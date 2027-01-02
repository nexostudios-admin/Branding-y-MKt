// Pasa los videos verticales de sponsors a 1920×1080 (H.264 + AAC) con el marco del programa.
// Uso: node tanda/exportar-tanda.js   (los originales van en tanda/originales/, no se suben al repo)
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const aqui = __dirname, orig = path.join(aqui, 'originales'), sal = path.join(aqui, 'exportado');
const BOXES = path.join(aqui, 'audio', 'boxes.wav');
const VIDEOS = [
  { src: 'volks-tootal.mp4', nombre: 'tanda-volks-tootal', q: { logo: '../assets/sponsors/hd/volks-total.jpg', fondo: '#ffffff', txt: 'Repuestos para tu *Volkswagen* · Ituzaingó' } },
  { src: 'condistelec.mp4', nombre: 'tanda-condistelec', q: { logo: '../assets/sponsors/hd/condistelec.jpg', fondo: '#0360b0', txt: 'Red *GPSTaller.com* · De\u00a0La\u00a0Quiaca a\u00a0Ushuaia' } },
  { src: 'liqui-moly.mov', nombre: 'tanda-liqui-moly', q: {} },
  { src: 'liqui-moly-2.mov', nombre: 'tanda-liqui-moly-2', q: {} },
  { src: 'liqui-moly-horizontal.mov', nombre: 'tanda-liqui-moly-horizontal', horizontal: true },
  { src: 'nonno-autopartes.mov', nombre: 'tanda-nonno-autopartes', horizontal: true },
  { nombre: 'tanda-el-desborde', flyer: true } // flyer animado: tanda/flyer.html
];
// Un video que ya es horizontal va a pantalla completa, sin marco (solo se escala a 1080p y se nivela el sonido)
function horizontal(v) {
  const ent = path.resolve(orig, v.src);
  const dur = parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', ent]).toString());
  const fo = (dur - 0.5).toFixed(2);
  const mudo = !execFileSync('ffprobe', ['-v', 'error', '-select_streams', 'a', '-show_entries', 'stream=index', '-of', 'csv=p=0', ent]).toString().trim();
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', ent, ...(mudo ? ['-t', String(dur), '-i', BOXES] : []), '-filter_complex',
    '[0:v]scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,format=yuv420p,fade=in:d=0.4,fade=out:st=' + fo + ':d=0.5[o];' +
    (mudo ? '[1:a]loudnorm=I=-22:TP=-3:LRA=9' : '[0:a]loudnorm=I=-16:TP=-1.5:LRA=11') + ',afade=in:d=0.3,afade=out:st=' + fo + ':d=0.5,aresample=48000[au]', // si vino mudo, va el ambiente de boxes bajito
    '-map', '[o]', '-map', '[au]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', path.join(sal, v.nombre + '.mp4')]);
  console.log('listo', v.nombre, dur.toFixed(1) + ' s');
}
// Un flyer quieto sale como aviso de 12 s: se captura cuadro por cuadro y lleva el ambiente de boxes
async function flyer(b, v) {
  const D = 12, N = D * 30, tmp = path.join(aqui, '_partes'); fs.mkdirSync(tmp, { recursive: true });
  const partes = [0, 1, 2, 3].map(k => path.join(tmp, `${v.nombre}-${k}.mp4`));
  await Promise.all(partes.map(async (sale, k) => {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto('file://' + path.join(aqui, 'flyer.html')); await p.evaluate(() => window.__listo);
    const ff = require('child_process').spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', sale], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = N * k / 4; f < N * (k + 1) / 4; f++) { await p.evaluate(t => window.__t(t), f * 1000 / 30); if (!ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 97 }))) await new Promise(r => ff.stdin.once('drain', r)); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); await p.close();
  }));
  const lista = path.join(tmp, v.nombre + '.txt'), junto = path.join(tmp, v.nombre + '.mp4'); fs.writeFileSync(lista, partes.map(f => `file '${f}'`).join('\n'));
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lista, '-c', 'copy', junto]);
  horizontal({ src: junto, nombre: v.nombre });
}
(async () => {
  fs.mkdirSync(sal, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const solo = process.argv[2];
  for (const v of VIDEOS) {
    if (solo && !v.nombre.includes(solo)) continue;
    if (v.flyer) { await flyer(b, v); continue; }
    if (v.horizontal) { horizontal(v); continue; }
    await p.goto('file://' + path.join(aqui, 'marco.html') + '?' + new URLSearchParams(v.q));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    const png = path.join(sal, '_marco-' + v.nombre + '.png');
    await p.screenshot({ path: png, omitBackground: true });
    const ent = path.join(orig, v.src);
    const dur = parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', ent]).toString());
    const fo = (dur - 0.5).toFixed(2);
    execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', ent, '-loop', '1', '-i', png, '-filter_complex',
      '[0:v]setsar=1,split[a][b];' +
      '[a]scale=1920:-2,crop=1920:1080,boxblur=30:2,eq=brightness=-0.12:saturation=1.2[fondo];' +
      '[b]scale=560:996:flags=lanczos[v];' +
      '[fondo][v]overlay=680:42[c];[c][1:v]overlay=0:0:shortest=1,format=yuv420p,fade=in:d=0.4,fade=out:st=' + fo + ':d=0.5[o];' +
      '[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,afade=in:d=0.3,afade=out:st=' + fo + ':d=0.5,aresample=48000[au]',
      '-map', '[o]', '-map', '[au]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
      '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', path.join(sal, v.nombre + '.mp4')]);
    fs.unlinkSync(png);
    console.log('listo', v.nombre, dur.toFixed(1) + ' s');
  }
  await b.close();
})();
