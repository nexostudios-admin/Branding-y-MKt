import { NextResponse } from "next/server";
import { normalizar, validar } from "@/lib/contacto";

/**
 * Recibe el formulario de contacto y lo envía por correo con Resend (https://resend.com).
 * Variables requeridas (servidor): RESEND_API_KEY, CONTACT_TO_EMAIL, CONTACT_FROM_EMAIL.
 * Si faltan, responde 503 y el formulario ofrece los canales alternativos:
 * el sitio NUNCA simula un envío exitoso.
 */

export const runtime = "nodejs";

// Límite simple en memoria: 5 envíos cada 10 minutos por IP (por instancia).
const VENTANA_MS = 10 * 60 * 1000;
const MAX_ENVIOS = 5;
const registro = new Map<string, number[]>();

function limitado(ip: string) {
  const ahora = Date.now();
  const previos = (registro.get(ip) ?? []).filter((t) => ahora - t < VENTANA_MS);
  if (previos.length >= MAX_ENVIOS) return true;
  previos.push(ahora);
  registro.set(ip, previos);
  if (registro.size > 5000) registro.clear();
  return false;
}

const esc = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);

export async function POST(req: Request) {
  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() || "local";
  if (limitado(ip)) {
    return NextResponse.json({ ok: false, error: "rate_limited" }, { status: 429 });
  }

  let raw: Record<string, unknown>;
  try {
    raw = await req.json();
  } catch {
    return NextResponse.json({ ok: false, error: "invalid_body" }, { status: 400 });
  }

  // Honeypot anti-spam: campo oculto que una persona no completa.
  if (typeof raw.sitio_web === "string" && raw.sitio_web.trim() !== "") {
    return NextResponse.json({ ok: true });
  }

  const consulta = normalizar(raw);
  const errores = validar(consulta);
  if (Object.keys(errores).length) {
    return NextResponse.json({ ok: false, error: "validation", errores }, { status: 422 });
  }

  const { RESEND_API_KEY, CONTACT_TO_EMAIL, CONTACT_FROM_EMAIL } = process.env;
  if (!RESEND_API_KEY || !CONTACT_TO_EMAIL || !CONTACT_FROM_EMAIL) {
    console.warn("[contacto] Envío no configurado: faltan variables RESEND_API_KEY / CONTACT_TO_EMAIL / CONTACT_FROM_EMAIL");
    return NextResponse.json({ ok: false, error: "not_configured" }, { status: 503 });
  }

  const filas: [string, string][] = [
    ["Nombre", consulta.nombre],
    ["Organización", consulta.organizacion || "—"],
    ["Correo", consulta.email],
    ["Teléfono", consulta.telefono || "—"],
    ["Servicio", consulta.servicio],
  ];
  const html = `<div style="font-family:Arial,sans-serif;color:#30383A">
    <h2 style="color:#172B27;margin:0 0 12px">Nueva consulta desde la web</h2>
    <table cellpadding="6" style="border-collapse:collapse">${filas
      .map(([k, v]) => `<tr><td style="font-weight:bold;color:#172B27">${k}</td><td>${esc(v)}</td></tr>`)
      .join("")}</table>
    <p style="margin-top:16px;white-space:pre-wrap">${esc(consulta.mensaje)}</p>
  </div>`;
  const text = `${filas.map(([k, v]) => `${k}: ${v}`).join("\n")}\n\n${consulta.mensaje}`;

  try {
    const r = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${RESEND_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: CONTACT_FROM_EMAIL,
        to: CONTACT_TO_EMAIL.split(",").map((s) => s.trim()),
        reply_to: consulta.email,
        subject: `Consulta web · ${consulta.servicio} · ${consulta.nombre}`,
        html,
        text,
      }),
      signal: AbortSignal.timeout(10000),
    });
    if (!r.ok) {
      console.error("[contacto] Resend respondió", r.status, await r.text().catch(() => ""));
      return NextResponse.json({ ok: false, error: "send_failed" }, { status: 502 });
    }
  } catch (err) {
    console.error("[contacto] Error de envío", err);
    return NextResponse.json({ ok: false, error: "send_failed" }, { status: 502 });
  }

  return NextResponse.json({ ok: true });
}
