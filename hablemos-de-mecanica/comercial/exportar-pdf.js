// Pasa la propuesta comercial (comercial.html, páginas de 1920×1080) a PDF.
// Uso: node comercial/exportar-pdf.js
const path = require('path'), { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(__dirname, 'comercial.html'), { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  const sal = path.join(__dirname, 'Hablemos_de_Mecanica_propuesta_comercial.pdf');
  await p.pdf({ path: sal, width: '1920px', height: '1080px', printBackground: true, preferCSSPageSize: true });
  for (let i = 0; i < 7; i++) { await p.evaluate(i => window.scrollTo(0, i * 1080), i); await p.screenshot({ path: `/tmp/claude-0/s/951117578582/scratchpad/c${i + 1}.png` }); }
  await b.close(); console.log('listo', sal);
})();
