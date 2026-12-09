import type { Metadata } from "next";
import { Download, FileText } from "lucide-react";
import { site } from "@/content/site";
import { CtaBand, Kicker, PageHero } from "@/components/ui";

export const metadata: Metadata = {
  title: "Información institucional",
  description: "Datos legales de la Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada: matrícula INAES, acta de inscripción, resolución y domicilio legal.",
  alternates: { canonical: "/institucional" },
};

export default function Institucional() {
  const { legal, documentos } = site;
  const filas: [string, string][] = [
    ["Denominación", legal.denominacion],
    ["Matrícula INAES", legal.matriculaInaes],
    ["Acta de inscripción", legal.actaInscripcion],
    ["Resolución", legal.resolucion],
    ["Fecha de constitución", legal.constitucion],
    ["Domicilio legal", legal.domicilio],
    ["Forma jurídica", "Cooperativa de trabajo"],
    ["Organismo de registro", "Instituto Nacional de Asociativismo y Economía Social (INAES)"],
  ];
  return (
    <>
      <PageHero kicker="Institucional" title={<>Información <span className="text-ocre">institucional</span></>}
        lead="Datos legales y registrales de la cooperativa, disponibles para organismos públicos, empresas y particulares." />
      <section className="py-20 sm:py-24">
        <div className="container-3t grid gap-14 lg:grid-cols-[1.5fr_1fr]">
          <div>
            <Kicker>Datos registrales</Kicker>
            <dl className="mt-6 divide-y divide-arena border-y-2 border-verde">
              {filas.map(([k, v]) => (
                <div key={k} className="grid gap-1 py-4 sm:grid-cols-[220px_1fr] sm:gap-6">
                  <dt className="font-display text-[13px] font-bold uppercase tracking-[0.1em] text-verde">{k}</dt>
                  <dd className="text-[16.5px]">{v}</dd>
                </div>
              ))}
            </dl>
          </div>
          <aside className="space-y-6">
            <div className="bg-verde p-7 text-blanco">
              <FileText aria-hidden className="h-8 w-8 text-ocre" strokeWidth={1.5} />
              <h2 className="mt-4 text-xl font-extrabold uppercase text-blanco">Documentación</h2>
              {documentos.length > 0 ? (
                <ul className="mt-4 space-y-3">
                  {documentos.map((d) => (
                    <li key={d.archivo}>
                      <a href={d.archivo} download className="inline-flex items-center gap-2 text-ocre hover:underline"><Download aria-hidden className="h-4 w-4" />{d.titulo}{d.peso ? ` (${d.peso})` : ""}</a>
                    </li>
                  ))}
                </ul>
              ) : (
                <p className="mt-3 text-[15px] text-[#c9cdc9]">La documentación institucional (estatuto, constancia de inscripción y otros) está disponible a pedido para organismos y empresas que la requieran en procesos de contratación.</p>
              )}
            </div>
            <div className="border border-arena bg-white p-7">
              <h2 className="font-display text-[14px] font-bold uppercase tracking-[0.12em]">Consultas institucionales</h2>
              <p className="mt-3 text-[15px] text-suave">Para solicitar documentación, presentaciones o información para procesos de compra y contratación, escribinos desde el formulario indicando el organismo o la empresa.</p>
            </div>
          </aside>
        </div>
      </section>
      <CtaBand title="¿Necesitás documentación?" text="Solicitá la información institucional que tu organismo o empresa requiera." />
    </>
  );
}
