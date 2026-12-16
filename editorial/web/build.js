// Arma la web privada de la temporada en web/dist/.
// Todo el contenido (datos, textos, imágenes y videos) sale cifrado con AES-256-GCM; la clave se deriva
// de usuario + clave con PBKDF2-SHA256. Ni el usuario ni la clave quedan escritos en ningún archivo:
// se pasan por variables de entorno.
//
// El cifrado es estable: la sal está en web/sal.txt (no es secreta) y el IV de cada archivo se deriva del
// contenido (HMAC), así un archivo que no cambió sale idéntico y una nueva publicación sube solo lo nuevo.
// Las imágenes y los videos se recomprimen para la web (caché en web/.cache, fuera del repo).
//
// Uso: USUARIO=... CLAVE=... node web/build.js
const fs = require('fs'), path = require('path'), crypto = require('crypto'), { execFileSync } = require('child_process');
const raiz = path.resolve(__dirname, '..');
const dist = path.join(__dirname, 'dist'), cacheDir = path.join(__dirname, '.cache');
const USUARIO = (process.env.USUARIO || '').trim().toLowerCase(), CLAVE = process.env.CLAVE || '';
if (!USUARIO || !CLAVE) { console.error('Faltan USUARIO y CLAVE en el entorno.'); process.exit(1); }

const ITER = 600000;
const salRuta = path.join(__dirname, 'sal.txt');
if (!fs.existsSync(salRuta)) fs.writeFileSync(salRuta, crypto.randomBytes(16).toString('base64') + '\n');
const sal = Buffer.from(fs.readFileSync(salRuta, 'utf8').trim(), 'base64');
const clave = crypto.pbkdf2Sync(`${USUARIO}\n${CLAVE}`, sal, ITER, 32, 'sha256');
const claveIV = crypto.createHmac('sha256', clave).update('iv').digest();
const cifrar = buf => {
  const iv = crypto.createHmac('sha256', claveIV).update(buf).digest().subarray(0, 12);
  const c = crypto.createCipheriv('aes-256-gcm', clave, iv);
  return Buffer.concat([iv, c.update(buf), c.final(), c.getAuthTag()]);
};

// ---------- versiones para la web (con caché) ----------
fs.mkdirSync(cacheDir, { recursive: true });
const JPG_Q = '5', VIDEO_CRF = '30', VIDEO_ALTO = 1280;   // JPG ≈ calidad 80; video 720×1280 (el sitio tiene que entrar en 1 GB)
function paraWeb(ruta){
  const st = fs.statSync(ruta), ext = path.extname(ruta).toLowerCase();
  if (ext === '.mp3') return fs.readFileSync(ruta);
  const h = crypto.createHash('sha1').update(`${ruta}|${st.size}|${st.mtimeMs}|${JPG_Q}|${VIDEO_CRF}`).digest('hex').slice(0, 16);
  const out = path.join(cacheDir, h + ext);
  if (!fs.existsSync(out)) {
    const tmp = out + '.tmp' + ext;
    if (ext === '.mp4') execFileSync('ffmpeg', ['-y','-loglevel','error','-i',ruta,'-vf',`scale=-2:${VIDEO_ALTO}`,'-c:v','libx264','-preset','medium','-crf',VIDEO_CRF,'-pix_fmt','yuv420p','-c:a','aac','-b:a','96k','-movflags','+faststart',tmp]);
    else execFileSync('ffmpeg', ['-y','-loglevel','error','-i',ruta,'-q:v',JPG_Q,tmp]);
    if (fs.statSync(tmp).size >= st.size) fs.copyFileSync(ruta, tmp);   // si recomprimir no achica, va el original
    fs.renameSync(tmp, out);
  }
  return fs.readFileSync(out);
}
const TIPO = r => r.endsWith('.mp4') ? 'video/mp4' : r.endsWith('.mp3') ? 'audio/mpeg' : 'image/jpeg';
// paquete: [4 bytes largo del índice][índice JSON {nombre:[inicio,largo,tipo]}][bytes]
const paquete = archivos => {
  const idx = {}; let off = 0; const partes = [];
  for (const [nombre, ruta] of archivos) {
    const b = paraWeb(ruta);
    idx[nombre] = [off, b.length, TIPO(ruta)]; off += b.length; partes.push(b);
  }
  const h = Buffer.from(JSON.stringify(idx)), len = Buffer.alloc(4); len.writeUInt32BE(h.length);
  return Buffer.concat([len, h, ...partes]);
};

fs.mkdirSync(path.join(dist, 'm'), { recursive: true });
fs.mkdirSync(path.join(dist, 's'), { recursive: true });
const escritos = new Set();
const escribir = (nombre, buf) => {
  const ruta = path.join(dist, nombre), datos = cifrar(buf); escritos.add(nombre);
  if (!fs.existsSync(ruta) || !fs.readFileSync(ruta).equals(datos)) fs.writeFileSync(ruta, datos);
  return datos.length;
};

// ---------- semanas ----------
const leer = r => fs.readFileSync(path.join(raiz, r), 'utf8');
const temporada = JSON.parse(leer('plan/temporada.json'));
const MESES = { DICIEMBRE: 'Diciembre', ENERO: 'Enero', FEBRERO: 'Febrero', MARZO: 'Marzo' };
const porSemana = {};
for (const d of temporada.dias) (porSemana[d.semana] = porSemana[d.semana] || []).push(d);
const semanas = [{ num: 1, desde: '2026-12-15', hasta: '2026-12-21', mes: 'Diciembre', tema: 'Volver a creer',
                   subtema_fab: 'Ocupado no es construir', subtema_ha: 'Amar sin pertenecer' }];
