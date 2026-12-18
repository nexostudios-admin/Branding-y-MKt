'use client';
import Link from 'next/link';
import { useEffect, useState } from 'react';
import { Icono } from '@/components/ui/Icono';
import { useCliente } from '@/lib/carrito';
import { useMontado } from '@/lib/useMontado';
import { pesos, porcentajeOff } from '@/lib/formato';
import type { ProductoTarjeta } from '@/lib/servidor/catalogo';
import { ImagenProducto } from './ImagenProducto';
import { BotonFavorito } from './BotonFavorito';
import { useMostrarPrecios } from './ModoPrecios';
import { precioVisible } from '@/lib/ajustes';

export function ListaFavoritos() {
  const montado = useMontado();
  const mostrarPrecios = useMostrarPrecios();
  const favs = useCliente((s) => s.favoritos);
  const [items, setItems] = useState<ProductoTarjeta[] | null>(null);
  const clave = favs.join(',');
  useEffect(() => {
    if (!montado) return;
    if (!favs.length) { setItems([]); return; }
    fetch(`/api/productos?ids=${clave}`).then((r) => r.json()).then((d) => setItems(d.items)).catch(() => setItems([]));
  }, [montado, clave]); // eslint-disable-line react-hooks/exhaustive-deps

  if (!montado || items == null) return <div className="mt-8 grid grid-cols-2 gap-4 md:grid-cols-4">{[0, 1, 2, 3].map((i) => <div key={i} className="aspect-[4/5] animate-pulse rounded-tarjeta bg-fondo" />)}</div>;
  const visibles = items.filter((i) => favs.includes(i.id));
  if (!visibles.length) {
    return (
      <div className="mt-8 rounded-3xl bg-fondo px-6 py-16 text-center">
        <Icono nombre="corazon" className="mx-auto size-12 text-suave" />
        <p className="mt-4 font-display text-xl font-bold">Todavía no guardaste favoritos</p>
        <p className="mt-1 text-sm text-texto">Tocá el corazón de cualquier producto para guardarlo acá.</p>
        <Link href="/catalogo" className="btn-primario mt-6">Explorar productos</Link>
      </div>
    );
  }
  return (
    <div className="mt-8 grid grid-cols-2 gap-x-3 gap-y-7 sm:gap-x-5 md:grid-cols-3 lg:grid-cols-4">
      {visibles.map((p) => (
        <article key={p.id} className="relative">
          <Link href={`/producto/${p.slug}`} className="relative block aspect-[4/5] overflow-hidden rounded-tarjeta bg-fondo"><ImagenProducto src={p.imagen} alt={p.name} sizes="25vw" /></Link>
          <BotonFavorito id={p.id} nombre={p.name} className="absolute right-2.5 top-2.5" />
          <h3 className="mt-3 line-clamp-2 text-[15px] font-medium"><Link href={`/producto/${p.slug}`}>{p.name}</Link></h3>
          {precioVisible(mostrarPrecios, p.price) && <p className="mt-1 font-bold">{pesos(p.price)} {porcentajeOff(p.price, p.compareAtPrice) > 0 && <s className="ml-1 text-sm font-normal text-suave">{pesos(p.compareAtPrice)}</s>}</p>}
          {!p.disponible && <p className="text-xs font-semibold text-oferta">Sin stock</p>}
        </article>
      ))}
    </div>
  );
}
