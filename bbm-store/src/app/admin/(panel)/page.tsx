import Link from 'next/link';
import { and, desc, eq, gte, inArray, sql } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Icono } from '@/components/ui/Icono';
import { Encabezado, EstadoPedido, Tarjeta, Vacio, td, th } from '@/components/admin/ui';
import { exigirSesion } from '@/lib/servidor/auth';
import { leerAjustes } from '@/lib/servidor/ajustes';
import { borrarDemo } from '@/lib/servidor/acciones/general';
import { fecha, pesos, pesosOCotizar } from '@/lib/formato';

const VENTA = ['confirmado', 'preparando', 'despachado', 'entregado'] as const;

export default async function Panel({ searchParams }: { searchParams: Promise<{ error?: string; dias?: string }> }) {
  const s = await exigirSesion();
  const sp = await searchParams;
  const dias = [7, 30, 90].includes(Number(sp.dias)) ? Number(sp.dias) : 30;
  const desde = new Date(Date.now() - dias * 86400_000);
  const o = schema.orders;
  const umbral = (await leerAjustes()).umbralStockBajo;
  const [ajustes, [resumen], porDia, ultimos, topVendidos, topVistos, stockBajo, [{ demo }]] = await Promise.all([
    leerAjustes(),
    db.select({
      pedidos: sql<number>`count(*)::int`,
      porAtender: sql<number>`count(*) filter (where ${o.status} in ('nuevo','pendiente'))::int`,
      ventas: sql<number>`count(*) filter (where ${o.status} in ('confirmado','preparando','despachado','entregado'))::int`,
      facturado: sql<number>`coalesce(sum(${o.total}) filter (where ${o.status} in ('confirmado','preparando','despachado','entregado')),0)::int`,
      cancelados: sql<number>`count(*) filter (where ${o.status} = 'cancelado')::int`,
    }).from(o).where(gte(o.createdAt, desde)),
    db.select({ dia: sql<string>`to_char(date_trunc('day', ${o.createdAt} at time zone 'America/Argentina/Buenos_Aires'), 'YYYY-MM-DD')`, n: sql<number>`count(*)::int`,
      ventas: sql<number>`count(*) filter (where ${o.status} in ('confirmado','preparando','despachado','entregado'))::int` })
      .from(o).where(gte(o.createdAt, desde)).groupBy(sql`1`).orderBy(sql`1`),
    db.select().from(o).orderBy(desc(o.createdAt)).limit(8),
    db.select({ nombre: schema.orderItems.productName, productId: schema.orderItems.productId, unidades: sql<number>`sum(${schema.orderItems.quantity})::int`, monto: sql<number>`sum(${schema.orderItems.subtotal})::int` })
      .from(schema.orderItems).innerJoin(o, eq(o.id, schema.orderItems.orderId))
      .where(and(gte(o.createdAt, desde), inArray(o.status, [...VENTA]))).groupBy(schema.orderItems.productName, schema.orderItems.productId).orderBy(desc(sql`3`)).limit(6),
    db.select({ id: schema.products.id, nombre: schema.products.name, vistas: schema.products.views }).from(schema.products).where(sql`${schema.products.views} > 0`).orderBy(desc(schema.products.views)).limit(6),
    db.execute<{ id: number; nombre: string; variante: string | null; stock: number }>(sql`
      select p.id, p.name as nombre, v.title as variante, coalesce(v.stock, p.stock) as stock
      from products p left join product_variants v on v.product_id = p.id and v.active
      where p.active and p.track_stock and coalesce(v.stock, p.stock) <= ${umbral}
        and (v.id is not null or not exists(select 1 from product_variants x where x.product_id = p.id and x.active))
      order by coalesce(v.stock, p.stock), p.name limit 10`),
    db.select({ demo: sql<number>`count(*)::int` }).from(schema.products).where(eq(schema.products.isDemo, true)),
  ]);
  const max = Math.max(1, ...porDia.map((d) => d.n));
  const serie = Array.from({ length: dias }, (_, i) => {
    const d = new Date(Date.now() - (dias - 1 - i) * 86400_000).toLocaleDateString('en-CA', { timeZone: 'America/Argentina/Buenos_Aires' });
    const f = porDia.find((x) => x.dia === d);
    return { d, n: f?.n ?? 0, v: f?.ventas ?? 0 };
  });

  return (
    <>
      <Encabezado titulo={`Hola, ${s.nombre.split(' ')[0]}`} bajada={`Resumen de los últimos ${dias} días`}>
        {[7, 30, 90].map((d) => <Link key={d} href={`/admin?dias=${d}`} className={`rounded-lg px-3 py-1.5 text-sm font-medium ring-1 ${d === dias ? 'bg-marca-600 text-white ring-marca-600' : 'bg-white ring-linea'}`}>{d} días</Link>)}
      </Encabezado>
      {sp.error === 'permisos' && <p className="mb-4 rounded-xl bg-red-50 px-4 py-3 text-sm text-oferta">No tenés permisos para esa sección.</p>}
      {!ajustes.whatsapp && (
        <p className="mb-4 flex flex-wrap items-center gap-2 rounded-xl bg-amber-50 px-4 py-3 text-sm text-amber-900 ring-1 ring-amber-200">
          <Icono nombre="alerta" className="size-5" />Falta configurar el WhatsApp comercial: los clientes no pueden enviar pedidos.
          {s.rol === 'admin' && <Link href="/admin/configuracion" className="font-semibold underline">Configurarlo ahora</Link>}
        </p>
      )}
      {demo > 0 && (
        <div className="mb-4 flex flex-wrap items-center justify-between gap-3 rounded-xl bg-amber-50 px-4 py-3 text-sm text-amber-900 ring-1 ring-amber-200">
          <span className="flex items-center gap-2"><Icono nombre="info" className="size-5" />Hay {demo} productos de demostración visibles en la tienda (con la etiqueta DEMO). Eliminalos antes de publicar.</span>
          {s.rol === 'admin' && <form action={borrarDemo}><button className="rounded-lg bg-amber-900 px-3 py-1.5 font-semibold text-white">Eliminar productos de demostración</button></form>}
        </div>
      )}

      <div className="grid grid-cols-2 gap-3 lg:grid-cols-4">
        {[
          ['Pedidos recibidos', String(resumen.pedidos), 'pedidos'],
          ['Por atender', String(resumen.porAtender), 'whatsapp'],
          ['Ventas confirmadas', String(resumen.ventas), 'check'],
          ['Facturación confirmada', pesos(resumen.facturado), 'grafico'],
        ].map(([t, v, ic]) => (
          <div key={t} className="rounded-2xl bg-white p-5 ring-1 ring-linea">
            <div className="flex items-center justify-between text-suave"><span className="text-[13px] font-medium">{t}</span><Icono nombre={ic as 'grafico'} className="size-5" /></div>
            <p className="mt-2 text-2xl font-bold tracking-tight">{v}</p>
          </div>
        ))}
      </div>
      <p className="mt-2 text-xs text-suave">Ticket promedio de ventas confirmadas: {resumen.ventas ? pesos(resumen.facturado / resumen.ventas) : '—'} · Cancelados: {resumen.cancelados}. La facturación solo cuenta pedidos confirmados por el comercio.</p>

      <Tarjeta titulo="Pedidos por día" className="mt-6">
        <div className="flex h-44 items-end gap-[3px] px-5 pb-4 pt-6" role="img" aria-label="Gráfico de pedidos por día">
          {serie.map((x) => (
            <div key={x.d} className="group relative flex h-full flex-1 flex-col justify-end" title={`${x.d}: ${x.n} pedidos, ${x.v} confirmados`}>
              <div className="w-full rounded-t-[3px] bg-marca-200" style={{ height: `${(x.n / max) * 100}%`, minHeight: x.n ? 3 : 0 }}>
                <div className="w-full rounded-t-[3px] bg-marca-600" style={{ height: `${x.n ? (x.v / x.n) * 100 : 0}%` }} />
              </div>
            </div>
          ))}
        </div>
        <div className="flex gap-4 border-t border-linea px-5 py-2.5 text-xs text-suave"><span className="flex items-center gap-1.5"><span className="size-2.5 rounded-sm bg-marca-200" />Recibidos</span><span className="flex items-center gap-1.5"><span className="size-2.5 rounded-sm bg-marca-600" />Confirmados</span></div>
      </Tarjeta>

      <div className="mt-6 grid gap-6 xl:grid-cols-[1.5fr_1fr]">
        <Tarjeta titulo="Últimos pedidos" accion={<Link href="/admin/pedidos" className="text-[13px] font-semibold text-marca-700">Ver todos</Link>}>
          {ultimos.length === 0 ? <Vacio texto="Todavía no hay pedidos." /> : (
            <div className="overflow-x-auto"><table className="w-full text-sm">
              <thead className="border-b border-linea"><tr><th className={th}>Pedido</th><th className={th}>Cliente</th><th className={th}>Estado</th><th className={`${th} text-right`}>Total</th></tr></thead>
              <tbody className="divide-y divide-linea">
                {ultimos.map((p) => (
                  <tr key={p.id} className="hover:bg-fondo">
                    <td className={td}><Link href={`/admin/pedidos/${p.id}`} className="font-semibold text-marca-700">{p.code}</Link><span className="block text-xs text-suave">{fecha(p.createdAt)}</span></td>
                    <td className={td}>{p.customerName}</td>
                    <td className={td}><EstadoPedido estado={p.status} /></td>
                    <td className={`${td} text-right font-semibold tabular-nums`}>{pesosOCotizar(p.total)}</td>
                  </tr>
                ))}
              </tbody>
            </table></div>
          )}
        </Tarjeta>
        <div className="space-y-6">
          <Tarjeta titulo="Más vendidos (confirmados)">
            {topVendidos.length === 0 ? <Vacio texto="Aparecen cuando confirmes pedidos." /> : (
              <ul className="divide-y divide-linea text-sm">{topVendidos.map((t) => <li key={t.nombre} className="flex justify-between gap-3 px-5 py-2.5"><span className="truncate">{t.nombre}</span><span className="shrink-0 text-suave">{t.unidades} u. · {pesos(t.monto)}</span></li>)}</ul>
            )}
          </Tarjeta>
          <Tarjeta titulo="Más consultados">
            {topVistos.length === 0 ? <Vacio texto="Todavía no hay visitas registradas." /> : (
              <ul className="divide-y divide-linea text-sm">{topVistos.map((t) => <li key={t.id} className="flex justify-between gap-3 px-5 py-2.5"><Link href={`/admin/productos/${t.id}`} className="truncate hover:text-marca-700">{t.nombre}</Link><span className="shrink-0 text-suave">{t.vistas} visitas</span></li>)}</ul>
            )}
          </Tarjeta>
          <Tarjeta titulo={`Stock bajo (≤ ${ajustes.umbralStockBajo})`}>
            {stockBajo.length === 0 ? <Vacio texto="Sin alertas de stock." /> : (
              <ul className="divide-y divide-linea text-sm">{stockBajo.map((t, i) => <li key={i} className="flex justify-between gap-3 px-5 py-2.5"><Link href={`/admin/productos/${t.id}`} className="truncate hover:text-marca-700">{t.nombre}{t.variante ? <span className="text-suave"> · {t.variante}</span> : null}</Link><span className={`shrink-0 font-semibold ${t.stock <= 0 ? 'text-oferta' : 'text-amber-700'}`}>{t.stock <= 0 ? 'Sin stock' : `${t.stock} u.`}</span></li>)}</ul>
            )}
          </Tarjeta>
        </div>
      </div>
    </>
  );
}
