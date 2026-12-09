import Link from "next/link";
import { WhatsAppLink } from "@/components/WhatsAppButton";
import { asset } from "@/lib/base";
import { ArrowRight, Building2, Handshake, Landmark, MapPin, ShieldCheck, GraduationCap, Users, Home as HomeIcon, FileText } from "lucide-react";
import { servicios } from "@/content/servicios";
import { site } from "@/content/site";
import { ArrowLink, CtaBand, Kicker, PhotoSlot, SectionTitle, iconos } from "@/components/ui";

export default function Home() {
  return (
    <>
      {/* HERO */}
      <section className="relative overflow-hidden bg-verde text-blanco">
        <div aria-hidden className="diag-plane absolute inset-y-0 right-0 hidden w-[55%] bg-verde-medio/55 lg:block" />
        <div aria-hidden className="hex-pattern absolute inset-y-0 right-0 hidden w-[46%] lg:block" />
        <div aria-hidden className="absolute -bottom-10 right-[30%] hidden h-[140%] w-5 -skew-x-[30deg] bg-ocre lg:block" />
        <div aria-hidden className="absolute -bottom-10 right-[26.5%] hidden h-[140%] w-2.5 -skew-x-[30deg] bg-ocre/45 lg:block" />

        <div className="container-3t relative grid items-center gap-12 pb-40 pt-16 sm:pt-20 lg:grid-cols-[1.25fr_1fr] lg:pb-48 lg:pt-28">
          <div className="animate-fade-up">
            <Kicker onDark>Cooperativa de Trabajo · La Matanza</Kicker>
            <h1 className="mt-6 text-[clamp(2.9rem,7.6vw,6rem)] font-extrabold uppercase leading-[0.95] tracking-[-0.01em] text-blanco">
              Trabajo que <span className="text-ocre">transforma.</span>
            </h1>
            <p className="mt-7 max-w-xl text-[1.15rem] leading-relaxed text-[#d9dcd7]">
              Somos una cooperativa de trabajo orientada al desarrollo de soluciones para la construcción, el mantenimiento, la infraestructura y el cuidado de los espacios.
            </p>
            <div className="mt-10 flex flex-wrap gap-4">
              <Link href="/servicios" className="btn-primary">Conocé nuestros servicios <ArrowRight aria-hidden className="h-4 w-4" /></Link>
              <WhatsAppLink />
              <Link href="/contacto" className="btn-outline-light">Solicitar una propuesta</Link>
            </div>
          </div>
          <div className="relative hidden justify-center lg:flex" aria-hidden>
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src={asset("/brand/Isotipo_Negativo.svg")} alt="" width={400} height={400} className="w-[min(420px,90%)] drop-shadow-[0_30px_60px_rgba(0,0,0,0.35)]" />
          </div>
        </div>
      </section>

      {/* FRANJA DE SERVICIOS */}
      <section aria-label="Áreas de trabajo" className="relative z-10 -mt-28 lg:-mt-32">
        <div className="container-3t">
          <ul className="grid grid-cols-1 border border-blanco/10 bg-grafito shadow-2xl shadow-black/25 sm:grid-cols-2 lg:grid-cols-5">
            {servicios.map((s, i) => {
              const Icon = iconos[s.icono];
              return (
                <li key={s.slug} className={`border-blanco/10 ${i > 0 ? "border-t sm:border-t-0" : ""} sm:[&:nth-child(n+3)]:border-t lg:[&:nth-child(n+3)]:border-t-0 lg:border-l lg:first:border-l-0 sm:even:border-l`}>
                  <Link href={`/servicios/${s.slug}`} className="group flex h-full flex-col gap-3 p-6 transition-colors hover:bg-verde-medio">
                    <Icon aria-hidden className="h-9 w-9 text-ocre" strokeWidth={1.5} />
                    <span className="font-display text-[12px] font-bold uppercase tracking-[0.14em] text-piedra">3T</span>
                    <span className="font-display -mt-2 text-[15px] font-bold uppercase leading-tight tracking-[0.04em] text-blanco">{s.area}</span>
                    <span className="text-[14px] leading-snug text-[#c9cdc9]">{s.resumen}</span>
                    <span className="font-display mt-auto inline-flex items-center gap-1.5 pt-2 text-[12px] font-bold uppercase tracking-[0.1em] text-ocre">
                      Ver más <ArrowRight aria-hidden className="h-3.5 w-3.5 transition-transform group-hover:translate-x-1" />
                    </span>
                  </Link>
                </li>
              );
            })}
          </ul>
        </div>
      </section>

      {/* PRESENTACIÓN */}
      <section className="py-20 sm:py-28">
        <div className="container-3t grid items-center gap-14 lg:grid-cols-2">
          <div>
            <SectionTitle kicker="Quiénes somos" title={<>Una cooperativa organizada para <span className="text-[#7a5a12]">trabajar en el territorio.</span></>} />
            <div className="prose-3t mt-6 text-[1.05rem] text-suave">
              <p>3T es una cooperativa de trabajo de San Justo, La Matanza. Reunimos oficios y capacidades para brindar soluciones en construcción, mantenimiento, infraestructura y cuidado de espacios verdes.</p>
              <p>Trabajamos de manera autogestionada, con compromiso, calidad y responsabilidad social, para transformar nuestro entorno.</p>
            </div>
            <dl className="mt-9 grid grid-cols-3 border-y border-arena">
              {[
                ["Matrícula INAES", site.legal.matriculaInaes],
                ["Constitución", "2022"],
                ["Sede", "San Justo"],
              ].map(([k, v]) => (
                <div key={k} className="py-5 pr-3">
                  <dt className="font-display text-[11.5px] font-bold uppercase tracking-[0.12em] text-suave">{k}</dt>
                  <dd className="font-display mt-1 text-xl font-extrabold text-verde sm:text-2xl">{v}</dd>
                </div>
              ))}
            </dl>
            <div className="mt-8"><ArrowLink href="/nosotros">Conocé a la cooperativa</ArrowLink></div>
          </div>
          <PhotoSlot label="Equipo de la cooperativa" hint="Foto grupal de asociadas y asociados con indumentaria institucional." className="aspect-[4/3] lg:aspect-[5/4]" />
        </div>
      </section>

      {/* ÁREAS */}
      <section className="bg-white py-20 sm:py-28">
        <div className="container-3t">
          <div className="flex flex-col justify-between gap-6 md:flex-row md:items-end">
            <SectionTitle kicker="Áreas de trabajo" title="Soluciones integrales para cada necesidad" lead="Cinco líneas de trabajo contempladas en nuestro objeto social. El alcance de cada trabajo se define en una propuesta a medida." />
            <ArrowLink href="/servicios">Todos los servicios</ArrowLink>
          </div>
          <div className="mt-12 grid gap-5 sm:grid-cols-2 lg:grid-cols-3">
            {servicios.map((s) => {
              const Icon = iconos[s.icono];
              return (
                <Link key={s.slug} href={`/servicios/${s.slug}`} className="group relative flex flex-col border border-arena bg-blanco p-7 transition hover:-translate-y-0.5 hover:border-verde hover:shadow-xl hover:shadow-verde/10">
                  <span aria-hidden className="absolute left-0 top-0 h-1 w-0 bg-ocre transition-all duration-300 group-hover:w-full" />
                  <Icon aria-hidden className="h-10 w-10 text-verde" strokeWidth={1.4} />
                  <h3 className="mt-5 text-xl font-extrabold uppercase tracking-[0.02em]">{s.nombre}</h3>
                  <p className="mt-2 text-[15.5px] text-suave">{s.resumen}</p>
                  {s.enValidacion && <span className="mt-4 self-start bg-[#f3e6c4] px-2.5 py-1 text-[12px] font-semibold text-[#7a5a12]">Alcance en definición</span>}
                  <span className="font-display mt-auto inline-flex items-center gap-2 pt-6 text-[13px] font-bold uppercase tracking-[0.1em] text-verde">
                    Ver detalle <ArrowRight aria-hidden className="h-4 w-4 transition-transform group-hover:translate-x-1" />
                  </span>
                </Link>
              );
            })}
            <Link href="/contacto" className="group flex flex-col justify-between bg-verde p-7 text-blanco">
              <div>
                <p className="kicker kicker-on-dark">¿No sabés por dónde empezar?</p>
                <p className="font-display mt-4 text-2xl font-extrabold uppercase leading-tight">Contanos tu proyecto</p>
              </div>
              <span className="btn-primary mt-8 self-start">Solicitar una propuesta</span>
            </Link>
          </div>
        </div>
      </section>

      {/* MODELO COOPERATIVO */}
      <section className="relative overflow-hidden bg-verde py-20 text-blanco sm:py-28">
        <div aria-hidden className="hex-pattern absolute inset-0 opacity-50" />
        <div className="container-3t relative">
          <SectionTitle onDark kicker="Modelo cooperativo" title={<>Trabajo, transformación <span className="text-ocre">y territorio.</span></>} lead="Así interpretamos las tres T de nuestra marca: una forma de organizarnos y de entender el trabajo." />
          <div className="mt-14 grid gap-px bg-blanco/10 md:grid-cols-3">
            {[
              ["Trabajo", "Trabajo asociado y autogestionado. Las decisiones y los resultados se construyen entre todos.", Users],
              ["Transformación", "Cada intervención mejora un espacio concreto: una calle, una plaza, un edificio.", Handshake],
              ["Territorio", "Trabajamos donde vivimos. El desarrollo local es parte de nuestro propósito.", MapPin],
            ].map(([t, d, I]) => {
              const Icon = I as typeof Users;
              return (
                <div key={t as string} className="bg-verde p-8">
                  <span className="font-display text-6xl font-extrabold leading-none text-ocre">T</span>
                  <h3 className="mt-6 text-xl font-extrabold uppercase text-blanco">{t as string}</h3>
                  <p className="mt-3 text-[#c9cdc9]">{d as string}</p>
                  <Icon aria-hidden className="mt-6 h-6 w-6 text-piedra" strokeWidth={1.5} />
                </div>
              );
            })}
          </div>
          <div className="mt-10"><ArrowLink onDark href="/modelo-cooperativo">Qué significa ser una cooperativa de trabajo</ArrowLink></div>
        </div>
      </section>

      {/* COMPROMISO */}
      <section className="py-20 sm:py-28">
        <div className="container-3t grid items-center gap-14 lg:grid-cols-[1fr_1.1fr]">
          <PhotoSlot label="Trabajo en el barrio" hint="Registro real de una intervención en espacio público, con elementos de seguridad visibles." className="order-last aspect-[4/3] lg:order-first" />
          <div>
            <SectionTitle kicker="Compromiso territorial" title="Cómo trabajamos" />
            <ul className="mt-9 grid gap-6 sm:grid-cols-2">
              {[
                [FileText, "Propuesta clara", "Alcance, plazos y condiciones por escrito antes de empezar."],
                [ShieldCheck, "Seguridad", "Elementos de protección y señalización en cada tarea."],
                [GraduationCap, "Formación", "Capacitación teórica y práctica como parte del trabajo."],
                [MapPin, "Arraigo local", "Una organización de La Matanza, para el territorio."],
              ].map(([I, t, d]) => {
                const Icon = I as typeof Users;
                return (
                  <li key={t as string} className="flex gap-4">
                    <span className="flex h-12 w-12 shrink-0 items-center justify-center bg-verde"><Icon aria-hidden className="h-6 w-6 text-ocre" strokeWidth={1.6} /></span>
                    <div>
                      <h3 className="font-display text-[15px] font-bold uppercase tracking-[0.06em]">{t as string}</h3>
                      <p className="mt-1 text-[15px] text-suave">{d as string}</p>
                    </div>
                  </li>
                );
              })}
            </ul>
          </div>
        </div>
      </section>

      {/* PÚBLICOS */}
      <section className="border-t border-arena bg-white py-20">
        <div className="container-3t">
          <SectionTitle kicker="Con quién trabajamos" title="Una cooperativa preparada para distintos interlocutores" />
          <div className="mt-12 grid gap-5 sm:grid-cols-2 lg:grid-cols-4">
            {[
              [Landmark, "Municipios y organismos", "Programas de mantenimiento urbano, obra pública y desarrollo territorial."],
              [Building2, "Empresas y constructoras", "Un proveedor formal para obras, mantenimiento y espacios verdes."],
              [Users, "Instituciones", "Escuelas, clubes y organizaciones de la comunidad."],
              [HomeIcon, "Particulares", "Reparaciones, mantenimiento y espacios verdes en tu propiedad."],
            ].map(([I, t, d]) => {
              const Icon = I as typeof Users;
              return (
                <div key={t as string} className="border-t-4 border-verde bg-blanco p-6">
                  <Icon aria-hidden className="h-8 w-8 text-verde" strokeWidth={1.5} />
                  <h3 className="mt-4 text-lg font-extrabold">{t as string}</h3>
                  <p className="mt-2 text-[15px] text-suave">{d as string}</p>
                </div>
              );
            })}
          </div>
        </div>
      </section>

      <CtaBand />
    </>
  );
}
