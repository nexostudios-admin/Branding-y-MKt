import 'server-only';
import { unstable_cache } from 'next/cache';
import { and, asc, desc, eq, inArray, sql, type SQL } from 'drizzle-orm';
import { db, schema } from '@/db';
import type { Category, ProductOption } from '@/db/schema';

const { products: p, categories: c } = schema;

export type ProductoTarjeta = {
  id: number; slug: string; name: string; price: number; compareAtPrice: number | null;
  imagen: string | null; imagen2: string | null; isNew: boolean; isDemo: boolean;
  disponible: boolean; stockTotal: number; trackStock: boolean; categoria: string | null; tieneVariantes: boolean; precioDesde: boolean;
};

export type CategoriaNodo = Category & { hijos: Category[] };

/* ---------- Categorías ---------- */
export const leerCategorias = unstable_cache(async (): Promise<CategoriaNodo[]> => {
  const todas = await db.select().from(c).where(eq(c.active, true)).orderBy(asc(c.sortOrder), asc(c.name));
  return todas.filter((x) => !x.parentId).map((x) => ({ ...x, hijos: todas.filter((h) => h.parentId === x.id) }));
}, ['categorias'], { tags: ['catalogo'], revalidate: 300 });

export async function categoriaPorSlug(slug: string) {
  const arbol = await leerCategorias();
  for (const raiz of arbol) {
    if (raiz.slug === slug) return { categoria: raiz as Category, padre: null, raiz };
    const hija = raiz.hijos.find((h) => h.slug === slug);
    if (hija) return { categoria: hija, padre: raiz as Category, raiz };
  }
  return null;
}

/* ---------- Fragmentos SQL comunes ---------- */
const imagenN = (n: number) => sql<string | null>`(select i.url from product_images i where i.product_id = ${p.id} order by i.sort_order, i.id offset ${n} limit 1)`;
const tieneVariantes = sql<boolean>`exists(select 1 from product_variants v where v.product_id = ${p.id} and v.active)`;
const stockTotal = sql<number>`(case when ${tieneVariantes} then coalesce((select sum(greatest(v.stock,0)) from product_variants v where v.product_id = ${p.id} and v.active),0) else greatest(${p.stock},0) end)::int`;
const precioMin = sql<number>`(case when ${tieneVariantes} then coalesce((select min(coalesce(nullif(v.price, 0), ${p.price})) from product_variants v where v.product_id = ${p.id} and v.active), ${p.price}) else ${p.price} end)::int`;
const precioVaria = sql<boolean>`(${tieneVariantes} and (select count(distinct coalesce(v.price, ${p.price})) from product_variants v where v.product_id = ${p.id} and v.active) > 1)`;
const disponible = sql<boolean>`(not ${p.trackStock} or ${stockTotal} > 0)`;

const columnasTarjeta = {
  id: p.id, slug: p.slug, name: p.name, price: precioMin, compareAtPrice: p.compareAtPrice,
  imagen: imagenN(0), imagen2: imagenN(1), isNew: p.isNew, isDemo: p.isDemo,
  disponible, stockTotal, trackStock: p.trackStock, categoria: c.name, tieneVariantes, precioDesde: precioVaria,
};

function terminosBusqueda(q: string) {
  return q.trim().split(/\s+/).filter((t) => t.length > 1).slice(0, 6);
}

function condicionBusqueda(q: string): SQL | undefined {
  const terms = terminosBusqueda(q);
  if (!terms.length) return undefined;
  return and(...terms.map((t) => {
    const like = `%${t.replace(/[%_\\]/g, '')}%`;
    return sql`(unaccent_imm(${p.name}) like unaccent_imm(${like})
      or unaccent_imm(coalesce(${p.brand},'')) like unaccent_imm(${like})
      or unaccent_imm(coalesce(${p.shortDescription},'')) like unaccent_imm(${like})
      or unaccent_imm(coalesce(${c.name},'')) like unaccent_imm(${like})
      or unaccent_imm(${t}) <% unaccent_imm(${p.name}))`;
  }));
}

/* ---------- Listado con filtros ---------- */
export type Orden = 'relevancia' | 'precio-asc' | 'precio-desc' | 'populares' | 'novedades';
export type Filtros = {
  categoriaIds?: number[]; q?: string; ofertas?: boolean; novedades?: boolean; destacados?: boolean;
  min?: number; max?: number; disponible?: boolean; atributos?: Record<string, string[]>;
  orden?: Orden; pagina?: number; porPagina?: number; excluirId?: number; ids?: number[];
};

