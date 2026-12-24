const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY, bypass: 'localhost,127.0.0.1' } });
  const p = await (await b.newContext({ viewport: { width: 1080, height: 3300 }, ignoreHTTPSErrors: true })).newPage();
  await p.goto('http://127.0.0.1:8790/flyer.html'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  await (await p.$('#feed')).screenshot({ path: 'Nexo_Navidad_flyer_feed.png' });
  await (await p.$('#hist')).screenshot({ path: 'Nexo_Navidad_flyer_historia.png' });
  await b.close();
})();
