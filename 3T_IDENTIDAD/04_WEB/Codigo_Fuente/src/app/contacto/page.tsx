import type { Metadata } from "next";
import { ESTATICO } from "@/lib/base";
import { Suspense } from "react";
import { Clock, Mail, Phone } from "lucide-react";
import { site, whatsappUrl } from "@/content/site";
import { WhatsAppIcon } from "@/components/WhatsAppButton";
import { ContactForm } from "@/components/ContactForm";
import { Kicker, PageHero } from "@/components/ui";

export const metadata: Metadata = {
  title: "Contacto",
  description: "Solicitá una propuesta a 3T Cooperativa de Trabajo. Contacto: Juan Pablo Cucci, secretario de la cooperativa.",
  alternates: { canonical: "/contacto" },
};

export default function Contacto() {
  const { contacto, responsable } = site;
  const wa = whatsappUrl();
  return (
    <>
      <PageHero kicker="Contacto" title={<>Solicitá tu <span className="text-ocre">propuesta</span></>}
        lead="Contanos tu proyecto y te respondemos a la brevedad. Cuanto más detalle nos des (lugar, tipo de trabajo, superficie, plazos), más precisa será la propuesta." />

      <section className="py-20 sm:py-24">
        <div className="container-3t grid gap-14 lg:grid-cols-[1.4fr_1fr]">
          <div className="border border-arena bg-blanco p-6 sm:p-10 lg:bg-white">
            <h2 className="text-2xl font-extrabold uppercase">Formulario de consulta</h2>
            <p className="mb-8 mt-2 text-suave">{ESTATICO ? "Completá los datos y se abre WhatsApp con tu consulta lista para enviar." : "Respondemos por correo electrónico o por teléfono, según prefieras."}</p>
            <Suspense fallback={<p className="text-suave">Cargando formulario…</p>}>
              <ContactForm />
            </Suspense>
          </div>

          <aside className="space-y-8">
            <div className="relative overflow-hidden bg-verde p-7 text-blanco">
              <div aria-hidden className="hex-pattern absolute inset-0 opacity-60" />
              <div className="relative">
                <Kicker onDark>Contacto institucional</Kicker>
                <p className="font-display mt-5 text-2xl font-extrabold uppercase leading-tight text-blanco">{responsable.nombre}</p>
                <p className="mt-1 text-[#c9cdc9]">{responsable.cargo}</p>
                <div className="mt-6 flex flex-col gap-3">
                  {contacto.telefono && (
                    <a href={`tel:${contacto.telefono.replace(/[^\d+]/g, "")}`} className="btn-primary justify-start">
                      <Phone aria-hidden className="h-4 w-4" /> {contacto.telefono}
                    </a>
                  )}
                  {wa && (
                    <a href={wa} target="_blank" rel="noopener noreferrer" className="btn-whatsapp justify-start">
                      <WhatsAppIcon /> Escribir por WhatsApp
                    </a>
                  )}
                </div>
              </div>
            </div>

            {(contacto.email || contacto.horario) && (
              <ul className="space-y-5">
                {contacto.email && (
                  <li className="flex items-start gap-4"><span className="flex h-12 w-12 shrink-0 items-center justify-center bg-verde"><Mail aria-hidden className="h-6 w-6 text-ocre" /></span>
                    <span><span className="font-display block text-[13px] font-bold uppercase tracking-[0.1em]">Correo</span><a className="break-all text-suave hover:underline" href={`mailto:${contacto.email}`}>{contacto.email}</a></span></li>
                )}
                {contacto.horario && (
                  <li className="flex items-start gap-4"><span className="flex h-12 w-12 shrink-0 items-center justify-center bg-verde"><Clock aria-hidden className="h-6 w-6 text-ocre" /></span>
                    <span><span className="font-display block text-[13px] font-bold uppercase tracking-[0.1em]">Horario</span><span className="text-suave">{contacto.horario}</span></span></li>
                )}
              </ul>
            )}
          </aside>
        </div>
      </section>
    </>
  );
}
