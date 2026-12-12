// Exporta build/guia.html (A3 apaisado) a PDF y una vista JPG por página.
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'build', 'guia.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  await p.pdf({ path: path.join(__dirname, 'build', 'out', 'Guia_de_impresion_El_Natural.pdf'), preferCSSPageSize: true, printBackground: true });
  await b.close();
})();
