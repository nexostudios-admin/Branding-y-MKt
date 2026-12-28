// Exporta las piezas animadas como video con transparencia (1920×1080, 30 cuadros) para vMix.
//  - video/*.mov: ProRes 4444 con canal alfa (vMix, Premiere, Resolve, Final Cut). Pesan ~5 MB por segundo: no van al repo.
//  - video/*.webm: VP9 con canal alfa, muy livianos (OBS, navegadores, vMix como Web Browser input).
//  - video/muestras/*.mp4: la misma animación sobre fondo oscuro, para mirarla en el celular (sin alfa).
// Uso: node exportar-video.js [solo esta pieza, ej. "panelista-1"]   ·   FPS=60 node exportar-video.js
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const { chromium } = require(process.env.PLAYWRIGHT || 'playwright');
const aqui = __dirname, FPS = Number(process.env.FPS) || 30, DUR = 8000, SALE = 7000, PARALELO = 3;
const slug = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const tmp = fs.mkdtempSync(path.join(require('os').tmpdir(), 'hdm-video-'));
const salida = path.join(aqui, 'video'), muestras = path.join(salida, 'muestras');
fs.mkdirSync(muestras, { recursive: true });

async function pagina(b) {
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + path.join(aqui, 'Hablemos_de_Mecanica_grafica.html') + '#png');
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(600);
  return p;
}
async function grabar(p, pieza) {
  const dir = path.join(tmp, pieza.nombre); fs.mkdirSync(dir, { recursive: true });
  await p.evaluate(o => window.__preparar(o), pieza.o);
  const cuadros = Math.round(pieza.dur / 1000 * FPS);
  for (let f = 0; f < cuadros; f++) {
    await p.evaluate(ms => window.__t(ms), f * 1000 / FPS);
    await p.screenshot({ path: path.join(dir, String(f).padStart(5, '0') + '.png'), omitBackground: true });
  }
  const ent = ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(dir, '%05d.png')];
  execFileSync('ffmpeg', ent.concat(['-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', '-alpha_bits', '16', '-vendor', 'apl0', '-qscale:v', '9', path.join(salida, pieza.nombre + '.mov')]));
  execFileSync('ffmpeg', ent.concat(['-c:v', 'libvpx-vp9', '-pix_fmt', 'yuva420p', '-b:v', '0', '-crf', '30', '-row-mt', '1', '-auto-alt-ref', '0', path.join(salida, pieza.nombre + '.webm')]));
  execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'lavfi', '-i', `color=c=0x2a2d31:s=1920x1080:r=${FPS}`, '-framerate', String(FPS), '-i', path.join(dir, '%05d.png'),
    '-filter_complex', '[0][1]overlay=shortest=1,scale=1280:-2', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '23', '-movflags', '+faststart', path.join(muestras, pieza.nombre + '.mp4')]);
  fs.rmSync(dir, { recursive: true, force: true });
  console.log('listo', pieza.nombre, `(${cuadros} cuadros)`);
}

(async () => {
  const b = await chromium.launch();
  const p0 = await pagina(b);
  const T = await p0.evaluate(() => window.__textos());
  const rotN = T.sponsors.filter(x => x.rot !== false && (x.logo || x.nom)).length;
  const rotDur = Math.max(1, rotN) * Math.max(2, Number(T.rotSeg) || 8) * 1000;
  const zoc = capa => ({ dur: DUR, o: { capa, entrada: true, salida: SALE } });
  let piezas = [
    { nombre: 'mosca-loop', dur: 8000, o: { mosca: true, vivo: true } },
    { nombre: 'mosca-entrada-y-salida', dur: DUR, o: { mosca: true, vivo: true, entrada: true, salida: SALE } },
    ...T.personas.map((x, i) => Object.assign({ nombre: `panelista-${i + 1}-${slug(x.nom)}` }, zoc({ t: 'p', i }))),
    ...T.sponsors.map((x, i) => Object.assign({ nombre: `sponsor-${i + 1}-${slug(x.nom)}` }, zoc({ t: 's', i }))),
    ...T.ctas.map((x, i) => Object.assign({ nombre: `cartel-${i + 1}-${slug(x.tag || x.tit).slice(0, 30)}` }, zoc({ t: 'c', i }))),
    { nombre: 'redes-me-gusta-seguinos-suscribite', dur: 10000, o: { capa: { t: 'r', i: 0 }, entrada: true, salida: 9200 } },
    { nombre: 'redes-loop', dur: 12000, o: { capa: { t: 'r', i: 0 }, repetir: true } },
    { nombre: 'rotador-sponsors-loop', dur: rotDur, o: { rot: true } }
  ];
  if (process.argv[2]) piezas = piezas.filter(x => x.nombre.startsWith(process.argv[2]));
  const paginas = [p0]; for (let i = 1; i < PARALELO; i++) paginas.push(await pagina(b));
  let sig = 0;
  await Promise.all(paginas.map(async p => { while (sig < piezas.length) await grabar(p, piezas[sig++]); }));
  await b.close();
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log('Videos en', salida);
})();
