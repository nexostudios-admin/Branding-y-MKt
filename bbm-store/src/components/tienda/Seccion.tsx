import Link from 'next/link';
import { Icono } from '@/components/ui/Icono';
import type { ProductoTarjeta } from '@/lib/servidor/catalogo';
import { TarjetaProducto } from './TarjetaProducto';

export function Seccion({ titulo, bajada, href, items, umbral }: { titulo: string; bajada?: string; href?: string; items: ProductoTarjeta[]; umbral?: number }) {
  if (!items.length) return null;
  return (
    <section className="contenedor mt-14 sm:mt-20">
      <div className="mb-6 flex items-end justify-between gap-4">
        <div>
          <h2 className="titulo-seccion">{titulo}</h2>
          {bajada && <p className="mt-1 text-sm text-suave">{bajada}</p>}
        </div>
        {href && <Link href={href} className="flex shrink-0 items-center gap-1 text-sm font-semibold text-marca-700 hover:gap-2 transition-all">Ver todo<Icono nombre="derecha" className="size-4" /></Link>}
      </div>
      <div className="sin-barra -mx-4 flex snap-x snap-mandatory gap-3 overflow-x-auto px-4 sm:mx-0 sm:grid sm:grid-cols-4 sm:gap-5 sm:overflow-visible sm:px-0">
        {items.slice(0, 8).map((p, i) => (
          <div key={p.id} className={`w-[46vw] shrink-0 snap-start sm:w-auto ${i >= 4 ? 'sm:hidden' : ''}`}>
            <TarjetaProducto p={p} umbral={umbral} />
          </div>
        ))}
      </div>
    </section>
  );
}
