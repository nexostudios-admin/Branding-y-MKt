// Exporta build/*.html a PDF vectorial (RGB) y PNG 300 dpi. Uso: node render.js [filtro]
// Después: python3 empaquetar.py (CMYK con Ghostscript y armado de carpetas).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const B = path.join(__dirname, 'build');
const docs = JSON.parse(fs.readFileSync(path.join(B, 'docs.json')));
const filtro = process.argv[2] || '';
const MM = 96 / 25.4;

(async () => {
  const b = await chromium.launch();
  for (const d of docs.filter(d => d.nombre.includes(filtro))) {
    const dir = path.join(B, 'out', d.carpeta);
    fs.mkdirSync(dir, { recursive: true });
    const ctx = await b.newContext({ viewport: { width: Math.ceil(d.w * MM) + 4, height: Math.ceil(d.h * MM) + 4 }, deviceScaleFactor: 300 / 96 });
    const p = await ctx.newPage();
    await p.goto('file://' + path.join(B, d.html));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(150);
    await p.pdf({ path: path.join(dir, d.nombre + '.pdf'), preferCSSPageSize: true, printBackground: true });
    const [sel, n] = d.png[0];
    const els = await p.$$(sel);
    for (let i = 0; i < Math.min(n, els.length); i++) {
      const suf = n > 1 ? `_${i === 0 ? 'frente' : 'dorso'}` : '';
      await els[i].screenshot({ path: path.join(dir, `${d.nombre}${suf}.png`), omitBackground: d.transparente });
    }
    await ctx.close();
    process.stdout.write('.');
  }
  await b.close();
  console.log(' ok');
})();
