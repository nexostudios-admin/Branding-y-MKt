import Link from "next/link";
import Foto from "@/components/Foto";
import { TarjetaProducto, TarjetaNota, BotonesCompra } from "@/components/Piezas";
import { productos, notas, sitio, enlaceWhatsApp } from "@/lib/contenido";
import { meta } from "@/lib/seo";

export const metadata = meta({
  descripcion: "Cultivamos nuestro propio pasto de trigo en Nordelta y lo prensamos en frío. Vital Grass: jugo de brotes jóvenes de trigo, rico en clorofila, para tu ritual de cada mañana.",
  ruta: "/",
  en: "/en/",
});

const VALORES = ["Cultivo propio", "Prensado en frío", "100% natural", "Sin aditivos", "Hecho en Nordelta", "Salud viva, todos los días"];
const PASOS = [
  { t: "Semilla", d: "Grano de trigo sembrado en bandejas, en Nordelta." },
  { t: "Brote", d: "Crece de 8 a 10 días con luz y agua." },
  { t: "Cosecha", d: "Se corta joven, en su verde más intenso." },
  { t: "Prensado en frío", d: "Se extrae el jugo y se envasa fresco." },
];
const SELLOS = [
  { i: "100-natural", t: "100% natural" },
  { i: "sin-aditivos", t: "Sin aditivos" },
  { i: "prensado-en-frio", t: "Prensado en frío" },
];

