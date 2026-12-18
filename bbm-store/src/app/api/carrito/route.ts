import { NextResponse } from 'next/server';
import { z } from 'zod';
import { cotizar, evaluarCupon, lineaSchema } from '@/lib/servidor/pedidos';

const entrada = z.object({ items: z.array(lineaSchema).max(50), cupon: z.string().max(40).nullable().optional() });

/** Recalcula el carrito con precios, stock y variantes actuales de la base. */
export async function POST(req: Request) {
  const r = entrada.safeParse(await req.json().catch(() => null));
  if (!r.success) return NextResponse.json({ error: 'Datos inválidos' }, { status: 400 });
  const { lineas, subtotal, ahorro, variantes, sinControl } = await cotizar(r.data.items);
  const cup = await evaluarCupon(r.data.cupon, subtotal);
  const porProducto: Record<number, { id: number; titulo: string; precio: number | null; precioAnterior: number | null; stock: number }[]> = {};
  for (const v of variantes.filter((x) => x.active)) {
    (porProducto[v.productId] ??= []).push({ id: v.id, titulo: v.title, precio: v.price, precioAnterior: v.compareAtPrice, stock: sinControl.has(v.productId) ? 99 : v.stock });
  }
  return NextResponse.json({
    lineas, subtotal, ahorro, variantes: porProducto,
    cupon: r.data.cupon ? { codigo: cup.cupon?.code ?? r.data.cupon.toUpperCase(), descuento: cup.descuento, error: cup.error ?? null, descripcion: cup.cupon?.description ?? null } : null,
  });
}
