'use client';
import { useMostrarPrecios } from './ModoPrecios';

/** Etiqueta de descuento: sólo se muestra cuando la tienda publica precios. */
export function InsigniaOff({ off }: { off: number }) {
  const mostrar = useMostrarPrecios();
  if (!mostrar || off <= 0) return null;
  return <span className="rounded-md bg-oferta px-2 py-0.5 text-[11px] font-bold text-white">-{off}%</span>;
}
