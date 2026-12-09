import type { Metadata } from "next";
import { Suspense } from "react";
import { Clock, ExternalLink, Mail, MapPin, MessageCircle, Phone } from "lucide-react";
import { site, whatsappUrl } from "@/content/site";
import { ContactForm } from "@/components/ContactForm";
import { Kicker, PageHero } from "@/components/ui";

export const metadata: Metadata = {
  title: "Contacto",
  description: "Solicitá una propuesta a 3T Cooperativa de Trabajo. San Justo, La Matanza, Provincia de Buenos Aires.",
  alternates: { canonical: "/contacto" },
};

export default function Contacto() {
  const { contacto, mapa, legal } = site;
  const wa = whatsappUrl();
  const q = encodeURIComponent(mapa.consulta);
  return (
    <>
      <PageHero kicker="Contacto" title={<>Solicitá tu <span className="text-ocre">propuesta</span></>}
        lead="Contanos tu proyecto y te respondemos a la brevedad. Cuanto más detalle nos des (lugar, tipo de trabajo, superficie, plazos), más precisa será la propuesta." />

      <section className="py-20 sm:py-24">
        <div className="container-3t grid gap-14 lg:grid-cols-[1.4fr_1fr]">
          <div className="border border-arena bg-blanco p-6 sm:p-10 lg:bg-white">
            <h2 className="text-2xl font-extrabold uppercase">Formulario de consulta</h2>
            <p className="mb-8 mt-2 text-suave">Respondemos por correo electrónico o por teléfono, según prefieras.</p>
            <Suspense fallback={<p className="text-suave">Cargando formulario…</p>}>
              <ContactForm />
            </Suspense>
          </div>

          <aside className="space-y-8">
            <div>
              <Kicker>Otros canales</Kicker>
              <ul className="mt-6 space-y-5">
                {wa && (
                  <li><a href={wa} target="_blank" rel="noopener noreferrer" className="group flex items-start gap-4">
                    <span className="flex h-12 w-12 shrink-0 items-center justify-center bg-[#25D366]"><MessageCircle aria-hidden className="h-6 w-6 text-white" /></span>
                    <span><span className="font-display block text-[13px] font-bold uppercase tracking-[0.1em]">WhatsApp</span><span className="text-suave group-hover:underline">Escribinos un mensaje</span></span>
                  </a></li>
                )}
                {contacto.telefono && (
                  <li className="flex items-start gap-4"><span className="flex h-12 w-12 shrink-0 items-center justify-center bg-verde"><Phone aria-hidden className="h-6 w-6 text-ocre" /></span>
                    <span><span className="font-display block text-[13px] font-bold uppercase tracking-[0.1em]">Teléfono</span><a className="text-suave hover:underline" href={`tel:${contacto.telefono.replace(/[^\d+]/g, "")}`}>{contacto.telefono}</a></span></li>
                )}
                {contacto.email && (
                  <li className="flex items-start gap-4"><span className="flex h-12 w-12 shrink-0 items-center justify-center bg-verde"><Mail aria-hidden className="h-6 w-6 text-ocre" /></span>
                    <span><span className="font-display block text-[13px] font-bold uppercase tracking-[0.1em]">Correo</span><a className="break-all text-suave hover:underline" href={`mailto:${contacto.email}`}>{contacto.email}</a></span></li>
                )}
                <li className="flex items-start gap-4"><span className="flex h-12 w-12 shrink-0 items-center justify-center bg-verde"><MapPin aria-hidden className="h-6 w-6 text-ocre" /></span>
                  <span><span className="font-display block text-[13px] font-bold uppercase tracking-[0.1em]">Sede</span><span className="text-suave">{legal.domicilio}</span></span></li>
                {contacto.horario && (
                  <li className="flex items-start gap-4"><span className="flex h-12 w-12 shrink-0 items-center justify-center bg-verde"><Clock aria-hidden className="h-6 w-6 text-ocre" /></span>
                    <span><span className="font-display block text-[13px] font-bold uppercase tracking-[0.1em]">Horario</span><span className="text-suave">{contacto.horario}</span></span></li>
                )}
              </ul>
            </div>

            <figure className="border border-arena bg-white">
              <iframe
                title="Mapa: ubicación de la sede de 3T en San Justo, La Matanza"
                src={`https://www.google.com/maps?q=${q}&output=embed`}
                className="block aspect-[4/3] w-full"
                loading="lazy"
                referrerPolicy="no-referrer-when-downgrade"
              />
              <figcaption className="flex items-center justify-between gap-4 p-4 text-[14px]">
                <span className="text-suave">{legal.domicilioCorto}</span>
                <a href={`https://www.google.com/maps/search/?api=1&query=${q}`} target="_blank" rel="noopener noreferrer" className="inline-flex shrink-0 items-center gap-1.5 font-semibold text-verde hover:underline">
                  Abrir en Maps <ExternalLink aria-hidden className="h-4 w-4" />
                </a>
              </figcaption>
            </figure>
          </aside>
        </div>
      </section>
    </>
  );
}
