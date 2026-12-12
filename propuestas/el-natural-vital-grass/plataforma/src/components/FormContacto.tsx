"use client";
import { useState } from "react";

const MOTIVOS = [
  { v: "pedido", t: "Pedido o producto" },
  { v: "comercial", t: "Consulta comercial" },
  { v: "distribuidor", t: "Quiero ser distribuidor" },
  { v: "eventos", t: "Eventos y alianzas" },
  { v: "prensa", t: "Prensa" },
  { v: "otro", t: "Otro" },
];

type Errores = Partial<Record<"nombre" | "email" | "mensaje" | "acepto" | "envio", string>>;

/**
 * Formulario de contacto con Netlify Forms (gratis, sin servidor propio).
 * Antispam: campo trampa oculto (honeypot) + tiempo mínimo de llenado.
 * Solo muestra "enviado" si Netlify respondió OK.
 */
export default function FormContacto({ motivoInicial = "pedido" }: { motivoInicial?: string }) {
  const [errores, setErrores] = useState<Errores>({});
  const [estado, setEstado] = useState<"listo" | "enviando" | "ok">("listo");
  const [inicio] = useState(() => Date.now());

  async function enviar(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const err: Errores = {};
    const nombre = String(f.get("nombre") || "").trim();
    const email = String(f.get("email") || "").trim();
    const mensaje = String(f.get("mensaje") || "").trim();
    if (nombre.length < 2) err.nombre = "Escribí tu nombre.";
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) err.email = "Revisá el e-mail.";
    if (mensaje.length < 10) err.mensaje = "Contanos un poco más (mínimo 10 caracteres).";
    if (!f.get("acepto")) err.acepto = "Necesitamos tu consentimiento para responderte.";
    setErrores(err);
    if (Object.keys(err).length) return;
    if (f.get("sitio-web") || Date.now() - inicio < 2500) { setEstado("ok"); return; } // bot: se descarta en silencio
    setEstado("enviando");
    try {
      f.set("form-name", "contacto");
      const r = await fetch("/__forms.html", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: new URLSearchParams(f as unknown as Record<string, string>).toString(),
      });
      if (!r.ok) throw new Error(String(r.status));
      setEstado("ok");
    } catch {
      setEstado("listo");
      setErrores({ envio: "No pudimos enviar el mensaje. Probá de nuevo o escribinos por Instagram." });
    }
  }

  if (estado === "ok")
    return <div className="estado-ok" role="status"><b>¡Gracias!</b> Recibimos tu mensaje y te respondemos a la brevedad.</div>;

  const inv = (k: keyof Errores) => (errores[k] ? { "aria-invalid": true, "aria-describedby": `err-${k}` } : {});
  return (
    <form className="form" onSubmit={enviar} noValidate>
      <p className="oculto"><label>No completar <input name="sitio-web" tabIndex={-1} autoComplete="off" /></label></p>
      <div className="form-2">
        <div className="campo">
          <label htmlFor="nombre">Nombre</label>
          <input id="nombre" name="nombre" autoComplete="name" required {...inv("nombre")} />
          {errores.nombre && <span className="error" id="err-nombre">{errores.nombre}</span>}
        </div>
        <div className="campo">
          <label htmlFor="email">E-mail</label>
          <input id="email" name="email" type="email" autoComplete="email" required {...inv("email")} />
          {errores.email && <span className="error" id="err-email">{errores.email}</span>}
        </div>
      </div>
      <div className="form-2">
        <div className="campo">
          <label htmlFor="telefono">Teléfono (opcional)</label>
          <input id="telefono" name="telefono" type="tel" autoComplete="tel" />
        </div>
        <div className="campo">
          <label htmlFor="motivo">Motivo</label>
          <select id="motivo" name="motivo" defaultValue={motivoInicial}>
            {MOTIVOS.map((m) => <option key={m.v} value={m.v}>{m.t}</option>)}
          </select>
        </div>
      </div>
      <div className="campo">
        <label htmlFor="mensaje">Mensaje</label>
        <textarea id="mensaje" name="mensaje" rows={5} required maxLength={3000} {...inv("mensaje")} />
        {errores.mensaje && <span className="error" id="err-mensaje">{errores.mensaje}</span>}
      </div>
      <div>
        <label className="check"><input type="checkbox" name="acepto" value="si" {...inv("acepto")} /> <span>Acepto que El Natural use estos datos solo para responder mi consulta, según la <a className="enlace" href="/privacidad/">política de privacidad</a>.</span></label>
        {errores.acepto && <span className="error" id="err-acepto">{errores.acepto}</span>}
      </div>
      {errores.envio && <p className="error" role="alert">{errores.envio}</p>}
      <div><button className="btn" type="submit" disabled={estado === "enviando"}>{estado === "enviando" ? "Enviando…" : "Enviar mensaje"}</button></div>
    </form>
  );
}
