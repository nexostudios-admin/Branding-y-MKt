import type { Metadata } from "next";
import { FileText, GraduationCap, MapPin, ShieldCheck, Users, Wrench } from "lucide-react";
import { site } from "@/content/site";
import { ArrowLink, CtaBand, Kicker, PageHero, PhotoSlot, SectionTitle } from "@/components/ui";

export const metadata: Metadata = {
  title: "Nosotros",
  description: "Quiénes somos: una cooperativa de trabajo de San Justo, La Matanza, organizada bajo el modelo de trabajo asociado.",
  alternates: { canonical: "/nosotros" },
};

const valores = [
  [Users, "Trabajo colectivo", "Las decisiones y los resultados se construyen entre todos."],
  [ShieldCheck, "Compromiso", "Cumplimos lo que acordamos, en tiempo y forma."],
  [Wrench, "Profesionalismo", "Hacemos bien el trabajo y lo mejoramos con formación."],
  [FileText, "Transparencia", "Información clara para asociados, clientes y organismos."],
  [GraduationCap, "Formación", "Aprender el oficio y compartirlo es parte del trabajo."],
  [MapPin, "Arraigo territorial", "Trabajamos donde vivimos y para quienes viven ahí."],
] as const;

export default function Nosotros() {
  return (
    <>
      <PageHero kicker="Nosotros" title={<>Una cooperativa de <span className="text-ocre">trabajo asociado</span></>}
        lead="Somos una cooperativa de trabajo dedicada a brindar soluciones en construcción, infraestructura, mantenimiento y desarrollo ambiental." />

      <section className="py-20 sm:py-24">
        <div className="container-3t grid items-start gap-14 lg:grid-cols-2">
          <div>
            <SectionTitle kicker="Quiénes somos" title="Trabajo organizado, con identidad cooperativa" />
            <div className="prose-3t mt-6 text-[1.05rem] text-suave">
              <p>La {site.legal.denominacion} fue constituida el {site.legal.constitucion} y está inscripta ante el Instituto Nacional de Asociativismo y Economía Social (INAES) con la matrícula N.º {site.legal.matriculaInaes}.</p>
              <p>Tenemos nuestra sede en San Justo, La Matanza. Trabajamos de manera autogestionada, con compromiso, calidad y responsabilidad social, para transformar nuestro entorno.</p>
              <p>Nuestro objeto social contempla la construcción, reparación y mantenimiento de obras públicas y privadas; oficios como albañilería, pintura, electricidad, herrería, carpintería y plomería; la fabricación de elementos para la construcción; el mantenimiento vial, la señalización y el bacheo; la creación y el mantenimiento de espacios verdes; y la capacitación teórica y práctica.</p>
            </div>
          </div>
          <PhotoSlot label="Nuestra sede" hint="Fachada de la sede de la cooperativa en San Justo." className="aspect-[4/3]" />
        </div>
      </section>

      <section className="bg-white py-20 sm:py-24">
        <div className="container-3t grid gap-12 lg:grid-cols-[1fr_1.4fr]">
          <div>
            <Kicker>Propósito</Kicker>
            <p className="font-display mt-5 text-[clamp(1.5rem,2.6vw,2.1rem)] font-extrabold leading-tight text-verde">Transformar los espacios donde vivimos y trabajamos a través del trabajo colectivo, organizado y responsable.</p>
          </div>
          <div className="grid gap-6 sm:grid-cols-2">
            <div className="border-t-4 border-ocre bg-blanco p-7">
              <h2 className="font-display text-[14px] font-bold uppercase tracking-[0.14em]">Misión</h2>
              <p className="mt-3 text-suave">Brindar soluciones en construcción, mantenimiento, infraestructura y cuidado de espacios verdes con calidad, cumplimiento y compromiso social, generando trabajo digno y autogestionado para nuestras asociadas y asociados.</p>
            </div>
            <div className="border-t-4 border-verde bg-blanco p-7">
              <h2 className="font-display text-[14px] font-bold uppercase tracking-[0.14em]">Visión</h2>
              <p className="mt-3 text-suave">Ser una cooperativa de referencia en La Matanza y el conurbano bonaerense por nuestra capacidad de ejecución, nuestra transparencia y nuestro aporte al desarrollo del territorio.</p>
            </div>
          </div>
        </div>
      </section>

      <section className="py-20 sm:py-24">
        <div className="container-3t">
          <SectionTitle kicker="Valores" title="Lo que guía nuestro trabajo" />
          <ul className="mt-12 grid gap-px border border-arena bg-arena sm:grid-cols-2 lg:grid-cols-3">
            {valores.map(([Icon, t, d]) => (
              <li key={t} className="bg-blanco p-7">
                <Icon aria-hidden className="h-8 w-8 text-verde" strokeWidth={1.5} />
                <h3 className="mt-4 text-lg font-extrabold uppercase">{t}</h3>
                <p className="mt-2 text-suave">{d}</p>
              </li>
            ))}
          </ul>
        </div>
      </section>

      <section className="relative overflow-hidden bg-verde py-20 text-blanco sm:py-24">
        <div aria-hidden className="hex-pattern absolute inset-0 opacity-50" />
        <div className="container-3t relative grid gap-12 lg:grid-cols-2">
          <SectionTitle onDark kicker="Organización" title="Cómo nos organizamos" lead="Como toda cooperativa de trabajo, 3T se gobierna de manera democrática: la asamblea de asociadas y asociados es el órgano máximo de decisión, y el consejo de administración conduce la gestión." />
          <div className="grid gap-5 self-end sm:grid-cols-3">
            {[["Asamblea", "Órgano de decisión de todas las asociadas y asociados."], ["Consejo de administración", "Conduce la gestión y representa a la cooperativa."], ["Sindicatura", "Fiscaliza el funcionamiento institucional."]].map(([t, d]) => (
              <div key={t} className="border border-blanco/15 p-5">
                <h3 className="font-display text-[14px] font-bold uppercase tracking-[0.08em] text-ocre">{t}</h3>
                <p className="mt-2 text-[14.5px] text-[#c9cdc9]">{d}</p>
              </div>
            ))}
          </div>
        </div>
        <div className="container-3t relative mt-10"><ArrowLink onDark href="/modelo-cooperativo">Conocé el modelo cooperativo</ArrowLink></div>
      </section>
      <CtaBand />
    </>
  );
}
