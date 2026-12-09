import Link from "next/link";
import { Mail, Phone, Clock, UserRound } from "lucide-react";
import { nav, site } from "@/content/site";
import { servicios } from "@/content/servicios";
import { asset } from "@/lib/base";

export function Footer() {
  const { contacto, redes, legal, responsable } = site;
  const redesActivas = Object.entries(redes).filter(([, url]) => url) as [string, string][];
  return (
    <footer className="relative overflow-hidden bg-verde text-[#d9dcd7]">
      <div aria-hidden className="hex-pattern absolute inset-y-0 right-0 w-1/3 opacity-60" />
      <div className="container-3t relative grid gap-12 py-16 md:grid-cols-2 lg:grid-cols-[1.3fr_1fr_1fr_1.2fr]">
        <div>
          {/* eslint-disable-next-line @next/next/no-img-element */}
          <img src={asset("/brand/Logo_Horizontal_Negativo.svg")} alt="3T Cooperativa de Trabajo — Trabajo que transforma." width={300} height={100} className="h-16 w-auto" />
          <p className="mt-6 max-w-xs text-[15px]">{legal.denominacion}</p>
          <p className="font-display mt-2 text-[13px] font-semibold uppercase tracking-[0.12em] text-piedra">Matrícula INAES N.º {legal.matriculaInaes}</p>
        </div>

        <div>
          <h2 className="font-display text-[13px] font-bold uppercase tracking-[0.16em] text-ocre">Sitio</h2>
          <ul className="mt-5 space-y-2.5 text-[15px]">
            {nav.map((n) => (
              <li key={n.href}><Link className="hover:text-blanco hover:underline" href={n.href}>{n.label}</Link></li>
            ))}
            <li><Link className="hover:text-blanco hover:underline" href="/novedades">Novedades</Link></li>
          </ul>
        </div>

        <div>
          <h2 className="font-display text-[13px] font-bold uppercase tracking-[0.16em] text-ocre">Servicios</h2>
          <ul className="mt-5 space-y-2.5 text-[15px]">
            {servicios.map((s) => (
              <li key={s.slug}><Link className="hover:text-blanco hover:underline" href={`/servicios/${s.slug}`}>{s.nombre}</Link></li>
            ))}
          </ul>
        </div>

        <div>
          <h2 className="font-display text-[13px] font-bold uppercase tracking-[0.16em] text-ocre">Contacto</h2>
          <ul className="mt-5 space-y-3 text-[15px]">
            <li className="flex gap-3"><UserRound aria-hidden className="mt-0.5 h-5 w-5 shrink-0 text-ocre" /><span>{responsable.nombre}<span className="block text-[13.5px] text-piedra">{responsable.cargo}</span></span></li>
            {contacto.telefono && <li className="flex gap-3"><Phone aria-hidden className="mt-0.5 h-5 w-5 shrink-0 text-ocre" /><a className="hover:text-blanco" href={`tel:${contacto.telefono.replace(/[^\d+]/g, "")}`}>{contacto.telefono}</a></li>}
            {contacto.email && <li className="flex gap-3"><Mail aria-hidden className="mt-0.5 h-5 w-5 shrink-0 text-ocre" /><a className="break-all hover:text-blanco" href={`mailto:${contacto.email}`}>{contacto.email}</a></li>}
            {contacto.horario && <li className="flex gap-3"><Clock aria-hidden className="mt-0.5 h-5 w-5 shrink-0 text-ocre" />{contacto.horario}</li>}
            <li><Link href="/contacto" className="font-display text-[13px] font-bold uppercase tracking-[0.1em] text-ocre hover:underline">Formulario de consulta →</Link></li>
          </ul>
          {redesActivas.length > 0 && (
            <ul className="mt-6 flex flex-wrap gap-4 text-[14px]">
              {redesActivas.map(([red, url]) => (
                <li key={red}><a href={url} target="_blank" rel="noopener noreferrer" className="capitalize hover:text-blanco hover:underline">{red}</a></li>
              ))}
            </ul>
          )}
        </div>
      </div>
      <div className="relative border-t border-blanco/10">
        <div className="container-3t flex flex-col gap-3 py-6 text-[13px] text-piedra md:flex-row md:items-center md:justify-between">
          <p>© {new Date().getFullYear()} {legal.denominacion}.</p>
          <div className="flex gap-5">
            <Link href="/privacidad" className="hover:text-blanco hover:underline">Política de privacidad</Link>
            <Link href="/institucional" className="hover:text-blanco hover:underline">Información institucional</Link>
          </div>
        </div>
      </div>
    </footer>
  );
}
