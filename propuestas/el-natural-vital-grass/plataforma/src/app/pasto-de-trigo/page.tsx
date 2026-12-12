import Link from "next/link";
import Foto from "@/components/Foto";
import JsonLd from "@/components/JsonLd";
import { PaginaCabeza, TarjetaNota } from "@/components/Piezas";
import { notas } from "@/lib/contenido";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "El pasto de trigo: qué es, historia y composición",
  descripcion: "Qué es el pasto de trigo (wheatgrass), su historia, la clorofila, su composición nutricional con fuentes y qué dice la ciencia, sin exagerar.",
  ruta: "/pasto-de-trigo/",
});

const COMPOSICION: [string, string][] = [
  ["Energía", "21 kcal"], ["Carbohidratos", "2 g"], ["Grasa", "0,06 g"], ["Clorofila", "42 a 71 mg"],
  ["Potasio", "147 mg"], ["Fósforo", "75 mg"], ["Magnesio", "24 mg"], ["Calcio", "24 mg"], ["Hierro", "0,6 mg"],
  ["Vitamina C", "3,6 mg"], ["Vitamina A", "427 UI"], ["Vitamina E", "15,2 UI"], ["Aminoácidos", "17 tipos"],
];
const HITOS = [
  { a: "1930", t: "En Kansas, el químico agrícola Charles F. Schnabel estudia los brotes jóvenes de pasto como alimento y lo vende en polvo como Cerophyl." },
  { a: "1956", t: "En Boston, Ann Wigmore funda el Hippocrates Health Institute y difunde el jugo fresco." },
  { a: "1985", t: "Wigmore publica The Wheatgrass Book y enseña a cultivar bandejas en casa." },
  { a: "Hoy", t: "Se toma en juguerías de todo el mundo. Y lo cultivamos en Nordelta." },
];

export default function PastoDeTrigo() {
  const lista = notas();
  return (
    <>
      <JsonLd data={migas([{ nombre: "El pasto de trigo", ruta: "/pasto-de-trigo/" }])} />
      <PaginaCabeza
        migas={[{ texto: "El pasto de trigo" }]}
        rotulo="El pasto de trigo"
        titulo={<>El brote más joven <span className="it">del trigo.</span></>}
        lead="El pasto de trigo, o wheatgrass, es la planta de trigo (Triticum aestivum) en sus primeros días de vida. Se cosecha a los 8 a 10 días, justo antes de que forme el tallo con nudos, y de ese brote se prensa el jugo."
      />
      <section className="banda">
        <div className="wrap duo">
          <div>
            <p className="rotulo">La clorofila</p>
            <h2>El verde <span className="it">de las plantas.</span></h2>
            <p className="lead suave" style={{ marginTop: 22 }}>La clorofila es el pigmento que usan las plantas para transformar la luz en energía. Su molécula se parece a la hemoglobina: cambia el átomo del centro, magnesio en una, hierro en la otra. Es un parecido de forma, no un efecto en el cuerpo.</p>
            <p style={{ marginTop: 22 }}><Link className="enlace" href="/conocimiento/la-clorofila/">Leer sobre la clorofila</Link></p>
          </div>
          <div className="duo-foto aparece"><Foto nombre="brillo" alt="Isotipo de El Natural: brotes de pasto de trigo sobre fondo verde" sizes="(max-width: 860px) 92vw, 46vw" /></div>
        </div>
      </section>
      <section className="banda banda-marfil">
        <div className="wrap">
          <div className="cabeza">
            <div><p className="rotulo">Historia</p><h2>Del laboratorio <span className="it">a tu mañana.</span></h2></div>
            <p className="lead suave">La historia moderna del pasto de trigo empieza en la ciencia agrícola de los años 30 y se vuelve ritual con el jugo fresco.</p>
          </div>
          <ol className="tiempo" style={{ listStyle: "none", padding: 0, margin: 0 }}>
            {HITOS.map((h) => <li className="hito" key={h.a}><b>{h.a}</b><p className="suave">{h.t}</p></li>)}
          </ol>
          <p style={{ marginTop: 32 }}><Link className="enlace" href="/conocimiento/historia-del-pasto-de-trigo/">Leer la historia completa</Link></p>
        </div>
      </section>
      <section className="banda">
        <div className="wrap duo" style={{ alignItems: "start" }}>
          <div>
            <p className="rotulo">Composición</p>
            <h2>Qué trae <span className="it">el brote.</span></h2>
            <p className="lead suave" style={{ marginTop: 22 }}>Clorofila, vitaminas A, C, E y del grupo B, minerales y 17 aminoácidos. Sin azúcar agregada ni cafeína.</p>
            <p className="aviso" style={{ marginTop: 28 }}>Valores de referencia del jugo de pasto de trigo según la revisión de Tullo y Abera (2023). Varían con la variedad y el cultivo; no son un análisis de Vital Grass.</p>
          </div>
          <div className="tabla" style={{ margin: 0 }}>
            <table className="datos">
              <caption className="oculto">Composición cada 100 g de jugo de pasto de trigo</caption>
              <thead><tr><th scope="col">Cada 100 g de jugo</th><th scope="col" style={{ textAlign: "right" }}>Valor</th></tr></thead>
              <tbody>{COMPOSICION.map(([k, v]) => <tr key={k}><td>{k}</td><td>{v}</td></tr>)}</tbody>
            </table>
          </div>
        </div>
      </section>
      <section className="banda banda-bosque">
        <div className="wrap">
          <div className="cabeza">
            <div><p className="rotulo">Qué dice la ciencia</p><h2>Sin exagerar.</h2></div>
            <p className="lead suave">La composición está bien estudiada. Los efectos en la salud, todavía no: la mayoría de los estudios son de laboratorio o en animales.</p>
          </div>
          <div className="pasos" style={{ gridTemplateColumns: "repeat(auto-fit, minmax(min(100%, 260px), 1fr))" }}>
            <div className="paso"><h3>Bien documentado</h3><p className="suave">Clorofila, vitaminas A, C, E y B, potasio, fósforo, magnesio, calcio, hierro, zinc y 17 aminoácidos.</p></div>
            <div className="paso"><h3>En estudio</h3><p className="suave">Acción antioxidante y antiinflamatoria, relación con colesterol y glucosa, digestión. Resultados preliminares.</p></div>
            <div className="paso"><h3>Lo que no decimos</h3><p className="suave">Vital Grass es un alimento. No cura, no trata ni previene enfermedades.</p></div>
          </div>
          <p style={{ marginTop: 40 }}><Link className="enlace" href="/conocimiento/que-dice-la-ciencia/">Leer el resumen de la evidencia</Link></p>
        </div>
      </section>
      <section className="banda">
        <div className="wrap">
          <h2 style={{ marginBottom: 32 }}>Para seguir aprendiendo</h2>
          <div className="notas">{lista.filter((n) => ["mitos-y-verdades", "cultiva-en-casa", "tres-formas-de-tomarlo"].includes(n.slug)).map((n) => <TarjetaNota key={n.slug} n={n} />)}</div>
        </div>
      </section>
    </>
  );
}
