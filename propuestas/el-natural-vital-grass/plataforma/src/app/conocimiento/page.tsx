import { PaginaCabeza, TarjetaNota } from "@/components/Piezas";
import JsonLd from "@/components/JsonLd";
import { notas, evidencias, tiposNota, type Evidencia } from "@/lib/contenido";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "Centro de conocimiento",
  descripcion: "Artículos, guías, recetas e investigación sobre el pasto de trigo y la clorofila, con fuentes y nivel de evidencia en cada nota.",
  ruta: "/conocimiento/",
});

export default function Conocimiento() {
  const todas = notas();
  const fuentes = new Map<string, string>();
  todas.forEach((n) => n.fuentes.forEach((f) => fuentes.set(f.url, f.titulo)));
  const tipos = [...new Set(todas.map((n) => n.tipo))];
  return (
    <>
      <JsonLd data={migas([{ nombre: "Conocimiento", ruta: "/conocimiento/" }])} />
      <PaginaCabeza
        migas={[{ texto: "Conocimiento" }]}
        rotulo="Centro de conocimiento"
        titulo={<>Todo lo que sabemos <span className="it">del pasto de trigo.</span></>}
        lead="Historia, ciencia, guías y recetas, contadas con datos y sin exagerar. Cada nota dice qué tipo de evidencia la respalda, para que sepas qué estás leyendo."
      />
      <section className="banda" style={{ paddingBottom: 24 }}>
        <div className="wrap">
          <h2 className="oculto">Niveles de evidencia</h2>
          <ul className="notas" style={{ listStyle: "none", padding: 0, margin: 0, gridTemplateColumns: "repeat(auto-fit, minmax(min(100%, 240px), 1fr))" }}>
            {(Object.keys(evidencias) as Evidencia[]).map((e) => (
              <li key={e} style={{ display: "grid", gap: 10 }}>
                <span className={`evid evid-${e}`}>{evidencias[e].nombre}</span>
                <span className="chico suave">{evidencias[e].explica}</span>
              </li>
            ))}
          </ul>
        </div>
      </section>
      {tipos.map((t) => (
        <section className="banda" key={t} style={{ paddingBlock: 40 }}>
          <div className="wrap">
            <h2 style={{ fontSize: "clamp(1.7rem,2.6vw,2.2rem)", marginBottom: 28 }}>{tiposNota[t]}{t === "historia" || t === "investigacion" ? "" : "s"}</h2>
            <div className="notas">{todas.filter((n) => n.tipo === t).map((n) => <TarjetaNota key={n.slug} n={n} />)}</div>
          </div>
        </section>
      ))}
      <section className="banda banda-marfil" id="bibliografia">
        <div className="wrap" style={{ maxWidth: 900 }}>
          <h2 style={{ marginBottom: 24 }}>Bibliografía</h2>
          <ol className="prosa" style={{ paddingLeft: "1.2em" }}>
            {[...fuentes].map(([url, titulo]) => <li key={url}><a className="enlace" href={url} target="_blank" rel="noopener">{titulo}</a></li>)}
          </ol>
          <p className="chico suave" style={{ marginTop: 24 }}>Próximamente: entrevistas, videos y novedades. Ningún contenido científico se traduce automáticamente: cada versión en otro idioma se publica después de una revisión.</p>
        </div>
      </section>
    </>
  );
}
