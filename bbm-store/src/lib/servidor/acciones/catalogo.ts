'use server';
import { revalidatePath, revalidateTag } from 'next/cache';
import { and, eq, ne } from 'drizzle-orm';
import { z } from 'zod';
import { db, schema } from '@/db';
import { autorizar, ErrorPermisos } from '@/lib/servidor/auth';
import { borrarImagen, guardarImagen } from '@/lib/servidor/almacenamiento';
import { slugify } from '@/lib/formato';

type Res = { ok?: boolean; error?: string };
const manejar = (e: unknown, msg: string): Res => {
  if (e instanceof ErrorPermisos) return { error: e.message };
  if (e instanceof z.ZodError) return { error: e.issues[0]?.message ?? 'Datos inválidos' };
  if (e instanceof Error && /formato|8 MB/.test(e.message)) return { error: e.message };
  console.error(e);
  return { error: msg };
};
const archivo = (f: FormDataEntryValue | null) => (f instanceof File && f.size > 0 ? f : null);
const fechaOpc = (v: FormDataEntryValue | null) => (v && String(v) ? new Date(String(v)) : null);

/* ---------- Categorías ---------- */
const catSchema = z.object({
  id: z.coerce.number().int().optional(),
  name: z.string().trim().min(2, 'El nombre es obligatorio').max(120),
  slug: z.string().trim().max(140).default(''),
  parentId: z.coerce.number().int().optional(),
  description: z.string().trim().max(600).default(''),
  sortOrder: z.coerce.number().int().default(0),
  seoTitle: z.string().trim().max(160).default(''),
  seoDescription: z.string().trim().max(320).default(''),
});

export async function guardarCategoria(_: Res, form: FormData): Promise<Res> {
  try {
    await autorizar();
    const raw = Object.fromEntries([...form.entries()].filter(([, v]) => typeof v === 'string' && v !== ''));
    const d = catSchema.parse(raw);
    if (d.id && d.parentId === d.id) return { error: 'Una categoría no puede ser su propia madre.' };
    if (d.parentId) {
      const madre = await db.query.categories.findFirst({ where: eq(schema.categories.id, d.parentId) });
      if (madre?.parentId) return { error: 'Solo se admiten dos niveles: categoría y subcategoría.' };
      if (d.id) {
        const hijas = await db.select({ id: schema.categories.id }).from(schema.categories).where(eq(schema.categories.parentId, d.id));
        if (hijas.length) return { error: 'Esta categoría tiene subcategorías: no puede pasar a ser subcategoría.' };
      }
    }
    let slug = slugify(d.slug || d.name);
    const choca = await db.select({ id: schema.categories.id }).from(schema.categories).where(d.id ? and(eq(schema.categories.slug, slug), ne(schema.categories.id, d.id)) : eq(schema.categories.slug, slug));
    if (choca.length) slug = `${slug}-${Date.now().toString(36).slice(-3)}`;
    const previa = d.id ? await db.query.categories.findFirst({ where: eq(schema.categories.id, d.id) }) : null;
    let imageUrl = previa?.imageUrl ?? null;
    const img = archivo(form.get('imagen'));
    if (img) { imageUrl = (await guardarImagen(img, 'categorias')).url; if (previa?.imageUrl) await borrarImagen(previa.imageUrl); }
    else if (form.get('quitarImagen') === 'on' && previa?.imageUrl) { await borrarImagen(previa.imageUrl); imageUrl = null; }
    const valores = {
      name: d.name, slug, parentId: d.parentId ?? null, description: d.description || null, sortOrder: d.sortOrder,
      active: form.get('active') === 'on', seoTitle: d.seoTitle || null, seoDescription: d.seoDescription || null, imageUrl,
    };
    if (d.id) await db.update(schema.categories).set(valores).where(eq(schema.categories.id, d.id));
    else await db.insert(schema.categories).values(valores);
    revalidateTag('catalogo'); revalidatePath('/admin/categorias');
    return { ok: true };
  } catch (e) { return manejar(e, 'No se pudo guardar la categoría.'); }
}

export async function eliminarCategoria(id: number): Promise<Res> {
  try {
    await autorizar('admin');
    const c = await db.query.categories.findFirst({ where: eq(schema.categories.id, id) });
    const hija = await db.query.categories.findFirst({ where: eq(schema.categories.parentId, id) });
    if (hija) return { error: 'Primero eliminá o mové sus subcategorías.' };
    await db.delete(schema.categories).where(eq(schema.categories.id, id));
    if (c?.imageUrl) await borrarImagen(c.imageUrl);
    revalidateTag('catalogo'); revalidatePath('/admin/categorias');
    return { ok: true };
  } catch (e) { return manejar(e, 'No se pudo eliminar.'); }
}

