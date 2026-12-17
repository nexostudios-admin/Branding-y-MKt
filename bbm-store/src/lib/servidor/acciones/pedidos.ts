'use server';
import { revalidatePath, revalidateTag } from 'next/cache';
import { eq } from 'drizzle-orm';
import { z } from 'zod';
import { db, schema } from '@/db';
import { autorizar, ErrorPermisos } from '@/lib/servidor/auth';
import { cambiarEstado, ErrorPedido } from '@/lib/servidor/pedidos';

type Res = { ok?: boolean; error?: string };
const ESTADOS = ['nuevo', 'pendiente', 'confirmado', 'preparando', 'despachado', 'entregado', 'cancelado'] as const;

export async function actualizarEstado(_: Res, form: FormData): Promise<Res> {
  try {
    const s = await autorizar();
    const id = Number(form.get('id'));
    const estado = z.enum(ESTADOS).parse(form.get('estado'));
    const nota = String(form.get('nota') ?? '').trim().slice(0, 500) || null;
    await cambiarEstado(id, estado, nota, s.uid);
    revalidatePath(`/admin/pedidos/${id}`); revalidatePath('/admin/pedidos'); revalidateTag('catalogo');
    return { ok: true };
  } catch (e) {
    if (e instanceof ErrorPermisos || e instanceof ErrorPedido) return { error: e.message };
    console.error(e);
    return { error: 'No se pudo cambiar el estado.' };
  }
}

const datosSchema = z.object({
  id: z.coerce.number().int(),
  paymentMethod: z.string().max(60),
  paymentStatus: z.enum(['pendiente', 'pagado', 'reembolsado']),
  shippingProvider: z.string().max(80),
  trackingCode: z.string().max(120),
  trackingUrl: z.string().url().or(z.literal('')),
  shippingCost: z.string().regex(/^\d*$/),
  internalNotes: z.string().max(4000),
});

export async function actualizarDatosPedido(_: Res, form: FormData): Promise<Res> {
  try {
    await autorizar();
    const r = datosSchema.safeParse(Object.fromEntries(form));
    if (!r.success) return { error: 'Revisá los datos: ' + r.error.issues.map((i) => i.path.join('.')).join(', ') };
    const d = r.data;
    const pedido = await db.query.orders.findFirst({ where: eq(schema.orders.id, d.id) });
    if (!pedido) return { error: 'Pedido inexistente' };
    const envio = d.shippingCost === '' ? null : Number(d.shippingCost);
    const total = pedido.subtotal - pedido.couponDiscount + (envio ?? 0);
    await db.update(schema.orders).set({
      paymentMethod: d.paymentMethod || null, paymentStatus: d.paymentStatus, shippingProvider: d.shippingProvider || null,
      trackingCode: d.trackingCode || null, trackingUrl: d.trackingUrl || null, internalNotes: d.internalNotes || null,
      shippingCost: envio, total, updatedAt: new Date(),
    }).where(eq(schema.orders.id, d.id));
    revalidatePath(`/admin/pedidos/${d.id}`);
    return { ok: true };
  } catch (e) {
    if (e instanceof ErrorPermisos) return { error: e.message };
    console.error(e);
    return { error: 'No se pudieron guardar los datos.' };
  }
}
