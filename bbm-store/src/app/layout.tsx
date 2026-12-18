import { URL_SITIO } from '@/lib/sitio';
import type { Metadata, Viewport } from 'next';
import { fuenteMarca, fuenteTexto } from './fuentes';
import './globals.css';

const sitio = URL_SITIO;

export const metadata: Metadata = {
  metadataBase: new URL(sitio),
  title: { default: 'BBM STORE · Bazar, blanquería, mueblería e indumentaria', template: '%s · BBM STORE' },
  description: 'Tienda online de bazar, blanquería, mueblería, electrodomésticos e indumentaria. Comprá online y confirmá tu pedido por WhatsApp.',
  icons: { icon: '/marca/favicon.png', apple: '/marca/isotipo-azul.png' },
  openGraph: { type: 'website', locale: 'es_AR', siteName: 'BBM STORE', images: ['/marca/logo-azul.png'] },
};

export const viewport: Viewport = { themeColor: '#1534c8', width: 'device-width', initialScale: 1, viewportFit: 'cover' };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es-AR" className={`${fuenteMarca.variable} ${fuenteTexto.variable}`}>
      <body>{children}</body>
    </html>
  );
}
