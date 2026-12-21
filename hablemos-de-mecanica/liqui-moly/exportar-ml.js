// Liqui Moly · Mercado Libre: placa a pantalla completa, zócalo transparente y el spot de verano con el link y el QR al costado.
// Uso: node liqui-moly/exportar-ml.js
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const { chromium } = require('playwright');
const aqui = __dirname, sal = path.join(aqui, 'exportado'), orig = path.join(aqui, '..', 'tanda', 'originales', 'liqui-moly-verano.mp4');
(async () => {
  fs.mkdirSync(sal, { recursive: true });
  const b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  const toma = async (m, archivo, transp) => {
    await p.goto('file://' + path.join(aqui, 'fuente-ml.html') + '?m=' + m);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500);
    await p.screenshot({ path: path.join(sal, archivo), omitBackground: !!transp });
    console.log('listo', archivo);
  };
  await toma('placa', 'liqui-moly-mercadolibre-placa.png');
  await toma('zocalo', 'liqui-moly-mercadolibre-zocalo.png', true);
  const marco = path.join(sal, '_marco-lateral.png');
  await toma('lateral', '_marco-lateral.png', true);
  await b.close();
  if (!fs.existsSync(orig)) return console.log('falta', orig);
  // Spot: el video vertical a la izquierda, fondo con el mismo video desenfocado y el panel con link, cupón y QR
  const dur = parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', orig]).toString());
  const fo = (dur - 0.5).toFixed(2);
  execFileSync('ffmpeg', ['-v', 'error', '-y', '-i', orig, '-loop', '1', '-i', marco, '-filter_complex',
    '[0:v]setsar=1,fps=30,split[a][b];' +
    '[a]scale=1920:-2,crop=1920:1080,boxblur=30:2,eq=brightness=-0.18:saturation=1.1[fondo];' +
    '[b]scale=560:996:flags=lanczos[v];' +
    '[fondo][v]overlay=200:42[c];[c][1:v]overlay=0:0:shortest=1,format=yuv420p,fade=in:d=0.4,fade=out:st=' + fo + ':d=0.5[o];' +
    '[0:a]loudnorm=I=-16:TP=-1.5:LRA=11,afade=in:d=0.3,afade=out:st=' + fo + ':d=0.5,aresample=48000[au]',
    '-map', '[o]', '-map', '[au]', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-profile:v', 'high', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
    '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', path.join(sal, 'liqui-moly-verano-con-link.mp4')]);
  fs.unlinkSync(marco);
  console.log('listo liqui-moly-verano-con-link.mp4', dur.toFixed(1) + ' s');
})();
