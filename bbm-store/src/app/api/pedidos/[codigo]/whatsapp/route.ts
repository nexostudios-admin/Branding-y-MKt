import { NextResponse } from 'next/server';
import { and, eq, sql } from 'drizzle-orm';
import { db, schema } from '@/db';

/** El cliente tocó "abrir WhatsApp": el pedido pasa a "pendiente de confirmación" (si seguía como nuevo).
    Abrir WhatsApp no garantiza que el mensaje se haya enviado: la venta la confirma el comercio. */
export async function POST(req: Request, { params }: { params: Promise<{ codigo: string }> }) {
  const { codigo } = await params;
  const { token } = (await req.json().catch(() => ({}))) as { token?: string };
  if (!token) return NextResponse.json({ ok: false }, { status: 400 });
  const pedido = await db.query.orders.findFirst({ where: and(eq(schema.orders.code, codigo), eq(schema.orders.accessToken, token)) });
  if (!pedido) return NextResponse.json({ ok: false }, { status: 404 });
  if (!pedido.whatsappOpenedAt) {
    await db.transaction(async (tx) => {
      await tx.update(schema.orders).set({ whatsappOpenedAt: sql`now()`, status: pedido.status === 'nuevo' ? 'pendiente' : pedido.status, updatedAt: new Date() }).where(eq(schema.orders.id, pedido.id));
      if (pedido.status === 'nuevo') await tx.insert(schema.orderStatusHistory).values({ orderId: pedido.id, status: 'pendiente', note: 'El cliente abrió WhatsApp con el pedido' });
    });
  }
  return NextResponse.json({ ok: true });
}