for (const [n, ds] of Object.entries(porSemana)) semanas.push({ num: +n, desde: ds[0].fecha, hasta: ds[ds.length-1].fecha,
  mes: MESES[ds[0].mes] || ds[0].mes, tema: ds[0].tema_mes, subtema_fab: ds[0].subtema_fab, subtema_ha: ds[0].subtema_ha,
  especiales: ds.filter(d => d.especial).map(d => [d.fecha, d.especial]) });
const listas = [];
let totalPiezas = 0;
for (const s of semanas) {
  const dir = path.join(raiz, `semana-${String(s.num).padStart(2,'0')}`, 'datos');
  if (!fs.existsSync(dir)) continue;
  const items = fs.readdirSync(dir).filter(f => f.endsWith('.json')).sort().flatMap(f => JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')));
  if (!items.length) continue;
  s.piezas = items.length; s.aprobadas = items.filter(i => i.estado === 'aprobado').length; totalPiezas += items.length;
  escribir(`s/${String(s.num).padStart(2,'0')}.bin`, Buffer.from(JSON.stringify(items)));
  listas.push(s);
}

// documento de temporada (tabla de semanas)
const dm = f => `${f.slice(8)}/${f.slice(5,7)}`;
const docTemporada = `# Temporada diciembre 2026 – marzo 2027\n\n${listas.length} semanas cargadas · ${totalPiezas.toLocaleString('es-AR')} piezas.\n\n| Semana | Fechas | Mes · tema | FABBenok | Huelga Afectiva |\n|---|---|---|---|---|\n` +
  semanas.map(s => `| ${String(s.num).padStart(2,'0')}${listas.includes(s) ? '' : ' (pendiente)'} | ${dm(s.desde)} – ${dm(s.hasta)} | ${s.mes} · ${s.tema} | ${s.subtema_fab} | ${s.subtema_ha} |`).join('\n') +
  `\n\nFechas especiales: ${semanas.flatMap(s => s.especiales || []).map(([f, e]) => `${dm(f)} ${e}`).join(' · ')}.\n`;
const datos = {
  generado: new Date().toISOString().slice(0, 10), semanas: listas,
  elegidas: JSON.parse(leer('direccion/elegidas.json')),
  docs: { readme: leer('README.md'), temporada: docTemporada, grilla: leer('semana-01/grilla.md'), brief: leer('plan/brief_redaccion.md'),
          direccion: leer('direccion/README.md'), tendencias: leer('direccion/tendencias.md'), sonido: leer('direccion/sonido.md') },
};
escribir('datos.bin', Buffer.from(JSON.stringify(datos)));

// ---------- medios por marca y día ----------
const todos = [];
(function rec(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); fs.statSync(p).isDirectory() ? rec(p) : todos.push(p); } })(path.join(raiz, 'PROYECTO'));
const grupos = {};
for (const p of todos) {
  const n = path.basename(p), m = n.match(/^(FABBENOK|HUELGA_AFECTIVA)_(\d{4}-\d{2}-\d{2})_/);
  if (!m || !/\.(jpg|mp4|mp3)$/.test(n)) continue;
  // si el reel ya tiene video, la música va dentro: no se suma el mp3 aparte
  if (n.endsWith('_MUSICA.mp3') && fs.existsSync(p.replace('_MUSICA.mp3', '.mp4'))) continue;
  const g = `${m[1] === 'FABBENOK' ? 'fab' : 'ha'}-${m[2]}`;
  (grupos[g] = grupos[g] || []).push([n, p]);
}
let total = 0, k = 0;
for (const [g, arch] of Object.entries(grupos).sort()) {
  total += escribir(`m/${g}.bin`, paquete(arch.sort()));
  if (++k % 20 === 0) console.log(`  ${k}/${Object.keys(grupos).length} días…`);
}
const lab = fs.readdirSync(path.join(raiz, 'direccion/laboratorio')).filter(f => f.endsWith('.jpg')).sort().map(f => [f, path.join(raiz, 'direccion/laboratorio', f)]);
const hojas = fs.readdirSync(path.join(raiz, 'semana-01')).filter(f => f.startsWith('hoja_contacto') && f.endsWith('.jpg')).map(f => [f, path.join(raiz, 'semana-01', f)]);
total += escribir('m/direccion.bin', paquete([...lab, ...hojas]));

// archivos de una publicación anterior que ya no corresponden
for (const sub of ['', 'm', 's']) for (const f of fs.readdirSync(path.join(dist, sub))) {
  const rel = sub ? `${sub}/${f}` : f;
  if ((f.endsWith('.bin') || f.endsWith('.txt')) && !escritos.has(rel)) fs.rmSync(path.join(dist, rel));
}

// ---------- página ----------
let html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
html = html.replace('__SAL__', sal.toString('base64')).replace('__ITER__', String(ITER)).replace('__GRUPOS__', JSON.stringify(Object.keys(grupos).sort()));
fs.writeFileSync(path.join(dist, 'index.html'), html);
console.log(`${totalPiezas} piezas en ${listas.length} semanas · ${Object.keys(grupos).length + 1} paquetes de medios · ${(total / 1048576).toFixed(1)} MB`);
