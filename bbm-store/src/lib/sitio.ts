/** URL pública del sitio (sin barra final): la configurada, o la que asigna Vercel, o localhost en desarrollo. */
export const URL_SITIO = (
  process.env.NEXT_PUBLIC_SITE_URL ||
  (process.env.VERCEL_PROJECT_PRODUCTION_URL ? `https://${process.env.VERCEL_PROJECT_PRODUCTION_URL}` : '') ||
  'http://localhost:3000'
).replace(/\/$/, '');
