// Renderiza las 3 piezas del sorteo Birras León: feed 1080x1350, vivo 1920x1080, historia 1080x1920.
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch();
  for (const [f, w, h, nom] of [['feed', 1080, 1350, 'Feed_Sorteo_BirrasLeon_1080x1350.png'], ['vivo', 1920, 1080, 'Vivo_Sorteo_BirrasLeon_1920x1080.png'], ['hist', 1080, 1920, 'Historia_Sorteo_BirrasLeon_1080x1920.png']]) {
    const p = await b.newPage({ viewport: { width: w, height: h } });
    await p.goto('file://' + path.join(__dirname, 'pieza.html') + '#' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    await p.screenshot({ path: path.join(__dirname, nom) }); console.log(nom);
  }
  await b.close();
})();
