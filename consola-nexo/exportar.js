// Exporta los PNG transparentes 1920×1080 (respaldo para cargar en vMix como imagen) y la vista previa.
// Uso: python3 build.py && node exportar.js
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const aqui = __dirname;
const slug = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(aqui, 'Nexo_consola_zocalos.html') + '#png');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(1000);
  const salida = path.join(aqui, 'png'); fs.rmSync(salida, { recursive: true, force: true }); fs.mkdirSync(salida, { recursive: true });
  const toma = async (nombre, o, dir = salida) => { await p.evaluate(o => { window.__preparar(Object.assign({ entrada: true }, o)); window.__t(o.t || 3000); }, o); await p.waitForTimeout(150); await p.screenshot({ path: path.join(dir, nombre), omitBackground: !o.previa }); };
  const T = await p.evaluate(() => window.__textos());
  await toma('mosca.png', { mosca: true, vivo: true });
  await toma('mosca-sin-cartel.png', { mosca: true, vivo: false });
  for (let i = 0; i < T.personas.length; i++) await toma(`persona-${i + 1}-${slug(T.personas[i].nom)}.png`, { capa: { t: 'p', i } });
  for (let i = 0; i < T.piezas.length; i++) await toma(`pieza-${i + 1}-${slug(T.piezas[i].nom)}.png`, { capa: { t: 'i', i } });
  for (let i = 0; i < T.sponsors.length; i++) await toma(`sponsor-${i + 1}-${slug(T.sponsors[i].nom)}.png`, { capa: { t: 's', i } });
  for (let i = 0; i < T.ctas.length; i++) await toma(`cartel-${i + 1}-${slug(T.ctas[i].tag || T.ctas[i].tit).slice(0, 30)}.png`, { capa: { t: 'c', i } });
  await toma('redes-me-gusta-seguinos-suscribite.png', { capa: { t: 'r', i: 0 }, t: 8000 });
  await toma('zocalo-libre.png', { capa: { t: 'x', i: 0 } });
  await toma('vista-previa.png', { mosca: true, vivo: true, rot: true, cont: true, vistas: 1234, capa: { t: 'p', i: 0 }, previa: 'estudio' }, aqui);
  await b.close();
  console.log('PNG listos en', salida);
})();
