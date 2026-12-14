// Tanda publicitaria en loop (1920×1080, 30 cps, H.264 + AAC):
// a la izquierda pasan los sponsors en grande, uno por vez; a la derecha corren los videos de las marcas uno detrás del otro;
// de fondo, ambiente de boxes sintetizado (tanda/boxes.py, libre de derechos). Dura lo mismo que los videos juntos y empalma en loop.
// Uso: node tanda/exportar-tanda-loop.js
const path = require('path'), fs = require('fs'), { spawn, execFileSync } = require('child_process');
const { chromium } = require('playwright');
const aqui = __dirname, sal = path.join(aqui, 'exportado'), tmp = path.join(aqui, '_partes'), FPS = 30;
const VIDEOS = ['volks-tootal.mp4', 'liqui-moly.mov', 'liqui-moly-2.mov', 'liqui-moly-horizontal.mov'].map(f => path.join(aqui, 'originales', f));
const VID = { x: 1320, y: 72, w: 540, h: 960 }; // el hueco del marco de la derecha (ver .vmarco en fuente-tanda.html)
const dura = f => parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString());
const run = (cmd, args) => execFileSync(cmd, args, { stdio: ['ignore', 'inherit', 'inherit'] });

(async () => {
  fs.mkdirSync(tmp, { recursive: true }); fs.mkdirSync(sal, { recursive: true });
  const D = Math.floor(VIDEOS.reduce((s, f) => s + dura(f), 0) * 10) / 10; // segundos, con un decimal
  const N = Math.round(D * FPS);
  console.log('Tanda de', D, 's,', N, 'cuadros');

  // 1) Sonido de boxes del mismo largo
  run('python3', [path.join(aqui, '..', 'loops', 'motor.py'), 'boxes1', path.join(aqui, 'audio', '_motor1.wav')]);
  run('python3', [path.join(aqui, '..', 'loops', 'motor.py'), 'boxes2', path.join(aqui, 'audio', '_motor2.wav')]);
  run('python3', [path.join(aqui, 'boxes.py'), String(D), path.join(aqui, 'audio', 'boxes.wav')]);

  // 2) Placas cuadro por cuadro, en 3 partes a la vez
  const b = await chromium.launch(), PARTES = 3, tramos = [];
  for (let k = 0; k < PARTES; k++) tramos.push([Math.round(N * k / PARTES), Math.round(N * (k + 1) / PARTES)]);
  await Promise.all(tramos.map(async ([desde, hasta], k) => {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto('file://' + path.join(aqui, 'fuente-tanda.html') + '?exportar&e=rotativa&dur=' + Math.round(D * 1000));
    await p.evaluate(() => window.__listo); await p.waitForTimeout(300);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
      '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '12', '-pix_fmt', 'yuv420p', path.join(tmp, `placas-${k}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = desde; f < hasta; f++) {
      await p.evaluate(t => window.__t(t), f * 1000 / FPS);
      const img = await p.screenshot({ type: 'jpeg', quality: 95 });
      if (!ff.stdin.write(img)) await new Promise(r => ff.stdin.once('drain', r));
      if ((f - desde) % 300 === 0) console.log(`parte ${k + 1}: ${f - desde}/${hasta - desde}`);
    }
    ff.stdin.end(); await new Promise(r => ff.on('close', r)); await p.close();
  }));
  await b.close();
  fs.writeFileSync(path.join(tmp, 'lista.txt'), tramos.map((_, k) => `file 'placas-${k}.mp4'`).join('\n'));

  // 3) Todo junto: placas + videos de las marcas en el marco + sonido (a -18 LUFS, sin picos)
  // cada video llena el hueco; si no es vertical (ej. 16:9) va centrado sobre una copia suya desenfocada
  const v = VIDEOS.map((_, k) => `[${k + 2}:v]fps=${FPS},setsar=1,split[f${k}][d${k}];` +
    `[f${k}]scale=${VID.w}:${VID.h}:force_original_aspect_ratio=increase,crop=${VID.w}:${VID.h},boxblur=24:2,eq=brightness=-0.15[b${k}];` +
    `[d${k}]scale=${VID.w}:${VID.h}:force_original_aspect_ratio=decrease:flags=lanczos[g${k}];` +
    `[b${k}][g${k}]overlay=(W-w)/2:(H-h)/2,setsar=1[m${k}]`).join(';');
  const filtro = `${v};${VIDEOS.map((_, k) => `[m${k}]`).join('')}concat=n=${VIDEOS.length}:v=1:a=0,trim=0:${D},setpts=PTS-STARTPTS[marcas];` +
    `[0:v][marcas]overlay=${VID.x}:${VID.y}:shortest=1,format=yuv420p[v];` +
    `[1:a]loudnorm=I=-18:TP=-2:LRA=9,alimiter=limit=0.75,aresample=48000[a]`;
  const final = path.join(sal, 'Hablemos_de_Mecanica_tanda_publicitaria.mp4');
  run('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'lista.txt'), '-i', path.join(aqui, 'audio', 'boxes.wav'),
    ...VIDEOS.flatMap(f => ['-i', f]), '-filter_complex', filtro, '-map', '[v]', '-map', '[a]', '-t', String(D),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', final]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('listo', final);
})();
