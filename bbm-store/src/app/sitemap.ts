import type { MetadataRoute } from 'next';
import { and, eq } from 'drizzle-orm';
import { db, schema } from '@/db';

export const dynamic = 'force-dynamic';
export const revalidate = 3600;

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const sitio = process.env.NEXT_PUBLIC_SITE_URL || 'http://localhost:3000';
  const [prods, cats] = await Promise.all([
    db.select({ slug: schema.products.slug, updatedAt: schema.products.updatedAt }).from(schema.products).where(and(eq(schema.products.active, true), eq(schema.products.isDemo, false))),
    db.select({ slug: schema.categories.slug }).from(schema.categories).where(eq(schema.categories.active, true)),
  ]);
  return [
    { url: sitio, changeFrequency: 'daily', priority: 1 },
    { url: `${sitio}/catalogo`, changeFrequency: 'daily', priority: 0.9 },
    { url: `${sitio}/ofertas`, changeFrequency: 'daily', priority: 0.8 },
    { url: `${sitio}/novedades`, changeFrequency: 'daily', priority: 0.8 },
    ...cats.map((c) => ({ url: `${sitio}/categoria/${c.slug}`, changeFrequency: 'weekly' as const, priority: 0.8 })),
    ...prods.map((p) => ({ url: `${sitio}/producto/${p.slug}`, lastModified: p.updatedAt, changeFrequency: 'weekly' as const, priority: 0.7 })),
  ];
}
