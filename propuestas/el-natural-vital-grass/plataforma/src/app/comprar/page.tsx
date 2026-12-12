import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import { PaginaCabeza, BotonesCompra } from "@/components/Piezas";
import { sitio, productos, precioTexto, canalPedido } from "@/lib/contenido";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "Cómo comprar",
  descripcion: "Cómo comprar Vital Grass: pedido por mensaje con entrega refrigerada en zona norte, y tienda en Liberty.",
  ruta: "/comprar/",
});

export default function Comprar() {
  const enLiberty = productos().filter((p) => p.libertyUrl);
  return (
    <>
      <JsonLd data={migas([{ nombre: "Comprar", ruta: "/comprar/" }])} />
      <PaginaCabeza migas={[{ texto: "Comprar" }]} rotulo="Comprar" titulo={<>Hoy por mensaje, <span className="it">pronto en Liberty.</span></>} lead="Empezamos cerca: pedís por mensaje y coordinamos la entrega. Cuando cada producto esté publicado en nuestra tienda de Liberty, vas a poder comprarlo desde su ficha.">
        <div style={{ marginTop: 32 }}><BotonesCompra /></div>
      </PaginaCabeza>
      <section className="banda">
        <div className="wrap">
          <ol className="pasos" style={{ listStyle: "none", padding: 0, margin: 0 }}>
            {[
              { t: "Escribinos", d: `Mandanos un mensaje por ${canalPedido()} con lo que querés: shot, sachet, caja o caja regalo.` },
              { t: "Coordinamos", d: "Te confirmamos stock, precio, forma de pago y día de entrega." },
              { t: "Recibís en frío", d: `Entregamos en ${sitio.entrega.zona}. ${sitio.entrega.detalle}` },
              { t: "A la heladera", d: "Guardalo siempre refrigerado y tomalo antes de la fecha del envase." },
            ].map((p, i) => (
              <li key={p.t} className="paso" style={{ borderColor: "var(--linea)" }}>
                <span className="paso-num" style={{ color: "var(--color-hoja)" }} aria-hidden="true">{i + 1}</span>
                <h3 style={{ color: "var(--color-bosque)" }}>{p.t}</h3>
                <p className="suave">{p.d}</p>
              </li>
            ))}
          </ol>
        </div>
      </section>
      <section className="banda banda-marfil">
        <div className="wrap duo" style={{ alignItems: "start" }}>
          <div>
            <p className="rotulo">Liberty</p>
            <h2>Nuestra tienda <span className="it">en Liberty.</span></h2>
            <p className="lead suave" style={{ marginTop: 22 }}>Liberty es un marketplace donde vas a poder ver el catálogo y comprar. La entrega la coordina siempre El Natural, que responde por la cadena de frío.</p>
            {sitio.liberty.tienda
              ? <div className="acciones" style={{ marginTop: 28 }}><a className="btn" href={sitio.liberty.tienda} target="_blank" rel="noopener">Ir a la tienda en Liberty</a></div>
              : <p className="aviso" style={{ marginTop: 28 }}>La tienda todavía no está publicada. Mientras tanto, todos los pedidos se hacen por mensaje.</p>}
          </div>
          <div className="tabla" style={{ margin: 0 }}>
            <table className="datos">
              <caption className="oculto">Presentaciones y dónde comprarlas</caption>
              <thead><tr><th scope="col">Presentación</th><th scope="col">Precio</th><th scope="col" style={{ textAlign: "right" }}>Liberty</th></tr></thead>
              <tbody>
                {productos().map((p) => (
                  <tr key={p.slug}>
                    <td><Link className="enlace" href={`/productos/${p.slug}/`}>{p.nombre}</Link></td>
                    <td>{precioTexto(p)}</td>
                    <td>{p.libertyUrl ? <a className="enlace" href={p.libertyUrl} target="_blank" rel="noopener">Comprar</a> : "Por mensaje"}</td>
                  </tr>
                ))}
              </tbody>
            </table>
            {enLiberty.length === 0 && <p className="chico suave" style={{ padding: "12px 16px" }}>Ningún producto publicado en Liberty todavía.</p>}
          </div>
        </div>
      </section>
    </>
  );
}
