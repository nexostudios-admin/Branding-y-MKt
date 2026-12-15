import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import { enlaceWhatsApp } from "@/lib/contenido";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "La Isla del Natural · Próximamente",
  descripcion: "Próximamente: La Isla del Natural, el nuevo espacio de El Natural en el Delta de Tigre. Encuentros, Stream desde la Isla y mentorías para cultivar tu propio pasto de trigo.",
  ruta: "/la-isla/",
});

const QUE = [
  { t: "Stream desde la Isla", d: "El programa de El Natural, en vivo desde el río: cultivo, la mesa, invitados y tus preguntas." },
  { t: "Encuentros", d: "Jornadas de cosecha, desayunos verdes y talleres de cultivo en la isla." },
  { t: "Mentorías de cultivo", d: "Un video gratis con el paso a paso y un kit para armar tu cajón de pasto de trigo en casa." },
];
const KIT = ["Bandeja", "Semillas", "Tierra", "Botellita", "Cuchara de madera", "Guía paso a paso en PDF"];
const AVISO = "Hola, quiero que me avisen cuando abra La Isla del Natural.";

export default function LaIsla() {
  return (
    <>
      <JsonLd data={migas([{ nombre: "La Isla del Natural", ruta: "/la-isla/" }])} />
      <section className="banda banda-bosque banda-rio" style={{ paddingTop: "clamp(40px, 6vw, 80px)" }}>
        <div className="wrap duo">
          <div>
            <nav className="migas" aria-label="Migas de pan" style={{ marginBottom: 26, color: "color-mix(in srgb, var(--color-crudo) 75%, transparent)" }}>
              <Link href="/">Inicio</Link><span aria-hidden="true">/</span><span aria-current="page">La Isla</span>
            </nav>
            <p className="isla-pronto">Próximamente</p>
            <h1>Un lugar propio, <span className="it">en el río.</span></h1>
            <p className="lead suave" style={{ marginTop: 22 }}>La Isla del Natural es el nuevo espacio de El Natural en el Delta de Tigre. Ahí vamos a cultivar, grabar y recibirte. Vas a poder seguir todo el proceso desde el primer día.</p>
            <div className="acciones" style={{ marginTop: 30 }}>
              <a className="btn" href={enlaceWhatsApp(AVISO)} rel="noopener" target="_blank">Quiero que me avisen</a>
              <Link className="btn btn-sec" href="/productos/">Mientras tanto, Vital Grass</Link>
            </div>
          </div>
          <div style={{ display: "grid", placeItems: "center" }}>
            <img className="isla-logo" src="/img/marca/la-isla-principal-crema-600.webp" alt="La Isla del Natural" width={600} height={648} />
          </div>
        </div>
      </section>

      <section className="banda">
        <div className="wrap">
          <p className="rotulo">Qué va a ser</p>
          <h2>Tres formas de <span className="it">vivir la isla.</span></h2>
          <ul className="isla-items" style={{ marginTop: 34 }}>
            {QUE.map((q) => (
              <li key={q.t} style={{ borderColor: "color-mix(in srgb, var(--color-bosque) 18%, transparent)" }}>
                <h3 style={{ color: "var(--color-bosque)" }}>{q.t}</h3>
                <p className="suave" style={{ margin: 0 }}>{q.d}</p>
              </li>
            ))}
          </ul>
        </div>
      </section>

      <section className="banda banda-marfil">
        <div className="wrap duo" style={{ alignItems: "start" }}>
          <div>
            <p className="rotulo">Mentorías · estimadas para enero</p>
            <h2>Cultivá tu propio <span className="it">pasto de trigo.</span></h2>
            <p className="lead suave" style={{ marginTop: 22 }}>Vamos a publicar un video gratis con el paso a paso. Para hacerlo en casa, vas a poder comprar el kit y las máquinas para el jugo.</p>
          </div>
          <div>
            <h3>Qué trae el kit</h3>
            <ul className="isla-kit">{KIT.map((k) => <li key={k}>{k}</li>)}</ul>
            <p className="chico suave" style={{ marginTop: 18 }}>El contenido final, los precios y la fecha de lanzamiento se confirman al abrir la venta.</p>
            <div className="acciones" style={{ marginTop: 24 }}>
              <a className="btn" href={enlaceWhatsApp("Hola, quiero que me avisen cuando salgan las mentorías de cultivo.")} rel="noopener" target="_blank">Avisame cuando salga</a>
            </div>
          </div>
        </div>
      </section>

      <section className="banda banda-bosque banda-rio">
        <div className="wrap" style={{ textAlign: "center" }}>
          <img src="/img/marca/la-isla-sello-rio-600.webp" alt="" width={600} height={600} loading="lazy" style={{ width: 180, margin: "0 auto 24px" }} />
          <p className="isla-firma">Volver a la tierra es volver a vos.</p>
          <p className="suave" style={{ marginTop: 16 }}>La Isla del Natural · Delta de Tigre</p>
        </div>
      </section>
    </>
  );
}
