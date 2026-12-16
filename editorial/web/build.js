// Arma la web privada de la biblioteca editorial en web/dist/.
// Todo el contenido (datos, textos, imágenes y videos) sale encriptado con AES-256-GCM;
// la clave se deriva de usuario + clave con PBKDF2-SHA256. Ni el usuario ni la clave
// quedan escritos en ningún archivo: se pasan por variables de entorno.
//
// Uso: USUARIO=... CLAVE=... node web/build.js
const fs = require('fs'), path = require('path'), crypto = require('crypto');
const raiz = path.resolve(__dirname, '..');
const dist = path.join(__dirname, 'dist');
const USUARIO = (process.env.USUARIO || '').trim().toLowerCase(), CLAVE = process.env.CLAVE || '';
if (!USUARIO || !CLAVE) { console.error('Faltan USUARIO y CLAVE en el entorno.'); process.exit(1); }

const ITER = 600000, sal = crypto.randomBytes(16);
const clave = crypto.pbkdf2Sync(`${USUARIO}\n${CLAVE}`, sal, ITER, 32, 'sha256');
const cifrar = buf => {
  const iv = crypto.randomBytes(12), c = crypto.createCipheriv('aes-256-gcm', clave, iv);
  return Buffer.concat([iv, c.update(buf), c.final(), c.getAuthTag()]);
};
// paquete: [4 bytes largo del índice][índice JSON {nombre:[inicio,largo,tipo]}][bytes]
const paquete = archivos => {
  const idx = {}; let off = 0; const partes = [];
  for (const [nombre, ruta] of archivos) {
    const b = fs.readFileSync(ruta);
    idx[nombre] = [off, b.length, ruta.endsWith('.mp4') ? 'video/mp4' : ruta.endsWith('.mp3') ? 'audio/mpeg' : 'image/jpeg'];
    off += b.length; partes.push(b);
  }
  const h = Buffer.from(JSON.stringify(idx)), len = Buffer.alloc(4); len.writeUInt32BE(h.length);
  return Buffer.concat([len, h, ...partes]);
};

fs.rmSync(dist, { recursive: true, force: true });
fs.mkdirSync(path.join(dist, 'm'), { recursive: true });
const escribir = (nombre, buf) => { fs.writeFileSync(path.join(dist, nombre), cifrar(buf).toString('base64')); /* .txt: el hosting no sirve binarios */ return buf.length; };

// ---------- datos y documentos ----------
const semana = 'semana-01', datosDir = path.join(raiz, semana, 'datos');
const items = fs.readdirSync(datosDir).filter(f => f.endsWith('.json')).sort()
  .flatMap(f => JSON.parse(fs.readFileSync(path.join(datosDir, f), 'utf8')));
const leer = r => fs.readFileSync(path.join(raiz, r), 'utf8');
const elegidas = JSON.parse(leer('direccion/elegidas.json'));
const datos = {
  generado: new Date().toISOString(), semana,
  items,
  elegidas,
  docs: {
    readme: leer('README.md'), grilla: leer(`${semana}/grilla.md`),
    direccion: leer('direccion/README.md'), tendencias: leer('direccion/tendencias.md'), sonido: leer('direccion/sonido.md'),
  },
};
escribir('datos.txt', Buffer.from(JSON.stringify(datos)));

// ---------- imágenes por marca y día ----------
const proy = path.join(raiz, 'PROYECTO');
const todos = [];
(function rec(d) { for (const f of fs.readdirSync(d)) { const p = path.join(d, f); fs.statSync(p).isDirectory() ? rec(p) : todos.push(p); } })(proy);
const grupos = {};
for (const p of todos) {
  const n = path.basename(p), m = n.match(/^(FABBENOK|HUELGA_AFECTIVA)_(\d{4}-\d{2}-\d{2})_/);
  if (!m) continue;
  const clave = `${m[1] === 'FABBENOK' ? 'fab' : 'ha'}-${m[2]}`;
  (grupos[clave] = grupos[clave] || []).push([n, p]);
}
let total = 0;
for (const [g, arch] of Object.entries(grupos)) total += escribir(`m/${g}.txt`, paquete(arch.sort()));
const lab = fs.readdirSync(path.join(raiz, 'direccion/laboratorio')).filter(f => f.endsWith('.jpg')).sort()
  .map(f => [f, path.join(raiz, 'direccion/laboratorio', f)]);
const hojas = fs.readdirSync(path.join(raiz, semana)).filter(f => f.startsWith('hoja_contacto') && f.endsWith('.jpg'))
  .map(f => [f, path.join(raiz, semana, f)]);
total += escribir('m/direccion.txt', paquete([...lab, ...hojas]));

// ---------- página ----------
let html = fs.readFileSync(path.join(__dirname, 'index.html'), 'utf8');
html = html.replace('__SAL__', sal.toString('base64')).replace('__ITER__', String(ITER))
           .replace('__GRUPOS__', JSON.stringify(Object.keys(grupos).sort()));
fs.writeFileSync(path.join(dist, 'index.html'), html);
console.log(`${items.length} piezas · ${Object.keys(grupos).length + 1} paquetes · ${(total / 1048576).toFixed(1)} MB`);
