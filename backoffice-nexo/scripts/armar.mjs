// Arma las dos salidas desde la misma fuente:
//   public/oficina/index.html  la web (nexostudios.com.ar)
//   claude/index.html          la versión que vive como artifact de Claude
import { createHash } from 'node:crypto';
import { copyFileSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
const raiz = new URL('../', import.meta.url);
const leer = (f) => readFileSync(new URL(f, raiz), 'utf8');
const app = leer('app.js').replace('/*LOGOS*/{}', () => leer('logos.json').trim());
const armar = (js, cabeza) =>
  leer('fuente.html').replace('<!--CABEZA-->', () => cabeza).replace('/*ESTILO*/', () => leer('estilo.css')).replace('/*APP*/', () => js);
const guardar = (dir, html) => {
  mkdirSync(new URL(dir, raiz), { recursive: true });
  writeFileSync(new URL(dir + 'index.html', raiz), html);
  console.log(dir + 'index.html', Math.round(html.length / 1024), 'KB');
};
guardar('claude/', armar(app, ''));
const js = leer('web.js') + app;
const hash = createHash('sha256').update('\n' + js + '\n').digest('base64');
guardar('public/oficina/', armar(js,
  `<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'sha256-${hash}'; style-src 'unsafe-inline' https://fonts.googleapis.com; font-src https://fonts.gstatic.com; img-src data: blob:; connect-src 'self'; form-action 'none'; base-uri 'none'">
<meta name="robots" content="noindex, nofollow">
<meta name="description" content="Oficina central de NEXO Studios">
<meta property="og:type" content="website">
<meta property="og:site_name" content="NEXO Studios">
<meta property="og:title" content="NEXO, conectamos ideas">
<meta property="og:description" content="Oficina central de NEXO Studios">
<meta property="og:url" content="https://oficina.nexostudios.com.ar/oficina">
<meta property="og:image" content="https://oficina.nexostudios.com.ar/oficina/previa.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="es_AR">
<meta name="twitter:card" content="summary_large_image">`));
copyFileSync(new URL('previa.png', raiz), new URL('public/oficina/previa.png', raiz)); // la que muestra WhatsApp al pegar el link
