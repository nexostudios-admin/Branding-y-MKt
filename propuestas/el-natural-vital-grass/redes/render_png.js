// Exporta cada placa de carruseles.html a PNG 1080x1350: node render_png.js [filtro]
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, 'carruseles.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const ids = await p.$$eval('section.s', s => s.map(x => x.id));
  for (const id of ids) {
    if (process.argv[2] && !id.startsWith(process.argv[2])) continue;
    const [car, n] = [id.slice(0, -3), id.slice(-2)];
    fs.mkdirSync(path.resolve(__dirname, 'png', car), { recursive: true });
    await (await p.$('[id="' + id + '"]')).screenshot({ path: path.resolve(__dirname, 'png', car, n + '.png') });
  }
  await b.close();
})();
