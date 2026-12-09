import type { Metadata } from "next";
import Image from "next/image";
import { novedades } from "@/content/novedades";
import { CtaBand, PageHero } from "@/components/ui";

export const metadata: Metadata = {
  title: "Novedades",
  description: "Novedades institucionales de 3T Cooperativa de Trabajo.",
  alternates: { canonical: "/novedades" },
};

const fmt = (f: string) => new Date(`${f}T12:00:00`).toLocaleDateString("es-AR", { day: "numeric", month: "long", year: "numeric" });

export default function Novedades() {
  return (
    <>
      <PageHero kicker="Novedades" title={<>Lo que pasa <span className="text-ocre">en 3T</span></>} lead="Capacitaciones, trabajos finalizados y vida institucional de la cooperativa." />
      <section className="py-20">
        <div className="container-3t max-w-4xl">
          {novedades.length === 0 ? (
            <p className="border-l-4 border-ocre bg-white p-6 text-lg text-suave">Todavía no hay novedades publicadas. Muy pronto vas a encontrar acá información sobre nuestras actividades.</p>
          ) : (
            <ul className="divide-y divide-arena">
              {novedades.map((n) => (
                <li key={n.fecha + n.titulo} className="grid gap-6 py-8 sm:grid-cols-[200px_1fr]">
                  {n.imagen ? <Image src={n.imagen.src} alt={n.imagen.alt} width={400} height={300} className="aspect-[4/3] w-full object-cover" /> : <span />}
                  <div>
                    <time dateTime={n.fecha} className="font-display text-[12.5px] font-bold uppercase tracking-[0.12em] text-[#7a5a12]">{fmt(n.fecha)}</time>
                    <h2 className="mt-2 text-xl font-extrabold">{n.titulo}</h2>
                    <p className="mt-2 text-suave">{n.texto}</p>
                  </div>
                </li>
              ))}
            </ul>
          )}
        </div>
      </section>
      <CtaBand />
    </>
  );
}
