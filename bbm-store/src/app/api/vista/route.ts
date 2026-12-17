import { NextResponse } from 'next/server';
import { headers } from 'next/headers';
import { eq, sql } from 'drizzle-orm';
import { db, schema } from '@/db';
import { ipDe, permitir } from '@/lib/servidor/limite';

/** Cuenta visitas a la ficha de producto (estadística "más consultados"). Una por IP y producto cada 30 min. */
export async function POST(req: Request) {
  const { id } = (await req.json().catch(() => ({}))) as { id?: number };
  if (!Number.isInteger(id)) return NextResponse.json({ ok: false }, { status: 400 });
  const ip = ipDe(await headers());
  if (permitir(`vista:${ip}:${id}`, 1, 30 * 60_000)) {
    await db.update(schema.products).set({ views: sql`${schema.products.views} + 1` }).where(eq(schema.products.id, id!));
  }
  return NextResponse.json({ ok: true });
}
