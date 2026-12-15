// Exporta propuesta-isla.html a PDF (1080×1920 por hoja) y una vista JPG por hoja en build/.
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'build'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'propuesta-isla.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.pdf({ path: path.join(out, 'La_Isla_del_Natural_Propuesta_x_Nexo_Social_Media.pdf'), preferCSSPageSize: true, printBackground: true });
  const n = await p.$$eval('section.h', s => s.length);
  for (let i = 0; i < n; i++) { const el = (await p.$$('section.h'))[i]; await el.screenshot({ path: path.join(out, `hoja-${String(i + 1).padStart(2, '0')}.jpg`), quality: 85, type: 'jpeg' }); }
  await b.close(); console.log(n, 'hojas');
})();
