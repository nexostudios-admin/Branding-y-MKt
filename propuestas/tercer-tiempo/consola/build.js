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
    { titulo: 'Programa 27/12 · Especial de Fin de Año (en orden)', items: [
      { id: 'f-bienvenida', tab: '¡BIENVENIDOS!', izq: 'fa', a: 'Tercer Tiempo · <em>Especial de Fin de Año</em>',
        b: 'Domingo 27/12 · En vivo por YouTube, Kick y Twitch', card: { k: 'Apertura · 21:00', n: 'Bienvenida: Especial de Fin de Año', s: 'Presentación del programa · Fede' } },
      { id: 'f-reel', tab: 'ANALIZANDO EL REEL', izq: 'reel', a: 'Analizando el reel: <em>los mejores del año</em>',
        b: 'Con <span>Nico «Cuervo» Lahargou</span> · participan todos', card: { k: 'Sección · 21:15', n: 'Analizando el reel: los mejores del año', s: 'Nico «Cuervo» Lahargou y todos' } },
      { id: 'f-birras', tab: 'INVITADOS', izq: 'birras', sep: '#e8301c', sangria: true, a: 'Nos visitan los dueños de <em>Birras León</em>',
        b: '{ig}@birrasleon · Venta de bebidas · Flores, CABA', card: { k: 'Invitados · 21:30', n: 'Invitados: los dueños de Birras León', s: '@birrasleon · Flores, CABA' } },
      { id: 'f-wally', tab: 'ANALIZANDO EL REEL', izq: 'reel', a: 'Reaccionamos al reel viral de <em>Wally</em>',
        b: 'Con los dueños de <span>Birras León</span>', card: { k: 'Invitados · 21:35', n: 'El reel viral de Wally', s: 'Reacción con Birras León' } },
      { id: 'sorteo-birras', tab: '¡SORTEO NAVIDEÑO!', izq: 'birras', sep: '#e8303c', sangria: true, a: 'Camisetas de <em>Boca y River</em> + bebidas',
        b: 'Seguí a {ig}@nexo.studios.ar @birrasleon @tercertiempo.nx · comentá y compartí la publicación', card: { k: 'Anticipo · 21:45', n: 'Sorteo Birras León: camisetas y bebidas', s: 'Seguir 3 cuentas · comentar · compartir' } },
      { id: 'f-receso', tab: 'YA VOLVEMOS', izq: 'fa', a: 'Receso: <em>volvemos en 5 minutos</em>',
        b: 'A la vuelta, <span>sorteamos las camisetas de Boca y River</span>', card: { k: 'Receso · 21:50', n: 'Receso: ya volvemos', s: 'A la vuelta, el sorteo' } },
      { id: 'f-sorteo', tab: '¡SORTEO EN VIVO!', izq: 'birras', sep: '#e8303c', sangria: true, a: 'Sorteamos las camisetas de <em>Boca y River</em>',
        b: 'Y las bebidas · gentileza de <span>Birras León</span> {ig}@birrasleon', card: { k: 'Sorteo · 22:00', n: 'Sorteo en vivo: camisetas y bebidas', s: 'Gentileza de Birras León' } },
      { id: 'f-monami', tab: 'EN VIVO EN EL ESTUDIO', izq: 'nota', a: 'Música en vivo: <em>Monami</em>',
        b: 'Banda de cumbia · {ig}@monamicumbia', card: { k: 'Monami · 22:10', n: 'Monami en vivo', s: 'Música y entrevista' } },
      { id: 'f-cierre', tab: 'CIERRE DEL AÑO', izq: 'fa', a: 'Sueños cumplidos y <em>proyectos para 2027</em>',
        b: 'El resumen del año de cada uno · Participan todos', card: { k: 'Cierre · 22:35', n: 'Cierre del año', s: 'Sueños cumplidos · proyectos 2027' } },
      { id: 'feliz-2027', tab: '¡FELIZ AÑO NUEVO!', izq: 'fa', a: 'Brindamos con ustedes: <em>¡Feliz 2027!</em>',
        b: 'Gracias por acompañarnos este año · <span>Se viene la Temporada Summer 2027</span>', card: { k: 'Brindis · 22:50', n: '¡Feliz 2027!', s: 'Brindis de fin de año' } },
      { id: 'desp-3', tab: '¡GRACIAS POR ACOMPAÑARNOS!', izq: 'cal:ENE:3', a: 'Los esperamos <em>el domingo que viene</em>',
        b: '<span>Domingo 3/1 · 21 h</span> · Arranca la Temporada Summer 2027', card: { k: 'Cierre · 22:57', n: 'Próximo: Domingo 3/1', s: 'Arranca la Temporada Summer 2027' } },
    ] },
    { titulo: 'Sponsors', items: [
      { id: 'sp-tostado', tab: 'SPONSOR DE TERCER TIEMPO', izq: 'tostado', sep: '#3ff02a', sangria: true, a: '{pin}Av. Cabildo 2700', b: 'Esquina Pedro Rivera',
        card: { k: 'Sponsor', n: 'Tostado Café Club', s: 'Av. Cabildo 2700 · esq. Pedro Rivera' } },
      { id: 'sp-birras', tab: 'SPONSOR DE TERCER TIEMPO', izq: 'birras', sep: '#e8301c', sangria: true, a: '{ig}@birrasleon', b: 'Venta de bebidas · Flores, CABA',
        card: { k: 'Sponsor', n: 'Birras León', s: '@birrasleon · Flores, CABA' } },
      { id: 'sp-masherr', tab: 'SPONSOR DE TERCER TIEMPO', izq: 'masherr', sep: '#4a6fd1', sangria: true, a: '{ig}@masherrferreteria', b: 'masherrferreteria.com.ar · Hipólito Yrigoyen 4335, Villa Lynch',
        card: { k: 'Sponsor · nuevo', n: 'Masherr Ferretería', s: '@masherrferreteria · Villa Lynch, San Martín' } },
      { id: 'sp-rica', tab: 'SPONSOR DE TERCER TIEMPO', izq: 'rica', sep: '#86a052', sangria: true, a: '{ig}@rica_vianda', b: 'Viandas caseras saludables · Pedidos por WhatsApp {wa}<span>11 2846-6595</span>',
        card: { k: 'Sponsor · nuevo', n: 'Rica Viandas', s: '@rica_vianda · WhatsApp 11 2846-6595' } },
      { id: 'promo-rica', tab: 'PROMO EXCLUSIVA · RICA VIANDAS', izq: 'rica', sep: '#e8914a', sangria: true, a: 'Pedí con el código <em>TERCER TIEMPO</em>',
        b: '<span>15% de descuento</span> · {wa}11 2846-6595 · {ig}@rica_vianda', card: { k: 'Promo', n: 'Promo Rica: 15% OFF', s: 'Código TERCER TIEMPO · 15% de descuento' } },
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
    { titulo: 'Sorteo Masherr (anuncio del ganador)', items: [
      { id: 'sorteo-nav', tab: '¡SORTEO NAVIDEÑO!', izq: 'masherr', sep: '#e8303c', sangria: true, a: 'Ganate un <em>kit de herramientas</em>',
        b: 'Seguí a {ig}@tercertiempo.nx @masherrferreteria @nexo.studios.ar · comentá y compartí la publicación', card: { k: 'Sorteo Masherr', n: 'Sorteo navideño: kit de herramientas', s: 'Seguir 3 cuentas · comentar · compartir' } },
    ] },
    { titulo: 'Cierre de enero', items: [
      { id: 'desp-summer', tab: '¡GRACIAS POR ACOMPAÑARNOS!', izq: 'sol', a: 'Los esperamos <em>el domingo que viene</em>',
        b: '<span>Domingos 21 a 23 h</span> · Temporada Summer 2027 · YouTube · Kick · Twitch', card: { k: 'Cierre de enero', n: 'Todos los domingos', s: 'Temporada Summer 2027 · 21 h' } },
    ] },
    { titulo: 'Agregados 27/12 · Tragos El Negro y cierre de Monami', items: [
      { id: 'f-negro', tab: 'DESPEDIMOS EL AÑO CON', izq: 'negro', sep: '#f7a21b', sangria: true, a: 'El Negro Mati prepara <em>los tragos de fin de año</em>',
        b: '<span>Tragos El Negro</span> · {ig}@tragoselnegro @cisneros_maty', card: { k: 'Invitado · brindis', n: 'El Negro Mati: tragos de fin de año', s: 'Tragos El Negro · @tragoselnegro' } },
      { id: 'sp-negro', tab: 'TRAGOS EL NEGRO', izq: 'negro', sep: '#f7a21b', sangria: true, a: '{ig}@tragoselnegro',
        b: 'Pedidos {wa}<span>11 3554-0347</span> · Jueves a domingos desde las 21 h · Envíos a domicilio', card: { k: 'Emprendimiento', n: 'Tragos El Negro: redes y pedidos', s: '@tragoselnegro · 11 3554-0347' } },
      { id: 'f-monami-cierre', tab: 'CIERRA EL AÑO EN VIVO', izq: 'nota', a: '<em>Monami</em> cierra el año en vivo',
        b: 'Banda de cumbia · {ig}@monamicumbia · <span>¡Feliz 2027!</span>', card: { k: 'Cierre · 22:53', n: 'Monami cierra el año', s: 'Último tema en vivo' } },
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
// Botonera integrada: música, videos, reels, efectos y escaleta (datos en ../botonera/build.js)
// juego del día (Guido): marcador por equipos + preguntas en juego-hp/<id>.jpg (pregunta) y <id>-r.jpg (respuesta)
// Orden de juego: Fácil 1 de los 3 equipos, después Fácil 2, Difícil 1 y Difícil 2.
const NIV = [['f1', 'Fácil 1'], ['f2', 'Fácil 2'], ['d1', 'Difícil 1'], ['d2', 'Difícil 2']];
DATA.juego = { titulo: 'El Trofeo de los Tres Vagos', conduce: 'Guido Arellano',
  preguntas: NIV.flatMap(([k, t]) => [1, 2, 3].map(e => ({ id: `e${e}-${k}`, eq: e - 1, t }))),
  sonidos: [['cortina', '♪ Cortina mágica'], ['revelar', '✨ Varita (revelar)'], ['correcta', '✔ Correcta'], ['incorrecta', '✖ Incorrecta'], ['ganador', '🏆 Ganador'], ['corneta', '📯 Corneta']],
  equipos: [{ n: 'Equipo 1', j: 'Fede y Mica' }, { n: 'Equipo 2', j: 'Nico y Diego' }, { n: 'Equipo 3', j: 'Juan y Papagol' }] };
DATA.bot = (() => {
  const B = require('../botonera/build.js');
  const fix = p => ({ ...p, src: p.src.startsWith('../') ? p.src : '../botonera/' + p.src });
  return { escaleta: B.escaleta, media: B.media.map(fix), reels: (B.reels || []).map(fix), fx: [] }; // los efectos de sonido van en la botonera de Larry (aparte)
})();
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
