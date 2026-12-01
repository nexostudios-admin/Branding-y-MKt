// Uso: node render.js pagina.html salida.pdf [carpeta-png]
// Genera el PDF (1080×1920 por página) y, opcionalmente, un PNG por página para revisar.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.resolve(process.argv[2]), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  // Avisa si el contenido de alguna página pisa el pie
  const over = await p.evaluate(() => [...document.querySelectorAll('.pag')].map((s, i) => {
    const r = s.getBoundingClientRect();
    const pie = s.querySelector('.pie').getBoundingClientRect();
    let max = 0;
    s.querySelectorAll('*').forEach(e => {
      if (e.closest('.pie') || e.closest('.top') || e.classList.contains('anillo') || e.classList.contains('sol-deco')) return;
      const q = e.getBoundingClientRect();
      if (q.height) max = Math.max(max, q.bottom - r.top);
    });
    return { pag: i + 1, contenidoHasta: Math.round(max), pie: Math.round(pie.top - r.top) };
  }).filter(x => x.contenidoHasta > x.pie - 10));
  if (over.length) console.log('DESBORDE', JSON.stringify(over));
  await p.pdf({ path: process.argv[3], printBackground: true, preferCSSPageSize: true });
  if (process.argv[4]) {
    const secs = await p.$$('.pag');
    for (let i = 0; i < secs.length; i++) await secs[i].screenshot({ path: path.join(process.argv[4], `p${i + 1}.png`) });
  }
  await b.close();
})();
