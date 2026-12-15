// Arma index.html de la consola de zócalos cifrando los datos con el usuario y la clave del operador.
// Uso: BOT_USER=... BOT_PASS=... node build.js   (la clave no se guarda en el repo)
const fs = require('fs'), path = require('path'), { webcrypto: c } = require('crypto');
const AQUI = __dirname;
// canal secreto del relevo (ntfy): se crea una vez y se guarda fuera del repo para que los links de vMix no cambien
const FCANAL = path.join(AQUI, '.canal');
if (!fs.existsSync(FCANAL)) fs.writeFileSync(FCANAL, 'tt-' + require('crypto').randomBytes(12).toString('hex'));
const CANAL = process.env.BOT_CANAL || fs.readFileSync(FCANAL, 'utf8').trim();
const DATA = {
  canal: CANAL,
  integrantes: [
    { id: 'fede', nombre: 'Fede Aguirre', rol: 'Conducción', ig: 'fedeaguirreshow' },
    { id: 'guido', nombre: 'Guido Arellano', rol: 'Co-conducción', ig: 'garellano99_' },
    { id: 'nico', nombre: 'Nico Lahargou', rol: 'Panelista', ig: 'nico.lahargou' },
    { id: 'diego', nombre: 'Diego Ojeda', rol: 'Panelista', ig: 'die.ojeda_' },
    { id: 'juan', nombre: 'Juan Carnez', rol: 'Panelista', ig: 'juancarnez' },
    { id: 'eze', nombre: 'Eze Papagol', rol: 'Panelista', ig: 'ezemaximiliano' },
  ],
  extra: [
    { id: 'ig-tt', tab: 'SEGUINOS EN INSTAGRAM', izq: 'igg', nombre: true, handle: true, a: '@tercertiempo.nx', b: 'Clips, sorteos y todo lo del vivo',
      card: { k: 'Programa', n: 'Instagram de Tercer Tiempo', s: '@tercertiempo.nx' } },
  ],
  grupos: [
    { titulo: 'Sponsors', items: [
      { id: 'sp-tostado', tab: 'SPONSOR DE TERCER TIEMPO', izq: 'tostado', sep: '#3ff02a', sangria: true, a: '{pin}Av. Cabildo 2700', b: 'Esquina Pedro Rivera',
        card: { k: 'Sponsor', n: 'Tostado Café Club', s: 'Av. Cabildo 2700 · esq. Pedro Rivera' } },
      { id: 'sp-birras', tab: 'SPONSOR DE TERCER TIEMPO', izq: 'birras', sep: '#e8301c', sangria: true, a: '{ig}@birrasleon', b: 'Venta de bebidas · Flores, CABA',
        card: { k: 'Sponsor', n: 'Birras León', s: '@birrasleon · Flores, CABA' } },
    ] },
    { titulo: 'Redes y participación', items: [
      { id: 'wa', tab: '¡PARTICIPÁ DEL VIVO!', izq: 'wa', a: 'Escribinos por WhatsApp <em>11 7343-4292</em>',
        b: 'Mandanos tu mensaje y participá del programa · <span>+54 9 11 7343-4292</span>', card: { k: 'WhatsApp', n: 'Participá por WhatsApp', s: '+54 9 11 7343-4292' } },
      { id: 'wa-qr', tab: '¡PARTICIPÁ DEL VIVO!', izq: 'qrwa', a: 'Escaneá y escribinos por <em>WhatsApp</em>',
        b: '{wa}<span>+54 9 11 7343-4292</span> · Mandanos tu mensaje', card: { k: 'WhatsApp', n: 'WhatsApp con código QR', s: 'Escanean y les abre el chat' } },
      { id: 'suscribite', tab: 'SUSCRIBITE AL CANAL', izq: 'subs', min: true, a: 'Suscribite, activá la campanita y <em>comentá</em>',
        b: '{yt}youtube.com/@nexostudiosar', card: { k: 'YouTube', n: 'Suscribite y comentá', s: 'youtube.com/@nexostudiosar' } },
      { id: 'redes', tab: 'SEGUINOS EN REDES', izq: 'redes', min: true, a: 'Seguinos, suscribite y <em>comentá</em>',
        b: '{yt}@nexostudiosar {kick}tercertiempok {tw}tercertiempok {ig}@tercertiempo.nx', card: { k: 'Redes', n: 'Seguinos en redes', s: 'YouTube · Kick · Twitch · Instagram' } },
    ] },
    { titulo: 'Fechas especiales', items: [
      { id: 'feliz-navidad', tab: '¡FELIZ NAVIDAD!', izq: 'navi', a: '¡Feliz Navidad <em>les desea Tercer Tiempo</em>!',
        b: 'Gracias por acompañarnos cada domingo', card: { k: 'Domingo 20/12', n: '¡Feliz Navidad!', s: 'Saludo del Especial de Navidad' } },
      { id: 'feliz-2027', tab: '¡FELIZ AÑO NUEVO!', izq: 'fa', a: 'Brindamos con ustedes: <em>¡Feliz 2027!</em>',
        b: 'Gracias por acompañarnos este año · <span>Se viene la Temporada Summer 2027</span>', card: { k: 'Domingo 27/12', n: '¡Feliz 2027!', s: 'Saludo del Especial de Fin de Año' } },
    ] },
    { titulo: 'Cierre: próximo programa', items: [
      { id: 'desp-27', tab: '¡GRACIAS POR ACOMPAÑARNOS!', izq: 'cal:DIC:27', a: 'Los esperamos <em>el domingo que viene</em>',
        b: '<span>Domingo 27/12 · 21 h</span> · Especial de Fin de Año · YouTube · Kick · Twitch', card: { k: 'Al cierre del 20/12', n: 'Próximo: Domingo 27/12', s: 'Especial de Fin de Año · 21 h' } },
      { id: 'desp-3', tab: '¡GRACIAS POR ACOMPAÑARNOS!', izq: 'cal:ENE:3', a: 'Los esperamos <em>el domingo que viene</em>',
        b: '<span>Domingo 3/1 · 21 h</span> · Arranca la Temporada Summer 2027', card: { k: 'Al cierre del 27/12', n: 'Próximo: Domingo 3/1', s: 'Arranca la Temporada Summer 2027' } },
      { id: 'desp-summer', tab: '¡GRACIAS POR ACOMPAÑARNOS!', izq: 'sol', a: 'Los esperamos <em>el domingo que viene</em>',
        b: '<span>Domingos 21 a 23 h</span> · Temporada Summer 2027 · YouTube · Kick · Twitch', card: { k: 'Cierre de enero', n: 'Todos los domingos', s: 'Temporada Summer 2027 · 21 h' } },
    ] },
  ],
  creditos: [
    ['Conducción', ['Fede Aguirre']],
    ['Co-conducción', ['Guido Arellano']],
    ['Panelistas', ['Nico Lahargou', 'Diego Ojeda', 'Juan Carnez', 'Ezequiel Papagol']],
    ['Producción general', ['Fabricio Ortega']],
    ['Producción ejecutiva', ['Nexo Studios', 'Staff de Tercer Tiempo']],
    ['Operación técnica', ['Néstor "El Mago"']],
    ['Asistente de operación técnica', ['Ciro Silva']],
    ['Sonido', ['Larry']],
    ['Community manager', ['Mica Liporacci']],
  ],
};
if (require.main !== module) { module.exports = DATA; return; }
(async () => {
  const u = process.env.BOT_USER, p = process.env.BOT_PASS;
  if (!u || !p) { console.error('Faltan BOT_USER / BOT_PASS'); process.exit(1); }
  const salt = c.getRandomValues(new Uint8Array(16)), iv = c.getRandomValues(new Uint8Array(12));
  const base = await c.subtle.importKey('raw', new TextEncoder().encode(u.trim().toLowerCase() + ':' + p), 'PBKDF2', false, ['deriveBits']);
  const raw = new Uint8Array(await c.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: 200000 }, base, 256));
  const k = await c.subtle.importKey('raw', raw, 'AES-GCM', false, ['encrypt']);
  const ct = new Uint8Array(await c.subtle.encrypt({ name: 'AES-GCM', iv }, k, new TextEncoder().encode(JSON.stringify(DATA))));
  const qrg = require('./js/qrcode.js'); const q = qrg(0, 'M'); q.addData('https://wa.me/5491173434292'); q.make();
  const n = q.getModuleCount(); let d = '';
  for (let r = 0; r < n; r++) for (let x = 0; x < n; x++) if (q.isDark(r, x)) d += `M${x} ${r}h1v1h-1z`;
  const QRWA = `<svg viewBox="-2 -2 ${n + 4} ${n + 4}" shape-rendering="crispEdges"><rect x="-2" y="-2" width="${n + 4}" height="${n + 4}" fill="#fff"/><path d="${d}" fill="#06140a"/></svg>`;
  const html = fs.readFileSync(path.join(AQUI, 'plantilla.html'), 'utf8').replace('__QRWA__', QRWA).replace('__CIF__', Buffer.concat([salt, iv, ct]).toString('base64'));
  fs.writeFileSync(path.join(AQUI, 'index.html'), html);
  console.log('ok index.html', html.length);
})();
