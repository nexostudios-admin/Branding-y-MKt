// Exporta plan.html a PDF vertical (1080×1920) y una vista JPG por hoja en build/.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const out = path.join(__dirname, 'build'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto('file://' + path.join(__dirname, 'plan.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  await p.pdf({ path: path.join(out, 'Plan_de_contenido_2027_El_Natural_x_Nexo_Social_Media.pdf'), preferCSSPageSize: true, printBackground: true });
  const s = await p.$$('section.h');
  for (let i = 0; i < s.length; i++) await s[i].screenshot({ path: path.join(out, `hoja-${String(i + 1).padStart(2, '0')}.jpg`), type: 'jpeg', quality: 80 });
  await b.close(); console.log(s.length, 'hojas');
})();
