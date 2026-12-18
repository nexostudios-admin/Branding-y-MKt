import { URL_SITIO } from '@/lib/sitio';
import type { Metadata } from 'next';
import Link from 'next/link';
import { notFound } from 'next/navigation';
import { Icono } from '@/components/ui/Icono';
import { Galeria } from '@/components/tienda/Galeria';
import { SelectorCompra } from '@/components/tienda/SelectorCompra';
import { Seccion } from '@/components/tienda/Seccion';
import { ContadorVista } from '@/components/tienda/ContadorVista';
import { productoPorSlug, relacionados } from '@/lib/servidor/catalogo';
import { leerAjustes } from '@/lib/servidor/ajustes';
import { linkWhatsApp } from '@/lib/ajustes';
import { porcentajeOff } from '@/lib/formato';

type P = { params: Promise<{ slug: string }> };

export async function generateMetadata({ params }: P): Promise<Metadata> {
  const r = await productoPorSlug((await params).slug);
  if (!r) return { title: 'Producto no encontrado' };
  const { producto: p, imagenes } = r;
  const desc = p.seoDescription || p.shortDescription || p.description?.slice(0, 160) || `${p.name} en BBM STORE.`;
  return {
    title: p.seoTitle || p.name, description: desc,
    alternates: { canonical: `/producto/${p.slug}` },
    openGraph: { title: p.name, description: desc, type: 'website', images: imagenes.length ? imagenes.slice(0, 1).map((i) => i.url) : [{ url: '/marca/compartir.png', width: 1200, height: 630 }] },
    robots: p.isDemo ? { index: false, follow: false } : undefined,
  };
}

