"use client";
import { useCallback, useEffect, useState } from "react";
import type { Session } from "@supabase/supabase-js";
import { sb, comunidadActiva, CATEGORIAS } from "@/lib/supabase";

type Pub = { id: number; titulo: string; texto: string; categoria: string; creado: string; autor_nombre: string; likes: number; respuestas: number };
type Com = { id: number; texto: string; creado: string; perfiles: { nombre: string } | null };

const fecha = (t: string) => new Date(t).toLocaleDateString("es-AR", { day: "numeric", month: "short", year: "numeric" });
const nombreCat = (id: string) => CATEGORIAS.find((c) => c.id === id)?.nombre ?? id;

export default function Comunidad() {
  if (!comunidadActiva) return <EnPreparacion />;
  return <Foro />;
}

function EnPreparacion() {
  return (
    <div className="duo" style={{ alignItems: "start" }}>
      <div>
        <h2 style={{ marginBottom: 18 }}>Estamos preparando <span className="it">el espacio.</span></h2>
        <p className="lead suave">La comunidad abre pronto, con cuentas personales, preguntas y respuestas por tema y moderación del equipo de El Natural.</p>
        <p className="suave">Mientras tanto, seguinos en Instagram o escribinos.</p>
        <div className="acciones" style={{ marginTop: 26 }}><a className="btn" href="https://www.instagram.com/elnaturalvitalgrass/" target="_blank" rel="noopener">Seguir en Instagram</a><a className="btn btn-sec" href="/contacto/">Escribinos</a></div>
      </div>
      <ul className="faq" style={{ listStyle: "none", padding: 0, margin: 0 }}>
        {CATEGORIAS.map((c) => <li key={c.id} style={{ padding: "18px 0", borderBottom: "1px solid var(--linea)", font: "500 1.5rem var(--font-serif)", color: "var(--color-bosque)" }}>{c.nombre}</li>)}
      </ul>
    </div>
  );
}

