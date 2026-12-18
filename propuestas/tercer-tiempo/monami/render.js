// Anuncio de Monami para el cierre del 20/12: el video de la banda dentro del marco de Tercer Tiempo.
// Uso: node render.js <video original de Monami> <carpeta de salida>
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const AQUI = __dirname, [, , SRC, SAL] = process.argv;
if (!SRC || !SAL) { console.error('Uso: node render.js <video> <salida>'); process.exit(1); }
const TMP = path.join(SAL, '_tmp_monami'); fs.mkdirSync(path.join(TMP, 'anim'), { recursive: true });
(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const abrir = async p => { await pg.goto('file://' + path.join(AQUI, 'anuncio.html') + '#' + encodeURIComponent(JSON.stringify(p)));
    await pg.reload(); await pg.evaluate(() => document.fonts.ready);
    await pg.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => i.onload = i.onerror = r)))); };
  await abrir({ capa: 'anim' });
  await pg.evaluate(() => document.getAnimations().forEach(a => a.pause()));
  for (let f = 0; f < 120; f++) {
    await pg.evaluate(t => document.getAnimations().forEach(a => a.currentTime = t), f * 1000 / 30);
    await pg.screenshot({ path: path.join(TMP, 'anim', 'a' + String(f).padStart(3, '0') + '.png'), omitBackground: true });
  }
  await abrir({ capa: 'dis' });
  const H = await pg.evaluate(() => window.HUECO);
  const dis = path.join(TMP, 'dis.png'); await pg.screenshot({ path: dis, omitBackground: true });
  await b.close();
  const D = (+execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', SRC]).toString()).toFixed(3);
  const py = H.y + H.h + 16, out = path.join(SAL, 'Anuncio_Monami_27-12_TercerTiempo.mp4');
  const fc = [
    `color=c=black:s=1920x1080:r=30:d=${D}[base]`,
    `[0:v]fps=30,scale=${H.w}:${H.h}:force_original_aspect_ratio=increase,crop=${H.w}:${H.h},setsar=1[v]`,
    `[base][v]overlay=${H.x}:${H.y}[a]`, `[a][1:v]overlay=0:0[b]`, `[b][2:v]overlay=0:0[c]`,
    `color=c=0xff2bd6:s=${H.w}x10:r=30:d=${D}[y1]`, `color=c=0x2a2f33:s=${H.w}x10:r=30:d=${D}[y2]`,
    `[y1][y2]hstack=2,crop=w=${H.w}:h=10:x='${H.w}-${H.w}*t/${D}':y=0[bar]`,
    `[c][bar]overlay=${H.x}:${py},fade=t=in:st=0:d=0.4,format=yuv420p[o]`,
  ].join(';');
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', SRC, '-loop', '1', '-framerate', '30', '-i', dis,
    '-stream_loop', '-1', '-framerate', '30', '-i', path.join(TMP, 'anim', 'a%03d.png'),
    '-filter_complex', fc, '-map', '[o]', '-map', '0:a?', '-t', D,
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '7M', '-bufsize', '14M', '-r', '30',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-af', 'afade=t=in:d=0.3', '-movflags', '+faststart', out], { stdio: 'inherit' });
  console.log('ok', out, D + ' s');
})();
