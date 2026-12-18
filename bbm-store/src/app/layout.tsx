import { URL_SITIO } from '@/lib/sitio';
import type { Metadata, Viewport } from 'next';
import { fuenteMarca, fuenteTexto } from './fuentes';
import './globals.css';

const sitio = URL_SITIO;

export const metadata: Metadata = {
  metadataBase: new URL(sitio),
  title: { default: 'BBM STORE · Bazar, blanquería, mueblería e indumentaria', template: '%s · BBM STORE' },
  description: 'Tienda online de bazar, blanquería, mueblería, electrodomésticos, indumentaria y bicicletas. Comprá online y confirmá tu pedido por WhatsApp.',
  icons: { icon: '/marca/favicon.png', apple: '/marca/isotipo-azul.png' },
  openGraph: {
    type: 'website', locale: 'es_AR', siteName: 'BBM STORE', url: '/',
    title: 'BBM STORE · Todo para tu casa y tu estilo',
    description: 'Bazar, blanquería, mueblería, electrodomésticos, indumentaria y bicicletas. Armá tu pedido y confirmalo por WhatsApp.',
    images: [{ url: '/marca/compartir.png', width: 1200, height: 630, alt: 'BBM STORE' }],
  },
  twitter: { card: 'summary_large_image', images: ['/marca/compartir.png'] },
};

export const viewport: Viewport = { themeColor: '#1534c8', width: 'device-width', initialScale: 1, viewportFit: 'cover' };

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es-AR" className={`${fuenteMarca.variable} ${fuenteTexto.variable}`}>
      <body>{children}</body>
    </html>
  );
}
