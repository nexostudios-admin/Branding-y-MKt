const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch({ proxy: { server: process.env.HTTPS_PROXY, bypass: 'localhost,127.0.0.1' } });
  const p = await (await b.newContext({ viewport: { width: 1080, height: 1920 }, ignoreHTTPSErrors: true })).newPage();
  await p.goto('http://127.0.0.1:8790/escena.html'); await p.evaluate(() => window.listo);
  await p.evaluate(() => { render(23.2); document.querySelectorAll('.t').forEach(e => e.style.display = 'none'); document.getElementById('g').style.display='none'; });
  await p.screenshot({ path: 'fondo_flyer.png' }); await b.close();
})();
