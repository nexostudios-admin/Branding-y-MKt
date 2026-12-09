import type { Metadata } from "next";
import Image from "next/image";
import { Calendar, Camera, MapPin } from "lucide-react";
import { proyectos } from "@/content/proyectos";
import { servicios } from "@/content/servicios";
import { CtaBand, Kicker, PageHero } from "@/components/ui";

export const metadata: Metadata = {
  title: "Proyectos",
  description: "Trabajos realizados por 3T Cooperativa de Trabajo.",
  alternates: { canonical: "/proyectos" },
};

const fmtFecha = (f: string) => {
  const [a, m] = f.split("-").map(Number);
  return new Date(a, (m || 1) - 1).toLocaleDateString("es-AR", { month: "long", year: "numeric" });
};

export default function Proyectos() {
  return (
    <>
      <PageHero kicker="Proyectos" title={<>Trabajos <span className="text-ocre">realizados</span></>}
        lead="Un registro de las obras y servicios que realiza la cooperativa, con su lugar, su fecha y sus resultados." />

      <section className="py-20 sm:py-24">
        <div className="container-3t">
          {proyectos.length === 0 ? (
            <div className="grid items-center gap-12 lg:grid-cols-[1fr_1.1fr]">
              <div>
                <Kicker>En preparación</Kicker>
                <h2 className="mt-4 text-[clamp(1.7rem,3vw,2.4rem)] font-extrabold leading-tight">Estamos documentando nuestros trabajos.</h2>
                <p className="mt-5 text-lg text-suave">
                  Esta sección va a reunir registros reales de las obras y servicios de la cooperativa: fotografías propias, ubicación, fecha y resultados. Preferimos mostrar solo lo que podemos respaldar.
                </p>
                <p className="mt-4 text-suave">Si necesitás referencias de trabajos anteriores, solicitalas a través del formulario de contacto.</p>
              </div>
              <div className="grid grid-cols-2 gap-4" aria-hidden>
                {["Nombre del proyecto", "Ubicación", "Servicio", "Fecha", "Fotografías", "Resultados"].map((c) => (
                  <div key={c} className="stripes flex aspect-[4/3] flex-col justify-end bg-verde p-4">
                    <Camera className="mb-auto h-5 w-5 text-ocre/70" />
                    <span className="font-display text-[11.5px] font-bold uppercase tracking-[0.12em] text-piedra">{c}</span>
                  </div>
                ))}
              </div>
            </div>
          ) : (
            <div className="grid gap-8 md:grid-cols-2 lg:grid-cols-3">
              {proyectos.map((p) => {
                const serv = servicios.find((s) => s.slug === p.servicio);
                return (
                  <article key={p.slug} className="flex flex-col border border-arena bg-white">
                    {p.fotos[0] && <Image src={p.fotos[0].src} alt={p.fotos[0].alt} width={800} height={600} className="aspect-[4/3] w-full object-cover" sizes="(min-width:1024px) 33vw, (min-width:768px) 50vw, 100vw" />}
                    <div className="flex flex-1 flex-col p-6">
                      {serv && <p className="font-display text-[12px] font-bold uppercase tracking-[0.12em] text-[#7a5a12]">{serv.nombre}</p>}
                      <h2 className="mt-2 text-xl font-extrabold">{p.nombre}</h2>
                      <p className="mt-3 flex flex-wrap gap-x-5 gap-y-1 text-[14px] text-suave">
                        <span className="inline-flex items-center gap-1.5"><MapPin aria-hidden className="h-4 w-4" />{p.ubicacion}</span>
                        <span className="inline-flex items-center gap-1.5"><Calendar aria-hidden className="h-4 w-4" />{fmtFecha(p.fecha)}</span>
                      </p>
                      <p className="mt-4 text-[15.5px]">{p.descripcion}</p>
                      {p.resultados && (
                        <ul className="mt-4 space-y-1.5 border-t border-arena pt-4 text-[14.5px]">
                          {p.resultados.map((r) => <li key={r} className="flex gap-2"><span aria-hidden className="mt-2 h-1.5 w-3 shrink-0 bg-ocre" />{r}</li>)}
                        </ul>
                      )}
                      {p.fotos.length > 1 && (
                        <div className="mt-5 grid grid-cols-3 gap-2">
                          {p.fotos.slice(1, 4).map((f) => <Image key={f.src} src={f.src} alt={f.alt} width={240} height={180} className="aspect-[4/3] w-full object-cover" />)}
                        </div>
                      )}
                    </div>
                  </article>
                );
              })}
            </div>
          )}
        </div>
      </section>
      <CtaBand />
    </>
  );
}
