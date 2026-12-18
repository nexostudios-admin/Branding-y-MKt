/* Carga (o actualiza) el catálogo real desde catalogo/productos.json.
   - Las fotos ya optimizadas viven en public/catalogo/<slug>/NN.webp y se sirven tal cual.
   - Los productos se cargan SIN precio (0 = “a consultar”) y sin control de stock:
     el precio y la disponibilidad se confirman por WhatsApp. Ambas cosas se editan luego en el panel.
   - Es idempotente: si el producto ya existe (mismo slug) actualiza textos, categoría, opciones y fotos,
     pero NO pisa precio, stock, estado activo ni destacados que se hayan cambiado desde el panel.
   Uso: npm run catalogo:importar   (agregar -- --borrar-demo para quitar los productos de demostración) */
import { createHash } from 'node:crypto';
import { readFile } from 'node:fs/promises';
import { existsSync } from 'node:fs';
import path from 'node:path';
import { eq, inArray } from 'drizzle-orm';
import { db, schema, sql } from './conexion.mts';

type Foto = { url: string; ancho: number; alto: number };
type Item = {
  slug: string; nombre: string; marca: string | null; categoria: string; corta: string; descripcion: string;
  opciones: { name: string; values: string[] }[]; fotos: Foto[];
};

const raiz = process.cwd();
const items: Item[] = JSON.parse(await readFile(path.join(raiz, 'catalogo/productos.json'), 'utf8'));
const cats = await db.select({ id: schema.categories.id, slug: schema.categories.slug }).from(schema.categories);
const idCat = new Map(cats.map((c) => [c.slug, c.id]));

const faltan = [...new Set(items.map((i) => i.categoria).filter((c) => !idCat.has(c)))];
if (faltan.length) throw new Error(`Categorías inexistentes (corré npm run db:semilla): ${faltan.join(', ')}`);
for (const i of items) for (const f of i.fotos) {
  if (!existsSync(path.join(raiz, 'public', f.url))) throw new Error(`Falta la foto ${f.url} de ${i.slug}`);
}

if (process.argv.includes('--borrar-demo')) {
  const r = await db.delete(schema.products).where(eq(schema.products.isDemo, true)).returning({ id: schema.products.id });
  console.log(`✓ ${r.length} productos de demostración eliminados`);
}

/* Huella de cada producto ya importado: si no cambió en productos.json, no se vuelve a procesar
   (cada deploy sólo toca los productos nuevos o modificados y termina mucho más rápido). */
await sql`create table if not exists app_meta (key text primary key, value text not null)`;
await sql`alter table app_meta enable row level security`;
const huellas = new Map((await sql<{ key: string; value: string }[]>`select key, value from app_meta where key like 'producto:%'`).map((r) => [r.key.slice(9), r.value]));
const existentes = new Set((await db.select({ slug: schema.products.slug }).from(schema.products)).map((p) => p.slug));

let nuevos = 0, actualizados = 0, iguales = 0;
for (const i of items) {
  const huella = createHash('sha256').update(JSON.stringify(i)).digest('hex');
  if (existentes.has(i.slug) && huellas.get(i.slug) === huella) { iguales++; continue; }
  const datos = {
    name: i.nombre.slice(0, 200), brand: i.marca?.slice(0, 120) || null, categoryId: idCat.get(i.categoria)!,
    shortDescription: i.corta.slice(0, 300) || null, description: i.descripcion || null, options: i.opciones,
  };
  const [previo] = await db.select({ id: schema.products.id }).from(schema.products).where(eq(schema.products.slug, i.slug));
  let id: number;
  if (previo) {
    id = previo.id;
    await db.update(schema.products).set({ ...datos, updatedAt: new Date() }).where(eq(schema.products.id, id));
    actualizados++;
  } else {
    const [p] = await db.insert(schema.products).values({ ...datos, slug: i.slug, price: 0, stock: 0, trackStock: false }).returning({ id: schema.products.id });
    id = p.id;
    nuevos++;
  }

  /* Fotos: se reemplazan sólo las del catálogo importado (/catalogo/...); las subidas desde el panel se conservan. */
  const actuales = await db.select().from(schema.productImages).where(eq(schema.productImages.productId, id));
  const importadas = actuales.filter((f) => f.url.startsWith('/catalogo/'));
  if (importadas.length) await db.delete(schema.productImages).where(inArray(schema.productImages.id, importadas.map((f) => f.id)));
  const propias = actuales.length - importadas.length;
  if (i.fotos.length) {
    await db.insert(schema.productImages).values(i.fotos.map((f, n) => ({
      productId: id, url: f.url, alt: i.nombre.slice(0, 200), width: f.ancho, height: f.alto, sortOrder: propias + n,
    })));
  }

  /* Variantes: sólo se crean si el producto todavía no tiene (no se tocan las editadas en el panel). */
  const [{ n: cantVar }] = await sql`select count(*)::int as n from product_variants where product_id = ${id}`;
  if (!cantVar && i.opciones.length) {
    const combinar = (ops: { name: string; values: string[] }[]): Record<string, string>[] =>
      ops.reduce<Record<string, string>[]>((acc, o) => acc.flatMap((c) => o.values.map((v) => ({ ...c, [o.name]: v }))), [{}]);
    await db.insert(schema.productVariants).values(combinar(i.opciones).map((o, n) => ({
      productId: id, options: o, title: Object.values(o).join(' / ').slice(0, 200), stock: 0, sortOrder: n,
    })));
  }
  await sql`insert into app_meta (key, value) values (${'producto:' + i.slug}, ${huella}) on conflict (key) do update set value = excluded.value`;
}

console.log(`✓ Catálogo importado: ${nuevos} productos nuevos, ${actualizados} actualizados, ${iguales} sin cambios (${items.length} en total)`);
await sql.end();
