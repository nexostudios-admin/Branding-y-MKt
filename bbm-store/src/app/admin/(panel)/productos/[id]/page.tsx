import Link from 'next/link';
import { notFound } from 'next/navigation';
import { asc, eq } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Icono } from '@/components/ui/Icono';
import { Encabezado } from '@/components/admin/ui';
import { EditorProducto } from '@/components/admin/EditorProducto';
import { arbolCategoriasAdmin } from '@/lib/servidor/categoriasAdmin';

export const metadata = { title: 'Editar producto' };

export default async function Editar({ params, searchParams }: { params: Promise<{ id: string }>; searchParams: Promise<{ creado?: string }> }) {
  const id = Number((await params).id);
  if (!Number.isInteger(id)) notFound();
  const p = await db.query.products.findFirst({ where: eq(schema.products.id, id) });
  if (!p) notFound();
  const [vars, imgs, cats] = await Promise.all([
    db.select().from(schema.productVariants).where(eq(schema.productVariants.productId, id)).orderBy(asc(schema.productVariants.sortOrder), asc(schema.productVariants.id)),
    db.select({ id: schema.productImages.id, url: schema.productImages.url, alt: schema.productImages.alt }).from(schema.productImages).where(eq(schema.productImages.productId, id)).orderBy(asc(schema.productImages.sortOrder), asc(schema.productImages.id)),
    arbolCategoriasAdmin(),
  ]);
  const creado = (await searchParams).creado === '1';
  return (
    <>
      <Link href="/admin/productos" className="mb-3 inline-flex items-center gap-1 text-sm text-suave hover:text-tinta"><Icono nombre="izquierda" className="size-4" />Productos</Link>
      <Encabezado titulo={p.name} bajada={`${p.views} visitas · ${p.salesCount} unidades vendidas (pedidos confirmados)`} />
      {creado && <p className="mb-4 rounded-xl bg-emerald-50 px-4 py-3 text-sm text-emerald-800 ring-1 ring-emerald-200">Producto creado. Ahora podés subir sus fotos.</p>}
      {p.isDemo && <p className="mb-4 rounded-xl bg-amber-50 px-4 py-3 text-sm text-amber-900 ring-1 ring-amber-200">Producto de demostración: se muestra con la etiqueta DEMO y no se indexa en buscadores.</p>}
      <EditorProducto key={p.updatedAt.toISOString()} categorias={cats} imagenes={imgs} inicial={{
        id: p.id, name: p.name, slug: p.slug, shortDescription: p.shortDescription ?? '', description: p.description ?? '', categoryId: p.categoryId,
        brand: p.brand ?? '', sku: p.sku ?? '', price: p.price, compareAtPrice: p.compareAtPrice, stock: p.stock, trackStock: p.trackStock,
        active: p.active, featured: p.featured, isNew: p.isNew, seoTitle: p.seoTitle ?? '', seoDescription: p.seoDescription ?? '',
        options: p.options, variants: vars.map((v) => ({ id: v.id, options: v.options, sku: v.sku ?? '', price: v.price, compareAtPrice: v.compareAtPrice, stock: v.stock, active: v.active })),
      }} />
    </>
  );
}
