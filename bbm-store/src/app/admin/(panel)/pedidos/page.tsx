import Link from 'next/link';
import { and, desc, eq, ilike, or, sql, type SQL } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Encabezado, EstadoPedido, Paginacion, Tarjeta, Vacio, td, th } from '@/components/admin/ui';
import { ESTADOS } from '@/lib/servidor/pedidos';
import { fecha, pesos, pesosOCotizar } from '@/lib/formato';
import type { OrderStatus } from '@/db/schema';

export const metadata = { title: 'Pedidos' };
const POR_PAGINA = 25;

export default async function Pedidos({ searchParams }: { searchParams: Promise<{ estado?: string; q?: string; pagina?: string }> }) {
  const sp = await searchParams;
  const o = schema.orders;
  const estado = ESTADOS.some((e) => e.id === sp.estado) ? (sp.estado as OrderStatus) : undefined;
  const pagina = Math.max(1, Number(sp.pagina) || 1);
  const q = sp.q?.trim().slice(0, 60);
  const w: (SQL | undefined)[] = [];
  if (estado) w.push(eq(o.status, estado));
  if (q) w.push(or(ilike(o.code, `%${q}%`), ilike(o.customerName, `%${q}%`), ilike(o.customerPhone, `%${q.replace(/\D/g, '') || q}%`), ilike(o.city, `%${q}%`)));
  const where = and(...w);
  const [filas, [{ total }], conteos] = await Promise.all([
    db.select().from(o).where(where).orderBy(desc(o.createdAt)).limit(POR_PAGINA).offset((pagina - 1) * POR_PAGINA),
    db.select({ total: sql<number>`count(*)::int` }).from(o).where(where),
    db.select({ status: o.status, n: sql<number>`count(*)::int` }).from(o).groupBy(o.status),
  ]);
  const cuenta = (id?: string) => (id ? conteos.find((c) => c.status === id)?.n ?? 0 : conteos.reduce((s, c) => s + c.n, 0));
  const href = (cambios: Record<string, string | undefined>) => {
    const u = new URLSearchParams(Object.entries({ estado, q, ...cambios }).filter(([, v]) => v) as [string, string][]);
    return `/admin/pedidos${u.size ? `?${u}` : ''}`;
  };
  return (
    <>
      <Encabezado titulo="Pedidos" bajada="Todos los pedidos generados desde la tienda. Confirmá cada venta después de hablar con el cliente." />
      <div className="sin-barra mb-4 flex gap-2 overflow-x-auto">
        <Link href={href({ estado: undefined, pagina: undefined })} className={!estado ? 'chip chip-activo shrink-0' : 'chip shrink-0'}>Todos ({cuenta()})</Link>
        {ESTADOS.map((e) => <Link key={e.id} href={href({ estado: e.id, pagina: undefined })} className={estado === e.id ? 'chip chip-activo shrink-0' : 'chip shrink-0'}>{e.nombre} ({cuenta(e.id)})</Link>)}
      </div>
      <form className="mb-4 flex gap-2">
        {estado && <input type="hidden" name="estado" value={estado} />}
        <input name="q" defaultValue={q} placeholder="Buscar por número, nombre, teléfono o localidad" className="campo h-10 max-w-md bg-white" />
        <button className="btn-oscuro h-10">Buscar</button>
      </form>
      <Tarjeta>
        {filas.length === 0 ? <Vacio texto="No hay pedidos con estos filtros." /> : (
          <div className="overflow-x-auto"><table className="w-full min-w-[760px] text-sm">
            <thead className="border-b border-linea"><tr><th className={th}>Pedido</th><th className={th}>Cliente</th><th className={th}>Entrega</th><th className={th}>Estado</th><th className={`${th} text-right`}>Total</th></tr></thead>
            <tbody className="divide-y divide-linea">
              {filas.map((p) => (
                <tr key={p.id} className="hover:bg-fondo">
                  <td className={td}><Link href={`/admin/pedidos/${p.id}`} className="font-semibold text-marca-700">{p.code}</Link><span className="block text-xs text-suave">{fecha(p.createdAt)}</span></td>
                  <td className={td}>{p.customerName}<span className="block text-xs text-suave">{p.customerPhone} · {p.city}, {p.province}</span></td>
                  <td className={td}>{p.deliveryMethodName}</td>
                  <td className={td}><EstadoPedido estado={p.status} />{p.status === 'nuevo' && !p.whatsappOpenedAt && <span className="mt-1 block text-[11px] text-suave">WhatsApp sin abrir</span>}</td>
                  <td className={`${td} text-right font-semibold tabular-nums`}>{pesosOCotizar(p.total)}</td>
                </tr>
              ))}
            </tbody>
          </table></div>
        )}
        <Paginacion pagina={pagina} paginas={Math.ceil(total / POR_PAGINA)} href={(n) => href({ pagina: String(n) })} />
      </Tarjeta>
    </>
  );
}
