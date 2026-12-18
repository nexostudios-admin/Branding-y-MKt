import Link from 'next/link';
import { notFound } from 'next/navigation';
import { asc, eq } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Icono } from '@/components/ui/Icono';
import { Encabezado, EstadoPedido, Tarjeta } from '@/components/admin/ui';
import { FormDatos, FormEstado } from '@/components/admin/FormulariosPedido';
import { ESTADOS } from '@/lib/servidor/pedidos';
import { linkWhatsApp } from '@/lib/ajustes';
import { fecha, pesos, pesosOCotizar, telefonoWhatsApp } from '@/lib/formato';

export default async function DetallePedido({ params }: { params: Promise<{ id: string }> }) {
  const id = Number((await params).id);
  if (!Number.isInteger(id)) notFound();
  const p = await db.query.orders.findFirst({ where: eq(schema.orders.id, id) });
  if (!p) notFound();
  const [items, historial] = await Promise.all([
    db.select().from(schema.orderItems).where(eq(schema.orderItems.orderId, id)).orderBy(asc(schema.orderItems.id)),
    db.select({ h: schema.orderStatusHistory, quien: schema.adminUsers.name }).from(schema.orderStatusHistory)
      .leftJoin(schema.adminUsers, eq(schema.adminUsers.id, schema.orderStatusHistory.adminUserId))
      .where(eq(schema.orderStatusHistory.orderId, id)).orderBy(asc(schema.orderStatusHistory.createdAt)),
  ]);
  const tel = telefonoWhatsApp(p.customerPhone);
  const saludo = `¡Hola ${p.customerName.split(' ')[0]}! Te escribimos de BBM STORE por tu pedido ${p.code}.`;
  return (
    <>
      <Link href="/admin/pedidos" className="mb-3 inline-flex items-center gap-1 text-sm text-suave hover:text-tinta"><Icono nombre="izquierda" className="size-4" />Pedidos</Link>
      <Encabezado titulo={`Pedido ${p.code}`} bajada={`Creado el ${fecha(p.createdAt)}${p.whatsappOpenedAt ? ` · el cliente abrió WhatsApp el ${fecha(p.whatsappOpenedAt)}` : ' · el cliente todavía no abrió WhatsApp'}`}>
        <EstadoPedido estado={p.status} />
      </Encabezado>
      <div className="grid gap-6 xl:grid-cols-[1fr_360px]">
        <div className="space-y-6">
          <Tarjeta titulo="Productos">
            <div className="overflow-x-auto"><table className="w-full min-w-[520px] text-sm">
              <tbody className="divide-y divide-linea">
                {items.map((i) => (
                  <tr key={i.id}>
                    <td className="px-5 py-3">{i.productId ? <Link href={`/admin/productos/${i.productId}`} className="font-medium hover:text-marca-700">{i.productName}</Link> : <span className="font-medium">{i.productName}</span>}
                      <span className="block text-xs text-suave">{i.variantTitle ?? 'Única'}{i.sku ? ` · SKU ${i.sku}` : ''}</span></td>
                    <td className="px-5 py-3 text-right text-suave">{i.quantity} × {pesosOCotizar(i.unitPrice)}</td>
                    <td className="px-5 py-3 text-right font-semibold tabular-nums">{pesosOCotizar(i.subtotal, '—')}</td>
                  </tr>
                ))}
              </tbody>
            </table></div>
            <dl className="space-y-1.5 border-t border-linea px-5 py-4 text-sm">
              <div className="flex justify-between"><dt className="text-suave">Subtotal</dt><dd>{pesosOCotizar(p.subtotal)}</dd></div>
              {p.productSavings > 0 && <div className="flex justify-between"><dt className="text-suave">Ahorro por ofertas (incluido)</dt><dd>{pesos(p.productSavings)}</dd></div>}
              <div className="flex justify-between"><dt className="text-suave">Descuento{p.couponCode ? ` · cupón ${p.couponCode}` : ''}</dt><dd>{p.couponDiscount ? `-${pesos(p.couponDiscount)}` : '$0'}</dd></div>
              <div className="flex justify-between"><dt className="text-suave">Envío</dt><dd>{p.shippingCost == null ? 'A confirmar' : pesos(p.shippingCost)}</dd></div>
              <div className="flex justify-between pt-1 text-base font-bold"><dt>Total</dt><dd>{pesosOCotizar(p.total)}</dd></div>
            </dl>
          </Tarjeta>
          <Tarjeta titulo="Pago, envío y notas"><FormDatos p={p} /></Tarjeta>
          <Tarjeta titulo="Mensaje enviado por WhatsApp">
            <pre className="max-h-80 overflow-auto whitespace-pre-wrap px-5 py-4 font-sans text-[13px] text-texto">{p.whatsappMessage}</pre>
          </Tarjeta>
        </div>
        <div className="space-y-6">
          <Tarjeta titulo="Cliente">
            <div className="space-y-1 px-5 py-4 text-sm">
              <p className="font-semibold">{p.customerName}</p>
              <p>{p.customerPhone}</p>
              <p className="text-texto">{p.deliveryMethodName}</p>
              <p className="text-texto">{[p.address, p.postalCode && `CP ${p.postalCode}`, p.city, p.province].filter(Boolean).join(', ')}</p>
              {p.notes && <p className="mt-2 rounded-lg bg-fondo p-2.5 text-texto"><b>Observaciones:</b> {p.notes}</p>}
              <div className="flex flex-wrap gap-2 pt-3">
                <a href={linkWhatsApp(tel, saludo)} target="_blank" rel="noopener noreferrer" className="btn-whatsapp h-10 px-4 text-[13px]"><Icono nombre="whatsapp" className="size-[18px]" />Escribirle</a>
                {p.customerId && <Link href={`/admin/clientes/${p.customerId}`} className="btn-secundario h-10 px-4 text-[13px]">Ver cliente</Link>}
              </div>
            </div>
          </Tarjeta>
          <Tarjeta titulo="Estado"><FormEstado id={p.id} estado={p.status} /></Tarjeta>
          <Tarjeta titulo="Historial">
            <ol className="space-y-3 px-5 py-4 text-sm">
              {historial.map(({ h, quien }) => (
                <li key={h.id}><b className="font-medium">{ESTADOS.find((e) => e.id === h.status)?.nombre}</b><span className="block text-xs text-suave">{fecha(h.createdAt)}{quien ? ` · ${quien}` : ''}</span>{h.note && <span className="block text-[13px] text-texto">{h.note}</span>}</li>
              ))}
            </ol>
          </Tarjeta>
        </div>
      </div>
    </>
  );
}
