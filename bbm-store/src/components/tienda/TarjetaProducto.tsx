import Link from 'next/link';
import type { ProductoTarjeta } from '@/lib/servidor/catalogo';
import { porcentajeOff } from '@/lib/formato';
import { ImagenProducto } from './ImagenProducto';
import { Precio } from './Precio';
import { BotonFavorito } from './BotonFavorito';

export function TarjetaProducto({ p, umbral = 3, prioridad }: { p: ProductoTarjeta; umbral?: number; prioridad?: boolean }) {
  const off = porcentajeOff(p.price, p.compareAtPrice);
  const stockBajo = p.trackStock && p.disponible && p.stockTotal <= umbral;
  return (
    <article className="group relative flex flex-col animate-entrar">
      <Link href={`/producto/${p.slug}`} className="relative block aspect-[4/5] overflow-hidden rounded-tarjeta bg-fondo" aria-label={p.name}>
        <ImagenProducto src={p.imagen} alt={p.name} sizes="(min-width:1280px) 300px, (min-width:768px) 33vw, 50vw" prioridad={prioridad}
          className="transition duration-500 group-hover:scale-[1.04]" />
        {p.imagen2 && <ImagenProducto src={p.imagen2} alt="" sizes="(min-width:1280px) 300px, 33vw" className="opacity-0 transition duration-500 group-hover:opacity-100" />}
        <div className="absolute left-2.5 top-2.5 flex flex-col items-start gap-1.5">
          {p.isDemo && <span className="rounded-md bg-amber-400 px-2 py-0.5 text-[10px] font-bold uppercase tracking-wider text-amber-950">Demo</span>}
          {off > 0 && <span className="rounded-md bg-oferta px-2 py-0.5 text-[11px] font-bold text-white">-{off}%</span>}
          {p.isNew && <span className="rounded-md bg-marca-600 px-2 py-0.5 text-[11px] font-bold text-white">Nuevo</span>}
        </div>
        {!p.disponible && <span className="absolute inset-x-2.5 bottom-2.5 rounded-lg bg-white/90 py-1.5 text-center text-xs font-semibold text-texto backdrop-blur">Sin stock</span>}
      </Link>
      <BotonFavorito id={p.id} nombre={p.name} className="absolute right-2.5 top-2.5" />
      <div className="flex flex-1 flex-col px-0.5 pt-3">
        {p.categoria && <span className="text-[11px] font-semibold uppercase tracking-wider text-suave">{p.categoria}</span>}
        <h3 className="mt-0.5 line-clamp-2 text-[14px] font-medium leading-snug text-tinta sm:text-[15px]">
          <Link href={`/producto/${p.slug}`} className="hover:text-marca-700">{p.name}</Link>
        </h3>
        <Precio precio={p.price} anterior={p.compareAtPrice} desde={p.precioDesde} className="mt-1.5" />
        {stockBajo && <span className="mt-1 text-xs font-semibold text-amber-700">¡Últimas {p.stockTotal} unidades!</span>}
      </div>
    </article>
  );
}

export function GrillaProductos({ items, umbral, prioridad = 0 }: { items: ProductoTarjeta[]; umbral?: number; prioridad?: number }) {
  return (
    <div className="grid grid-cols-2 gap-x-3 gap-y-7 sm:gap-x-5 md:grid-cols-3 lg:grid-cols-4">
      {items.map((p, i) => <TarjetaProducto key={p.id} p={p} umbral={umbral} prioridad={i < prioridad} />)}
    </div>
  );
}
