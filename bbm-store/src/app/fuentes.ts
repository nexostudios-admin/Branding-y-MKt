import localFont from 'next/font/local';

export const fuenteMarca = localFont({
  src: [
    { path: '../fonts/montserrat-latin-600-normal.woff2', weight: '600' },
    { path: '../fonts/montserrat-latin-700-normal.woff2', weight: '700' },
    { path: '../fonts/montserrat-latin-800-normal.woff2', weight: '800' },
    { path: '../fonts/montserrat-latin-900-normal.woff2', weight: '900' },
  ],
  variable: '--fuente-marca',
  display: 'swap',
});

export const fuenteTexto = localFont({
  src: '../fonts/inter.woff2',
  variable: '--fuente-texto',
  weight: '100 900',
  display: 'swap',
});
