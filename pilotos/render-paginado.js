// Igual que render.js, pero espera a que el paginador de la página termine (window.__paged).
const { chromium } = require('/opt/node-tools/node_modules/playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage();
  p.on('console', m => { if (m.type() === 'warning' || m.type() === 'error') console.log('[página]', m.text()); });
  await p.goto('file://' + process.argv[2], { waitUntil: 'networkidle' });
  await p.waitForFunction(() => window.__paged === true);
  await p.pdf({ path: process.argv[3], width: '100mm', height: '222mm', printBackground: true, preferCSSPageSize: true });
  await b.close();
})();