/* ---------- Banners ---------- */
const bannerSchema = z.object({
  id: z.coerce.number().int().optional(),
  eyebrow: z.string().trim().max(80).default(''),
  title: z.string().trim().min(2, 'El título es obligatorio').max(140),
  subtitle: z.string().trim().max(280).default(''),
  ctaLabel: z.string().trim().max(60).default(''),
  ctaHref: z.string().trim().max(300).refine((v) => !v || v.startsWith('/') || /^https?:\/\//.test(v), 'El enlace debe empezar con / o https://').default(''),
  theme: z.enum(['azul', 'claro']).default('azul'),
  sortOrder: z.coerce.number().int().default(0),
});

export async function guardarBanner(_: Res, form: FormData): Promise<Res> {
  try {
    await autorizar();
    const d = bannerSchema.parse(Object.fromEntries([...form.entries()].filter(([, v]) => typeof v === 'string' && v !== '')));
    const previo = d.id ? await db.query.banners.findFirst({ where: eq(schema.banners.id, d.id) }) : null;
    let imageUrl = previo?.imageUrl ?? null;
    const img = archivo(form.get('imagen'));
    if (img) { imageUrl = (await guardarImagen(img, 'banners')).url; if (previo?.imageUrl) await borrarImagen(previo.imageUrl); }
    else if (form.get('quitarImagen') === 'on' && previo?.imageUrl) { await borrarImagen(previo.imageUrl); imageUrl = null; }
    const valores = {
      eyebrow: d.eyebrow || null, title: d.title, subtitle: d.subtitle || null, ctaLabel: d.ctaLabel || null, ctaHref: d.ctaHref || null,
      theme: d.theme, sortOrder: d.sortOrder, active: form.get('active') === 'on', imageUrl,
      startsAt: fechaOpc(form.get('startsAt')), endsAt: fechaOpc(form.get('endsAt')),
    };
    if (d.id) await db.update(schema.banners).set(valores).where(eq(schema.banners.id, d.id));
    else await db.insert(schema.banners).values(valores);
    revalidateTag('catalogo'); revalidatePath('/admin/promociones');
    return { ok: true };
  } catch (e) { return manejar(e, 'No se pudo guardar el banner.'); }
}

export async function eliminarBanner(id: number): Promise<Res> {
  try {
    await autorizar();
    const [b] = await db.delete(schema.banners).where(eq(schema.banners.id, id)).returning();
    if (b?.imageUrl) await borrarImagen(b.imageUrl);
    revalidateTag('catalogo'); revalidatePath('/admin/promociones');
    return { ok: true };
  } catch (e) { return manejar(e, 'No se pudo eliminar.'); }
}

/* ---------- Cupones ---------- */
const cuponSchema = z.object({
  id: z.coerce.number().int().optional(),
  code: z.string().trim().toUpperCase().regex(/^[A-Z0-9_-]{3,40}$/, 'El código usa letras, números, guiones (3 a 40)'),
  description: z.string().trim().max(200).default(''),
  type: z.enum(['porcentaje', 'monto']),
  value: z.coerce.number().int().min(1, 'El valor debe ser mayor a 0'),
  minSubtotal: z.coerce.number().int().min(0).default(0),
  maxUses: z.coerce.number().int().min(1).optional(),
});

export async function guardarCupon(_: Res, form: FormData): Promise<Res> {
  try {
    await autorizar();
    const d = cuponSchema.parse(Object.fromEntries([...form.entries()].filter(([, v]) => typeof v === 'string' && v !== '')));
    if (d.type === 'porcentaje' && d.value > 100) return { error: 'El porcentaje no puede superar 100.' };
    const choca = await db.select({ id: schema.coupons.id }).from(schema.coupons).where(d.id ? and(eq(schema.coupons.code, d.code), ne(schema.coupons.id, d.id)) : eq(schema.coupons.code, d.code));
    if (choca.length) return { error: 'Ya existe un cupón con ese código.' };
    const valores = {
      code: d.code, description: d.description || null, type: d.type, value: d.value, minSubtotal: d.minSubtotal, maxUses: d.maxUses ?? null,
      active: form.get('active') === 'on', startsAt: fechaOpc(form.get('startsAt')), endsAt: fechaOpc(form.get('endsAt')),
    };
    if (d.id) await db.update(schema.coupons).set(valores).where(eq(schema.coupons.id, d.id));
    else await db.insert(schema.coupons).values(valores);
    revalidatePath('/admin/promociones');
    return { ok: true };
  } catch (e) { return manejar(e, 'No se pudo guardar el cupón.'); }
}

export async function eliminarCupon(id: number): Promise<Res> {
  try {
    await autorizar();
    await db.delete(schema.coupons).where(eq(schema.coupons.id, id));
    revalidatePath('/admin/promociones');
    return { ok: true };
  } catch (e) { return manejar(e, 'No se pudo eliminar.'); }
}
