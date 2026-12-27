// Flyer de Tragos El Negro para el 27/12: feed 1080x1350 e historia 1080x1920. Uso: node flyer.js
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch();
  for (const [f, h, n] of [['feed', 1350, 'Feed_1080x1350'], ['hist', 1920, 'Historia_1080x1920']]) {
    const p = await b.newPage({ viewport: { width: 1080, height: h } });
    await p.goto('file://' + path.join(__dirname, 'flyer.html') + '?f=' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    const N = `Flyer_TragosElNegro_TercerTiempo_${n}.png`; await p.screenshot({ path: path.join(__dirname, N) }); console.log(N); await p.close() }
  await b.close() })();
