import type { Metadata } from "next";
import { ESTATICO } from "@/lib/base";
import { site } from "@/content/site";
import { PageHero } from "@/components/ui";

export const metadata: Metadata = {
  title: "Política de privacidad",
  description: "Cómo trata la cooperativa los datos personales enviados a través del sitio.",
  alternates: { canonical: "/privacidad" },
};

/**
 * Texto base conforme a la Ley 25.326 de Protección de Datos Personales (Argentina).
 * Revisar con asesoramiento legal antes de publicar y completar el canal de contacto.
 */
export default function Privacidad() {
  const { legal, contacto } = site;
  const canal = contacto.email ? <a className="font-semibold text-verde underline" href={`mailto:${contacto.email}`}>{contacto.email}</a> : contacto.telefono ? `el formulario de contacto del sitio o al ${contacto.telefono}` : "el formulario de contacto del sitio";
  return (
    <>
      <PageHero kicker="Legal" title="Política de privacidad" />
      <section className="py-16 sm:py-20">
        <div className="container-3t max-w-3xl space-y-8 text-[16.5px] leading-relaxed [&_h2]:text-xl [&_h2]:font-extrabold [&_h2]:uppercase">
          <p className="text-suave">Última actualización: diciembre de 2026.</p>
          <div><h2>Responsable</h2><p className="mt-3">{legal.denominacion}, matrícula INAES N.º {legal.matriculaInaes} (en adelante, “la cooperativa”).</p></div>
          <div><h2>Qué datos recopilamos</h2><p className="mt-3">Solo los que ingresás voluntariamente en el formulario de contacto: nombre y apellido, organización (opcional), correo electrónico, teléfono (opcional), tipo de servicio y mensaje. El sitio no utiliza cookies de seguimiento ni herramientas de publicidad.</p></div>
          <div><h2>Para qué los usamos</h2><p className="mt-3">Exclusivamente para responder tu consulta y, si corresponde, enviarte una propuesta. No los cedemos ni los vendemos a terceros. {ESTATICO ? "La consulta no pasa por servidores del sitio: el formulario la abre en WhatsApp y la enviás vos desde tu teléfono; WhatsApp la procesa según sus propias condiciones." : "El envío del formulario se procesa a través de un proveedor de correo electrónico que actúa por cuenta de la cooperativa."}</p></div>
          <div><h2>Cuánto tiempo los conservamos</h2><p className="mt-3">Durante el tiempo necesario para gestionar la consulta y la eventual relación comercial, y luego se eliminan.</p></div>
          <div><h2>Tus derechos</h2><p className="mt-3">Podés solicitar el acceso, la rectificación, la actualización o la supresión de tus datos escribiendo a {canal}. El ejercicio del derecho de acceso es gratuito en intervalos no inferiores a seis meses, salvo interés legítimo (art. 14, inc. 3, Ley 25.326).</p>
            <p className="mt-3 text-[15px] text-suave">La Agencia de Acceso a la Información Pública, en su carácter de órgano de control de la Ley 25.326, tiene la atribución de atender las denuncias y reclamos que interpongan quienes resulten afectados en sus derechos por incumplimiento de las normas vigentes en materia de protección de datos personales.</p></div>
        </div>
      </section>
    </>
  );
}
