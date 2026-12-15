// Exporta cada versión de vec.json a out/01 Logo/Vectores: PDF vectorial (texto embebido), SVG con el texto en curvas
// (pdftocairo) y PNG transparente de 2000 px de ancho.
const { chromium } = require('/opt/node-tools/node_modules/playwright');
const fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
(async () => {
  const V = JSON.parse(fs.readFileSync(path.join(__dirname, 'vec.json')));
  const css = fs.readFileSync(path.join(__dirname, 'piezas.html'), 'utf8').match(/<style>([\s\S]*?)<\/style>/)[1];
  const out = path.join(__dirname, 'out', '01 Logo', 'Vectores'); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch(); const p = await b.newPage({ deviceScaleFactor: 1 });
  for (const v of V) {
    const [, , w, h] = v.vb.split(' ').map(Number); const W = 1000, H = Math.round(W * h / w);
    await p.setViewportSize({ width: W, height: H });
    const html = `<!doctype html><html><head><meta charset="utf-8"><style>${css} html,body{margin:0;background:transparent} @page{size:${W}px ${H}px;margin:0}</style></head><body><svg xmlns="http://www.w3.org/2000/svg" viewBox="${v.vb}" width="${W}" height="${H}" style="display:block;overflow:visible">${v.svg}</svg></body></html>`;
    fs.writeFileSync(path.join(__dirname, 'tmp.html'), html);
    await p.goto('file://' + path.join(__dirname, 'tmp.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(150);
    const pdf = path.join(out, `la-isla-${v.nombre}.pdf`);
    await p.pdf({ path: pdf, width: `${W}px`, height: `${H}px`, printBackground: true, pageRanges: '1' });
    execFileSync('pdftocairo', ['-svg', pdf, path.join(out, `la-isla-${v.nombre}.svg`)]);
    const p2 = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 2 });
    await p2.goto('file://' + path.join(__dirname, 'tmp.html')); await p2.evaluate(() => document.fonts.ready); await p2.waitForTimeout(150);
    await p2.screenshot({ path: path.join(out, `la-isla-${v.nombre}.png`), omitBackground: true }); await p2.close();
  }
  fs.unlinkSync(path.join(__dirname, 'tmp.html'));
  await b.close(); console.log(V.length, 'versiones');
})();
