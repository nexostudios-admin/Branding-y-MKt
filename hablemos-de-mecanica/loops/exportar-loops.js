// Exporta los loops con sonido: Hablemos_de_Mecanica_loop_previa.mp4 y Hablemos_de_Mecanica_loop_ya_volvemos.mp4
// 1920×1080, 60 cuadros, H.264 alta calidad (CRF 14) + AAC 320 kbps 48 kHz. Empalman sin corte al repetirse.
// Uso: python3 build-loops.py && node exportar-loops.js [previa|volvemos]
// Hace falta: Node con Playwright, ffmpeg y Python con numpy y scipy (para el motor).
const path = require('path'), fs = require('fs'), os = require('os'), { execFileSync } = require('child_process');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const aqui = __dirname, FPS = Number(process.env.FPS) || 60, PARALELO = 3;
const LOOPS = { previa: { archivo: 'Hablemos_de_Mecanica_loop_previa', lufs: -16 }, volvemos: { archivo: 'Hablemos_de_Mecanica_loop_ya_volvemos', lufs: -16 } };
const cuales = process.argv[2] ? [process.argv[2]] : Object.keys(LOOPS);

async function cuadros(b, modo, dir) {
  const url = 'file://' + path.join(aqui, 'Hablemos_de_Mecanica_loops.html') + '?exportar#' + modo;
  const paginas = await Promise.all(Array.from({ length: PARALELO }, async () => {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
    await p.goto(url); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500); return p;
  }));
  const dur = await paginas[0].evaluate(() => window.__duracion), total = Math.round(dur * FPS);
  let sig = 0;
  await Promise.all(paginas.map(async p => {
    while (sig < total) {
      const f = sig++;
      await p.evaluate(ms => window.__t(ms), f * 1000 / FPS);
      await p.screenshot({ path: path.join(dir, String(f).padStart(5, '0') + '.png') });
    }
  }));
  await Promise.all(paginas.map(p => p.close()));
  return total;
}
(async () => {
  const b = await chromium.launch();
  for (const modo of cuales) {
    const L = LOOPS[modo], tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'hdm-loop-'));
    const total = await cuadros(b, modo, tmp);
    const wav = path.join(tmp, 'motor.wav');
    execFileSync('python3', [path.join(aqui, 'motor.py'), modo, wav], { stdio: 'inherit' });
    // Medir la sonoridad y llevarla a la de streaming (-16 LUFS), con limitador para no pasar de -1,5 dBTP
    const med = require('child_process').spawnSync('ffmpeg', ['-hide_banner', '-i', wav, '-af', 'ebur128', '-f', 'null', '-']).stderr.toString();
    const I = Number(/I:\s+(-?[\d.]+) LUFS\s*\n\s*Threshold[\s\S]*?LRA/.exec(med)[1]);
    const gan = (L.lufs - I).toFixed(2);
    const salida = path.join(aqui, L.archivo + '.mp4');
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.png'), '-i', wav,
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-profile:v', 'high', '-g', String(FPS * 2),
      '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
      '-af', `volume=${gan}dB,alimiter=limit=0.7:level=false`, '-c:a', 'aac', '-b:a', '320k', '-ar', '48000',
      '-t', String(total / FPS), '-movflags', '+faststart', salida]);
    fs.rmSync(tmp, { recursive: true, force: true });
    console.log('listo', path.basename(salida), `(${total} cuadros, audio ${I} LUFS -> ${L.lufs}, ganancia ${gan} dB)`);
  }
  await b.close();
})();
