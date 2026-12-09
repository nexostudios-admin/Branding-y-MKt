import type { Metadata } from "next";
import Link from "next/link";
import { ArrowRight } from "lucide-react";
import { servicios } from "@/content/servicios";
import { CtaBand, PageHero, iconos } from "@/components/ui";

export const metadata: Metadata = {
  title: "Servicios",
  description: "Construcción, infraestructura, espacios verdes, producción y reciclado, y capacitación: las líneas de trabajo de 3T Cooperativa de Trabajo.",
  alternates: { canonical: "/servicios" },
};

export default function Servicios() {
  return (
    <>
      <PageHero kicker="Servicios" title={<>Nuestras <span className="text-ocre">áreas de trabajo</span></>}
        lead="Cinco líneas de trabajo contempladas en nuestro objeto social. Cada trabajo se define en una propuesta con alcance, plazos y condiciones, según las especialidades y la capacidad operativa disponibles." />
      <section className="py-20 sm:py-24">
        <div className="container-3t grid gap-6">
          {servicios.map((s, i) => {
            const Icon = iconos[s.icono];
            return (
              <article key={s.slug} className="group grid overflow-hidden border border-arena bg-white md:grid-cols-[280px_1fr]">
                <div className={`relative flex flex-col justify-between p-8 ${i % 2 ? "bg-grafito" : "bg-verde"} text-blanco`}>
                  <span className="font-display text-[64px] font-extrabold leading-none text-ocre/90">{String(i + 1).padStart(2, "0")}</span>
                  <Icon aria-hidden className="mt-10 h-12 w-12 text-ocre" strokeWidth={1.3} />
                </div>
                <div className="flex flex-col p-8 sm:p-10">
                  <h2 className="text-2xl font-extrabold uppercase sm:text-3xl">{s.nombre}</h2>
                  <p className="mt-3 max-w-2xl text-lg text-suave">{s.resumen}</p>
                  {s.enValidacion && <p className="mt-4 self-start bg-[#f3e6c4] px-3 py-1.5 text-[13px] font-semibold text-[#7a5a12]">Alcance en definición · consultanos</p>}
                  <ul className="mt-6 flex flex-wrap gap-2">
                    {s.alcance.map((a) => (
                      <li key={a} className="border border-arena bg-blanco px-3 py-1.5 text-[14px] text-grafito">{a}</li>
                    ))}
                  </ul>
                  <div className="mt-8 flex flex-wrap gap-5">
                    <Link href={`/servicios/${s.slug}`} className="btn-outline">Ver detalle <ArrowRight aria-hidden className="h-4 w-4" /></Link>
                    <Link href={`/contacto?servicio=${s.slug}`} className="font-display inline-flex items-center text-[13px] font-bold uppercase tracking-[0.1em] text-verde underline-offset-4 hover:underline">Solicitar información</Link>
                  </div>
                </div>
              </article>
            );
          })}
        </div>
      </section>
      <CtaBand />
    </>
  );
}
