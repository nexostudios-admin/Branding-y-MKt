import Link from "next/link";
import { notFound } from "next/navigation";
import Foto from "@/components/Foto";
import JsonLd from "@/components/JsonLd";
import { BotonesCompra, TarjetaProducto } from "@/components/Piezas";
import { productos, producto, categorias, precioTexto, etiquetaDisponibilidad, canalPedido } from "@/lib/contenido";
import { meta, migas, URL_SITIO } from "@/lib/seo";

export const dynamicParams = false;
export function generateStaticParams() {
  return productos().map((p) => ({ slug: p.slug }));
}

export async function generateMetadata({ params }: PageProps<"/productos/[slug]">) {
  const p = producto((await params).slug)!;
  return meta({ titulo: `${p.nombre} · Vital Grass`, descripcion: `${p.resumen} ${p.descripcion}`, ruta: `/productos/${p.slug}/`, imagen: `/img/fotos/${p.foto}-640.webp` });
}

const pendiente = (v: string, texto = "A confirmar") => (v ? v : <span className="pendiente">{texto}</span>);

export default async function Ficha({ params }: PageProps<"/productos/[slug]">) {
  const p = producto((await params).slug);
  if (!p) notFound();
  const cat = categorias.find((c) => c.slug === p.categoria)!;
  const otros = productos().filter((o) => o.slug !== p.slug).slice(0, 3);
  // Product sin "offers" mientras no haya precio confirmado: no publicamos datos comerciales inventados.
  const ld = {
    "@context": "https://schema.org", "@type": "Product", name: `Vital Grass · ${p.nombre}`, description: p.descripcion,
    brand: { "@type": "Brand", name: "Vital Grass" }, category: cat.nombre,
    image: `${URL_SITIO}/img/fotos/${p.foto}-640.webp`, url: `${URL_SITIO}/productos/${p.slug}/`,
    ...(p.precio != null ? { offers: { "@type": "Offer", price: p.precio, priceCurrency: p.moneda, availability: p.disponibilidad === "disponible" ? "https://schema.org/InStock" : "https://schema.org/OutOfStock", url: p.libertyUrl || undefined } } : {}),
  };
  return (
    <div className="con-barra">
      <JsonLd data={ld} />
      <JsonLd data={migas([{ nombre: "Productos", ruta: "/productos/" }, { nombre: p.nombre, ruta: `/productos/${p.slug}/` }])} />
      <section className="banda" style={{ paddingTop: "clamp(32px,5vw,64px)" }}>
        <div className="wrap ficha">
          <div className="ficha-foto"><Foto nombre={p.foto} alt={`${p.nombre} de Vital Grass`} sizes="(max-width: 860px) 92vw, 46vw" prioridad /></div>
          <div>
            <nav className="migas" aria-label="Migas de pan">
              <Link href="/">Inicio</Link><span aria-hidden="true">/</span><Link href="/productos/">Productos</Link><span aria-hidden="true">/</span><span aria-current="page">{p.nombre}</span>
            </nav>
            <p className="rotulo">{p.marca} · {cat.nombre}</p>
            <h1>{p.nombre}</h1>
            <p className="lead suave" style={{ marginTop: 18 }}>{p.resumen}</p>
            <p style={{ font: "500 2rem/1 var(--font-serif)", color: "var(--color-bosque)", margin: "28px 0 6px" }}>{precioTexto(p)}</p>
            <p className="chico suave">{etiquetaDisponibilidad[p.disponibilidad]}</p>
            <div style={{ marginTop: 26 }}><BotonesCompra p={p} /></div>
            {!p.libertyUrl && <p className="chico suave" style={{ marginTop: 14 }}>Todavía no está publicado en Liberty: el pedido se coordina por {canalPedido()}.</p>}
            <p style={{ marginTop: 32 }}>{p.descripcion}</p>
            <dl>
              <dt>Presentación</dt><dd>{pendiente(p.contenido)}</dd>
              <dt>Ingredientes</dt><dd>{p.ingredientes}</dd>
              <dt>Modo de consumo</dt><dd>{p.consumo}</dd>
              <dt>Conservación</dt><dd>{p.conservacion}</dd>
              <dt>Información nutricional</dt>
              <dd>{p.nutricion === "propia" ? "Ver rótulo del envase." : <>Valores de referencia bibliográfica, no del producto. <Link className="enlace" href="/conocimiento/composicion-del-jugo/">Ver composición del jugo</Link></>}</dd>
              <dt>Origen</dt><dd>Cultivado y prensado en frío en Nordelta, Buenos Aires.</dd>
            </dl>
            <p className="aviso">Vital Grass es un alimento. Si estás embarazada o en lactancia, sos celíaco o tenés alergia al trigo, o tomás medicación, consultá con tu profesional antes de consumirlo.</p>
          </div>
        </div>
      </section>
      <section className="banda banda-marfil">
        <div className="wrap">
          <h2 style={{ marginBottom: 36 }}>Otras presentaciones</h2>
          <div className="productos" style={{ gridTemplateColumns: "repeat(auto-fit, minmax(min(100%, 260px), 1fr))" }}>{otros.map((o) => <TarjetaProducto key={o.slug} p={o} />)}</div>
        </div>
      </section>
      <BotonesCompra p={p} barra />
    </div>
  );
}
