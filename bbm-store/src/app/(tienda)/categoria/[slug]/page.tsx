import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { VistaCatalogo } from '@/components/tienda/VistaCatalogo';
import { categoriaPorSlug } from '@/lib/servidor/catalogo';
import type { Params } from '@/lib/parametros';

type P = { params: Promise<{ slug: string }>; searchParams: Promise<Params> };

export async function generateMetadata({ params }: P): Promise<Metadata> {
  const r = await categoriaPorSlug((await params).slug);
  if (!r) return {};
  const nombre = r.padre ? `${r.categoria.name} · ${r.padre.name}` : r.categoria.name;
  const desc = r.categoria.seoDescription || r.categoria.description || `Comprá ${r.categoria.name.toLowerCase()} en BBM STORE. Confirmá tu pedido por WhatsApp.`;
  return {
    title: r.categoria.seoTitle || nombre, description: desc,
    alternates: { canonical: `/categoria/${r.categoria.slug}` },
    openGraph: { title: nombre, description: desc, images: [r.categoria.imageUrl || { url: '/marca/compartir.png', width: 1200, height: 630, alt: 'BBM STORE' }] },
  };
}

export default async function Categoria({ params, searchParams }: P) {
  const [{ slug }, sp] = await Promise.all([params, searchParams]);
  const r = await categoriaPorSlug(slug);
  if (!r) notFound();
  const ids = r.padre ? [r.categoria.id] : [r.raiz.id, ...r.raiz.hijos.map((h) => h.id)];
  const subcategorias = [
    { nombre: `Todo ${r.raiz.name}`, href: `/categoria/${r.raiz.slug}`, activa: !r.padre },
    ...r.raiz.hijos.map((h) => ({ nombre: h.name, href: `/categoria/${h.slug}`, activa: h.id === r.categoria.id })),
  ];
  return (
    <VistaCatalogo base={`/categoria/${slug}`} sp={sp} fijos={{ categoriaIds: ids }} titulo={r.categoria.name}
      descripcion={r.categoria.description}
      migas={r.padre ? [{ nombre: r.padre.name, href: `/categoria/${r.padre.slug}` }, { nombre: r.categoria.name }] : [{ nombre: r.categoria.name }]}
      subcategorias={subcategorias} />
  );
}
