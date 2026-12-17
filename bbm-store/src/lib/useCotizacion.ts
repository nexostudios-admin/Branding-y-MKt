'use client';
import { useEffect, useRef, useState } from 'react';
import { useCarrito } from './carrito';

export type Cotizacion = {
  lineas: { productId: number; variantId: number | null; precio: number; precioAnterior: number | null; subtotal: number; disponible: boolean; stock: number | null; mensaje?: string; nombre: string; variante: string | null }[];
  subtotal: number; ahorro: number;
  variantes: Record<number, { id: number; titulo: string; precio: number | null; precioAnterior: number | null; stock: number }[]>;
  cupon: { codigo: string; descuento: number; error: string | null; descripcion: string | null } | null;
};

/** Consulta al servidor precios, stock y variantes vigentes del carrito y actualiza las líneas guardadas. */
export function useCotizacion(activo = true) {
  const items = useCarrito((s) => s.items);
  const cupon = useCarrito((s) => s.cupon);
  const actualizar = useCarrito((s) => s.actualizar);
  const [datos, setDatos] = useState<Cotizacion | null>(null);
  const [cargando, setCargando] = useState(false);
  const firma = JSON.stringify([items.map((i) => [i.productId, i.variantId, i.cantidad]), cupon]);
  const ultima = useRef('');

  useEffect(() => {
    if (!activo || !items.length) { setDatos(null); return; }
    if (ultima.current === firma) return;
    ultima.current = firma;
    const ctrl = new AbortController();
    setCargando(true);
    fetch('/api/carrito', {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, signal: ctrl.signal,
      body: JSON.stringify({ items: items.map((i) => ({ productId: i.productId, variantId: i.variantId, cantidad: i.cantidad })), cupon }),
    }).then((r) => r.json()).then((d: Cotizacion) => {
      setDatos(d);
      d.lineas.forEach((l) => {
        const it = items.find((i) => i.productId === l.productId && i.variantId === l.variantId);
        if (it && (it.precio !== l.precio || it.precioAnterior !== l.precioAnterior || it.stock !== l.stock)) {
          actualizar(it.clave, { precio: l.precio, precioAnterior: l.precioAnterior, stock: l.stock });
        }
      });
    }).catch(() => { ultima.current = ''; }).finally(() => setCargando(false));
    return () => ctrl.abort();
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [firma, activo]);

  return { datos, cargando };
}
