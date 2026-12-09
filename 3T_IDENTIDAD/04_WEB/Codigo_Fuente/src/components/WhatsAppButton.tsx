import type { ReactNode } from "react";
import { site, whatsappUrl } from "@/content/site";

/** Logo de WhatsApp (trazo propio, sin dependencias). */
export function WhatsAppIcon({ className = "h-5 w-5" }: { className?: string }) {
  return (
    <svg viewBox="0 0 32 32" aria-hidden className={`${className} fill-current`}>
      <path d="M16.04 3C8.86 3 3.03 8.82 3.03 16c0 2.3.6 4.53 1.74 6.5L3 29l6.68-1.75A12.94 12.94 0 0 0 16.04 29C23.2 29 29 23.18 29 16S23.2 3 16.04 3Zm0 23.62c-2.02 0-4-.54-5.72-1.57l-.41-.24-3.96 1.04 1.06-3.86-.27-.4A10.6 10.6 0 0 1 5.4 16c0-5.87 4.77-10.64 10.64-10.64S26.66 10.13 26.66 16c0 5.86-4.76 10.62-10.62 10.62Zm5.83-7.96c-.32-.16-1.89-.93-2.18-1.04-.29-.1-.5-.16-.72.16-.21.32-.82 1.04-1 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59-.95-.85-1.59-1.9-1.78-2.22-.18-.32-.02-.5.14-.65.14-.14.32-.37.48-.56.16-.18.21-.32.32-.53.1-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55h-.61c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.14 3.08 1.3 3.3.16.2 2.25 3.43 5.45 4.81.76.33 1.36.53 1.82.67.77.24 1.46.21 2.01.13.61-.09 1.89-.77 2.15-1.52.27-.74.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37Z" />
    </svg>
  );
}

/** Enlace a WhatsApp de Juan Pablo Cucci. No se renderiza si no hay número configurado. */
export function WhatsAppLink({
  mensaje,
  className = "btn-whatsapp",
  children,
}: {
  mensaje?: string;
  className?: string;
  children?: ReactNode;
}) {
  const url = whatsappUrl(mensaje);
  if (!url) return null;
  return (
    <a href={url} target="_blank" rel="noopener noreferrer" className={className}>
      <WhatsAppIcon />
      {children ?? "Escribinos por WhatsApp"}
      <span className="sr-only"> (se abre en una pestaña nueva)</span>
    </a>
  );
}

/** Botón flotante. Solo se renderiza si hay número de WhatsApp configurado. */
export function WhatsAppButton() {
  const url = whatsappUrl();
  if (!url) return null;
  const nombre = site.responsable.nombre.split(" ").slice(0, 2).join(" ");
  return (
    <a
      href={url}
      target="_blank"
      rel="noopener noreferrer"
      aria-label={`Escribile a ${site.responsable.nombre} por WhatsApp (se abre en una pestaña nueva)`}
      className="group fixed bottom-5 right-5 z-40 flex items-center gap-3 rounded-full bg-[#25D366] p-3.5 text-white shadow-lg shadow-black/25 transition-transform hover:scale-105 sm:pr-6"
    >
      <WhatsAppIcon className="h-7 w-7" />
      <span aria-hidden className="font-display hidden text-[13px] font-bold uppercase leading-tight tracking-[0.06em] text-[#0b3d2a] sm:block">
        Hablá con<br />{nombre}
      </span>
    </a>
  );
}
