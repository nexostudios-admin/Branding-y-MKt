import Link from "next/link";
import type { ReactNode } from "react";
import {
  ArrowRight,
  BrickWall,
  Camera,
  GraduationCap,
  Recycle,
  TrafficCone,
  Trees,
  type LucideIcon,
} from "lucide-react";
import type { Icono } from "@/content/servicios";
import { WhatsAppLink } from "./WhatsAppButton";
import { asset } from "@/lib/base";

export const iconos: Record<Icono, LucideIcon> = {
  construccion: BrickWall,
  infraestructura: TrafficCone,
  "espacios-verdes": Trees,
  reciclado: Recycle,
  capacitacion: GraduationCap,
};

/** Logotipo oficial (archivos de 02_LOGOTIPOS copiados a /public/brand). */
export function Logo({ variant = "negativo", className = "h-10 w-auto" }: { variant?: "negativo" | "color"; className?: string }) {
  const src = asset(variant === "negativo" ? "/brand/Logo_Horizontal_Negativo_Sin_Claim.svg" : "/brand/Logo_Horizontal_Sin_Claim.svg");
  // eslint-disable-next-line @next/next/no-img-element
  return <img src={src} alt="3T Cooperativa de Trabajo" width={260} height={88} className={className} />;
}

export function Kicker({ children, onDark = false }: { children: ReactNode; onDark?: boolean }) {
  return <p className={`kicker ${onDark ? "kicker-on-dark" : ""}`}>{children}</p>;
}

/** Cabecera de página interior. */
export function PageHero({ kicker, title, lead, children }: { kicker: string; title: ReactNode; lead?: string; children?: ReactNode }) {
  return (
    <section className="relative overflow-hidden bg-verde text-blanco">
      <div aria-hidden className="diag-plane absolute inset-y-0 right-0 hidden w-[48%] bg-verde-medio/60 md:block" />
      <div aria-hidden className="hex-pattern absolute inset-y-0 right-0 hidden w-[40%] md:block" />
      <div aria-hidden className="absolute -bottom-6 right-[16%] hidden h-[130%] w-4 -skew-x-[30deg] bg-ocre md:block" />
      <div className="container-3t relative py-16 sm:py-20 md:py-24">
        <div className="max-w-3xl animate-fade-up">
          <Kicker onDark>{kicker}</Kicker>
          <h1 className="mt-5 text-[clamp(2.2rem,5.4vw,4rem)] font-extrabold uppercase leading-[1.02] text-blanco">{title}</h1>
          {lead && <p className="mt-6 max-w-2xl text-lg text-[#d9dcd7]">{lead}</p>}
          {children}
        </div>
      </div>
    </section>
  );
}

export function SectionTitle({ kicker, title, lead, onDark = false, center = false }: { kicker: string; title: ReactNode; lead?: ReactNode; onDark?: boolean; center?: boolean }) {
  return (
    <div className={`max-w-3xl ${center ? "mx-auto text-center [&_.kicker]:justify-center" : ""}`}>
      <Kicker onDark={onDark}>{kicker}</Kicker>
      <h2 className={`mt-4 text-[clamp(1.8rem,3.6vw,2.75rem)] font-extrabold leading-[1.08] ${onDark ? "text-blanco" : ""}`}>{title}</h2>
      {lead && <p className={`mt-5 text-lg ${onDark ? "text-[#d9dcd7]" : "text-suave"}`}>{lead}</p>}
    </div>
  );
}

/**
 * Espacio reservado para fotografía propia. Cuando exista la imagen real,
 * reemplazar por <Image/> con su epígrafe. Nunca usar stock como trabajo propio.
 */
export function PhotoSlot({ label, hint, className = "aspect-[4/3]", onLight = false }: { label: string; hint?: string; className?: string; onLight?: boolean }) {
  return (
    <figure
      className={`stripes relative flex flex-col justify-end overflow-hidden p-5 ${onLight ? "bg-verde" : "bg-gradient-to-br from-[#22403a] to-verde"} ${className}`}
      aria-label={`Espacio reservado para fotografía: ${label}`}
    >
      <Camera aria-hidden className="absolute left-5 top-5 h-7 w-7 text-ocre/80" strokeWidth={1.5} />
      <figcaption className="relative">
        <span className="font-display block text-[12px] font-bold uppercase tracking-[0.14em] text-ocre">{label}</span>
        {hint && <span className="mt-1 block text-[13.5px] leading-snug text-[#c9cdc9]">{hint}</span>}
        <span className="mt-3 inline-block border border-blanco/25 px-2 py-0.5 text-[11px] uppercase tracking-[0.12em] text-piedra">
          Espacio para fotografía propia
        </span>
      </figcaption>
    </figure>
  );
}

export function ArrowLink({ href, children, onDark = false }: { href: string; children: ReactNode; onDark?: boolean }) {
  return (
    <Link
      href={href}
      className={`font-display group inline-flex items-center gap-2 text-[13.5px] font-bold uppercase tracking-[0.1em] ${onDark ? "text-ocre" : "text-verde"} underline-offset-4 hover:underline`}
    >
      {children}
      <ArrowRight aria-hidden className="h-4 w-4 transition-transform group-hover:translate-x-1" />
    </Link>
  );
}

export function CtaBand({ title = "¿Tenés un proyecto?", text = "Contanos qué necesitás y te enviamos una propuesta con alcance, plazos y condiciones." }: { title?: string; text?: string }) {
  return (
    <section className="relative overflow-hidden bg-grafito text-blanco">
      <div aria-hidden className="absolute -bottom-10 right-[10%] hidden h-[160%] w-6 -skew-x-[30deg] bg-ocre md:block" />
      <div aria-hidden className="absolute -bottom-10 right-[14%] hidden h-[160%] w-3 -skew-x-[30deg] bg-ocre/50 md:block" />
      <div className="container-3t relative flex flex-col gap-8 py-16 md:flex-row md:items-center md:justify-between">
        <div className="max-w-2xl">
          <h2 className="text-[clamp(1.7rem,3.2vw,2.5rem)] font-extrabold uppercase leading-tight text-blanco">{title}</h2>
          <p className="mt-3 text-lg text-[#d9dcd7]">{text}</p>
        </div>
        <div className="flex shrink-0 flex-wrap gap-3">
          <Link href="/contacto" className="btn-primary">
            Solicitar una propuesta <ArrowRight aria-hidden className="h-4 w-4" />
          </Link>
          <WhatsAppLink>WhatsApp</WhatsAppLink>
        </div>
      </div>
    </section>
  );
}
