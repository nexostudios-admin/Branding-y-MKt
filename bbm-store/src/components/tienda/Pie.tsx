import Link from 'next/link';
import Image from 'next/image';
import { Icono } from '@/components/ui/Icono';
import { linkWhatsApp, type Ajustes } from '@/lib/ajustes';
import type { CategoriaNodo } from '@/lib/servidor/catalogo';

export function Pie({ ajustes, categorias }: { ajustes: Ajustes; categorias: CategoriaNodo[] }) {
  const redes = [
    ajustes.instagram && { href: ajustes.instagram, icono: 'instagram' as const, nombre: 'Instagram' },
    ajustes.facebook && { href: ajustes.facebook, icono: 'facebook' as const, nombre: 'Facebook' },
    ajustes.tiktok && { href: ajustes.tiktok, icono: 'tiktok' as const, nombre: 'TikTok' },
    ajustes.whatsapp && { href: linkWhatsApp(ajustes.whatsapp), icono: 'whatsapp' as const, nombre: 'WhatsApp' },
  ].filter(Boolean) as { href: string; icono: 'instagram'; nombre: string }[];
  return (
    <footer className="mt-20 bg-marca-900 text-white/80">
      <div className="contenedor grid gap-10 py-14 md:grid-cols-[1.3fr_1fr_1fr_1.2fr]">
        <div>
          <Link href="/" className="flex items-center gap-3" aria-label="BBM STORE">
            <Image src="/marca/isotipo-blanco.png" alt="" width={240} height={291} className="h-12 w-auto" />
            <span className="font-display text-xl font-black leading-[.92] text-white">BBM<br />STORE</span>
          </Link>
          {ajustes.descripcion && <p className="mt-5 max-w-xs text-sm leading-relaxed text-white/65">{ajustes.descripcion}</p>}
          {redes.length > 0 && (
            <div className="mt-6 flex gap-2.5">
              {redes.map((r) => <a key={r.nombre} href={r.href} target="_blank" rel="noopener noreferrer" aria-label={r.nombre} className="grid size-10 place-items-center rounded-full ring-1 ring-white/25 transition hover:bg-white hover:text-marca-800"><Icono nombre={r.icono} className="size-[18px]" /></a>)}
            </div>
          )}
        </div>
        <div>
          <h2 className="text-xs font-bold uppercase tracking-[.14em] text-white">Categorías</h2>
          <ul className="mt-4 space-y-2.5 text-sm">
            {categorias.map((c) => <li key={c.id}><Link href={`/categoria/${c.slug}`} className="hover:text-white">{c.name}</Link></li>)}
            {ajustes.mostrarPrecios && <li><Link href="/ofertas" className="hover:text-white">Ofertas</Link></li>}
            <li><Link href="/novedades" className="hover:text-white">Novedades</Link></li>
          </ul>
        </div>
        <div>
          <h2 className="text-xs font-bold uppercase tracking-[.14em] text-white">Ayuda</h2>
          <ul className="mt-4 space-y-2.5 text-sm">
            <li><Link href="/ayuda/como-comprar" className="hover:text-white">Cómo comprar</Link></li>
            {ajustes.textoEnvios && <li><Link href="/ayuda/envios" className="hover:text-white">Envíos y entregas</Link></li>}
            {ajustes.textoPagos && <li><Link href="/ayuda/pagos" className="hover:text-white">Formas de pago</Link></li>}
            {ajustes.textoCambios && <li><Link href="/ayuda/cambios" className="hover:text-white">Cambios y devoluciones</Link></li>}
            <li><Link href="/cuenta" className="hover:text-white">Seguimiento de pedidos</Link></li>
          </ul>
        </div>
        <div>
          <h2 className="text-xs font-bold uppercase tracking-[.14em] text-white">Contacto</h2>
          <ul className="mt-4 space-y-3 text-sm">
            {ajustes.whatsapp && <li><a href={linkWhatsApp(ajustes.whatsapp)} target="_blank" rel="noopener noreferrer" className="flex items-center gap-2.5 hover:text-white"><Icono nombre="whatsapp" className="size-[18px]" />{ajustes.telefonoVisible || `+${ajustes.whatsapp}`}</a></li>}
            {ajustes.email && <li><a href={`mailto:${ajustes.email}`} className="flex items-center gap-2.5 hover:text-white"><Icono nombre="mail" className="size-[18px]" />{ajustes.email}</a></li>}
            {ajustes.direccion && <li className="flex items-center gap-2.5"><Icono nombre="ubicacion" className="size-[18px]" />{ajustes.direccion}</li>}
            {ajustes.horario && <li className="flex items-center gap-2.5"><Icono nombre="reloj" className="size-[18px]" />{ajustes.horario}</li>}
          </ul>
          {ajustes.mediosDePago.length > 0 && (
            <div className="mt-6 flex flex-wrap gap-1.5">
              {ajustes.mediosDePago.map((m) => <span key={m} className="rounded-md bg-white/10 px-2.5 py-1 text-[11px] font-semibold text-white/90">{m}</span>)}
            </div>
          )}
        </div>
      </div>
      <div className="border-t border-white/10">
        <div className="contenedor flex flex-col justify-between gap-2 py-5 text-xs text-white/50 sm:flex-row">
          <span>© {new Date().getFullYear()} {ajustes.nombreTienda}. Todos los derechos reservados.</span>
          <span>{ajustes.mostrarPrecios ? 'Los precios y la disponibilidad se confirman al cerrar cada pedido.' : 'Consultá precios y disponibilidad por WhatsApp.'}</span>
        </div>
      </div>
    </footer>
  );
}
