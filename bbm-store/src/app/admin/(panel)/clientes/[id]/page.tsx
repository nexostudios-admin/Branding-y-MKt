import Link from 'next/link';
import { notFound } from 'next/navigation';
import { desc, eq } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Icono } from '@/components/ui/Icono';
import { Encabezado, EstadoPedido, Tarjeta, td, th } from '@/components/admin/ui';
import { linkWhatsApp } from '@/lib/ajustes';
import { fecha, pesos, telefonoWhatsApp } from '@/lib/formato';

export default async function Cliente({ params }: { params: Promise<{ id: string }> }) {
  const id = Number((await params).id);
  if (!Number.isInteger(id)) notFound();
  const c = await db.query.customers.findFirst({ where: eq(schema.customers.id, id) });
  if (!c) notFound();
  const pedidos = await db.select().from(schema.orders).where(eq(schema.orders.customerId, id)).orderBy(desc(schema.orders.createdAt));
  const confirmado = pedidos.filter((p) => ['confirmado', 'preparando', 'despachado', 'entregado'].includes(p.status)).reduce((s, p) => s + p.total, 0);
  return (
    <>
      <Link href="/admin/clientes" className="mb-3 inline-flex items-center gap-1 text-sm text-suave hover:text-tinta"><Icono nombre="izquierda" className="size-4" />Clientes</Link>
      <Encabezado titulo={c.name} bajada={`Cliente desde ${fecha(c.createdAt, false)}`}>
        <a href={linkWhatsApp(telefonoWhatsApp(c.phone), `¡Hola ${c.name.split(' ')[0]}! Te escribimos de BBM STORE.`)} target="_blank" rel="noopener noreferrer" className="btn-whatsapp h-10"><Icono nombre="whatsapp" className="size-[18px]" />Escribirle</a>
      </Encabezado>
      <div className="grid gap-6 lg:grid-cols-[320px_1fr]">
        <Tarjeta titulo="Datos">
          <dl className="space-y-3 px-5 py-4 text-sm">
            {[['Teléfono', c.phone], ['Provincia', c.province], ['Localidad', c.city], ['Dirección', c.address], ['Código postal', c.postalCode], ['Pedidos', String(c.ordersCount)], ['Compras confirmadas', pesos(confirmado)]]
              .map(([k, v]) => <div key={k}><dt className="text-xs font-semibold uppercase tracking-wider text-suave">{k}</dt><dd>{v || '—'}</dd></div>)}
          </dl>
        </Tarjeta>
        <Tarjeta titulo="Pedidos">
          <div className="overflow-x-auto"><table className="w-full text-sm">
            <thead className="border-b border-linea"><tr><th className={th}>Pedido</th><th className={th}>Estado</th><th className={`${th} text-right`}>Total</th></tr></thead>
            <tbody className="divide-y divide-linea">
              {pedidos.map((p) => (
                <tr key={p.id}><td className={td}><Link href={`/admin/pedidos/${p.id}`} className="font-semibold text-marca-700">{p.code}</Link><span className="block text-xs text-suave">{fecha(p.createdAt)}</span></td><td className={td}><EstadoPedido estado={p.status} /></td><td className={`${td} text-right tabular-nums`}>{pesos(p.total)}</td></tr>
              ))}
            </tbody>
          </table></div>
        </Tarjeta>
      </div>
    </>
  );
}
