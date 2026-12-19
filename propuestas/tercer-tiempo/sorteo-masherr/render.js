// Placa del sorteo de Masherr para la consola del vivo: diseño fijo + capa animada en loop.
// Uso: node render.js <carpeta de salida> [segundos, múltiplo de 4 para que el loop no se note]
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const AQUI = __dirname, SAL = process.argv[2], D = +(process.argv[3] || 16);
if (!SAL) { console.error('Uso: node render.js <salida> [segundos]'); process.exit(1); }
const TMP = path.join(SAL, '_tmp_sorteo'); fs.mkdirSync(path.join(TMP, 'anim'), { recursive: true });
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const abrir = async p => { await pg.goto('file://' + path.join(AQUI, 'sorteo.html') + '#' + encodeURIComponent(JSON.stringify(p)));
    await pg.reload(); await pg.evaluate(() => document.fonts.ready);
    await pg.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => i.onload = i.onerror = r)))); };
  await abrir({ capa: 'anim' });
  await pg.evaluate(() => document.getAnimations().forEach(a => a.pause()));
  for (let f = 0; f < 120; f++) {
    await pg.evaluate(t => document.getAnimations().forEach(a => a.currentTime = t), f * 1000 / 30);
    await pg.screenshot({ path: path.join(TMP, 'anim', 'a' + String(f).padStart(3, '0') + '.png'), omitBackground: true });
  }
  await abrir({ capa: 'dis' });
  const dis = path.join(TMP, 'dis.png'); await pg.screenshot({ path: dis });
  await b.close();
  const out = path.join(SAL, 'Sorteo_Masherr_TercerTiempo.mp4');
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-loop', '1', '-framerate', '30', '-i', dis,
    '-stream_loop', '-1', '-framerate', '30', '-i', path.join(TMP, 'anim', 'a%03d.png'),
    '-filter_complex', `[0:v][1:v]overlay=0:0,format=yuv420p[o]`, '-map', '[o]', '-t', String(D),
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-r', '30', '-movflags', '+faststart', out], { stdio: 'inherit' });
  fs.rmSync(TMP, { recursive: true, force: true });
  console.log('ok', out, D + ' s');
})();
