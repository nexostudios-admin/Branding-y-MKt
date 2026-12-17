import { NextResponse } from 'next/server';
import { listarProductos } from '@/lib/servidor/catalogo';

/** Tarjetas de productos por id (favoritos guardados en el dispositivo). */
export async function GET(req: Request) {
  const ids = (new URL(req.url).searchParams.get('ids') ?? '').split(',').map(Number).filter((n) => Number.isInteger(n) && n > 0).slice(0, 60);
  const { items } = await listarProductos({ ids, porPagina: 60 });
  return NextResponse.json({ items });
}
