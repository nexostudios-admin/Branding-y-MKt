import Link from 'next/link';
import { desc, ilike, or, sql } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Encabezado, Paginacion, Tarjeta, Vacio, td, th } from '@/components/admin/ui';
import { fecha, pesos } from '@/lib/formato';

export const metadata = { title: 'Clientes' };
const POR_PAGINA = 30;

export default async function Clientes({ searchParams }: { searchParams: Promise<{ q?: string; pagina?: string }> }) {
  const sp = await searchParams;
  const c = schema.customers;
  const pagina = Math.max(1, Number(sp.pagina) || 1);
  const where = sp.q ? or(ilike(c.name, `%${sp.q}%`), ilike(c.phone, `%${sp.q.replace(/\D/g, '') || sp.q}%`), ilike(c.city, `%${sp.q}%`)) : undefined;
  const comprado = sql<number>`(select coalesce(sum(o.total),0)::int from orders o where o.customer_id = ${c.id} and o.status in ('confirmado','preparando','despachado','entregado'))`;
  const [filas, [{ total }]] = await Promise.all([
    db.select({ id: c.id, name: c.name, phone: c.phone, city: c.city, province: c.province, ordersCount: c.ordersCount, lastOrderAt: c.lastOrderAt, comprado })
      .from(c).where(where).orderBy(desc(c.lastOrderAt)).limit(POR_PAGINA).offset((pagina - 1) * POR_PAGINA),
    db.select({ total: sql<number>`count(*)::int` }).from(c).where(where),
  ]);
  return (
    <>
      <Encabezado titulo="Clientes" bajada="Se crean automáticamente con cada pedido (se identifican por teléfono). Usá estos datos solo para gestionar sus compras." />
      <form className="mb-4 flex gap-2"><input name="q" defaultValue={sp.q} placeholder="Buscar por nombre, teléfono o localidad" className="campo h-10 max-w-md bg-white" /><button className="btn-oscuro h-10">Buscar</button></form>
      <Tarjeta>
        {filas.length === 0 ? <Vacio texto="Todavía no hay clientes." /> : (
          <div className="overflow-x-auto"><table className="w-full min-w-[680px] text-sm">
            <thead className="border-b border-linea"><tr><th className={th}>Cliente</th><th className={th}>Localidad</th><th className={th}>Pedidos</th><th className={`${th} text-right`}>Compras confirmadas</th><th className={th}>Último pedido</th></tr></thead>
            <tbody className="divide-y divide-linea">
              {filas.map((f) => (
                <tr key={f.id} className="hover:bg-fondo">
                  <td className={td}><Link href={`/admin/clientes/${f.id}`} className="font-semibold text-marca-700">{f.name}</Link><span className="block text-xs text-suave">{f.phone}</span></td>
                  <td className={td}>{[f.city, f.province].filter(Boolean).join(', ')}</td>
                  <td className={td}>{f.ordersCount}</td>
                  <td className={`${td} text-right tabular-nums`}>{pesos(f.comprado)}</td>
                  <td className={td}>{fecha(f.lastOrderAt, false)}</td>
                </tr>
              ))}
            </tbody>
          </table></div>
        )}
        <Paginacion pagina={pagina} paginas={Math.ceil(total / POR_PAGINA)} href={(n) => `/admin/clientes?${new URLSearchParams({ ...(sp.q ? { q: sp.q } : {}), pagina: String(n) })}`} />
      </Tarjeta>
    </>
  );
}
