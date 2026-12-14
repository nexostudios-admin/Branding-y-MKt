// Renderiza cuadro por cuadro una historia de historia.html.
// Uso: node render.js <grilla|crearte|mecanica> <carpeta-salida> [fps=30] [tiempos,separados,por,coma]
const path = require('path');
const fs = require('fs');
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/node-tools/node_modules/playwright'); }
(async () => {
  const [story, outDir, fpsArg, times] = process.argv.slice(2);
  const fps = +(fpsArg || 30);
  fs.mkdirSync(outDir, { recursive: true });
  const b = await pw.chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.resolve(__dirname, 'historia.html') + `?s=${story}&frame=1`, { waitUntil: 'networkidle' });
  await p.evaluate(async () => { await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => {}))); });
  const dur = await p.evaluate(() => window.DUR);
  const list = times ? times.split(',').map(Number) : [...Array(Math.round(dur * fps)).keys()].map(i => i / fps);
  for (let i = 0; i < list.length; i++) {
    await p.evaluate(t => window.render(t), list[i]);
    const name = times ? `t${list[i].toFixed(2)}.jpg` : `f${String(i).padStart(4, '0')}.jpg`;
    await p.screenshot({ path: path.join(outDir, name), type: 'jpeg', quality: 95 });
  }
  await b.close();
  console.log(story, list.length, 'cuadros');
})();
