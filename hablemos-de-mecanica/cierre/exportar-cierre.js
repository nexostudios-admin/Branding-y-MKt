// Resumen del año a pantalla completa: 1920×1080, 30 cps, H.264 + AAC.
// Uso: python3 cierre/fotos.py && node cierre/exportar-cierre.js      (--muestra 1.5,6,20 guarda solo esos segundos como imagen)
const path = require('path'), fs = require('fs'), { spawn, execFileSync } = require('child_process'); const { chromium } = require('playwright');
const aqui = __dirname, FPS = 30, P = 4, tmp = path.join(aqui, '_partes'), url = 'file://' + path.join(aqui, 'fuente-cierre.html');
(async () => {
  fs.mkdirSync(tmp, { recursive: true }); fs.mkdirSync(path.join(aqui, 'exportado'), { recursive: true });
  const b = await chromium.launch(), abrir = async () => { const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); await p.goto(url); await p.evaluate(() => window.__listo); await p.waitForTimeout(300); return p; };
  const m = process.argv.indexOf('--muestra'), p0 = await abrir(), D = await p0.evaluate(() => window.__dur / 1000), N = Math.round(D * FPS);
  if (m > 0) { for (const s of process.argv[m + 1].split(',')) { await p0.evaluate(t => window.__t(t), s * 1000); await p0.screenshot({ path: path.join(tmp, 'm-' + s.padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 88 }); } return b.close(); }
  await p0.close();
  await Promise.all(Array.from({ length: P }, async (_, k) => {
    const p = await abrir(), de = Math.round(N * k / P), a = Math.round(N * (k + 1) / P);
    const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '11', '-pix_fmt', 'yuv420p', path.join(tmp, `p${k}.mp4`)], { stdio: ['pipe', 'inherit', 'inherit'] });
    for (let f = de; f < a; f++) { await p.evaluate(t => window.__t(t), f * 1000 / FPS); if (!ff.stdin.write(await p.screenshot({ type: 'jpeg', quality: 95 }))) await new Promise(r => ff.stdin.once('drain', r)); if ((f - de) % 100 === 0) console.log(k, f - de, a - de); }
    ff.stdin.end(); await new Promise(r => ff.on('close', r));
  }));
  await b.close(); fs.writeFileSync(path.join(tmp, 'lista.txt'), Array.from({ length: P }, (_, k) => `file 'p${k}.mp4'`).join('\n'));
  // Sonido: la música del video original; sobre la placa final, dos aceleradas del motor del programa
  const mus = path.join(aqui, 'originales', 'resumen-2026.mp4'), motor = path.join(aqui, '..', 'loops', 'Hablemos_de_Mecanica_loop_previa.mp4'), fin = D - 6.5;
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', path.join(tmp, 'lista.txt'), '-i', mus, '-ss', '16.2', '-t', '7', '-i', motor, '-filter_complex',
    `[0:v]scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p[v];[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,aformat=channel_layouts=stereo,afade=out:st=${(fin - .8).toFixed(2)}:d=0.8,apad=whole_dur=${D}[m];` +
    `[2:a]aresample=48000,aformat=channel_layouts=stereo,afade=in:d=0.4,afade=out:st=4.8:d=1.8,adelay=${Math.round((fin - .4) * 1000)}:all=1[r];[m][r]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:level=false[a]`,
    '-map', '[v]', '-map', '[a]', '-t', String(D), '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-maxrate', '9M', '-bufsize', '18M', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', path.join(aqui, 'exportado', 'Hablemos_de_Mecanica_resumen_primera_temporada.mp4')]);
  fs.rmSync(tmp, { recursive: true, force: true }); console.log('LISTO', D.toFixed(1), 's');
})().catch(e => { console.error(e); process.exit(1); });
