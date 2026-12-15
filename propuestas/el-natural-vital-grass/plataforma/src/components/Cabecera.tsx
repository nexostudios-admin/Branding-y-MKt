"use client";
import Link from "next/link";
import { usePathname } from "next/navigation";
import { useState } from "react";

export const NAV = [
  { href: "/nuestra-historia/", texto: "Nuestra historia" },
  { href: "/pasto-de-trigo/", texto: "El pasto de trigo" },
  { href: "/productos/", texto: "Productos" },
  { href: "/conocimiento/", texto: "Conocimiento" },
  { href: "/comunidad/", texto: "Comunidad" },
  { href: "/la-isla/", texto: "La Isla" },
  { href: "/contacto/", texto: "Contacto" },
];

export default function Cabecera() {
  const ruta = usePathname();
  // El menú queda abierto solo en la ruta donde se abrió: al navegar se cierra solo.
  const [abiertoEn, setAbiertoEn] = useState<string | null>(null);
  const abierto = abiertoEn === ruta;
  const setAbierto = (v: boolean) => setAbiertoEn(v ? ruta : null);
  return (
    <header className="cabecera">
      <div className="wrap">
        <Link href="/" className="logo" aria-label="El Natural, inicio">
          <img src="/img/marca/el-natural-horizontal-480.webp" alt="El Natural" width={480} height={95} />
        </Link>
        <button className="menu-btn" aria-expanded={abierto} aria-controls="nav" onClick={() => setAbierto(!abierto)}>
          {abierto ? "Cerrar" : "Menú"}
          <svg width="20" height="14" viewBox="0 0 20 14" aria-hidden="true"><path d={abierto ? "M3 1l14 12M17 1L3 13" : "M0 1h20M0 7h20M0 13h20"} stroke="currentColor" strokeWidth="1.6" fill="none" /></svg>
        </button>
        <nav id="nav" className="nav" data-abierto={abierto} aria-label="Principal">
          {NAV.map((n) => (
            <Link key={n.href} href={n.href} aria-current={ruta?.startsWith(n.href) ? "page" : undefined}>{n.texto}</Link>
          ))}
          <Link href="/comprar/" className="btn">Comprar</Link>
        </nav>
      </div>
    </header>
  );
}