function condiciones(f: Filtros, conAtributos = true) {
  const w: (SQL | undefined)[] = [eq(p.active, true)];
  if (f.categoriaIds?.length) w.push(inArray(p.categoryId, f.categoriaIds));
  if (f.q) w.push(condicionBusqueda(f.q));
  if (f.ofertas) w.push(sql`${p.compareAtPrice} > ${p.price}`);
  if (f.novedades) w.push(eq(p.isNew, true));
  if (f.destacados) w.push(eq(p.featured, true));
  if (f.min != null) w.push(sql`${precioMin} >= ${f.min}`);
  if (f.max != null) w.push(sql`${precioMin} <= ${f.max}`);
  if (f.disponible) w.push(disponible);
  if (f.excluirId) w.push(sql`${p.id} <> ${f.excluirId}`);
  if (f.ids) w.push(f.ids.length ? inArray(p.id, f.ids) : sql`false`);
  if (conAtributos && f.atributos) {
    for (const [nombre, valores] of Object.entries(f.atributos)) {
      if (!valores.length) continue;
      w.push(sql`exists(select 1 from product_variants v where v.product_id = ${p.id} and v.active
        and v.options->>${nombre} in (${sql.join(valores.map((v) => sql`${v}`), sql`, `)}))`);
    }
  }
  return and(...w);
}

function ordenSQL(f: Filtros): SQL[] {
  switch (f.orden) {
    case 'precio-asc': return [sql`${precioMin} asc`, desc(p.id)];
    case 'precio-desc': return [sql`${precioMin} desc`, desc(p.id)];
    case 'populares': return [desc(p.salesCount), desc(p.views), desc(p.id)];
    case 'novedades': return [desc(p.createdAt), desc(p.id)];
    default: {
      const base = [sql`${disponible} desc`, desc(p.featured), desc(p.salesCount), desc(p.createdAt)];
      if (f.q) {
        const q = f.q.trim();
        return [sql`word_similarity(unaccent_imm(${q}), unaccent_imm(${p.name})) desc`, ...base];
      }
      return base;
    }
  }
}

export async function listarProductos(f: Filtros) {
  const porPagina = Math.min(f.porPagina ?? 24, 60);
  const pagina = Math.max(1, f.pagina ?? 1);
  const where = condiciones(f);
  const [items, [{ total }]] = await Promise.all([
    db.select(columnasTarjeta).from(p).leftJoin(c, eq(c.id, p.categoryId)).where(where)
      .orderBy(...ordenSQL(f)).limit(porPagina).offset((pagina - 1) * porPagina),
    db.select({ total: sql<number>`count(*)::int` }).from(p).leftJoin(c, eq(c.id, p.categoryId)).where(where),
  ]);
  return { items: items as ProductoTarjeta[], total, pagina, porPagina, paginas: Math.max(1, Math.ceil(total / porPagina)) };
}

/** Atributos (talle, color…) y rango de precios disponibles para el listado actual, sin aplicar el filtro de atributos. */
export async function facetas(f: Filtros) {
  const where = condiciones({ ...f, atributos: undefined, min: undefined, max: undefined });
  const filas = await db.select({ options: p.options, precio: precioMin }).from(p).leftJoin(c, eq(c.id, p.categoryId)).where(where);
  const mapa = new Map<string, Set<string>>();
  let min = Infinity, max = 0;
  for (const fila of filas) {
    min = Math.min(min, fila.precio); max = Math.max(max, fila.precio);
    for (const o of (fila.options as ProductOption[]) ?? []) {
      const set = mapa.get(o.name) ?? new Set<string>();
      o.values.forEach((v) => set.add(v));
      mapa.set(o.name, set);
    }
  }
  return {
    atributos: [...mapa].map(([name, values]) => ({ name, values: [...values] })),
    precioMin: Number.isFinite(min) ? min : 0,
    precioMax: max,
  };
}

