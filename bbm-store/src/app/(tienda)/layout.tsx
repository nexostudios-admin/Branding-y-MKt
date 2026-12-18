import { leerAjustes } from '@/lib/servidor/ajustes';
import { leerCategorias } from '@/lib/servidor/catalogo';
import { Cabecera } from '@/components/tienda/Cabecera';
import { Pie } from '@/components/tienda/Pie';
import { PanelCarrito } from '@/components/tienda/PanelCarrito';
import { NavegacionMovil } from '@/components/tienda/AccionesCabecera';
import { WhatsAppFlotante } from '@/components/tienda/WhatsAppFlotante';
import { Analitica } from '@/components/tienda/Analitica';
import { ProveedorPrecios } from '@/components/tienda/ModoPrecios';

export const dynamic = 'force-dynamic';

export default async function LayoutTienda({ children }: { children: React.ReactNode }) {
  const [ajustes, categorias] = await Promise.all([leerAjustes(), leerCategorias()]);
  const sitio = process.env.NEXT_PUBLIC_SITE_URL || 'http://localhost:3000';
  const org = {
    '@context': 'https://schema.org', '@type': 'Store', name: ajustes.nombreTienda, url: sitio, logo: `${sitio}/marca/logo-azul.png`,
    ...(ajustes.telefonoVisible ? { telephone: ajustes.telefonoVisible } : {}),
    sameAs: [ajustes.instagram, ajustes.facebook, ajustes.tiktok].filter(Boolean),
  };
  return (
    <ProveedorPrecios mostrar={ajustes.mostrarPrecios}>
      <a href="#contenido" className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-[100] focus:rounded-lg focus:bg-white focus:px-4 focus:py-2 focus:shadow">Saltar al contenido</a>
      <Cabecera categorias={categorias} ajustes={ajustes} />
      <main id="contenido" className="min-h-[60vh] pb-20 md:pb-0">{children}</main>
      <Pie ajustes={ajustes} categorias={categorias} />
      <div className="h-16 md:hidden" />
      <NavegacionMovil />
      <PanelCarrito />
      <WhatsAppFlotante numero={ajustes.whatsapp} />
      <Analitica ga={ajustes.googleAnalyticsId} pixel={ajustes.metaPixelId} />
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(org) }} />
    </ProveedorPrecios>
  );
}
