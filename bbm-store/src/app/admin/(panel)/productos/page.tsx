import Link from 'next/link';
import Image from 'next/image';
import { and, desc, eq, ilike, or, sql, type SQL } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Icono } from '@/components/ui/Icono';
import { Encabezado, Paginacion, Tarjeta, Vacio, td, th } from '@/components/admin/ui';
import { Interruptor } from '@/components/admin/InterruptorProducto';
import { leerAjustes } from '@/lib/servidor/ajustes';
import { pesos, pesosOCotizar } from '@/lib/formato';

export const metadata = { title: 'Productos' };
const POR_PAGINA = 30;

export default async function Productos({ searchParams }: { searchParams: Promise<{ q?: string; cat?: string; filtro?: string; pagina?: string }> }) {
  const sp = await searchParams;
  const p = schema.products;
  const pagina = Math.max(1, Number(sp.pagina) || 1);
  const umbral = (await leerAjustes()).umbralStockBajo;
  const stock = sql<number>`(case when exists(select 1 from product_variants v where v.product_id = ${p.id} and v.active) then (select coalesce(sum(v.stock),0) from product_variants v where v.product_id = ${p.id} and v.active) else ${p.stock} end)::int`;
  const w: (SQL | undefined)[] = [];
  if (sp.q) w.push(or(ilike(p.name, `%${sp.q}%`), ilike(p.sku, `%${sp.q}%`)));
  if (sp.cat) w.push(sql`(${p.categoryId} = ${Number(sp.cat)} or ${p.categoryId} in (select id from categories where parent_id = ${Number(sp.cat)}))`);
  if (sp.filtro === 'ocultos') w.push(eq(p.active, false));
  if (sp.filtro === 'destacados') w.push(eq(p.featured, true));
  if (sp.filtro === 'ofertas') w.push(sql`${p.compareAtPrice} > ${p.price}`);
  if (sp.filtro === 'stock-bajo') w.push(sql`${p.trackStock} and ${stock} <= ${umbral}`);
  if (sp.filtro === 'sin-fotos') w.push(sql`not exists(select 1 from product_images i where i.product_id = ${p.id})`);
  const where = and(...w);
  const [filas, [{ total }], cats] = await Promise.all([
    db.select({ id: p.id, name: p.name, slug: p.slug, price: p.price, compareAtPrice: p.compareAtPrice, active: p.active, featured: p.featured, isDemo: p.isDemo, trackStock: p.trackStock, stock,
      categoria: schema.categories.name, imagen: sql<string | null>`(select url from product_images i where i.product_id = ${p.id} order by sort_order, id limit 1)`,
      variantes: sql<number>`(select count(*)::int from product_variants v where v.product_id = ${p.id})` })
      .from(p).leftJoin(schema.categories, eq(schema.categories.id, p.categoryId)).where(where).orderBy(desc(p.updatedAt)).limit(POR_PAGINA).offset((pagina - 1) * POR_PAGINA),
    db.select({ total: sql<number>`count(*)::int` }).from(p).where(where),
    db.select({ id: schema.categories.id, name: schema.categories.name }).from(schema.categories).where(sql`${schema.categories.parentId} is null`).orderBy(schema.categories.sortOrder),
  ]);
  const href = (c: Record<string, string | undefined>) => {
    const u = new URLSearchParams(Object.entries({ q: sp.q, cat: sp.cat, filtro: sp.filtro, ...c }).filter(([, v]) => v) as [string, string][]);
    return `/admin/productos${u.size ? `?${u}` : ''}`;
  };
  const FILTROS = [[undefined, 'Todos'], ['stock-bajo', 'Stock bajo'], ['sin-fotos', 'Sin fotos'], ['ofertas', 'En oferta'], ['destacados', 'Destacados'], ['ocultos', 'Ocultos']] as const;
  return (
    <>
      <Encabezado titulo="Productos" bajada={`${total} productos`}>
        <Link href="/admin/productos/nuevo" className="btn-primario h-10"><Icono nombre="mas" className="size-4" grosor={2.4} />Nuevo producto</Link>
      </Encabezado>
      <div className="mb-4 flex flex-wrap items-center gap-2">
        {FILTROS.map(([f, t]) => <Link key={t} href={href({ filtro: f, pagina: undefined })} className={sp.filtro === f ? 'chip chip-activo' : 'chip'}>{t}</Link>)}
      </div>
      <form className="mb-4 flex flex-wrap gap-2">
        <input name="q" defaultValue={sp.q} placeholder="Buscar por nombre o SKU" className="campo h-10 max-w-xs bg-white" />
        <select name="cat" defaultValue={sp.cat ?? ''} className="campo h-10 w-auto bg-white"><option value="">Todas las categorías</option>{cats.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}</select>
        {sp.filtro && <input type="hidden" name="filtro" value={sp.filtro} />}
        <button className="btn-oscuro h-10">Filtrar</button>
      </form>
      <Tarjeta>
        {filas.length === 0 ? <Vacio texto="No hay productos con estos filtros."><Link href="/admin/productos/nuevo" className="btn-primario h-10">Cargar el primer producto</Link></Vacio> : (
          <div className="overflow-x-auto"><table className="w-full min-w-[820px] text-sm">
            <thead className="border-b border-linea"><tr><th className={th}>Producto</th><th className={th}>Categoría</th><th className={`${th} text-right`}>Precio</th><th className={`${th} text-right`}>Stock</th><th className={th}>Publicado</th><th className={th}>Destacado</th></tr></thead>
            <tbody className="divide-y divide-linea">
              {filas.map((f) => (
                <tr key={f.id} className="hover:bg-fondo">
                  <td className={td}>
                    <Link href={`/admin/productos/${f.id}`} className="flex items-center gap-3">
                      <span className="relative size-11 shrink-0 overflow-hidden rounded-lg bg-fondo ring-1 ring-linea">{f.imagen ? <Image src={f.imagen} alt="" fill sizes="44px" className="object-cover" /> : <Icono nombre="imagen" className="absolute inset-0 m-auto size-5 text-suave/50" />}</span>
                      <span><b className="font-medium hover:text-marca-700">{f.name}</b>{f.isDemo && <span className="ml-2 rounded bg-amber-300 px-1.5 text-[10px] font-bold">DEMO</span>}<span className="block text-xs text-suave">{f.variantes ? `${f.variantes} variantes` : 'Sin variantes'}</span></span>
                    </Link>
                  </td>
                  <td className={td}>{f.categoria ?? <span className="text-suave">—</span>}</td>
                  <td className={`${td} text-right tabular-nums`}>{pesosOCotizar(f.price, 'A consultar')}{f.compareAtPrice && f.compareAtPrice > f.price ? <s className="block text-xs text-suave">{pesos(f.compareAtPrice)}</s> : null}</td>
                  <td className={`${td} text-right`}>{!f.trackStock ? <span className="text-suave">No controla</span> : <span className={f.stock <= 0 ? 'font-semibold text-oferta' : f.stock <= umbral ? 'font-semibold text-amber-700' : ''}>{f.stock}</span>}</td>
                  <td className={td}><Interruptor id={f.id} campo="active" valor={f.active} etiqueta={`Publicar ${f.name}`} /></td>
                  <td className={td}><Interruptor id={f.id} campo="featured" valor={f.featured} etiqueta={`Destacar ${f.name}`} /></td>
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
