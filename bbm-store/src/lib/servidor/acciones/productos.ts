'use server';
import { revalidatePath, revalidateTag } from 'next/cache';
import { and, asc, eq, inArray, ne, notInArray, sql } from 'drizzle-orm';
import { z } from 'zod';
import { db, schema } from '@/db';
import { autorizar, ErrorPermisos } from '@/lib/servidor/auth';
import { borrarImagen, guardarImagen } from '@/lib/servidor/almacenamiento';
import { slugify } from '@/lib/formato';

const entero = z.coerce.number().int().min(0).max(1_000_000_000);
// null primero: z.coerce convertiría null en 0. Un 0 también se interpreta como “sin valor”.
const opcional = z.union([z.null(), entero]).transform((n) => (n ? n : null));

const productoSchema = z.object({
  id: z.number().int().nullable(),
  name: z.string().trim().min(2, 'El nombre es obligatorio').max(200),
  slug: z.string().trim().max(220).default(''),
  shortDescription: z.string().trim().max(300).default(''),
  description: z.string().trim().max(20000).default(''),
  categoryId: z.number().int().nullable(),
  brand: z.string().trim().max(120).default(''),
  sku: z.string().trim().max(80).default(''),
  price: entero.refine((n) => n > 0, 'El precio debe ser mayor a 0'),
  compareAtPrice: opcional,
  stock: entero.default(0),
  trackStock: z.boolean(),
  active: z.boolean(),
  featured: z.boolean(),
  isNew: z.boolean(),
  seoTitle: z.string().trim().max(160).default(''),
  seoDescription: z.string().trim().max(320).default(''),
  options: z.array(z.object({ name: z.string().trim().min(1).max(40), values: z.array(z.string().trim().min(1).max(60)).min(1).max(40) })).max(3),
  variants: z.array(z.object({
    id: z.number().int().nullable(), options: z.record(z.string(), z.string()), sku: z.string().max(80).default(''),
    price: opcional, compareAtPrice: opcional, stock: entero, active: z.boolean(),
  })).max(300),
});
export type ProductoEntrada = z.infer<typeof productoSchema>;

type Res = { ok?: boolean; error?: string; id?: number };

function refrescar(id?: number) {
  revalidateTag('catalogo');
  revalidatePath('/admin/productos');
  if (id) revalidatePath(`/admin/productos/${id}`);
}

export async function guardarProducto(datos: ProductoEntrada): Promise<Res> {
  try {
    await autorizar();
    const r = productoSchema.safeParse(datos);
    if (!r.success) return { error: r.error.issues[0]?.message ?? 'Datos inválidos' };
    const d = r.data;
    if (d.compareAtPrice != null && d.compareAtPrice <= d.price) d.compareAtPrice = null;
    const nombresOpc = d.options.map((o) => o.name);
    if (new Set(nombresOpc.map((n) => n.toLowerCase())).size !== nombresOpc.length) return { error: 'Hay opciones con el mismo nombre.' };
    for (const v of d.variants) {
      if (!nombresOpc.every((n) => v.options[n])) return { error: 'Cada variante debe tener un valor para todas las opciones.' };
    }

    let slug = slugify(d.slug || d.name) || 'producto';
    const choca = await db.select({ id: schema.products.id }).from(schema.products)
      .where(d.id ? and(eq(schema.products.slug, slug), ne(schema.products.id, d.id)) : eq(schema.products.slug, slug));
    if (choca.length) slug = `${slug}-${Date.now().toString(36).slice(-4)}`;

    const valores = {
      name: d.name, slug, shortDescription: d.shortDescription || null, description: d.description || null, categoryId: d.categoryId,
      brand: d.brand || null, sku: d.sku || null, price: d.price, compareAtPrice: d.compareAtPrice, stock: d.stock, trackStock: d.trackStock,
      active: d.active, featured: d.featured, isNew: d.isNew, seoTitle: d.seoTitle || null, seoDescription: d.seoDescription || null,
      options: d.options, updatedAt: new Date(),
    };

    const id = await db.transaction(async (tx) => {
      let pid = d.id;
      if (pid) {
        const [act] = await tx.update(schema.products).set(valores).where(eq(schema.products.id, pid)).returning({ id: schema.products.id });
        if (!act) throw new Error('Producto inexistente');
      } else {
        [{ id: pid }] = await tx.insert(schema.products).values(valores).returning({ id: schema.products.id });
      }
      const conservar = d.variants.filter((v) => v.id).map((v) => v.id!);
      await tx.delete(schema.productVariants).where(and(eq(schema.productVariants.productId, pid!),
        conservar.length ? notInArray(schema.productVariants.id, conservar) : sql`true`));
      let orden = 0;
      for (const v of d.variants) {
        const fila = {
          productId: pid!, options: v.options, title: nombresOpc.map((n) => v.options[n]).join(' / '), sku: v.sku || null,
          price: v.price, compareAtPrice: v.compareAtPrice, stock: v.stock, active: v.active, sortOrder: orden++,
        };
        if (v.id) await tx.update(schema.productVariants).set(fila).where(and(eq(schema.productVariants.id, v.id), eq(schema.productVariants.productId, pid!)));
        else await tx.insert(schema.productVariants).values(fila);
      }
      return pid!;
    });
    refrescar(id);
    return { ok: true, id };
  } catch (e) {
    if (e instanceof ErrorPermisos) return { error: e.message };
    console.error(e);
    return { error: 'No se pudo guardar el producto.' };
  }
}

