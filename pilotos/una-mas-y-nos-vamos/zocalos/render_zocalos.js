// Exporta cada zócalo de zocalos.html como PNG 1920×1080 con transparencia.
// uso: node render_zocalos.js
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(__dirname, 'zocalos.html'));
  await p.addStyleTag({ content: 'body{background:transparent!important}.z{outline:none!important;margin:0!important}' });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  const ids = await p.$$eval('section.z', s => s.map(e => e.id));
  for (const id of ids) {
    await p.locator('#' + id).screenshot({ path: path.join(__dirname, id + '.png'), omitBackground: true });
    console.log(id);
  }
  await b.close();
})();