export default async function Producto({ params }: P) {
  const { slug } = await params;
  const r = await productoPorSlug(slug);
  if (!r) notFound();
  const { producto: p, imagenes, variantes, categoria, padre } = r;
  const [rel, ajustes] = await Promise.all([relacionados(p.id, p.categoryId, padre?.id ?? null), leerAjustes()]);
  const sitio = URL_SITIO;
  const stockTotal = variantes.length ? variantes.reduce((s, v) => s + Math.max(0, v.stock), 0) : p.stock;
  const disponible = !p.trackStock || stockTotal > 0;
  const precios = variantes.length ? variantes.map((v) => v.price || p.price) : [p.price];
  const conPrecio = ajustes.mostrarPrecios && precios.every((x) => x > 0);
  const off = conPrecio ? porcentajeOff(p.price, p.compareAtPrice) : 0;

  const ld = {
    '@context': 'https://schema.org', '@type': 'Product', name: p.name, sku: p.sku || undefined, brand: p.brand ? { '@type': 'Brand', name: p.brand } : undefined,
    description: p.shortDescription || p.description || undefined, image: imagenes.map((i) => i.url.startsWith('http') ? i.url : sitio + i.url), category: categoria?.name,
    offers: conPrecio ? {
      '@type': 'AggregateOffer', priceCurrency: 'ARS', lowPrice: Math.min(...precios), highPrice: Math.max(...precios), offerCount: Math.max(1, variantes.length),
      availability: disponible ? 'https://schema.org/InStock' : 'https://schema.org/OutOfStock', url: `${sitio}/producto/${p.slug}`,
    } : undefined,
  };
  const migas = [padre, categoria].filter(Boolean) as { name: string; slug: string }[];

  return (
    <>
      <div className="contenedor pt-5 sm:pt-8">
        <nav aria-label="Ruta" className="flex flex-wrap items-center gap-1.5 text-[13px] text-suave">
          <Link href="/" className="hover:text-tinta">Inicio</Link>
          {migas.map((m) => <span key={m.slug} className="flex items-center gap-1.5"><Icono nombre="derecha" className="size-3.5" /><Link href={`/categoria/${m.slug}`} className="hover:text-tinta">{m.name}</Link></span>)}
        </nav>
        {p.isDemo && (
          <p className="mt-4 flex items-center gap-2 rounded-xl bg-amber-50 px-4 py-3 text-sm text-amber-900 ring-1 ring-amber-200">
            <Icono nombre="info" className="size-5 shrink-0" />Producto de demostración para probar la tienda. No está a la venta.
          </p>
        )}
        <div className="mt-5 grid gap-8 lg:mt-8 lg:grid-cols-[1.15fr_1fr] lg:gap-14">
          <div className="relative">
            <Galeria imagenes={imagenes.map((i) => ({ url: i.url, alt: i.alt }))} nombre={p.name} />
            <div className="pointer-events-none absolute left-3 top-3 flex flex-col gap-1.5 lg:left-[100px]">
              {off > 0 && <span className="rounded-lg bg-oferta px-2.5 py-1 text-xs font-bold text-white">-{off}% OFF</span>}
              {p.isNew && <span className="rounded-lg bg-marca-600 px-2.5 py-1 text-xs font-bold text-white">Nuevo</span>}
            </div>
          </div>
          <div className="lg:sticky lg:top-[150px] lg:self-start">
            {categoria && <Link href={`/categoria/${categoria.slug}`} className="text-xs font-semibold uppercase tracking-[.14em] text-marca-700">{categoria.name}</Link>}
            <h1 className="mt-2 font-display text-[26px] font-bold leading-tight tracking-tight sm:text-[32px]">{p.name}</h1>
            {p.brand && <p className="mt-1 text-sm text-suave">Marca: {p.brand}</p>}
            {p.shortDescription && <p className="mt-3 text-[15px] leading-relaxed text-texto">{p.shortDescription}</p>}
            <div className="mt-6">
              <SelectorCompra
                producto={{ id: p.id, slug: p.slug, name: p.name, price: p.price, compareAtPrice: p.compareAtPrice, stock: p.stock, trackStock: p.trackStock, options: p.options }}
                variantes={variantes.map((v) => ({ id: v.id, options: v.options, title: v.title, price: v.price, compareAtPrice: v.compareAtPrice, stock: v.stock }))}
                imagen={imagenes[0]?.url ?? null} umbral={ajustes.umbralStockBajo} />
            </div>
            <ul className="mt-7 divide-y divide-linea rounded-2xl ring-1 ring-linea">
              <li className="flex gap-3 p-4 text-sm"><Icono nombre="whatsapp" className="size-5 shrink-0 text-whatsapp" /><span><b className="font-semibold">Confirmás tu pedido por WhatsApp.</b> <span className="text-texto">Te respondemos para coordinar el pago y la entrega.</span></span></li>
              {ajustes.metodosEntrega.filter((m) => m.activo).map((m) => (
                <li key={m.id} className="flex gap-3 p-4 text-sm"><Icono nombre={m.requiereDireccion ? 'camion' : 'ubicacion'} className="size-5 shrink-0 text-marca-600" /><span><b className="font-semibold">{m.nombre}.</b> <span className="text-texto">{m.descripcion}</span></span></li>
              ))}
            </ul>
            {ajustes.whatsapp && (
              <a href={linkWhatsApp(ajustes.whatsapp, `¡Hola BBM STORE! Quiero consultar por: ${p.name} (${sitio}/producto/${p.slug})`)} target="_blank" rel="noopener noreferrer" className="mt-4 inline-flex items-center gap-2 text-sm font-semibold text-whatsapp hover:underline">
                <Icono nombre="whatsapp" className="size-5" />¿Tenés dudas? Consultanos por este producto
              </a>
            )}
          </div>
        </div>

        {p.description && (
          <section className="mt-14 max-w-3xl border-t border-linea pt-10" aria-labelledby="t-desc">
            <h2 id="t-desc" className="titulo-seccion">Descripción</h2>
            <div className="mt-4 whitespace-pre-line text-[15px] leading-relaxed text-texto">{p.description}</div>
          </section>
        )}
      </div>
      <Seccion titulo="También te puede interesar" items={rel} umbral={ajustes.umbralStockBajo} href={categoria ? `/categoria/${categoria.slug}` : undefined} />
      <ContadorVista id={p.id} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(ld) }} />
    </>
  );
}
