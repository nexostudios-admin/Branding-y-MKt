// Arma la tanda publicitaria completa en pantalla grande (1920×1080, 30 cps, H.264 + AAC):
// apertura → placa de cada sponsor (con los videos de Volks-Tootal y Liqui Moly intercalados) → cierre.
// Antes: node tanda/exportar-tanda.js (los videos verticales en marco). Uso: node tanda/exportar-tanda-completa.js
const path = require('path'), fs = require('fs'), { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');
const aqui = __dirname, sal = path.join(aqui, 'exportado'), tmp = path.join(aqui, '_partes');
const FPS = 30, CAMA = path.join(aqui, '..', 'loops', 'Hablemos_de_Mecanica_loop_ya_volvemos.mp4');
const ORDEN = [
  ['placa', 'e=apertura'], ['placa', 'e=sponsor&i=0'], ['video', 'tanda-volks-tootal.mp4'],
  ['placa', 'e=sponsor&i=1'], ['placa', 'e=sponsor&i=2'], ['placa', 'e=sponsor&i=3'], ['placa', 'e=sponsor&i=4'], ['placa', 'e=sponsor&i=5'],
  ['video', 'tanda-liqui-moly.mp4'],
  ['placa', 'e=sponsor&i=6'], ['placa', 'e=sponsor&i=7'], ['placa', 'e=sponsor&i=8'], ['placa', 'e=sponsor&i=9'], ['placa', 'e=sponsor&i=10'], ['placa', 'e=sponsor&i=11'],
  ['placa', 'e=cierre']
];
async function placa(b, q, archivo, desde) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(aqui, 'fuente-tanda.html') + '?exportar&' + q);
  await p.evaluate(() => window.__listo); await p.waitForTimeout(300);
  const dur = await p.evaluate(() => window.__dur), n = Math.round(dur / 1000 * FPS), seg = dur / 1000;
  // Cama de sonido: el motor del loop "Ya volvemos", bajo, con fundidos
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-ss', String(desde % 18), '-stream_loop', '-1', '-i', CAMA, '-filter_complex',
    `[1:a]atrim=0:${seg},asetpts=PTS-STARTPTS,volume=0.45,afade=in:d=0.25,afade=out:st=${seg - 0.4}:d=0.4,aresample=48000[a]`,
    '-map', '0:v', '-map', '[a]', '-t', String(seg), '-c:v', 'libx264', '-preset', 'slow', '-crf', '17', '-pix_fmt', 'yuv420p', '-r', String(FPS),
    '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', archivo], { stdio: ['pipe', 'inherit', 'inherit'] });
  for (let f = 0; f < n; f++) {
    await p.evaluate(t => window.__t(t), f * 1000 / FPS);
    const img = await p.screenshot({ type: 'jpeg', quality: 95 });
    if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once('drain', r));
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await p.close();
}
(async () => {
  fs.mkdirSync(tmp, { recursive: true });
  const b = await chromium.launch();
  const partes = ORDEN.map((x, k) => x[0] === 'video' ? path.join(sal, x[1]) : path.join(tmp, `parte-${String(k).padStart(2, '0')}.mp4`));
  const cola = ORDEN.map((x, k) => [x, k]).filter(([x]) => x[0] === 'placa');
  let sig = 0;
  await Promise.all([0, 1, 2].map(async () => { while (sig < cola.length) { const [x, k] = cola[sig++]; await placa(b, x[1], partes[k], k * 5.5); console.log('placa', x[1]); } }));
  await b.close();
  const ent = partes.flatMap(f => ['-i', f]);
  const filtro = partes.map((_, k) => `[${k}:v]fps=${FPS},scale=1920:1080,setsar=1,format=yuv420p[v${k}];[${k}:a]aresample=48000,aformat=channel_layouts=stereo[a${k}]`).join(';') + ';' +
    partes.map((_, k) => `[v${k}][a${k}]`).join('') + `concat=n=${partes.length}:v=1:a=1[v][a]`;
  const final = path.join(sal, 'Hablemos_de_Mecanica_tanda_completa.mp4');
  execFileSync('ffmpeg', ['-v', 'error', '-y', ...ent, '-filter_complex', filtro, '-map', '[v]', '-map', '[a]',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', final]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('listo', final);
})();
