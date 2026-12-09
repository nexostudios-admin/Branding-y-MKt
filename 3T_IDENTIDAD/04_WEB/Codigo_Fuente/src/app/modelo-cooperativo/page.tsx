import type { Metadata } from "next";
import { CtaBand, Kicker, PageHero, SectionTitle } from "@/components/ui";

export const metadata: Metadata = {
  title: "Modelo cooperativo",
  description: "Qué significa trabajar bajo un modelo cooperativo: trabajo asociado, participación, responsabilidad colectiva y desarrollo territorial.",
  alternates: { canonical: "/modelo-cooperativo" },
};

const ejes = [
  ["Trabajo asociado", "En una cooperativa de trabajo, quienes trabajan son también sus dueños. No hay patrón ni empleados: hay asociadas y asociados que aportan su trabajo y comparten los resultados."],
  ["Participación", "Cada persona asociada tiene voz y voto. Las decisiones importantes se toman en asamblea, con el principio de una persona, un voto."],
  ["Responsabilidad colectiva", "El cumplimiento de cada trabajo es un compromiso de todo el grupo. La reputación de la cooperativa se construye entre todos."],
  ["Desarrollo territorial", "Los resultados del trabajo quedan en la comunidad: generan ingresos locales, fortalecen oficios y mejoran los espacios del barrio."],
  ["Valor social del trabajo", "Además de resolver una necesidad concreta, cada obra genera trabajo digno y formación para quienes la realizan."],
  ["Formación permanente", "La educación y la capacitación son principios cooperativos: aprender el oficio y transmitirlo es parte del modelo."],
];

const principios = [
  "Adhesión voluntaria y abierta",
  "Gestión democrática por parte de los asociados",
  "Participación económica de los asociados",
  "Autonomía e independencia",
  "Educación, formación e información",
  "Cooperación entre cooperativas",
  "Compromiso con la comunidad",
];

export default function ModeloCooperativo() {
  return (
    <>
      <PageHero kicker="Modelo cooperativo" title={<>El trabajo <span className="text-ocre">como bien común</span></>}
        lead="Una cooperativa de trabajo es una organización de personas que se asocian para trabajar juntas, de manera autogestionada y democrática." />

      <section className="py-20 sm:py-24">
        <div className="container-3t">
          <SectionTitle kicker="Qué significa" title="Trabajar bajo un modelo cooperativo" />
          <div className="mt-12 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
            {ejes.map(([t, d], i) => (
              <article key={t} className="border border-arena bg-white p-7">
                <span className="font-display text-sm font-extrabold text-[#7a5a12]">{String(i + 1).padStart(2, "0")}</span>
                <h2 className="mt-3 text-xl font-extrabold uppercase">{t}</h2>
                <p className="mt-3 text-suave">{d}</p>
              </article>
            ))}
          </div>
        </div>
      </section>

      <section className="bg-verde py-20 text-blanco sm:py-24">
        <div className="container-3t grid gap-12 lg:grid-cols-[1fr_1.2fr]">
          <div>
            <Kicker onDark>Principios cooperativos</Kicker>
            <h2 className="mt-4 text-[clamp(1.8rem,3.4vw,2.6rem)] font-extrabold leading-tight text-blanco">Los siete principios que compartimos con el movimiento cooperativo</h2>
            <p className="mt-5 text-[#c9cdc9]">Definidos por la Alianza Cooperativa Internacional, son la base de todas las cooperativas del mundo.</p>
          </div>
          <ol className="grid gap-px bg-blanco/10">
            {principios.map((p, i) => (
              <li key={p} className="flex items-center gap-5 bg-verde py-4">
                <span className="font-display w-10 text-2xl font-extrabold text-ocre">{i + 1}</span>
                <span className="text-lg">{p}</span>
              </li>
            ))}
          </ol>
        </div>
      </section>

      <section className="py-20 sm:py-24">
        <div className="container-3t max-w-4xl">
          <Kicker>Para quienes nos contratan</Kicker>
          <p className="font-display mt-5 text-[clamp(1.4rem,2.6vw,2rem)] font-bold leading-snug text-verde">
            Contratar a una cooperativa de trabajo significa trabajar con un proveedor formal, con interlocución directa, y al mismo tiempo generar trabajo y desarrollo en el territorio.
          </p>
        </div>
      </section>
      <CtaBand />
    </>
  );
}