/* ---------- Secciones del inicio ---------- */
export const seccionesInicio = unstable_cache(async () => {
  const base = db.select(columnasTarjeta).from(p).leftJoin(c, eq(c.id, p.categoryId));
  const [masVendidos, novedades, ofertas, recomendados] = await Promise.all([
    base.where(and(eq(p.active, true), sql`${p.salesCount} > 0`)).orderBy(desc(p.salesCount)).limit(8),
    db.select(columnasTarjeta).from(p).leftJoin(c, eq(c.id, p.categoryId)).where(and(eq(p.active, true), eq(p.isNew, true))).orderBy(desc(p.createdAt)).limit(8),
    db.select(columnasTarjeta).from(p).leftJoin(c, eq(c.id, p.categoryId)).where(and(eq(p.active, true), sql`${p.compareAtPrice} > ${p.price}`)).orderBy(sql`(${p.compareAtPrice} - ${p.price})::float / ${p.compareAtPrice} desc`).limit(8),
    db.select(columnasTarjeta).from(p).leftJoin(c, eq(c.id, p.categoryId)).where(and(eq(p.active, true), eq(p.featured, true))).orderBy(desc(p.updatedAt)).limit(8),
  ]);
  /* Vidriera por rubro: siempre hay algo que mostrar aunque todavía no haya ventas, destacados ni novedades. */
  const cats = await db.select({ id: c.id, name: c.name, slug: c.slug, parentId: c.parentId }).from(c).where(eq(c.active, true)).orderBy(asc(c.sortOrder));
  const porCategoria = (await Promise.all(cats.filter((x) => !x.parentId).map(async (r) => {
    const ids = [r.id, ...cats.filter((h) => h.parentId === r.id).map((h) => h.id)];
    const items = await db.select(columnasTarjeta).from(p).leftJoin(c, eq(c.id, p.categoryId))
      .where(and(eq(p.active, true), inArray(p.categoryId, ids))).orderBy(desc(p.featured), desc(p.salesCount), desc(p.createdAt), desc(p.id)).limit(8);
    return { nombre: r.name, slug: r.slug, items: items as ProductoTarjeta[] };
  }))).filter((x) => x.items.length);
  return { masVendidos, novedades, ofertas, recomendados, porCategoria } as Record<'masVendidos' | 'novedades' | 'ofertas' | 'recomendados', ProductoTarjeta[]> & { porCategoria: typeof porCategoria };
}, ['inicio'], { tags: ['catalogo'], revalidate: 300 });

export const bannersActivos = unstable_cache(async () => {
  return db.select().from(schema.banners)
    .where(and(eq(schema.banners.active, true),
      sql`(${schema.banners.startsAt} is null or ${schema.banners.startsAt} <= now())`,
      sql`(${schema.banners.endsAt} is null or ${schema.banners.endsAt} >= now())`))
    .orderBy(asc(schema.banners.sortOrder), asc(schema.banners.id));
}, ['banners'], { tags: ['catalogo'], revalidate: 300 });

/* ---------- Ficha de producto ---------- */
export const productoPorSlug = unstable_cache(async (slug: string) => {
  const prod = await db.query.products.findFirst({
    where: and(eq(p.slug, slug), eq(p.active, true)),
    with: undefined,
  });
  if (!prod) return null;
  const [imagenes, variantes, categoria] = await Promise.all([
    db.select().from(schema.productImages).where(eq(schema.productImages.productId, prod.id)).orderBy(asc(schema.productImages.sortOrder), asc(schema.productImages.id)),
    db.select().from(schema.productVariants).where(and(eq(schema.productVariants.productId, prod.id), eq(schema.productVariants.active, true))).orderBy(asc(schema.productVariants.sortOrder), asc(schema.productVariants.id)),
    prod.categoryId ? db.query.categories.findFirst({ where: eq(c.id, prod.categoryId) }) : Promise.resolve(undefined),
  ]);
  const padre = categoria?.parentId ? await db.query.categories.findFirst({ where: eq(c.id, categoria.parentId) }) : undefined;
  return { producto: prod, imagenes, variantes, categoria: categoria ?? null, padre: padre ?? null };
}, ['producto'], { tags: ['catalogo'], revalidate: 300 });

export async function relacionados(productoId: number, categoriaId: number | null, padreId: number | null) {
  const ids = [categoriaId, padreId].filter((x): x is number => x != null);
  let items: ProductoTarjeta[] = [];
  if (categoriaId) items = (await listarProductos({ categoriaIds: [categoriaId], excluirId: productoId, porPagina: 8 })).items;
  if (items.length < 4 && ids.length) {
    const hermanos = padreId ? (await db.select({ id: c.id }).from(c).where(eq(c.parentId, padreId))).map((x) => x.id) : [];
    const extra = (await listarProductos({ categoriaIds: [...ids, ...hermanos], excluirId: productoId, porPagina: 8 })).items;
    for (const e of extra) if (!items.some((i) => i.id === e.id)) items.push(e);
  }
  return items.slice(0, 8);
}

export async function sugerencias(q: string) {
  if (terminosBusqueda(q).length === 0) return [];
  const { items } = await listarProductos({ q, porPagina: 6 });
  return items;
}
