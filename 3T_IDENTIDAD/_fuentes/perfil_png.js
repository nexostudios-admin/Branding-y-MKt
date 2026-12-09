// Exporta las fotos de perfil de 03_RECURSOS/Redes a PNG (1080 y 640 px).
// Uso: node perfil_png.js [--preview ARCHIVO]  (vista previa con recorte circular)
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const DIR = path.resolve(__dirname, '../03_RECURSOS/Redes');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  const files = fs.readdirSync(DIR).filter(f => f.startsWith('Perfil_') && f.endsWith('.svg')).sort();
  for (const f of files) {
    const svg = fs.readFileSync(path.join(DIR, f), 'utf8');
    for (const w of [1080, 640]) {
      await page.setViewportSize({ width: w, height: w });
      await page.setContent(`<body style="margin:0">${svg.replace(/width="\d+" height="\d+"/, `width="${w}" height="${w}"`)}</body>`);
      await page.screenshot({ path: path.join(DIR, f.replace('.svg', `_${w}px.png`)) });
    }
  }
  const i = process.argv.indexOf('--preview');
  if (i > -1) {
    const cells = files.map(f => { const s = fs.readFileSync(path.join(DIR, f), 'utf8').replace(/width="\d+" height="\d+"/, 'width="420" height="420"');
      const sm = s.replace('width="420" height="420"', 'width="56" height="56"');
      return `<div style="display:flex;gap:30px;align-items:center"><div style="border-radius:50%;overflow:hidden;width:420px;height:420px">${s}</div>
      <div style="display:flex;align-items:center;gap:14px;background:#fff;padding:12px 18px;width:360px;font:16px sans-serif"><div style="border-radius:50%;overflow:hidden;width:56px;height:56px">${sm}</div><div><b>Juan Pablo Cucci</b><br><span style="color:#667">Hola, ¿en qué te ayudo?</span></div></div></div>`; }).join('');
    await page.setViewportSize({ width: 900, height: 920 });
    await page.setContent(`<body style="margin:0;padding:20px;background:#ECE5DD;display:grid;gap:20px">${cells}</body>`);
    await page.screenshot({ path: process.argv[i + 1], fullPage: true });
  }
  await browser.close();
})();
