// Saludo vertical 1080x1920 con audio: captura cuadro a cuadro las animaciones y le pone la mezcla.
// Uso: node video.js <nochebuena|navidad> [tmp] [--fotos t1,t2,...]
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const P = process.argv[2] || 'nochebuena'; const TMP = process.argv[3] || path.join(__dirname, '_tmp_' + P); fs.mkdirSync(TMP, { recursive: true });
const DATA = JSON.parse(fs.readFileSync(path.join(__dirname, 'audio', 'tiempos.json')));
const DUR = Math.round((2 + DATA[P].dur + 3.6) * 10) / 10; const fi = process.argv.indexOf('--fotos');
const NOMBRE = { nochebuena: 'Saludo_Nochebuena_TercerTiempo_1080x1920.mp4', navidad: 'Saludo_Navidad_TercerTiempo_1080x1920.mp4' }[P];
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.addInitScript(d => { window.DATA = d }, DATA);
  await p.goto('file://' + path.join(__dirname, 'pieza.html') + '#' + P); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
  const pon = t => p.evaluate(t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t }), t);
  if (fi > 0) { for (const t of process.argv[fi + 1].split(',')) { await pon(+t * 1000); await p.screenshot({ path: path.join(TMP, 'foto_' + t + '.png') }) } await b.close(); return }
  const FPS = 30, N = Math.round(DUR * FPS);
  for (let i = 0; i < N; i++) { await pon(i * 1000 / FPS); await p.screenshot({ path: path.join(TMP, String(i).padStart(4, '0') + '.jpg'), type: 'jpeg', quality: 95 }) }
  await b.close();
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-framerate', String(FPS), '-i', path.join(TMP, '%04d.jpg'), '-i', path.join(__dirname, 'audio', 'mezcla_' + P + '.wav'),
    '-c:v', 'libx264', '-preset', 'slow', '-crf', '19', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', path.join(__dirname, NOMBRE)]);
  console.log('ok', NOMBRE, DUR);
})();