export async function eliminarProducto(id: number): Promise<Res> {
  try {
    await autorizar();
    const imgs = await db.select().from(schema.productImages).where(eq(schema.productImages.productId, id));
    await db.delete(schema.products).where(eq(schema.products.id, id));
    await Promise.all(imgs.map((i) => borrarImagen(i.url)));
    refrescar();
    return { ok: true };
  } catch (e) {
    if (e instanceof ErrorPermisos) return { error: e.message };
    console.error(e);
    return { error: 'No se pudo eliminar.' };
  }
}

export async function cambiarRapido(id: number, campo: 'active' | 'featured', valor: boolean): Promise<Res> {
  try {
    await autorizar();
    await db.update(schema.products).set({ [campo]: valor, updatedAt: new Date() }).where(eq(schema.products.id, id));
    refrescar(id);
    return { ok: true };
  } catch (e) {
    return { error: e instanceof ErrorPermisos ? e.message : 'No se pudo actualizar.' };
  }
}

/* ---------- Fotos ---------- */
export async function subirFotos(productId: number, form: FormData): Promise<Res & { imagenes?: { id: number; url: string; alt: string | null }[] }> {
  try {
    await autorizar();
    const archivos = form.getAll('fotos').filter((f): f is File => f instanceof File && f.size > 0).slice(0, 12);
    if (!archivos.length) return { error: 'Elegí al menos una foto.' };
    const prod = await db.query.products.findFirst({ where: eq(schema.products.id, productId), columns: { id: true, name: true } });
    if (!prod) return { error: 'Producto inexistente' };
    const [{ max }] = await db.select({ max: sql<number>`coalesce(max(${schema.productImages.sortOrder}), -1)::int` }).from(schema.productImages).where(eq(schema.productImages.productId, productId));
    let orden = max + 1;
    for (const a of archivos) {
      const g = await guardarImagen(a, 'productos');
      await db.insert(schema.productImages).values({ productId, url: g.url, width: g.width, height: g.height, alt: prod.name, sortOrder: orden++ });
    }
    refrescar(productId);
    const imagenes = await db.select({ id: schema.productImages.id, url: schema.productImages.url, alt: schema.productImages.alt }).from(schema.productImages)
      .where(eq(schema.productImages.productId, productId)).orderBy(asc(schema.productImages.sortOrder), asc(schema.productImages.id));
    return { ok: true, imagenes };
  } catch (e) {
    if (e instanceof ErrorPermisos) return { error: e.message };
    return { error: e instanceof Error ? e.message : 'No se pudieron subir las fotos.' };
  }
}

export async function ordenarFotos(productId: number, ids: number[]): Promise<Res> {
  try {
    await autorizar();
    const ex = await db.select({ id: schema.productImages.id }).from(schema.productImages).where(and(eq(schema.productImages.productId, productId), inArray(schema.productImages.id, ids)));
    if (ex.length !== ids.length) return { error: 'Fotos inválidas' };
    await db.transaction(async (tx) => {
      for (const [i, id] of ids.entries()) await tx.update(schema.productImages).set({ sortOrder: i }).where(eq(schema.productImages.id, id));
    });
    refrescar(productId);
    return { ok: true };
  } catch (e) {
    return { error: e instanceof ErrorPermisos ? e.message : 'No se pudo ordenar.' };
  }
}

export async function borrarFoto(productId: number, fotoId: number): Promise<Res> {
  try {
    await autorizar();
    const [f] = await db.delete(schema.productImages).where(and(eq(schema.productImages.id, fotoId), eq(schema.productImages.productId, productId))).returning();
    if (f) await borrarImagen(f.url);
    refrescar(productId);
    return { ok: true };
  } catch (e) {
    return { error: e instanceof ErrorPermisos ? e.message : 'No se pudo borrar.' };
  }
}

export async function textoAlternativo(productId: number, fotoId: number, alt: string): Promise<Res> {
  try {
    await autorizar();
    await db.update(schema.productImages).set({ alt: alt.slice(0, 200) }).where(and(eq(schema.productImages.id, fotoId), eq(schema.productImages.productId, productId)));
    refrescar(productId);
    return { ok: true };
  } catch (e) {
    return { error: e instanceof ErrorPermisos ? e.message : 'No se pudo guardar.' };
  }
}