export default function Inicio() {
  const destacadas = notas().filter((n) => ["que-es-el-pasto-de-trigo", "mitos-y-verdades", "historia-del-pasto-de-trigo"].includes(n.slug));
  return (
    <>
      <section className="hero">
        <div className="wrap hero-grid">
          <div>
            <p className="lema" style={{ color: "var(--color-brote)", marginBottom: 26 }}>El Natural · Nordelta</p>
            <h1 className="display">Volver a la tierra es <em>volver a vos.</em></h1>
            <p className="lead">Cultivamos nuestro propio pasto de trigo y lo prensamos en frío. Clorofila de brotes jóvenes de trigo, para sumar a tu ritual de cada mañana.</p>
            <div className="acciones">
              <Link className="btn" href="/productos/">Conocé Vital Grass</Link>
              <Link className="btn btn-sec" href="/pasto-de-trigo/">Qué es el pasto de trigo</Link>
            </div>
            <div className="hero-firma">
              <img src="/img/marca/vital-grass-crema-400.webp" alt="Vital Grass" width={400} height={109} style={{ height: 48, width: "auto" }} />
            </div>
          </div>
          <div className="hero-foto">
            <Foto nombre="botella" alt="Botella de Vital Grass, jugo de pasto de trigo, rodeada de brotes" sizes="(max-width: 860px) 92vw, 46vw" prioridad />
          </div>
        </div>
      </section>

      <div className="cinta" aria-hidden="true">
        <div className="cinta-pista">
          {[0, 1].map((k) => VALORES.map((v) => <span key={`${k}${v}`}>{v}</span>))}
        </div>
      </div>

      <section className="banda">
        <div className="wrap">
          <div className="cabeza">
            <div>
              <p className="rotulo">El ritual</p>
              <h2>Un shot verde, <span className="it">cada mañana.</span></h2>
            </div>
            <p className="lead suave">Jugo de brotes jóvenes de trigo, cosechados en su verde más intenso. Un solo ingrediente, de la semilla a la botella.</p>
          </div>
          <div className="cifras">
            <div className="cifra"><b>8–10</b><span>días del brote a la cosecha</span></div>
            <div className="cifra"><b>30 ml</b><span>un shot por día</span></div>
            <div className="cifra"><b>17</b><span>aminoácidos en el jugo*</span></div>
            <div className="cifra"><b>21 kcal</b><span>cada 100 g de jugo*</span></div>
          </div>
          <p className="chico suave" style={{ marginTop: 18 }}>* Valores de referencia del jugo de pasto de trigo según Tullo y Abera (2023). <Link className="enlace" href="/conocimiento/composicion-del-jugo/">Ver composición completa</Link></p>
        </div>
      </section>

      <section className="banda banda-marfil">
        <div className="wrap">
          <div className="cabeza">
            <div>
              <p className="rotulo">Productos Vital Grass</p>
              <h2>Elegí cómo sumarlo.</h2>
            </div>
            <div>
              <p className="lead suave" style={{ marginBottom: 18 }}>Cuatro presentaciones del mismo jugo fresco. Precio y stock se confirman al pedir.</p>
              <Link className="enlace" href="/productos/">Ver catálogo completo</Link>
            </div>
          </div>
          <div className="productos">{productos().map((p) => <TarjetaProducto key={p.slug} p={p} />)}</div>
        </div>
      </section>

      <section className="banda banda-bosque">
        <div className="wrap">
          <div className="cabeza">
            <div>
              <p className="rotulo">Del brote a la botella</p>
              <h2>Un proceso corto, <span className="it">a la vista.</span></h2>
            </div>
            <p className="lead suave">Cultivamos lo que ofrecemos. Cada paso pasa en Nordelta, para que sepas de dónde viene lo que tomás.</p>
          </div>
          <ol className="pasos" style={{ listStyle: "none", padding: 0, margin: 0 }}>
            {PASOS.map((p, i) => (
              <li className="paso aparece" key={p.t}>
                <span className="paso-num" aria-hidden="true">{["i", "ii", "iii", "iv"][i]}</span>
                <h3>{p.t}</h3>
                <p className="suave">{p.d}</p>
              </li>
            ))}
          </ol>
          <ul className="sellos" style={{ listStyle: "none", paddingLeft: 0 }}>
            {SELLOS.map((s) => (
              <li className="sello" key={s.i}><img src={`/img/iconos/${s.i}_bosque.svg`} alt="" width={44} height={44} loading="lazy" />{s.t}</li>
            ))}
          </ul>
        </div>
      </section>

      <section className="banda">
        <div className="wrap duo">
          <div className="duo-foto aparece"><Foto nombre="local" alt="Espacio El Natural con estanterías y brotes de pasto de trigo" sizes="(max-width: 860px) 92vw, 46vw" /></div>
          <div>
            <p className="rotulo">Nuestra historia</p>
            <h2>Cultivamos lo que <span className="it">ofrecemos.</span></h2>
            <p className="lead suave" style={{ marginTop: 22 }}>El Natural nace para acercar el pasto de trigo a la vida cotidiana, con información clara sobre su origen. Creemos en procesos cortos, origen visible y comunicación honesta.</p>
            <div className="acciones" style={{ marginTop: 28 }}><Link className="btn btn-sec" href="/nuestra-historia/">Conocer la historia</Link></div>
          </div>
        </div>
      </section>

      <section className="banda banda-bosque banda-rio" aria-labelledby="isla-titulo">
        <div className="wrap duo">
          <div style={{ display: "grid", placeItems: "center" }}>
            <img className="isla-logo" src="/img/marca/la-isla-principal-crema-600.webp" alt="La Isla del Natural" width={600} height={648} loading="lazy" />
          </div>
          <div>
            <p className="isla-pronto">Próximamente</p>
            <h2 id="isla-titulo">La Isla <span className="it">del Natural.</span></h2>
            <p className="lead suave" style={{ marginTop: 22 }}>Estamos preparando un lugar propio en el Delta de Tigre: encuentros, un programa en vivo y mentorías para que cultives tu propio pasto de trigo.</p>
            <div className="acciones" style={{ marginTop: 28 }}>
              <Link className="btn" href="/la-isla/">Conocer La Isla</Link>
              <a className="btn btn-sec" href={enlaceWhatsApp("Hola, quiero que me avisen cuando abra La Isla del Natural.")} rel="noopener" target="_blank">Quiero que me avisen</a>
            </div>
          </div>
        </div>
      </section>

      <section className="banda banda-marfil">
        <div className="wrap">
          <div className="cabeza">
            <div>
              <p className="rotulo">Centro de conocimiento</p>
              <h2>Lo que se sabe, <span className="it">y lo que se estudia.</span></h2>
            </div>
            <div>
              <p className="lead suave" style={{ marginBottom: 18 }}>Cada nota indica su nivel de evidencia: científica, preliminar, experiencia de uso o institucional.</p>
              <Link className="enlace" href="/conocimiento/">Ir al centro de conocimiento</Link>
            </div>
          </div>
          <div className="notas">{destacadas.map((n) => <TarjetaNota key={n.slug} n={n} />)}</div>
        </div>
      </section>

      <section className="banda banda-bosque">
        <div className="wrap duo" style={{ alignItems: "end" }}>
          <div>
            <p className="rotulo">Cómo comprar</p>
            <h2>Hoy por mensaje, <span className="it">pronto en Liberty.</span></h2>
            <p className="lead suave" style={{ marginTop: 22 }}>Nos escribís, confirmamos stock, forma de pago y entrega en {sitio.entrega.zona}. El producto viaja refrigerado.</p>
            <div style={{ marginTop: 30 }}><BotonesCompra /></div>
          </div>
          <div>
            <p className="rotulo">Comunidad</p>
            <h3 style={{ color: "var(--color-crudo)" }}>Un espacio para acompañarnos en el ritual: recetas, cultivo en casa y preguntas.</h3>
            <p style={{ marginTop: 20 }}><Link className="enlace" href="/comunidad/">Sumarme a la comunidad</Link></p>
          </div>
        </div>
      </section>
    </>
  );
}
