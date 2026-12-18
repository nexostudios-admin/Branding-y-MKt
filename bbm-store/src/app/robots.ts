import { URL_SITIO } from '@/lib/sitio';
import type { MetadataRoute } from 'next';

export default function robots(): MetadataRoute.Robots {
  const sitio = URL_SITIO;
  return {
    rules: [{ userAgent: '*', allow: '/', disallow: ['/admin', '/api', '/checkout', '/carrito', '/pedido', '/cuenta', '/favoritos', '/vendedores'] }],
    sitemap: `${sitio}/sitemap.xml`,
  };
}
