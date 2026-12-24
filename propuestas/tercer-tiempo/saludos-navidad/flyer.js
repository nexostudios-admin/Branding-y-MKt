// Flyers estáticos: feed 1080x1350 e historia 1080x1920 de Nochebuena y Navidad. Uso: node flyer.js
const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch();
  for (const P of ['nochebuena', 'navidad']) for (const [F, h, n] of [['feed', 1350, 'Feed_1080x1350'], ['hist', 1920, 'Historia_1080x1920']]) {
    const p = await b.newPage({ viewport: { width: 1080, height: h } });
    await p.goto('file://' + path.join(__dirname, 'flyer.html') + '?flyer=' + F + '#' + P); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.evaluate(() => document.getAnimations().forEach(a => { a.pause(); a.currentTime = 1800 + 2400 }));
    const N = `Flyer_${P === 'navidad' ? 'Navidad' : 'Nochebuena'}_TercerTiempo_${n}.png`;
    await p.screenshot({ path: path.join(__dirname, N) }); console.log(N); await p.close() }
  await b.close() })();
