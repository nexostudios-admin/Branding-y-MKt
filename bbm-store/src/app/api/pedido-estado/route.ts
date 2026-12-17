import { NextResponse } from 'next/server';
import { z } from 'zod';
import { and, eq, or } from 'drizzle-orm';
import { db, schema } from '@/db';

const entrada = z.object({ pedidos: z.array(z.object({ codigo: z.string().max(24), token: z.string().max(64) })).max(30) });

/** Estado de los pedidos hechos desde este dispositivo (requiere el token de cada pedido). */
export async function POST(req: Request) {
  const r = entrada.safeParse(await req.json().catch(() => null));
  if (!r.success || !r.data.pedidos.length) return NextResponse.json({ pedidos: [] });
  const filas = await db.select({ codigo: schema.orders.code, estado: schema.orders.status, total: schema.orders.total, fecha: schema.orders.createdAt, token: schema.orders.accessToken })
    .from(schema.orders)
    .where(or(...r.data.pedidos.map((p) => and(eq(schema.orders.code, p.codigo), eq(schema.orders.accessToken, p.token)))));
  return NextResponse.json({ pedidos: filas.map(({ token: _t, ...f }) => f) });
}
