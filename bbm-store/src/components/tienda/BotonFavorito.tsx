'use client';
import { clsx } from 'clsx';
import { Icono } from '@/components/ui/Icono';
import { useCliente } from '@/lib/carrito';
import { useMontado } from '@/lib/useMontado';
import { evento } from '@/lib/analitica';

export function BotonFavorito({ id, nombre, className, conTexto }: { id: number; nombre: string; className?: string; conTexto?: boolean }) {
  const montado = useMontado();
  const favs = useCliente((s) => s.favoritos);
  const alternar = useCliente((s) => s.alternarFavorito);
  const activo = montado && favs.includes(id);
  return (
    <button
      type="button"
      onClick={(e) => { e.preventDefault(); e.stopPropagation(); if (!activo) evento('add_to_wishlist', { item_id: id }); alternar(id); }}
      aria-pressed={activo}
      aria-label={activo ? `Quitar ${nombre} de favoritos` : `Guardar ${nombre} en favoritos`}
      className={clsx('grid place-items-center transition', conTexto ? 'btn-secundario w-full' : 'size-9 rounded-full bg-white/95 shadow-sm ring-1 ring-black/5 backdrop-blur hover:scale-105', activo ? 'text-oferta' : 'text-tinta', className)}
    >
      <span className="flex items-center gap-2">
        <Icono nombre="corazon" className={clsx(conTexto ? 'size-5' : 'size-[18px]', activo && 'fill-current')} />
        {conTexto && (activo ? 'Guardado en favoritos' : 'Guardar en favoritos')}
      </span>
    </button>
  );
}
