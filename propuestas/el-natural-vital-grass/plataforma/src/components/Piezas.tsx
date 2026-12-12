import Link from "next/link";
import Foto from "./Foto";
import {
  type Producto, type Nota, categorias, etiquetaDisponibilidad, precioTexto, evidencias, tiposNota,
  enlaceWhatsApp, canalPedido, sitio,
} from "@/lib/contenido";

export function PaginaCabeza({ titulo, lead, migas, rotulo, children }: {
  titulo: React.ReactNode; lead?: React.ReactNode; rotulo?: string;
  migas?: { href?: string; texto: string }[]; children?: React.ReactNode;
}) {
  return (
    <section className="pagina-cabeza">
      <div className="wrap">
        {migas && (
          <nav className="migas" aria-label="Migas de pan">
            <Link href="/">Inicio</Link>
            {migas.map((m) => (
              <span key={m.texto} style={{ display: "contents" }}>
                <span aria-hidden="true">/</span>
                {m.href ? <Link href={m.href}>{m.texto}</Link> : <span aria-current="page">{m.texto}</span>}
              </span>
            ))}
          </nav>
        )}
        {rotulo && <p className="rotulo">{rotulo}</p>}
        <h1>{titulo}</h1>
        {lead && <p className="lead suave">{lead}</p>}
        {children}
      </div>
    </section>
  );
}

export function TarjetaProducto({ p }: { p: Producto }) {
  const cat = categorias.find((c) => c.slug === p.categoria)?.nombre;
  return (
    <Link href={`/productos/${p.slug}/`} className="producto aparece">
      <div className="producto-foto">
        <Foto nombre={p.foto} alt={`${p.nombre} de Vital Grass`} sizes="(max-width: 520px) 92vw, (max-width: 1020px) 46vw, 300px" />
      </div>
      <div className="producto-txt">
        <span className="chico suave">{cat}</span>
        <h3>{p.nombre}</h3>
        <p className="suave chico">{p.resumen}</p>
        <div className="producto-pie"><b>{precioTexto(p)}</b><span>{p.contenido || "Ver ficha"}</span></div>
      </div>
    </Link>
  );
}

export function EtiquetaEvidencia({ e }: { e: Nota["evidencia"] }) {
  return <span className={`evid evid-${e}`} title={evidencias[e].explica}>{evidencias[e].nombre}</span>;
}

export function TarjetaNota({ n }: { n: Nota }) {
  return (
    <Link href={`/conocimiento/${n.slug}/`} className="nota aparece">
      <EtiquetaEvidencia e={n.evidencia} />
      <h3>{n.titulo}</h3>
      <p className="suave chico">{n.resumen}</p>
      <span className="meta"><span>{tiposNota[n.tipo]}</span><span>{n.minutos} min de lectura</span></span>
    </Link>
  );
}

/** Acciones de compra reales: Liberty solo si hay enlace cargado; si no, pedido por mensaje. */
export function BotonesCompra({ p, barra = false }: { p?: Producto; barra?: boolean }) {
  const liberty = p ? p.libertyUrl : sitio.liberty.tienda;
  const texto = p ? `${sitio.whatsapp.mensajeBase}: ${p.nombre}` : undefined;
  const cls = barra ? "barra-compra" : "acciones";
  return (
    <div className={cls}>
      {liberty && <a className="btn" href={liberty} target="_blank" rel="noopener">Comprar en Liberty</a>}
      <a className={liberty ? "btn btn-sec" : "btn"} href={enlaceWhatsApp(texto)} target="_blank" rel="noopener">
        Pedir por {canalPedido()}
      </a>
    </div>
  );
}

export function Disponibilidad({ p }: { p: Producto }) {
  return <>{etiquetaDisponibilidad[p.disponibilidad]}</>;
}
