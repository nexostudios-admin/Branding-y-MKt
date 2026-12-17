import { NextResponse } from 'next/server';
import { headers } from 'next/headers';
import { revalidateTag } from 'next/cache';
import { pedidoSchema, crearPedido, ErrorPedido } from '@/lib/servidor/pedidos';
import { leerAjustes } from '@/lib/servidor/ajustes';
import { ipDe, permitir } from '@/lib/servidor/limite';

/** Guarda el pedido y devuelve el enlace de WhatsApp. El pedido existe en el sistema antes de abrir WhatsApp. */
export async function POST(req: Request) {
  const ip = ipDe(await headers());
  if (!permitir(`pedido:${ip}`, 8, 10 * 60_000)) {
    return NextResponse.json({ error: 'Hiciste muchos pedidos seguidos. Esperá unos minutos o escribinos por WhatsApp.' }, { status: 429 });
  }
  const r = pedidoSchema.safeParse(await req.json().catch(() => null));
  if (!r.success) {
    const campos: Record<string, string> = {};
    for (const i of r.error.issues) campos[i.path.join('.')] ??= i.message;
    return NextResponse.json({ error: 'Revisá los datos marcados.', campos }, { status: 400 });
  }
  try {
    const pedido = await crearPedido(r.data, await leerAjustes());
    revalidateTag('panel');
    return NextResponse.json(pedido, { status: 201 });
  } catch (e) {
    if (e instanceof ErrorPedido) return NextResponse.json({ error: e.message, detalle: e.detalle ?? null }, { status: 409 });
    console.error('Error al crear pedido', e);
    return NextResponse.json({ error: 'No pudimos guardar tu pedido. Intentá de nuevo en unos segundos.' }, { status: 500 });
  }
}
