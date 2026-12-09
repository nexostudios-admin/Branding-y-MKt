"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useState } from "react";
import { Menu, X } from "lucide-react";
import { nav } from "@/content/site";
import { Logo } from "./ui";
import { WhatsAppIcon, WhatsAppLink } from "./WhatsAppButton";
import { whatsappUrl } from "@/content/site";

export function Header() {
  const pathname = usePathname();
  const [open, setOpen] = useState(false);

  useEffect(() => setOpen(false), [pathname]);
  useEffect(() => {
    document.body.style.overflow = open ? "hidden" : "";
    const onKey = (e: KeyboardEvent) => e.key === "Escape" && setOpen(false);
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, [open]);

  const isActive = (href: string) => (href === "/" ? pathname === "/" : pathname.startsWith(href));

  return (
    <header className="sticky top-0 z-50 border-b border-blanco/10 bg-verde">
      <a href="#contenido" className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-4 focus:z-50 focus:bg-ocre focus:px-4 focus:py-2 focus:text-verde">
        Saltar al contenido
      </a>
      <div className="container-3t flex h-[76px] items-center justify-between gap-6">
        <Link href="/" aria-label="3T Cooperativa de Trabajo — Inicio" className="shrink-0">
          <Logo className="h-[38px] w-auto" />
        </Link>

        <nav aria-label="Principal" className="hidden xl:block">
          <ul className="flex items-center gap-0.5">
            {nav.slice(1).map((item) => (
              <li key={item.href}>
                <Link
                  href={item.href}
                  aria-current={isActive(item.href) ? "page" : undefined}
                  className={`font-display relative whitespace-nowrap px-2.5 py-2 text-[12.5px] font-semibold uppercase tracking-[0.08em] transition-colors ${
                    isActive(item.href) ? "text-ocre" : "text-blanco/85 hover:text-blanco"
                  }`}
                >
                  {item.label}
                </Link>
              </li>
            ))}
          </ul>
        </nav>

        <div className="flex items-center gap-3">
          {whatsappUrl() && (
            <a
              href={whatsappUrl()!}
              target="_blank"
              rel="noopener noreferrer"
              aria-label="WhatsApp (se abre en una pestaña nueva)"
              className="inline-flex h-11 w-11 items-center justify-center rounded-full bg-[#25D366] text-white transition-transform hover:scale-105"
            >
              <WhatsAppIcon className="h-6 w-6" />
            </a>
          )}
          <Link href="/contacto" className="btn-primary hidden whitespace-nowrap !px-5 !py-3 sm:inline-flex">
            Solicitar propuesta
          </Link>
          <button
            type="button"
            className="inline-flex h-11 w-11 items-center justify-center text-blanco xl:hidden"
            aria-expanded={open}
            aria-controls="menu-movil"
            aria-label={open ? "Cerrar menú" : "Abrir menú"}
            onClick={() => setOpen((v) => !v)}
          >
            {open ? <X className="h-7 w-7" /> : <Menu className="h-7 w-7" />}
          </button>
        </div>
      </div>

      <div id="menu-movil" hidden={!open} className="fixed inset-x-0 bottom-0 top-[76px] z-40 overflow-y-auto bg-verde xl:hidden">
        <nav aria-label="Menú móvil" className="container-3t flex min-h-full flex-col py-8">
          <ul className="divide-y divide-blanco/10 border-y border-blanco/10">
            {nav.map((item) => (
              <li key={item.href}>
                <Link
                  href={item.href}
                  aria-current={isActive(item.href) ? "page" : undefined}
                  className={`font-display flex items-center justify-between py-4 text-lg font-bold uppercase tracking-[0.06em] ${
                    isActive(item.href) ? "text-ocre" : "text-blanco"
                  }`}
                >
                  {item.label}
                </Link>
              </li>
            ))}
          </ul>
          <Link href="/contacto" className="btn-primary mt-8">
            Solicitar propuesta
          </Link>
          <WhatsAppLink className="btn-whatsapp mt-3" />
          <p className="font-display mt-auto pt-10 text-sm font-bold uppercase tracking-[0.14em] text-ocre">Trabajo que transforma.</p>
        </nav>
      </div>
    </header>
  );
}
