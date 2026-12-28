// Exporta la trivia: PNG (pregunta y respuesta) y videos 1920×1080 a 60 cuadros, H.264 alta calidad.
//  - trivia-N-entrada.mp4   (4 s)  la pregunta entrando
//  - trivia-N-loop.mp4      (14 s) la pregunta en pantalla, en movimiento; empalma sin corte (tildar Loop en vMix)
//  - trivia-N-respuesta.mp4 (8 s)  se revela la respuesta correcta
// Uso: python3 build-trivia.py && node exportar-trivia.js
const path = require('path'), fs = require('fs'), os = require('os'), { execFileSync } = require('child_process');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const aqui = __dirname, FPS = Number(process.env.FPS) || 60, PARALELO = 3, salida = path.join(aqui, 'exportado');
fs.mkdirSync(salida, { recursive: true });
async function pagina(b) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(aqui, 'Hablemos_de_Mecanica_trivia.html') + '#png');
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500); return p;
}
async function video(paginas, nombre, o, dur, desde) {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'hdm-trivia-')), total = Math.round(dur / 1000 * FPS);
  await Promise.all(paginas.map(p => p.evaluate(o => window.__preparar(o), o)));
  let sig = 0;
  await Promise.all(paginas.map(async p => { while (sig < total) { const f = sig++; await p.evaluate(ms => window.__t(ms), desde + f * 1000 / FPS); await p.screenshot({ path: path.join(tmp, String(f).padStart(5, '0') + '.png') }); } }));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%05d.png'),
    '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-profile:v', 'high', '-g', String(FPS * 2),
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', path.join(salida, nombre)]);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('listo', nombre);
}
(async () => {
  const b = await chromium.launch();
  const paginas = await Promise.all(Array.from({ length: PARALELO }, () => pagina(b)));
  const n = await paginas[0].evaluate(() => window.__cantidad());
  for (let i = 0; i < n; i++) {
    const p = paginas[0], N = i + 1;
    await p.evaluate(o => window.__preparar(o), { i }); await p.evaluate(() => window.__t(0));
    await p.screenshot({ path: path.join(salida, `trivia-${N}-pregunta.png`) });
    await p.evaluate(o => window.__preparar(o), { i, revelar: -2000 }); await p.evaluate(() => window.__t(0));
    await p.screenshot({ path: path.join(salida, `trivia-${N}-respuesta.png`) });
    await video(paginas, `trivia-${N}-entrada.mp4`, { i, entrada: 0 }, 4000, 0);
    await video(paginas, `trivia-${N}-loop.mp4`, { i }, 14000, 0);
    await video(paginas, `trivia-${N}-respuesta.mp4`, { i, revelar: 500 }, 8000, 0);
  }
  await b.close();
})();