function Foro() {
  const cli = sb()!;
  const [sesion, setSesion] = useState<Session | null>(null);
  const [cat, setCat] = useState<string>("");
  const [q, setQ] = useState("");
  const [pubs, setPubs] = useState<Pub[] | null>(null);
  const [abierta, setAbierta] = useState<Pub | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    cli.auth.getSession().then(({ data }) => setSesion(data.session));
    const { data } = cli.auth.onAuthStateChange((_e, s) => setSesion(s));
    return () => data.subscription.unsubscribe();
  }, [cli]);

  const cargar = useCallback(async () => {
    let consulta = cli.from("muro").select("id,titulo,texto,categoria,creado,autor_nombre,likes,respuestas").eq("estado", "publicado").order("fijado", { ascending: false }).order("creado", { ascending: false }).limit(50);
    if (cat) consulta = consulta.eq("categoria", cat);
    const limpio = q.trim().replace(/[%,()]/g, " ");
    if (limpio) consulta = consulta.or(`titulo.ilike.%${limpio}%,texto.ilike.%${limpio}%`);
    const { data, error } = await consulta;
    if (error) setError("No pudimos cargar las publicaciones."); else setPubs(data as Pub[]);
  }, [cli, cat, q]);
  useEffect(() => { const t = setTimeout(cargar, 250); return () => clearTimeout(t); }, [cargar]);

  if (abierta) return <Hilo pub={abierta} sesion={sesion} volver={() => { setAbierta(null); cargar(); }} />;
  return (
    <div style={{ display: "grid", gap: 32 }}>
      <Acceso sesion={sesion} />
      <div style={{ display: "flex", flexWrap: "wrap", gap: 12, alignItems: "end" }}>
        <div className="campo" style={{ flex: "1 1 260px" }}><label htmlFor="buscar">Buscar</label><input id="buscar" type="search" value={q} onChange={(e) => setQ(e.target.value)} placeholder="Recetas, cultivo, dudas…" /></div>
        <div className="campo" style={{ flex: "0 1 260px" }}><label htmlFor="cat">Categoría</label>
          <select id="cat" value={cat} onChange={(e) => setCat(e.target.value)}><option value="">Todas</option>{CATEGORIAS.map((c) => <option key={c.id} value={c.id}>{c.nombre}</option>)}</select>
        </div>
      </div>
      {sesion && <Publicar alPublicar={cargar} />}
      {error && <p className="error" role="alert">{error}</p>}
      {pubs === null ? <p className="suave">Cargando…</p> : pubs.length === 0 ? <p className="aviso">Todavía no hay publicaciones {cat ? `en ${nombreCat(cat)}` : ""}. {sesion ? "¡Abrí la primera!" : "Ingresá para abrir la primera."}</p> : (
        <ul style={{ listStyle: "none", padding: 0, margin: 0, borderTop: "1px solid var(--linea)" }}>
          {pubs.map((p) => (
            <li key={p.id} style={{ borderBottom: "1px solid var(--linea)" }}>
              <button onClick={() => setAbierta(p)} style={{ all: "unset", cursor: "pointer", display: "grid", gap: 6, padding: "20px 0", width: "100%" }}>
                <span className="chico" style={{ color: "var(--hoja-texto)", fontWeight: 600 }}>{nombreCat(p.categoria)}</span>
                <span style={{ font: "500 1.55rem/1.2 var(--font-serif)", color: "var(--color-bosque)" }}>{p.titulo}</span>
                <span className="chico suave">{p.autor_nombre} · {fecha(p.creado)} · {p.respuestas} respuestas · {p.likes} me gusta</span>
              </button>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
}

function Acceso({ sesion }: { sesion: Session | null }) {
  const cli = sb()!;
  const [modo, setModo] = useState<"entrar" | "registro">("entrar");
  const [msg, setMsg] = useState("");
  if (sesion) return (
    <p className="aviso" style={{ display: "flex", flexWrap: "wrap", gap: 12, justifyContent: "space-between", alignItems: "center" }}>
      <span>Ingresaste como <b>{sesion.user.email}</b>.</span>
      <button className="btn btn-sec" onClick={() => cli.auth.signOut()}>Salir</button>
    </p>
  );
  async function enviar(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const f = new FormData(e.currentTarget);
    const email = String(f.get("email")), password = String(f.get("password"));
    if (password.length < 8) { setMsg("La contraseña necesita al menos 8 caracteres."); return; }
    const r = modo === "entrar"
      ? await cli.auth.signInWithPassword({ email, password })
      : await cli.auth.signUp({ email, password, options: { data: { nombre: String(f.get("nombre") || "") } } });
    if (r.error) setMsg(modo === "entrar" ? "E-mail o contraseña incorrectos." : "No pudimos crear la cuenta. Revisá los datos.");
    else if (modo === "registro") setMsg("Te enviamos un e-mail para confirmar tu cuenta.");
  }
  return (
    <form className="form aviso" onSubmit={enviar}>
      <p style={{ margin: 0 }}><b>{modo === "entrar" ? "Ingresá para publicar y comentar." : "Creá tu cuenta."}</b> Leer es libre.</p>
      <div className="form-2">
        {modo === "registro" && <div className="campo"><label htmlFor="c-nombre">Nombre</label><input id="c-nombre" name="nombre" autoComplete="name" required /></div>}
        <div className="campo"><label htmlFor="c-email">E-mail</label><input id="c-email" name="email" type="email" autoComplete="email" required /></div>
        <div className="campo"><label htmlFor="c-pass">Contraseña</label><input id="c-pass" name="password" type="password" autoComplete={modo === "entrar" ? "current-password" : "new-password"} required minLength={8} /></div>
      </div>
      {msg && <p role="status" className="chico">{msg}</p>}
      <div className="acciones"><button className="btn" type="submit">{modo === "entrar" ? "Ingresar" : "Crear cuenta"}</button>
        <button type="button" className="enlace" style={{ background: "none", cursor: "pointer" }} onClick={() => { setModo(modo === "entrar" ? "registro" : "entrar"); setMsg(""); }}>{modo === "entrar" ? "Crear una cuenta" : "Ya tengo cuenta"}</button></div>
    </form>
  );
}

function Publicar({ alPublicar }: { alPublicar: () => void }) {
  const cli = sb()!;
  const [msg, setMsg] = useState("");
  async function enviar(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget, f = new FormData(form);
    const titulo = String(f.get("titulo")).trim(), texto = String(f.get("texto")).trim();
    if (titulo.length < 3) { setMsg("El título necesita al menos 3 caracteres."); return; }
    const { error } = await cli.from("publicaciones").insert({ titulo, texto, categoria: String(f.get("categoria")) });
    if (error) setMsg("No pudimos publicar. Probá de nuevo."); else { form.reset(); setMsg("Publicado."); alPublicar(); }
  }
  return (
    <details className="faq" style={{ borderTop: 0 }}>
      <summary>Nueva publicación</summary>
      <form className="form" onSubmit={enviar} style={{ paddingBottom: 24 }}>
        <div className="form-2">
          <div className="campo"><label htmlFor="p-titulo">Título</label><input id="p-titulo" name="titulo" maxLength={120} required /></div>
          <div className="campo"><label htmlFor="p-cat">Categoría</label><select id="p-cat" name="categoria">{CATEGORIAS.map((c) => <option key={c.id} value={c.id}>{c.nombre}</option>)}</select></div>
        </div>
        <div className="campo"><label htmlFor="p-texto">Texto</label><textarea id="p-texto" name="texto" rows={4} maxLength={5000} /></div>
        <p className="chico suave">Recordá: compartimos experiencias, no indicaciones médicas. El equipo modera las publicaciones.</p>
        {msg && <p role="status" className="chico">{msg}</p>}
        <div><button className="btn" type="submit">Publicar</button></div>
      </form>
    </details>
  );
}

function Hilo({ pub, sesion, volver }: { pub: Pub; sesion: Session | null; volver: () => void }) {
  const cli = sb()!;
  const [coms, setComs] = useState<Com[]>([]);
  const [msg, setMsg] = useState("");
  const consultar = useCallback(() => cli.from("comentarios").select("id,texto,creado,perfiles(nombre)").eq("publicacion", pub.id).eq("estado", "publicado").order("creado"), [cli, pub.id]);
  const cargar = useCallback(async () => setComs(((await consultar()).data as unknown as Com[]) ?? []), [consultar]);
  useEffect(() => {
    let vivo = true;
    consultar().then(({ data }) => { if (vivo) setComs((data as unknown as Com[]) ?? []); });
    return () => { vivo = false; };
  }, [consultar]);
  async function comentar(e: React.FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const form = e.currentTarget, texto = String(new FormData(form).get("texto")).trim();
    if (!texto) return;
    const { error } = await cli.from("comentarios").insert({ publicacion: pub.id, texto });
    if (error) setMsg("No pudimos enviar la respuesta."); else { form.reset(); setMsg(""); cargar(); }
  }
  async function reportar() {
    const { error } = await cli.from("reportes").insert({ publicacion: pub.id, motivo: "Reportado desde el sitio" });
    setMsg(error ? "No pudimos enviar el reporte." : "Gracias, el equipo lo va a revisar.");
  }
  return (
    <article style={{ display: "grid", gap: 20, maxWidth: 760 }}>
      <button className="enlace" style={{ background: "none", cursor: "pointer", justifySelf: "start" }} onClick={volver}>← Volver</button>
      <span className="chico" style={{ color: "var(--hoja-texto)", fontWeight: 600 }}>{nombreCat(pub.categoria)}</span>
      <h2>{pub.titulo}</h2>
      <p className="chico suave">{pub.autor_nombre} · {fecha(pub.creado)}</p>
      <p style={{ whiteSpace: "pre-wrap" }}>{pub.texto}</p>
      <h3 style={{ marginTop: 16 }}>Respuestas</h3>
      {coms.length === 0 ? <p className="suave">Todavía no hay respuestas.</p> : coms.map((c) => (
        <div key={c.id} style={{ borderTop: "1px solid var(--linea)", paddingTop: 14 }}><p className="chico suave">{c.perfiles?.nombre ?? "Miembro"} · {fecha(c.creado)}</p><p style={{ whiteSpace: "pre-wrap" }}>{c.texto}</p></div>
      ))}
      {sesion ? (
        <form className="form" onSubmit={comentar}>
          <div className="campo"><label htmlFor="r-texto">Tu respuesta</label><textarea id="r-texto" name="texto" rows={3} maxLength={2000} required /></div>
          <div className="acciones"><button className="btn" type="submit">Responder</button><button type="button" className="btn btn-sec" onClick={reportar}>Reportar publicación</button></div>
        </form>
      ) : <p className="aviso">Ingresá para responder.</p>}
      {msg && <p role="status" className="chico">{msg}</p>}
    </article>
  );
}
