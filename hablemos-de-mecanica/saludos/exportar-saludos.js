// Saludos de fin de año de los sponsors: cada video vertical en el marco del programa (1920×1080, 30 cps, H.264 + AAC) y todos juntos en uno.
// Uso: node saludos/exportar-saludos.js          (todos)
//      node saludos/exportar-saludos.js akpot,volks    (rehace solo esos y vuelve a unir)
const path = require('path'), fs = require('fs'), { execFileSync, spawn } = require('child_process');
const { chromium } = require('playwright');
const aqui = __dirname, sal = path.join(aqui, 'exportado'), HD = '../assets/sponsors/hd/';
const TXT = '¡Feliz *2027*!';
// espejo: se grabó con la cámara de selfie y los textos salían al revés
const SALUDOS = [
  { src: 'liqui-moly.mp4', nombre: 'saludo-liqui-moly', q: { logo: HD + 'liqui-moly.jpg', fondo: '#ffffff', txt: TXT } },
  { src: 'akpot.mp4', nombre: 'saludo-akpot', q: { logo: HD + 'akpot.png', fondo: '#111216', txt: TXT } },
  { src: 'taller-texa.mov', nombre: 'saludo-taller', espejo: true, q: { tit: '¡Feliz<br>2027!', txt: 'Gracias por acompañar a *Hablemos de Mecánica*' } }, // falta confirmar qué sponsor es
  { src: 'volks-tootal.mp4', nombre: 'saludo-volks-tootal', espejo: true, q: { logo: HD + 'volks-total.jpg', fondo: '#ffffff', txt: TXT } }
];
const FINAL = path.join(sal, 'Hablemos_de_Mecanica_saludos_sponsors.mp4');
const dura = f => parseFloat(execFileSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]).toString());
const X264 = ['-c:v', 'libx264', '-preset', 'medium', '-crf', '19', '-maxrate', '6M', '-bufsize', '12M', '-profile:v', 'high', '-color_range', 'tv', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
  '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2', '-movflags', '+faststart'];
const ff = args => new Promise((ok, mal) => spawn('ffmpeg', ['-v', 'error', '-y', ...args], { stdio: ['ignore', 'inherit', 'inherit'] }).on('close', c => c ? mal(new Error('ffmpeg ' + c)) : ok()));
(async () => {
  fs.mkdirSync(sal, { recursive: true });
  const solo = process.argv[2], b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1920, height: 1080 } }), hacer = [];
  for (const v of SALUDOS.filter(v => !solo || solo.split(',').some(x => v.nombre.includes(x)))) {
    await p.goto('file://' + path.join(aqui, '..', 'tanda', 'marco.html') + '?' + new URLSearchParams({ izq: 'Cierre de año 2026', vol: 'Saludo de fin de año', ...v.q }));
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
    const png = path.join(sal, '_' + v.nombre + '.png'); await p.screenshot({ path: png, omitBackground: true });
    hacer.push({ v, png });
  }
  await b.close();
  await Promise.all(hacer.map(async ({ v, png }) => {
    const ent = path.join(aqui, 'originales', v.src), dur = dura(ent), fo = (dur - 0.5).toFixed(2);
    await ff(['-i', ent, '-loop', '1', '-i', png, '-filter_complex',
      `[0:v]fps=30,setsar=1${v.espejo ? ',hflip' : ''},split[a][b];[a]scale=480:-2,crop=480:270,boxblur=8:2,scale=1920:1080,eq=brightness=-0.12:saturation=1.2[fondo];` +
      `[b]scale=560:996:flags=lanczos[v];[fondo][v]overlay=680:42[c];[c][1:v]overlay=0:0:shortest=1,setsar=1,format=yuv420p,fade=in:d=0.4,fade=out:st=${fo}:d=0.5[o];` +
      `[0:a]loudnorm=I=-16:TP=-2:LRA=11,aresample=48000,afade=in:d=0.2,afade=out:st=${fo}:d=0.5,alimiter=limit=0.8:level=false[au]`,
      '-map', '[o]', '-map', '[au]', '-t', dur.toFixed(3), ...X264, path.join(sal, v.nombre + '.mp4')]);
    fs.unlinkSync(png); console.log('listo', v.nombre, dur.toFixed(1) + ' s');
  }));
  const partes = SALUDOS.map(v => path.join(sal, v.nombre + '.mp4')), n = partes.length;
  await ff([...partes.flatMap(f => ['-i', f]), '-filter_complex', partes.map((_, k) => `[${k}:v][${k}:a]`).join('') + `concat=n=${n}:v=1:a=1[v][a]`, '-map', '[v]', '-map', '[a]', ...X264, FINAL]);
  console.log('LISTO', dura(FINAL).toFixed(1) + ' s');
})().catch(e => { console.error(e); process.exit(1); });
