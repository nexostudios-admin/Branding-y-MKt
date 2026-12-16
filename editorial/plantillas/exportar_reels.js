// Renderiza reels a MP4 (1080x1920, 24 fps, H.264) con el motor plantillas/reel.html y les mezcla la música.
// Uso: node plantillas/exportar_reels.js <semana-NN|ruta.json> [filtro] [--salida dir] [--workers N] [--crf N] [--lista ids.txt] [--forzar]
// --lista: solo los ids que figuran en ese archivo (por ejemplo plan/material_nuevo_cambios.txt).
// Sin --salida, deja cada video en PROYECTO/<MARCA>/<MES>/SEMANA_NN/REELS/<id>.mp4
const path = require('path'), fs = require('fs'), { spawn } = require('child_process');
let chromium; try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node-tools/node_modules/playwright')); }
const raiz = path.resolve(__dirname, '..');
const args = process.argv.slice(2), opt = k => { const i = args.indexOf(k); return i >= 0 ? args.splice(i, 2)[1] : null; };
const lista = opt('--lista'), salida = opt('--salida'), WORKERS = Number(opt('--workers') || 3), CRF = opt('--crf') || '23', FPS = 24;
const [fuente, filtro = ''] = args.filter(a => !a.startsWith('--'));
const MESES = ['ENERO','FEBRERO','MARZO','ABRIL','MAYO','JUNIO','JULIO','AGOSTO','SEPTIEMBRE','OCTUBRE','NOVIEMBRE','DICIEMBRE'];

function cargarItems(){
  if (fuente.endsWith('.json')) return JSON.parse(fs.readFileSync(fuente, 'utf8'));
  const d = path.join(raiz, fuente, 'datos');
  return fs.readdirSync(d).filter(f => f.endsWith('_reels.json')).sort().flatMap(f => JSON.parse(fs.readFileSync(path.join(d, f), 'utf8')));
}
function destino(item, proyecto){
  if (salida && !proyecto) return path.join(salida, item.id + '.mp4');
  const num = (fuente.match(/semana-(\d+)/) || [,'00'])[1].padStart(2, '0');
  const marca = item.marca === 'FABBenok' ? 'FABBenok' : 'HUELGA_AFECTIVA';
  return path.join(raiz, 'PROYECTO', marca, MESES[Number(item.fecha.slice(5,7)) - 1], `SEMANA_${num}`, 'REELS', item.id + '.mp4');
}
function musica(item, out){
  const nom = (item.audio && item.audio.archivo) || item.id + '_MUSICA.mp3';
  const cands = [path.join(path.dirname(out), nom), path.join(path.dirname(destino(item, true)), nom), path.join(raiz, 'musica', nom)];
  return cands.find(f => fs.existsSync(f)) || null;
}
async function renderReel(page, item){
  const out = destino(item); fs.mkdirSync(path.dirname(out), { recursive: true });
  const info = await page.evaluate(it => window.cargar(it), item);
  await page.evaluate(() => document.fonts.ready);
  const n = Math.round(info.duracion * FPS), mp3 = musica(item, out);
  const ff = ['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-'];
  if (mp3) ff.push('-i', mp3);
  ff.push('-map','0:v', ...(mp3 ? ['-map','1:a','-c:a','aac','-b:a','160k','-af',`afade=t=out:st=${Math.max(0, info.duracion - 1.2)}:d=1.2`] : []),
    '-c:v','libx264','-preset','veryfast','-crf',CRF,'-pix_fmt','yuv420p','-r',String(FPS),'-t',String(info.duracion),'-movflags','+faststart', out);
  const p = spawn('ffmpeg', ff, { stdio: ['pipe','inherit','inherit'] });
  const fin = new Promise((ok, mal) => p.on('close', c => c === 0 ? ok() : mal(new Error('ffmpeg ' + c))));
  let previa = null, buf = null, tomadas = 0;
  for (let i = 0; i < n; i++) {
    const firma = await page.evaluate(t => window.irA(t), i / FPS);
    if (firma !== previa || !buf) { buf = await page.screenshot({ type: 'jpeg', quality: 90 }); tomadas++; previa = firma; }
    if (!p.stdin.write(buf)) await new Promise(r => p.stdin.once('drain', r));
  }
  p.stdin.end(); await fin;
  return { out, n, tomadas, mp3: !!mp3 };
}
(async () => {
  require('./clips.js')();                            // cuadros de los clips de video (solo si faltan)
  const ids = lista ? new Set(fs.readFileSync(lista, 'utf8').split(/\s+/).filter(Boolean)) : null;
  const items = cargarItems().filter(i => (!filtro || i.id.includes(filtro)) && (!ids || ids.has(i.id)));
  const pend = items.filter(i => !fs.existsSync(destino(i)) || args.includes('--forzar'));
  console.log(`${items.length} reels, ${pend.length} por renderizar`);
  const b = await chromium.launch();
  let k = 0, hechos = 0; const t0 = Date.now();
  await Promise.all(Array.from({ length: Math.min(WORKERS, pend.length) }, async () => {
    const page = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 1 });
    page.on('pageerror', e => console.error('error de página:', e.message));
    await page.goto('file://' + path.join(__dirname, 'reel.html'));
    while (k < pend.length) {
      const item = pend[k++];
      try { const r = await renderReel(page, item); hechos++;
        console.log(`[${hechos}/${pend.length}] ${item.id}  ${r.n} cuadros (${r.tomadas} distintos)${r.mp3 ? ' + música' : ''}  ${((Date.now()-t0)/1000).toFixed(0)} s`);
      } catch (e) { console.error('FALLÓ', item.id, e.message); }
    }
    await page.close();
  }));
  await b.close();
})();
