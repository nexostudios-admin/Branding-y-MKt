// Exporta los PNG transparentes 1920×1080 y la vista previa.
// Uso: node exportar.js [css con las fuentes, si la compu no tiene internet]
const path = require('path'), fs = require('fs');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const aqui = __dirname;
const slug = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(aqui, 'Hablemos_de_Mecanica_grafica.html') + '#png');
  if (process.argv[2]) await p.addStyleTag({ path: process.argv[2] });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(800);
  const salida = path.join(aqui, 'png'); fs.rmSync(salida, { recursive: true, force: true }); fs.mkdirSync(salida, { recursive: true });
  const toma = async (nombre, o) => { await p.evaluate(o => { window.__preparar(Object.assign({ entrada: true }, o)); window.__t(o.t || 3000); }, o); await p.waitForTimeout(100); await p.screenshot({ path: path.join(salida, nombre), omitBackground: true }); };
  const T = await p.evaluate(() => window.__textos());
  await toma('mosca.png', { mosca: true, vivo: true });
  await toma('mosca-sin-cartel.png', { mosca: true, vivo: false });
  await toma('contador-ejemplo-1234.png', { cont: true, vistas: 1234 });
  for (let i = 0; i < T.personas.length; i++) await toma(`panelista-${i + 1}-${slug(T.personas[i].nom)}.png`, { capa: { t: 'p', i } });
  for (let i = 0; i < T.sponsors.length; i++) await toma(`sponsor-${i + 1}-${slug(T.sponsors[i].nom)}.png`, { capa: { t: 's', i } });
  await toma('redes-me-gusta-seguinos-suscribite.png', { capa: { t: 'r', i: 0 }, t: 8000 });
  for (let i = 0; i < T.ctas.length; i++) await toma(`cartel-${i + 1}-${slug(T.ctas[i].tag || T.ctas[i].tit).slice(0, 30)}.png`, { capa: { t: 'c', i } });
  // Vista previa: todo junto sobre el fondo de taller
  await toma('_vista-previa.png', { mosca: true, vivo: true, rot: true, cont: true, vistas: 1234, capa: { t: 'c', i: 0 }, previa: 'taller' });
  fs.renameSync(path.join(salida, '_vista-previa.png'), path.join(aqui, '_vista-previa.png'));
  await b.close();
  console.log('PNG listos en', salida);
})();
