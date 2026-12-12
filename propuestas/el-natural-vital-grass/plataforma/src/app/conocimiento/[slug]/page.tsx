import Link from "next/link";
import { notFound } from "next/navigation";
import JsonLd from "@/components/JsonLd";
import { EtiquetaEvidencia, TarjetaNota } from "@/components/Piezas";
import { notas, nota, tiposNota, evidencias, fechaLarga } from "@/lib/contenido";
import { meta, migas, URL_SITIO } from "@/lib/seo";

export const dynamicParams = false;
export function generateStaticParams() {
  return notas().map((n) => ({ slug: n.slug }));
}

export async function generateMetadata({ params }: PageProps<"/conocimiento/[slug]">) {
  const n = nota((await params).slug)!;
  return meta({ titulo: n.titulo, descripcion: n.resumen, ruta: `/conocimiento/${n.slug}/` });
}

/** Envuelve tablas del markdown para que hagan scroll horizontal en mobile. */
const conTablas = (html: string) => html.replace(/<table>/g, '<div class="tabla"><table>').replace(/<\/table>/g, "</table></div>");

export default async function NotaPagina({ params }: PageProps<"/conocimiento/[slug]">) {
  const n = nota((await params).slug);
  if (!n) notFound();
  const otras = notas().filter((o) => o.slug !== n.slug).slice(0, 3);
  return (
    <>
      <JsonLd data={{
        "@context": "https://schema.org", "@type": "Article", headline: n.titulo, description: n.resumen,
        datePublished: n.fecha, dateModified: n.revisado, inLanguage: "es-AR",
        author: { "@type": "Organization", name: "El Natural" }, publisher: { "@type": "Organization", name: "El Natural", logo: { "@type": "ImageObject", url: `${URL_SITIO}/img/marca/el-natural-apilado.png` } },
        mainEntityOfPage: `${URL_SITIO}/conocimiento/${n.slug}/`,
        citation: n.fuentes.map((f) => f.url),
      }} />
      <JsonLd data={migas([{ nombre: "Conocimiento", ruta: "/conocimiento/" }, { nombre: n.titulo, ruta: `/conocimiento/${n.slug}/` }])} />
      <article>
        <header className="pagina-cabeza">
          <div className="wrap" style={{ maxWidth: 940 }}>
            <nav className="migas" aria-label="Migas de pan">
              <Link href="/">Inicio</Link><span aria-hidden="true">/</span><Link href="/conocimiento/">Conocimiento</Link><span aria-hidden="true">/</span><span aria-current="page">{tiposNota[n.tipo]}</span>
            </nav>
            <EtiquetaEvidencia e={n.evidencia} />
            <h1 style={{ marginTop: 20 }}>{n.titulo}</h1>
            <p className="lead suave" style={{ marginTop: 20 }}>{n.resumen}</p>
            <p className="chico suave" style={{ marginTop: 20 }}>{tiposNota[n.tipo]} · {n.minutos} min de lectura · Revisado el <time dateTime={n.revisado}>{fechaLarga(n.revisado)}</time></p>
          </div>
        </header>
        <div className="banda" style={{ paddingTop: 48 }}>
          <div className="wrap" style={{ maxWidth: 940 }}>
            <div className="prosa" dangerouslySetInnerHTML={{ __html: conTablas(n.html) }} />
            <p className="aviso" style={{ marginTop: 40, maxWidth: "42rem" }}><b>{evidencias[n.evidencia].nombre}.</b> {evidencias[n.evidencia].explica} Esta información es educativa y no reemplaza la consulta con un profesional de la salud.</p>
            {n.fuentes.length > 0 && (
              <section style={{ marginTop: 40, maxWidth: "42rem" }}>
                <h2 style={{ fontSize: "1.6rem", marginBottom: 14 }}>Fuentes</h2>
                <ol className="chico" style={{ paddingLeft: "1.2em", display: "grid", gap: 8 }}>
                  {n.fuentes.map((f) => <li key={f.url}><a className="enlace" href={f.url} target="_blank" rel="noopener">{f.titulo}</a></li>)}
                </ol>
              </section>
            )}
          </div>
        </div>
      </article>
      <section className="banda banda-marfil">
        <div className="wrap">
          <h2 style={{ marginBottom: 32 }}>Seguí leyendo</h2>
          <div className="notas">{otras.map((o) => <TarjetaNota key={o.slug} n={o} />)}</div>
        </div>
      </section>
    </>
  );
}
