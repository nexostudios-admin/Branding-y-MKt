"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { useRef, useState, type FormEvent } from "react";
import { CircleAlert, CircleCheck, LoaderCircle, Send } from "lucide-react";
import { LIMITES, TIPOS_SERVICIO, normalizar, validar, type Consulta, type Errores } from "@/lib/contacto";
import { site, whatsappUrl } from "@/content/site";
import { WhatsAppIcon } from "./WhatsAppButton";
import { ESTATICO } from "@/lib/base";

type Estado = "idle" | "enviando" | "ok" | "error" | "no_configurado" | "limite";

const SERVICIO_POR_SLUG: Record<string, string> = {
  construccion: "3T Construcción",
  infraestructura: "3T Infraestructura",
  "espacios-verdes": "3T Espacios Verdes",
  "produccion-y-reciclado": "3T Producción y Reciclado",
  capacitacion: "3T Capacitación",
};

const campo =
  "mt-2 block w-full border border-[#cfccc0] bg-white px-4 py-3 text-[16px] text-grafito placeholder:text-[#8b9391] transition focus:border-verde focus:outline-none focus:ring-2 focus:ring-ocre aria-[invalid=true]:border-[#b3412a]";
const etiqueta = "font-display text-[13px] font-bold uppercase tracking-[0.08em] text-verde";

function FieldError({ id, msg }: { id: string; msg?: string }) {
  if (!msg) return null;
  return (
    <p id={id} className="mt-1.5 flex items-center gap-1.5 text-[14px] text-[#b3412a]">
      <CircleAlert aria-hidden className="h-4 w-4" /> {msg}
    </p>
  );
}

