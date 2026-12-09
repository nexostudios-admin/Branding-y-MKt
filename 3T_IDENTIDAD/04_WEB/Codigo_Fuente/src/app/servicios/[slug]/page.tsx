import type { Metadata } from "next";
import Image from "next/image";
import Link from "next/link";
import { notFound } from "next/navigation";
import { ArrowLeft, ArrowRight, Check, Info } from "lucide-react";
import { getServicio, servicios } from "@/content/servicios";
import { whatsappUrl } from "@/content/site";
import { WhatsAppIcon } from "@/components/WhatsAppButton";
import { CtaBand, Kicker, PageHero, PhotoSlot, iconos } from "@/components/ui";

type Props = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  return servicios.map((s) => ({ slug: s.slug }));
}

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const s = getServicio((await params).slug);
  if (!s) return {};
  return { title: s.nombre, description: s.resumen, alternates: { canonical: `/servicios/${s.slug}` } };
}

export default async function ServicioPage({ params }: Props) {
  const s = getServicio((await params).slug);
  if (!s) notFound();
  const Icon = iconos[s.icono];
  const idx = servicios.findIndex((x) => x.slug === s.slug);
  const sig = servicios[(idx + 1) % servicios.length];
  const wa = whatsappUrl(`Hola, quiero consultar por ${s.nombre}.`);

  return (
    <>
      <PageHero kicker={`Servicios · ${String(idx + 1).padStart(2, "0")}`} title={<>3T <span className="text-ocre">{s.area}</span></>} lead={s.resumen}>
        <div className="mt-9 flex flex-wrap gap-4">
          <Link href={`/contacto?servicio=${s.slug}`} className="btn-primary">Solicitar información <ArrowRight aria-hidden className="h-4 w-4" /></Link>
          {wa && <a href={wa} target="_blank" rel="noopener noreferrer" className="btn-whatsapp"><WhatsAppIcon /> Consultar por WhatsApp</a>}
        </div>
      </PageHero>

      {s.enValidacion && (
        <div className="border-b border-[#e6d3a3] bg-[#f3e6c4]">
          <p className="container-3t flex gap-3 py-4 text-[15px] text-grafito"><Info aria-hidden className="mt-0.5 h-5 w-5 shrink-0 text-[#7a5a12]" />{s.avisoValidacion}</p>
        </div>
      )}

      <section className="py-20 sm:py-24">
        <div className="container-3t grid gap-14 lg:grid-cols-[1.15fr_1fr]">
          <div>
            <Kicker>Descripción</Kicker>
            <div className="prose-3t mt-5 text-[1.08rem] leading-relaxed text-grafito">
              {s.descripcion.map((p) => <p key={p}>{p}</p>)}
            </div>

            <div className="mt-12 grid gap-10 sm:grid-cols-2">
              <div>
                <h2 className="font-display text-[14px] font-bold uppercase tracking-[0.14em]">{s.enValidacion ? "Contemplado en el objeto social" : "Alcance"}</h2>
                <ul className="mt-5 space-y-3">
                  {s.alcance.map((a) => (
                    <li key={a} className="flex gap-3"><Check aria-hidden className="mt-1 h-5 w-5 shrink-0 text-[#1e7a55]" />{a}</li>
                  ))}
                </ul>
              </div>
              <div>
                <h2 className="font-display text-[14px] font-bold uppercase tracking-[0.14em]">Aplicaciones</h2>
                <ul className="mt-5 space-y-3">
                  {s.aplicaciones.map((a) => (
                    <li key={a} className="flex gap-3"><span aria-hidden className="mt-2.5 h-1.5 w-3 shrink-0 bg-ocre" />{a}</li>
                  ))}
                </ul>
              </div>
            </div>
            <p className="mt-10 border-l-4 border-arena pl-4 text-[14.5px] text-suave">El alcance de cada trabajo se confirma en la propuesta, de acuerdo con las especialidades y la capacidad operativa disponibles.</p>
          </div>

          <div className="space-y-5">
            {s.imagen ? (
              <figure>
                <Image src={s.imagen.src} alt={s.imagen.alt} width={1200} height={900} className="aspect-[4/3] w-full object-cover" sizes="(min-width:1024px) 45vw, 100vw" />
                <figcaption className="mt-2 text-[13px] text-suave">
                  {s.imagen.ilustrativa ? "Imagen ilustrativa. No corresponde a un trabajo realizado por la cooperativa." : s.imagen.credito}
                </figcaption>
              </figure>
            ) : (
              <PhotoSlot label={`${s.nombre} en acción`} hint="Fotografía propia de un trabajo de esta línea, con lugar y fecha." />
            )}
            <div className="flex items-center gap-5 bg-verde p-6 text-blanco">
              <Icon aria-hidden className="h-12 w-12 shrink-0 text-ocre" strokeWidth={1.3} />
              <div>
                <p className="font-display text-lg font-extrabold uppercase">¿Necesitás este servicio?</p>
                <p className="text-[15px] text-[#c9cdc9]">Contanos el lugar, el tipo de trabajo y los plazos.</p>
              </div>
            </div>
          </div>
        </div>
      </section>

      <nav aria-label="Otros servicios" className="border-t border-arena bg-white">
        <div className="container-3t flex flex-col justify-between gap-4 py-8 sm:flex-row sm:items-center">
          <Link href="/servicios" className="font-display inline-flex items-center gap-2 text-[13px] font-bold uppercase tracking-[0.1em] text-verde hover:underline"><ArrowLeft aria-hidden className="h-4 w-4" /> Todos los servicios</Link>
          <Link href={`/servicios/${sig.slug}`} className="font-display inline-flex items-center gap-2 text-[13px] font-bold uppercase tracking-[0.1em] text-verde hover:underline">Siguiente: {sig.nombre} <ArrowRight aria-hidden className="h-4 w-4" /></Link>
        </div>
      </nav>
      <CtaBand />
    </>
  );
}
