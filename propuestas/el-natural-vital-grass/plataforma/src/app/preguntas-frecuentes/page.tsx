import Link from "next/link";
import JsonLd from "@/components/JsonLd";
import { PaginaCabeza } from "@/components/Piezas";
import { preguntas } from "@/lib/contenido";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "Preguntas frecuentes",
  descripcion: "Cómo se toma el jugo de pasto de trigo, cómo se conserva, si tiene gluten, quién debería consultar antes y cómo comprar Vital Grass.",
  ruta: "/preguntas-frecuentes/",
});

export default function Preguntas() {
  return (
    <>
      <JsonLd data={{
        "@context": "https://schema.org", "@type": "FAQPage",
        mainEntity: preguntas.map((q) => ({ "@type": "Question", name: q.p, acceptedAnswer: { "@type": "Answer", text: q.r } })),
      }} />
      <JsonLd data={migas([{ nombre: "Preguntas frecuentes", ruta: "/preguntas-frecuentes/" }])} />
      <PaginaCabeza migas={[{ texto: "Preguntas frecuentes" }]} rotulo="Preguntas frecuentes" titulo={<>Lo que más <span className="it">nos preguntan.</span></>} lead="¿Tenés otra duda? Preguntá en la comunidad o escribinos." />
      <section className="banda">
        <div className="wrap">
          <div className="faq">
            {preguntas.map((q, i) => <details key={q.p} open={i === 0}><summary>{q.p}</summary><p>{q.r}</p></details>)}
          </div>
          <div className="acciones" style={{ marginTop: 40 }}><Link className="btn" href="/contacto/">Escribinos</Link><Link className="btn btn-sec" href="/comunidad/">Ir a la comunidad</Link></div>
        </div>
      </section>
    </>
  );
}
