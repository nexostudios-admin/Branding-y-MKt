import Link from "next/link";
import Foto from "@/components/Foto";
import JsonLd from "@/components/JsonLd";
import { PaginaCabeza } from "@/components/Piezas";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "Nuestra historia",
  descripcion: "El Natural cultiva su propio pasto de trigo en Nordelta y lo prensa en frío. Procesos cortos, origen visible y comunicación honesta.",
  ruta: "/nuestra-historia/",
});

const VALORES = [
  { t: "Origen", d: "Cultivo propio, de la semilla a la botella." },
  { t: "Transparencia", d: "Lo que se sabe, y lo que todavía se estudia." },
  { t: "Calidad", d: "Producto fresco y cuidado en cada paso." },
  { t: "Comunidad", d: "Personas que eligen lo que comen por su origen." },
];

export default function Historia() {
  return (
    <>
      <JsonLd data={migas([{ nombre: "Nuestra historia", ruta: "/nuestra-historia/" }])} />
      <PaginaCabeza
        migas={[{ texto: "Nuestra historia" }]}
        rotulo="Nuestra historia"
        titulo={<>Cultivamos lo que <span className="it">ofrecemos.</span></>}
        lead="El Natural nace para acercar el pasto de trigo a la vida cotidiana, con información clara sobre su origen. Lo cultivamos y lo prensamos en frío en Nordelta."
      />
      <section className="banda">
        <div className="wrap duo">
          <div className="duo-foto aparece"><Foto nombre="cartel" alt="Cartel de El Natural entre plantas" sizes="(max-width: 860px) 92vw, 46vw" /></div>
          <div>
            <h2>Volver a la tierra <span className="it">es volver a vos.</span></h2>
            <p className="lead suave" style={{ marginTop: 22 }}>Creemos en procesos cortos, origen visible y comunicación honesta. Por eso cultivamos nuestro propio pasto de trigo, lo cosechamos joven y lo prensamos en frío, sin aditivos.</p>
            <p className="suave">Vital Grass es nuestra marca de jugo: un solo ingrediente, para sumar a tu ritual de cada mañana. Salud viva, todos los días.</p>
          </div>
        </div>
      </section>
      <section className="banda banda-marfil">
        <div className="wrap">
          <h2 style={{ marginBottom: 40 }}>Lo que nos mueve</h2>
          <div className="cifras">
            {VALORES.map((v) => <div className="cifra" key={v.t}><b style={{ fontSize: "clamp(1.8rem,3vw,2.4rem)" }}>{v.t}</b><span>{v.d}</span></div>)}
          </div>
        </div>
      </section>
      <section className="banda">
        <div className="wrap" style={{ maxWidth: 900 }}>
          <h2 style={{ marginBottom: 20 }}>El equipo y el camino</h2>
          <p className="lead suave">Esta parte de la historia la cuentan sus protagonistas. Muy pronto vas a encontrar acá cómo empezó El Natural, quiénes lo llevan adelante y las fotos del cultivo en Nordelta.</p>
          <p className="aviso" style={{ marginTop: 28 }}>Contenido en preparación: año de inicio, fundadores y fotos del equipo se publican cuando El Natural los confirme. No publicamos fechas ni certificaciones sin respaldo.</p>
          <div className="acciones" style={{ marginTop: 32 }}><Link className="btn" href="/productos/">Ver productos</Link><Link className="btn btn-sec" href="/contacto/">Contactanos</Link></div>
        </div>
      </section>
    </>
  );
}
