// Arma las dos salidas desde la misma fuente:
//   public/oficina/index.html  la web (nexostudios.com.ar)
//   claude/index.html          la versión que vive como artifact de Claude
import { createHash } from 'node:crypto';
import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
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
<meta name="robots" content="noindex, nofollow">`));
