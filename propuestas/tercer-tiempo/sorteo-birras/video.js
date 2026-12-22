// Placa animada del sorteo para la consola (loop de 8 s, 1920x1080): captura cuadro a cuadro las animaciones CSS.
const { chromium } = require('playwright'); const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const TMP = process.argv[2] || path.join(__dirname, '_tmp'); fs.mkdirSync(TMP, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(__dirname, 'pieza.html') + '#vivo'); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
  const FPS = 30, N = 8 * FPS;
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t }), i * 1000 / FPS);
    await p.screenshot({ path: path.join(TMP, String(i).padStart(3, '0') + '.png') });
  }
  await b.close();
  execFileSync('ffmpeg', ['-loglevel', 'error', '-y', '-framerate', String(FPS), '-i', path.join(TMP, '%03d.png'), '-c:v', 'libx264', '-preset', 'slow', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', path.join(__dirname, 'Sorteo_BirrasLeon_TercerTiempo.mp4')]);
  console.log('ok');
})();
