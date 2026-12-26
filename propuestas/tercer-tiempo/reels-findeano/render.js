// Arma los reels de "Analizando el reel" con el diseño de Fin de Año de Tercer Tiempo.
// Uso: node render.js <carpeta con los videos originales> <carpeta de salida>
// Por cada reel: marco fijo (PNG con el hueco del video) + papel picado y luces en loop de 4 s + barra de progreso, 1920x1080 30 fps.
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path');
const AQUI = __dirname, [, , ORIG, SAL] = process.argv;
if (!ORIG || !SAL) { console.error('Uso: node render.js <originales> <salida>'); process.exit(1); }
const { reels } = JSON.parse(fs.readFileSync(path.join(AQUI, 'reels.json'), 'utf8'));
const TMP = path.join(SAL, '_tmp'); fs.mkdirSync(TMP, { recursive: true });
const probe = (f, q) => execFileSync('ffprobe', ['-v', 'error', ...q, '-of', 'csv=p=0', f]).toString().trim();

(async () => {
  const b = await chromium.launch();
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const abrir = async p => { await pg.goto('file://' + path.join(AQUI, 'marco.html') + '#' + encodeURIComponent(JSON.stringify(p)));
    await pg.reload(); await pg.evaluate(() => document.fonts.ready);
    await pg.evaluate(() => Promise.all([...document.images].map(i => i.complete ? 1 : new Promise(r => i.onload = i.onerror = r)))); };
  // capa de nieve: 120 cuadros (4 s) por diseño
  for (const lay of ['v', 'h', 'c']) {
    const dir = path.join(TMP, 'nieve-' + lay); fs.mkdirSync(dir, { recursive: true });
    if (fs.existsSync(path.join(dir, 'n119.png'))) continue;
    await abrir({ lay, capa: 'nieve' });
    await pg.evaluate(() => document.getAnimations().forEach(a => a.pause()));
    for (let f = 0; f < 120; f++) {
      await pg.evaluate(t => document.getAnimations().forEach(a => a.currentTime = t), f * 1000 / 30);
      await pg.screenshot({ path: path.join(dir, 'n' + String(f).padStart(3, '0') + '.png'), omitBackground: true });
    }
  }
  const salidas = [];
  const SOLO = (process.env.SOLO || '').split(',').filter(Boolean).map(Number); // ej. SOLO=10,11 rehace solo esos
  for (const r of reels.filter(r => !SOLO.length || SOLO.includes(r.n))) {
    const src = path.join(ORIG, r.src);
    const [w, h] = probe(src, ['-select_streams', 'v:0', '-show_entries', 'stream=width,height']).split(',').map(Number);
    const dur = +probe(src, ['-show_entries', 'format=duration']);
    const lay = r.lay || (w > h * 1.2 ? 'h' : h > w * 1.2 ? 'v' : 'c'); // r.recorte saca franjas negras propias del video
    await abrir({ lay, n: r.n, total: reels.length, titulo: r.titulo, credito: r.credito, chat: r.chat, tab: r.tab, num: r.num });
    const H = await pg.evaluate(() => window.HUECO);
    const dis = path.join(TMP, `dis-${r.n}.png`);
    await pg.screenshot({ path: dis, omitBackground: true });
    const out = path.join(SAL, r.archivo || `Reel_${String(r.n).padStart(2, '0')}_AnalizandoElReel_FinDeAno.mp4`);
    const D = dur.toFixed(3), py = H.y + H.h + 16;
    const fc = [
      `color=c=black:s=1920x1080:r=30:d=${D}[base]`,
      `[0:v]${r.recorte ? 'crop=' + r.recorte + ',' : ''}fps=30,scale=${H.w}:${H.h}:force_original_aspect_ratio=increase,crop=${H.w}:${H.h},setsar=1[v]`,
      `[base][v]overlay=${H.x}:${H.y}[a]`,
      `[a][1:v]overlay=0:0[b]`,
      `[b][2:v]overlay=0:0:shortest=0[c]`,
      // barra de progreso: franja amarilla + franja de pista, recortada con x según el tiempo
      `color=c=0xffd23f:s=${H.w}x10:r=30:d=${D}[y1]`, `color=c=0x2a2f33:s=${H.w}x10:r=30:d=${D}[y2]`,
      `[y1][y2]hstack=2,crop=w=${H.w}:h=10:x='${H.w}-${H.w}*t/${D}':y=0[bar]`,
      `[c][bar]overlay=${H.x}:${py},fade=t=in:st=0:d=0.4,format=yuv420p[o]`,
    ].join(';');
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', src, '-loop', '1', '-framerate', '30', '-i', dis,
      '-stream_loop', '-1', '-framerate', '30', '-i', path.join(TMP, 'nieve-' + lay, 'n%03d.png'),
      '-filter_complex', fc, '-map', '[o]', '-map', '0:a?', '-t', D,
      '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-maxrate', '7M', '-bufsize', '14M', '-r', '30',
      '-c:a', 'aac', '-b:a', '160k', '-ar', '48000', '-af', 'afade=t=in:d=0.3', '-movflags', '+faststart', out], { stdio: 'inherit' });
    salidas.push({ n: r.n, archivo: path.basename(out), dur: Math.round(dur), lay });
    console.log('ok', path.basename(out), Math.round(dur) + ' s', lay);
  }
  fs.writeFileSync(path.join(SAL, 'salidas.json'), JSON.stringify(salidas, null, 1));
  await b.close();
})();
