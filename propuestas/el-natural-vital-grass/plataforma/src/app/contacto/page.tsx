import JsonLd from "@/components/JsonLd";
import FormContacto from "@/components/FormContacto";
import { PaginaCabeza } from "@/components/Piezas";
import { sitio, enlaceWhatsApp, canalPedido, telefono, telefonoTel } from "@/lib/contenido";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "Contacto",
  descripcion: "Pedidos, consultas comerciales, distribuidores, eventos y prensa. Escribile a El Natural.",
  ruta: "/contacto/",
});

export default function Contacto() {
  return (
    <>
      <JsonLd data={migas([{ nombre: "Contacto", ruta: "/contacto/" }])} />
      <PaginaCabeza migas={[{ texto: "Contacto" }]} rotulo="Contacto" titulo={<>Hablemos.</>} lead="Pedidos, consultas comerciales, distribuidores, eventos, prensa y alianzas. Te respondemos a la brevedad." />
      <section className="banda">
        <div className="wrap duo" style={{ alignItems: "start" }}>
          <div><FormContacto /></div>
          <div style={{ display: "grid", gap: 28 }}>
            <div>
              <h2 style={{ fontSize: "1.8rem", marginBottom: 10 }}>Pedidos y consultas</h2>
              <p className="suave">La forma más rápida es por mensaje.</p>
              <p><a className="enlace" href={enlaceWhatsApp()} target="_blank" rel="noopener">Escribir por {canalPedido()}</a></p>
              {telefono() && <p className="suave">WhatsApp y teléfono: <a className="enlace" href={`tel:${telefonoTel()}`} style={{ whiteSpace: "nowrap" }}>{telefono()}</a></p>}
              {sitio.email && <p className="suave">E-mail: <a className="enlace" href={`mailto:${sitio.email}`} style={{ overflowWrap: "anywhere" }}>{sitio.email}</a></p>}
            </div>
            <div>
              <h2 style={{ fontSize: "1.8rem", marginBottom: 10 }}>Redes</h2>
              <p><a className="enlace" href={sitio.instagram.url} target="_blank" rel="noopener">Instagram @{sitio.instagram.usuario}</a></p>
            </div>
            <div>
              <h2 style={{ fontSize: "1.8rem", marginBottom: 10 }}>Dónde estamos</h2>
              <p className="suave">{sitio.ubicacion}. {sitio.entrega.detalle}</p>
            </div>
            <div id="distribuidores" className="aviso" style={{ scrollMarginTop: 96 }}>
              <h2 style={{ fontSize: "1.6rem", marginBottom: 8 }}>Distribuidores y comercios</h2>
              <p className="suave">Cafeterías, dietéticas, gimnasios, centros holísticos: si querés ofrecer Vital Grass, elegí “Quiero ser distribuidor” en el formulario. Condiciones comerciales y zona se acuerdan con cada punto de venta.</p>
            </div>
          </div>
        </div>
      </section>
    </>
  );
}
