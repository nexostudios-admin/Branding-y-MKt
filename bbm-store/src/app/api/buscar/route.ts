import { NextResponse } from 'next/server';
import { sugerencias } from '@/lib/servidor/catalogo';

export async function GET(req: Request) {
  const q = new URL(req.url).searchParams.get('q')?.slice(0, 80) ?? '';
  const items = await sugerencias(q);
  return NextResponse.json({ items: items.map((i) => ({ slug: i.slug, nombre: i.name, precio: i.price, imagen: i.imagen, categoria: i.categoria })) },
    { headers: { 'Cache-Control': 'public, s-maxage=60, stale-while-revalidate=300' } });
}
