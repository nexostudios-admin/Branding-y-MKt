// Tanda publicitaria en loop (1920×1080, 30 cps, H.264 + AAC), todo en pantalla grande:
//   1) los videos de las marcas, uno detrás del otro, con su propio sonido (los verticales van en el marco del programa);
//   2) después, los sponsors en grande, uno por vez, con los logos en alta (assets/sponsors/hd) y de fondo
//      el ambiente de boxes sintetizado (tanda/audio/boxes.wav, libre de derechos).
// Al terminar vuelve al primer video: en vMix, Add Input → Video y tildar Loop.
// Uso: node tanda/exportar-tanda-loop.js   (antes: node tanda/exportar-tanda.js, que arma los videos en 16:9)
const path = require('path'), fs = require('fs'), { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');
const aqui = __dirname, sal = path.join(aqui, 'exportado'), tmp = path.join(aqui, '_partes'), FPS = 30;
const VIDEOS = ['tanda-volks-tootal.mp4', 'tanda-condistelec.mp4', 'tanda-liqui-moly.mp4', 'tanda-nonno-autopartes.mp4', 'tanda-liqui-moly-2.mp4', 'tanda-liqui-moly-horizontal.mp4', 'tanda-el-desborde.mp4'].map(f => path.join(sal, f));
const BOXES = path.join(aqui, 'audio', 'boxes.wav');
const dura = f => parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString());
const run = (cmd, args) => execFileSync(cmd, args, { stdio: ['ignore', 'inherit', 'inherit'] });

(async () => {
  for (const f of VIDEOS) if (!fs.existsSync(f)) throw new Error('Falta ' + f + ': correr antes node tanda/exportar-tanda.js');
  fs.mkdirSync(tmp, { recursive: true });

  // 1) Sonido de boxes (si no está, se sintetiza: dos motores en ralentí + ambiente de taller)
  if (!fs.existsSync(BOXES)) {
    run('python3', [path.join(aqui, '..', 'loops', 'motor.py'), 'boxes1', path.join(aqui, 'audio', '_motor1.wav')]);
    run('python3', [path.join(aqui, '..', 'loops', 'motor.py'), 'boxes2', path.join(aqui, 'audio', '_motor2.wav')]);
    run('python3', [path.join(aqui, 'boxes.py'), '87.6', BOXES]);
  }
  const D = Math.round(dura(BOXES) * 10) / 10, N = Math.round(D * FPS); // el tramo de logos dura lo mismo que el sonido
  console.log('Logos en grande:', D, 's,', N, 'cuadros; videos:', VIDEOS.map(f => dura(f).toFixed(1) + ' s').join(' + '));

  // 2) Placas de los sponsors en grande, cuadro por cuadro, en 3 partes a la vez
  const PARTES = 4, tramos = []; // con --reusar no se vuelven a hacer las placas (si solo cambió un video)
  const reusar = process.argv.includes('--reusar') && [0, 1, 2, 3].every(k => fs.existsSync(path.join(tmp, `placas-${k}.mp4`)));
  const b = await chromium.launch();
  for (let k = 0; k < PARTES; k++) tramos.push([Math.round(N * k / PARTES), Math.round(N * (k + 1) / PARTES)]);
  if (!reusar) await Promise.all(tramos.map(async ([desde, hasta], k) => {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto('file://' + path.join(aqui, 'fuente-tanda.html') + '?exportar&e=rotativa&grande&dur=' + Math.round(D * 1000));
    await p.evaluate(() => window.__listo); await p.waitForTimeout(300);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '10', '-pix_fmt', 'yuv420p', path.join(tmp, `placas-${k}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = desde; f < hasta; f++) {
      await p.evaluate(t => window.__t(t), f * 1000 / FPS);
      const img = await p.screenshot({ type: 'jpeg', quality: 97 });
      if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once('drain', r));
      if ((f - desde) % 300 === 0) console.log(`parte ${k + 1}: ${f - desde}/${hasta - desde}`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); await p.close();
  }));
  await b.close();
  fs.writeFileSync(path.join(tmp, 'lista.txt'), tramos.map((_, k) => `file 'placas-${k}.mp4'`).join('\n'));

  if (process.argv.includes('--solo-placas')) return console.log('placas listas');

  // 3) Todo junto: videos (con su sonido) y después los logos con el ambiente de boxes, con fundidos en cada corte
  const n = VIDEOS.length;
  // un video que vino mudo lleva de fondo el ambiente de boxes, bajito, para que no quede silencio al aire
  const mudo = VIDEOS.map(f => /max_volume: (-inf|-[6-9]\d|-1\d\d)/.test(require('child_process').spawnSync('ffmpeg', ['-hide_banner', '-i', f, '-vn', '-af', 'volumedetect', '-f', 'null', '-']).stderr.toString()));
  const vids = VIDEOS.map((f, k) => mudo[k] ? `[${k}:v]fps=${FPS},scale=1920:1080,setsar=1,format=yuv420p[v${k}];amovie='${BOXES}',atrim=0:${dura(f)},loudnorm=I=-22:TP=-3:LRA=9,aresample=48000,aformat=channel_layouts=stereo,afade=in:d=0.5,afade=out:st=${(dura(f) - 0.6).toFixed(2)}:d=0.6[a${k}]` : `[${k}:v]fps=${FPS},scale=1920:1080,setsar=1,format=yuv420p[v${k}];[${k}:a]aresample=48000,aformat=channel_layouts=stereo[a${k}]`).join(';');
  const fo = (D - 0.5).toFixed(2);
  const filtro = `${vids};` +
    `[${n}:v]fps=${FPS},setsar=1,format=yuv420p,trim=0:${D},setpts=PTS-STARTPTS,fade=in:d=0.4,fade=out:st=${fo}:d=0.5[vl];` +
    `[${n + 1}:a]loudnorm=I=-18:TP=-2:LRA=9,alimiter=limit=0.75:level=false,aresample=48000,aformat=channel_layouts=stereo,atrim=0:${D},afade=in:d=0.6,afade=out:st=${fo}:d=0.5[al];` +
    VIDEOS.map((_, k) => `[v${k}][a${k}]`).join('') + `[vl][al]concat=n=${n + 1}:v=1:a=1[v][am];[am]alimiter=limit=0.8:level=false[a]`;
  const final = path.join(sal, 'Hablemos_de_Mecanica_tanda_publicitaria.mp4');
  run('ffmpeg', ['-v', 'error', '-y', ...VIDEOS.flatMap(f => ['-i', f]), '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'lista.txt'), '-i', BOXES,
    '-filter_complex', filtro, '-map', '[v]', '-map', '[a]',
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-maxrate', '3200k', '-bufsize', '6400k' /* menos de 100 MB: tope de GitHub */, '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', final]);
  console.log('listo', final, dura(final).toFixed(1) + ' s');
})();
