// Exporta la gráfica de Crearte para vMix, con fondo transparente (1920×1080):
//  - png/: cada zócalo, título y la mosca quieta
//  - video/: cada zócalo y título animado (entra, queda 6 s y sale) en .mov QuickTime Animation con alfa
// Uso: python3 build.py && node exportar.js   (necesita Playwright y ffmpeg)
const { chromium } = require('playwright');
const { execFileSync } = require('child_process');
const fs = require('fs'), path = require('path'), os = require('os');
const FPS = 30, QUEDA = 6;
const aqui = __dirname, html = 'file://' + path.join(aqui, 'Crearte_grafica.html') + '#png';
// Solo los zócalos con datos confirmados; los de invitado y banda se completan en el panel el día del programa
const ZOCALOS = [0, 1, 4];
const slug = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\*/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 40);

(async () => {
  for (const d of ['png', 'video']) fs.mkdirSync(path.join(aqui, d), { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto(html); await p.evaluate(() => document.fonts.ready);
  const textos = await p.evaluate(() => window.__textos());
  const fin = () => p.evaluate(() => Math.max(0, ...document.getAnimations().filter(a => a.animationName !== 'late').map(a => a.effect.getComputedTiming().endTime)) / 1000);
  const foto = f => p.screenshot({ path: f, omitBackground: true });

  const piezas = [
    ...ZOCALOS.map((i, n) => ({ tipo: 'zocalo', i, nombre: `zocalo-${n + 1}-${slug(textos.zocalos[i].nom)}` })),
    ...textos.titulos.map((t, i) => ({ tipo: 'titulo', i, nombre: `titulo-${i + 1}-${slug(t.tit)}` })),
  ];
  for (const x of piezas) {
    const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'crearte-'));
    let k = 0; const cuadro = () => path.join(tmp, String(k++).padStart(4, '0') + '.png');
    await p.evaluate(o => window.__cuadro(o), { ...x, preparar: true, fase: 'entra', t: 0 });
    const tin = await fin();
    for (let f = 0; f <= Math.ceil(tin * FPS); f++) { await p.evaluate(o => window.__cuadro(o), { ...x, fase: 'entra', t: f / FPS }); await foto(cuadro()); }
    const quieto = path.join(aqui, 'png', x.nombre + '.png'); fs.copyFileSync(path.join(tmp, String(k - 1).padStart(4, '0') + '.png'), quieto);
    for (let f = 0; f < QUEDA * FPS; f++) fs.copyFileSync(quieto, cuadro());
    await p.evaluate(o => window.__cuadro(o), { ...x, fase: 'sale', t: 0 });
    const tout = await fin();
    for (let f = 1; f <= Math.ceil(tout * FPS) + 1; f++) { await p.evaluate(o => window.__cuadro(o), { ...x, fase: 'sale', t: f / FPS }); await foto(cuadro()); }
    execFileSync('ffmpeg', ['-y', '-loglevel', 'error', '-framerate', String(FPS), '-i', path.join(tmp, '%04d.png'), '-c:v', 'qtrle', '-pix_fmt', 'argb', path.join(aqui, 'video', x.nombre + '.mov')]);
    fs.rmSync(tmp, { recursive: true });
    console.log(x.nombre, `entra ${tin.toFixed(2)} s · sale ${tout.toFixed(2)} s`);
  }
  await p.evaluate(o => window.__cuadro(o), { tipo: 'mosca', preparar: true, fase: 'entra', t: 5 });
  await foto(path.join(aqui, 'png', 'mosca-en-vivo.png'));
  await p.evaluate(o => window.__cuadro(o), { tipo: 'mosca', preparar: true, vivo: false, fase: 'entra', t: 5 });
  await foto(path.join(aqui, 'png', 'mosca.png'));
  await b.close();
})();
