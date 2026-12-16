// Prepara los cuadros de los clips de video para el motor de reels (assets/video/clips.js):
// cada tramo pasa a JPG 1080x1920 en blanco y negro, 24 cuadros por segundo de reel (con la velocidad
// del clip ya aplicada), encuadrado por la cara. Uso: node plantillas/clips.js [--forzar]
// exportar_reels.js lo llama solo antes de renderizar.
const path = require('path'), fs = require('fs'), { execFileSync } = require('child_process');
const raiz = path.resolve(__dirname, '..');
const FPS = 24, W = 1080, H = 1920;
function preparar(forzar){
  const C = require(path.join(raiz, 'assets', 'video', 'clips.js'));
  for (const [k, c] of Object.entries(C)) {
    const dir = path.join(raiz, 'assets', 'video', 'cuadros', k), marca = path.join(dir, 'listo.json');
    if (!forzar && fs.existsSync(marca) && JSON.parse(fs.readFileSync(marca)).firma === JSON.stringify(c)) continue;
    fs.rmSync(dir, { recursive: true, force: true }); fs.mkdirSync(dir, { recursive: true });
    const src = path.join(raiz, 'assets', 'video', c.src);
    const [w, h] = execFileSync('ffprobe', ['-v','error','-select_streams','v','-show_entries','stream=width,height','-of','csv=p=0', src]).toString().trim().split(',').map(Number);
    const s = Math.max(W / w, H / h) * (c.zoom || 1), sw = Math.round(w * s / 2) * 2, sh = Math.round(h * s / 2) * 2;
    const x = Math.round(Math.min(Math.max(c.fx * sw - W / 2, 0), sw - W)), y = Math.round(Math.min(Math.max(c.fy * sh - H * .3, 0), sh - H));
    const vf = `setpts=(PTS-STARTPTS)/${c.vel},fps=${FPS},scale=${sw}:${sh},crop=${W}:${H}:${x}:${y},format=gray,eq=contrast=1.12`;
    execFileSync('ffmpeg', ['-v','error','-y','-ss',String(c.ini),'-to',String(c.fin),'-i',src,'-vf',vf,'-q:v','3',path.join(dir,'%04d.jpg')]);
    const n = fs.readdirSync(dir).filter(f => f.endsWith('.jpg')).length;
    fs.writeFileSync(marca, JSON.stringify({ firma: JSON.stringify(c), cuadros: n }));
    console.log(`clip ${k}: ${n} cuadros`);
  }
  // índice que lee reel.html (cantidad de cuadros de cada clip)
  const idx = {}; for (const k of Object.keys(C)) idx[k] = JSON.parse(fs.readFileSync(path.join(raiz, 'assets', 'video', 'cuadros', k, 'listo.json'))).cuadros;
  fs.writeFileSync(path.join(raiz, 'assets', 'video', 'cuadros', 'indice.js'), 'window.CLIP_CUADROS = ' + JSON.stringify(idx) + ';\n');
}
module.exports = preparar;
if (require.main === module) preparar(process.argv.includes('--forzar'));
