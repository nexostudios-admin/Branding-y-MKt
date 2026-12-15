// node render.js <archivo.html> [filtro]  ·  exporta cada <section data-out> a out/<ruta>.png
// Logos a 2x con fondo transparente; el resto a 1x. Si el body tiene data-pdf, también genera el PDF.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const file = path.resolve(__dirname, process.argv[2] || 'piezas.html'), filtro = process.argv[3] || '';
  const b = await chromium.launch();
  for (const dsf of [1, 2]) {
    const p = await b.newPage({ viewport: { width: 1200, height: 1200 }, deviceScaleFactor: dsf });
    await p.goto('file://' + file, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    if (dsf === 1) {
      const pdf = await p.$eval('body', e => e.dataset.pdf || '');
      if (pdf) { const d = path.resolve(__dirname, 'out', pdf); fs.mkdirSync(path.dirname(d), { recursive: true });
        await p.pdf({ path: d, preferCSSPageSize: true, printBackground: true }); }
    }
    await p.evaluate(() => document.querySelectorAll('[data-out]').forEach(e => { if (e.parentElement) { e.parentElement.style.transform = 'none'; e.parentElement.style.margin = '0'; } }));
    const secs = await p.$$('[data-out]');
    for (const s of secs) {
      const out = await s.getAttribute('data-out'), tr = (await s.getAttribute('data-tr')) === '1';
      if (!out.includes(filtro)) continue;
      if ((out.startsWith('01 Logo') ? 2 : 1) !== dsf) continue;
      const dest = path.resolve(__dirname, 'out', out); fs.mkdirSync(path.dirname(dest), { recursive: true });
      await s.screenshot({ path: dest, omitBackground: tr });
    }
    await p.close();
  }
  await b.close();
})();
