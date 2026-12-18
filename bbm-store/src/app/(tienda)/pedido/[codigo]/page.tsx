import type { Metadata } from 'next';
import Link from 'next/link';
import { notFound } from 'next/navigation';
import { and, asc, eq } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Icono } from '@/components/ui/Icono';
import { AccionesPedido } from '@/components/tienda/AccionesPedido';
import { ESTADOS } from '@/lib/servidor/pedidos';
import { leerAjustes } from '@/lib/servidor/ajustes';
import { linkWhatsApp } from '@/lib/ajustes';
import { fecha, pesos } from '@/lib/formato';

export const metadata: Metadata = { title: 'Tu pedido', robots: { index: false, follow: false } };

type P = { params: Promise<{ codigo: string }>; searchParams: Promise<{ t?: string; nuevo?: string; abierto?: string }> };

export default async function Pedido({ params, searchParams }: P) {
  const [{ codigo }, sp] = await Promise.all([params, searchParams]);
  if (!sp.t) notFound();
  const pedido = await db.query.orders.findFirst({ where: and(eq(schema.orders.code, codigo), eq(schema.orders.accessToken, sp.t)) });
  if (!pedido) notFound();
  const cotizado = pedido.total > 0;
  const [items, historial, ajustes] = await Promise.all([
    db.select().from(schema.orderItems).where(eq(schema.orderItems.orderId, pedido.id)).orderBy(asc(schema.orderItems.id)),
    db.select().from(schema.orderStatusHistory).where(eq(schema.orderStatusHistory.orderId, pedido.id)).orderBy(asc(schema.orderStatusHistory.createdAt)),
    leerAjustes(),
  ]);
  const estado = ESTADOS.find((e) => e.id === pedido.status)!;
  const numero = ajustes.whatsapp;
  const url = linkWhatsApp(numero, pedido.whatsappMessage);
  const recien = sp.nuevo === '1';

  return (
    <div className="contenedor max-w-4xl pt-8 sm:pt-12">
      <div className="text-center">
        <span className="mx-auto grid size-16 place-items-center rounded-full bg-emerald-100 text-emerald-700"><Icono nombre="check" className="size-8" grosor={2.4} /></span>
        <h1 className="mt-5 font-display text-[26px] font-extrabold tracking-tight sm:text-4xl">{recien ? '¡Tu pedido está preparado!' : 'Detalle de tu pedido'}</h1>
        <p className="mt-2 text-texto">Pedido <b className="font-semibold text-tinta">{pedido.code}</b> · {fecha(pedido.createdAt)}</p>
        <span className={`mt-3 inline-block rounded-full px-3 py-1 text-xs font-semibold ring-1 ${estado.color}`}>{estado.nombre}</span>
      </div>

      {recien && pedido.status !== 'cancelado' && (
        <div className="mx-auto mt-8 max-w-xl">
          {sp.abierto === '1'
            ? <p className="mb-4 text-center text-sm text-texto">Abrimos WhatsApp en otra pestaña con tu pedido. <b className="text-tinta">Tocá “Enviar” en WhatsApp</b> para que lo recibamos.</p>
            : <p className="mb-4 text-center text-sm text-texto">Guardamos tu pedido. Ahora abrí WhatsApp y <b className="text-tinta">tocá “Enviar”</b> para que lo recibamos.</p>}
          <AccionesPedido codigo={pedido.code} token={pedido.accessToken} url={url} mensaje={pedido.whatsappMessage} numero={numero} abierto={sp.abierto === '1'} />
          <p className="mt-4 text-center text-xs text-suave">Abrir WhatsApp no confirma la compra: el pedido queda confirmado cuando BBM STORE te responde.</p>
        </div>
      )}

      <div className="mt-10 grid gap-6 md:grid-cols-[1fr_300px]">
        <section className="rounded-3xl ring-1 ring-linea">
          <h2 className="border-b border-linea px-5 py-4 font-semibold">Productos</h2>
          <ul className="divide-y divide-linea px-5">
            {items.map((i) => (
              <li key={i.id} className="flex justify-between gap-4 py-3.5 text-sm">
                <span><b className="block font-medium">{i.productName}</b><span className="text-suave">{i.variantTitle ? `${i.variantTitle} · ` : ''}{i.quantity} {cotizado ? `× ${pesos(i.unitPrice)}` : i.quantity === 1 ? 'unidad' : 'unidades'}</span></span>
                {cotizado && <span className="font-semibold tabular-nums">{pesos(i.subtotal)}</span>}
              </li>
            ))}
          </ul>
          {cotizado ? <dl className="space-y-1.5 border-t border-linea px-5 py-4 text-sm">
            <div className="flex justify-between text-texto"><dt>Subtotal</dt><dd>{pesos(pedido.subtotal)}</dd></div>
            <div className="flex justify-between text-texto"><dt>Descuentos{pedido.couponCode ? ` (${pedido.couponCode})` : ''}</dt><dd>{pedido.couponDiscount ? `-${pesos(pedido.couponDiscount)}` : '$0'}</dd></div>
            <div className="flex justify-between text-texto"><dt>Envío</dt><dd>{pedido.shippingCost == null ? 'A confirmar' : pedido.shippingCost === 0 ? 'Sin costo' : pesos(pedido.shippingCost)}</dd></div>
            <div className="flex justify-between pt-2 text-base font-bold"><dt>Total estimado</dt><dd>{pesos(pedido.total)}{pedido.shippingCost == null ? ' + envío' : ''}</dd></div>
          </dl> : <p className="border-t border-linea px-5 py-4 text-sm text-texto">Precios, envío y total: <b>a confirmar por WhatsApp</b>.</p>}
        </section>
        <aside className="space-y-6">
          <section className="rounded-3xl bg-fondo p-5 text-sm">
            <h2 className="font-semibold">Entrega</h2>
            <p className="mt-2 text-texto">{pedido.deliveryMethodName}</p>
            <p className="text-texto">{[pedido.address, pedido.city, pedido.province].filter(Boolean).join(', ')}</p>
            {pedido.trackingCode && <p className="mt-2">Seguimiento: {pedido.trackingUrl ? <a href={pedido.trackingUrl} target="_blank" rel="noopener noreferrer" className="font-semibold text-marca-700 underline">{pedido.trackingCode}</a> : <b>{pedido.trackingCode}</b>}</p>}
          </section>
          <section className="rounded-3xl bg-fondo p-5 text-sm">
            <h2 className="font-semibold">Seguimiento</h2>
            <ol className="mt-3 space-y-3 border-l-2 border-marca-200 pl-4">
              {historial.map((h) => (
                <li key={h.id} className="relative">
                  <span className="absolute -left-[23px] top-1 size-3 rounded-full bg-marca-600 ring-4 ring-fondo" />
                  <b className="block font-medium">{ESTADOS.find((e) => e.id === h.status)?.nombre}</b>
                  <span className="text-xs text-suave">{fecha(h.createdAt)}</span>
                </li>
              ))}
            </ol>
          </section>
        </aside>
      </div>
      <div className="mt-8 text-center"><Link href="/catalogo" className="text-sm font-semibold text-marca-700">Seguir comprando</Link></div>
    </div>
  );
}
