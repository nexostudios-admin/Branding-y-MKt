// Exporta cada SVG de 02_LOGOTIPOS a PNG con fondo transparente.
// Uso: node png.js            -> 02_LOGOTIPOS/Versiones_PNG/<nombre>_<ancho>px.png
//      node png.js --sheet F  -> hoja de contacto (control de calidad) en F
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const SRC = path.join(ROOT, '02_LOGOTIPOS');
const OUT = path.join(SRC, 'Versiones_PNG');
const WIDTHS = { default: [600, 1600], Favicon: [32, 180, 512], Avatar_Redes: [400, 1080], Avatar_Redes_Claro: [400, 1080] };

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const files = fs.readdirSync(SRC).filter(f => f.endsWith('.svg')).sort();
  const sheetIdx = process.argv.indexOf('--sheet');
  if (sheetIdx > -1) {
    const cells = files.map(f => {
      const dark = /Negativo|Blanco|Sello_Verde/.test(f);
      return `<figure style="margin:0;background:${dark ? '#172B27' : '#F2F1EB'};padding:24px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:12px;border:1px solid #ccc">
      <div style="width:100%;height:220px;display:flex;align-items:center;justify-content:center">${fs.readFileSync(path.join(SRC, f),'utf8').replace(/width="[\d.]+" height="[\d.]+"/,'style="max-width:100%;max-height:220px;width:auto;height:auto"')}</div><figcaption style="font:12px sans-serif;color:${dark ? '#fff' : '#333'}">${f}</figcaption></figure>`;
    }).join('');
    await page.setViewportSize({ width: 1600, height: 900 });
    await page.setContent(`<body style="margin:0;display:grid;grid-template-columns:repeat(4,1fr);gap:8px;padding:8px;background:#999">${cells}</body>`);
    await page.waitForTimeout(300);
    await page.screenshot({ path: process.argv[sheetIdx + 1], fullPage: true });
    await browser.close();
    return;
  }
  fs.mkdirSync(OUT, { recursive: true });
  for (const f of files) {
    const svg = fs.readFileSync(path.join(SRC, f), 'utf8');
    const m = svg.match(/viewBox="0 0 ([\d.]+) ([\d.]+)"/);
    const [vw, vh] = [parseFloat(m[1]), parseFloat(m[2])];
    const base = f.replace('.svg', '');
    for (const w of WIDTHS[base] || WIDTHS.default) {
      const h = Math.round((w * vh) / vw);
      await page.setViewportSize({ width: w, height: h });
      const html = `<html><body style="margin:0;background:transparent">${svg.replace(/width="[\d.]+" height="[\d.]+"/, `width="${w}" height="${h}"`)}</body></html>`;
      await page.setContent(html);
      await page.screenshot({ path: path.join(OUT, `${base}_${w}px.png`), omitBackground: true, clip: { x: 0, y: 0, width: w, height: h } });
    }
    console.log('  ', base);
  }
  await browser.close();
})();