export function ContactForm() {
  const params = useSearchParams();
  const inicial = SERVICIO_POR_SLUG[params.get("servicio") ?? ""] ?? "";
  const [errores, setErrores] = useState<Errores>({});
  const [estado, setEstado] = useState<Estado>("idle");
  const [largo, setLargo] = useState(0);
  const formRef = useRef<HTMLFormElement>(null);
  const statusRef = useRef<HTMLDivElement>(null);

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    if (ESTATICO) return enviarPorWhatsApp();
    const fd = new FormData(e.currentTarget);
    const raw = Object.fromEntries(fd.entries()) as Record<string, unknown>;
    const datos: Consulta = normalizar(raw);
    const errs = validar(datos);
    setErrores(errs);
    if (Object.keys(errs).length) {
      const first = Object.keys(errs)[0];
      formRef.current?.querySelector<HTMLElement>(`[name="${first}"]`)?.focus();
      return;
    }
    setEstado("enviando");
    try {
      const r = await fetch("/api/contacto", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ ...datos, sitio_web: raw.sitio_web ?? "" }),
      });
      const j = await r.json().catch(() => ({}));
      if (r.ok && j.ok) {
        setEstado("ok");
        formRef.current?.reset();
        setLargo(0);
      } else if (r.status === 503) setEstado("no_configurado");
      else if (r.status === 429) setEstado("limite");
      else if (r.status === 422 && j.errores) {
        setErrores(j.errores);
        setEstado("idle");
      } else setEstado("error");
    } catch {
      setEstado("error");
    }
    requestAnimationFrame(() => statusRef.current?.focus());
  }

  /** Abre WhatsApp con la consulta armada. Solo exige los campos que hacen falta para responder. */
  function enviarPorWhatsApp() {
    const form = formRef.current;
    if (!form) return;
    const raw = Object.fromEntries(new FormData(form).entries()) as Record<string, unknown>;
    const d = normalizar(raw);
    const errs = validar(d);
    const necesarios: Errores = {};
    for (const k of ["nombre", "servicio", "mensaje"] as const) if (errs[k]) necesarios[k] = errs[k];
    setErrores(necesarios);
    if (Object.keys(necesarios).length) {
      form.querySelector<HTMLElement>(`[name="${Object.keys(necesarios)[0]}"]`)?.focus();
      return;
    }
    const texto = [
      `Hola, soy ${d.nombre}${d.organizacion ? ` (${d.organizacion})` : ""}.`,
      `Consulta por: ${d.servicio}.`,
      "",
      d.mensaje,
      d.email || d.telefono ? "" : null,
      d.email ? `Correo: ${d.email}` : null,
      d.telefono ? `Teléfono: ${d.telefono}` : null,
    ].filter((l) => l !== null).join("\n");
    const url = whatsappUrl(texto);
    if (url) window.open(url, "_blank", "noopener,noreferrer");
  }

  const wa = whatsappUrl();
  const alternativos = (
    <span>
      {wa || site.contacto.email ? " Podés escribirnos " : ""}
      {wa && <a className="font-semibold underline" href={wa} target="_blank" rel="noopener noreferrer">por WhatsApp</a>}
      {wa && site.contacto.email ? " o " : ""}
      {site.contacto.email && <a className="font-semibold underline" href={`mailto:${site.contacto.email}`}>por correo</a>}
      {wa || site.contacto.email ? "." : ""}
    </span>
  );

  if (estado === "ok") {
    return (
      <div ref={statusRef} tabIndex={-1} role="status" className="border-l-4 border-ocre bg-white p-8 outline-none">
        <CircleCheck aria-hidden className="h-10 w-10 text-[#1e7a55]" />
        <h3 className="mt-4 text-2xl font-extrabold">¡Gracias! Recibimos tu consulta.</h3>
        <p className="mt-2 text-suave">Te vamos a responder a la brevedad al correo que indicaste.</p>
        <button type="button" className="btn-outline mt-6" onClick={() => setEstado("idle")}>Enviar otra consulta</button>
      </div>
    );
  }

  const aria = (k: keyof Consulta) => ({ "aria-invalid": errores[k] ? true : undefined, "aria-describedby": errores[k] ? `err-${k}` : undefined });

  return (
    <form ref={formRef} noValidate onSubmit={onSubmit} className="grid gap-5 sm:grid-cols-2" aria-label="Formulario de consulta">
      <div className="sm:col-span-2">
        <label htmlFor="nombre" className={etiqueta}>Nombre y apellido <span aria-hidden className="text-[#b3412a]">*</span></label>
        <input id="nombre" name="nombre" autoComplete="name" required maxLength={LIMITES.nombre} className={campo} {...aria("nombre")} />
        <FieldError id="err-nombre" msg={errores.nombre} />
      </div>
      <div className="sm:col-span-2">
        <label htmlFor="organizacion" className={etiqueta}>Empresa / institución <span className="font-sans text-[13px] font-normal normal-case tracking-normal text-suave">(opcional)</span></label>
        <input id="organizacion" name="organizacion" autoComplete="organization" maxLength={LIMITES.organizacion} className={campo} {...aria("organizacion")} />
        <FieldError id="err-organizacion" msg={errores.organizacion} />
      </div>
      <div>
        <label htmlFor="email" className={etiqueta}>Correo electrónico {ESTATICO ? <span className="font-sans text-[13px] font-normal normal-case tracking-normal text-suave">(opcional)</span> : <span aria-hidden className="text-[#b3412a]">*</span>}</label>
        <input id="email" name="email" type="email" autoComplete="email" inputMode="email" required maxLength={LIMITES.email} className={campo} {...aria("email")} />
        <FieldError id="err-email" msg={errores.email} />
      </div>
      <div>
        <label htmlFor="telefono" className={etiqueta}>Teléfono / WhatsApp <span className="font-sans text-[13px] font-normal normal-case tracking-normal text-suave">(opcional)</span></label>
        <input id="telefono" name="telefono" type="tel" autoComplete="tel" inputMode="tel" maxLength={LIMITES.telefono} className={campo} {...aria("telefono")} />
        <FieldError id="err-telefono" msg={errores.telefono} />
      </div>
      <div className="sm:col-span-2">
        <label htmlFor="servicio" className={etiqueta}>Tipo de servicio <span aria-hidden className="text-[#b3412a]">*</span></label>
        <select id="servicio" name="servicio" required defaultValue={inicial} className={`${campo} appearance-none bg-[url('data:image/svg+xml,%3Csvg xmlns=%22http://www.w3.org/2000/svg%22 width=%2214%22 height=%228%22%3E%3Cpath d=%22M1 1l6 6 6-6%22 stroke=%22%23172B27%22 stroke-width=%222%22 fill=%22none%22/%3E%3C/svg%3E')] bg-[right_1rem_center] bg-no-repeat pr-10`} {...aria("servicio")}>
          <option value="" disabled>Seleccioná una opción</option>
          {TIPOS_SERVICIO.map((t) => <option key={t} value={t}>{t}</option>)}
        </select>
        <FieldError id="err-servicio" msg={errores.servicio} />
      </div>
      <div className="sm:col-span-2">
        <label htmlFor="mensaje" className={etiqueta}>Mensaje <span aria-hidden className="text-[#b3412a]">*</span></label>
        <textarea id="mensaje" name="mensaje" rows={6} required maxLength={LIMITES.mensaje} onChange={(e) => setLargo(e.target.value.length)}
          placeholder="Contanos qué necesitás: tipo de trabajo, lugar, superficie aproximada, plazos…" className={`${campo} resize-y`} {...aria("mensaje")} />
        <div className="flex justify-between"><FieldError id="err-mensaje" msg={errores.mensaje} /><span className="ml-auto mt-1.5 text-[13px] text-suave">{largo}/{LIMITES.mensaje}</span></div>
      </div>

      {/* Honeypot: invisible para personas */}
      <div aria-hidden className="absolute left-[-9999px] h-0 w-0 overflow-hidden">
        <label htmlFor="sitio_web">No completar</label>
        <input id="sitio_web" name="sitio_web" tabIndex={-1} autoComplete="off" />
      </div>

      <div className="sm:col-span-2">
        <label className="flex items-start gap-3 text-[15px] leading-snug">
          <input type="checkbox" name="consentimiento" className="mt-0.5 h-5 w-5 shrink-0 accent-verde" {...aria("consentimiento")} />
          <span>Acepto que la cooperativa use estos datos solo para responder mi consulta, según la <Link href="/privacidad" className="font-semibold text-verde underline">política de privacidad</Link>.</span>
        </label>
        <FieldError id="err-consentimiento" msg={errores.consentimiento} />
      </div>

      <div ref={statusRef} tabIndex={-1} aria-live="polite" className="outline-none sm:col-span-2">
        {estado === "no_configurado" && (
          <p role="alert" className="border-l-4 border-ocre bg-[#f3e6c4] p-4 text-[15px] text-grafito">
            <b>El envío por formulario todavía no está habilitado.</b> Tu mensaje no fue enviado.{alternativos}
          </p>
        )}
        {estado === "error" && (
          <p role="alert" className="border-l-4 border-[#b3412a] bg-[#f1dad3] p-4 text-[15px]">
            <b>No pudimos enviar tu consulta.</b> Probá de nuevo en unos minutos.{alternativos}
          </p>
        )}
        {estado === "limite" && (
          <p role="alert" className="border-l-4 border-[#b3412a] bg-[#f1dad3] p-4 text-[15px]">Recibimos varios envíos seguidos. Esperá unos minutos e intentá nuevamente.</p>
        )}
      </div>

      <div className="flex flex-wrap items-center gap-4 sm:col-span-2">
        {!ESTATICO && (
          <button type="submit" disabled={estado === "enviando"} className="btn-primary disabled:opacity-60">
            {estado === "enviando" ? <LoaderCircle aria-hidden className="h-4 w-4 animate-spin" /> : <Send aria-hidden className="h-4 w-4" />}
            {estado === "enviando" ? "Enviando…" : "Enviar consulta"}
          </button>
        )}
        {wa && (
          <button type="button" onClick={enviarPorWhatsApp} className="btn-whatsapp">
            <WhatsAppIcon /> Enviar por WhatsApp
          </button>
        )}
        <p className="text-[13px] text-suave"><span aria-hidden className="text-[#b3412a]">*</span> Campos obligatorios{ESTATICO ? ". La consulta se abre en WhatsApp para que la envíes desde tu teléfono." : wa ? ". Por WhatsApp alcanza con nombre, servicio y mensaje." : ""}</p>
      </div>
    </form>
  );
}
