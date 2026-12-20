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
    { titulo: 'Programa 20/12 · Especial de Navidad (en orden)', items: [
      { id: 'n-sketch', tab: 'SKETCH DE APERTURA', izq: 'carta', a: 'La cartita a <em>Papá Noel</em>',
        b: 'Papá Noel: <span>Juan Carnez</span> · Jorgito: <span>Diego Ojeda</span>', card: { k: 'Apertura · 21:00', n: 'Sketch: la cartita a Papá Noel', s: 'Juan (Papá Noel) y Diego (Jorgito)' } },
      { id: 'n-bienvenida', tab: '¡BIENVENIDOS!', izq: 'navi', a: 'Tercer Tiempo · <em>Especial de Navidad</em>',
        b: 'Domingo 20/12 · En vivo por YouTube, Kick y Twitch', card: { k: 'Apertura · 21:05', n: 'Bienvenida: Especial de Navidad', s: 'Presentación del programa · Fede' } },
      { id: 'n-columna', tab: 'COLUMNA DEPORTIVA', izq: 'pelota', a: 'Columna <em>deportiva</em>',
        b: 'Con <span>Diego Ojeda</span> y <span>Juan Carnez</span>', card: { k: 'Columna · 21:20', n: 'Columna deportiva', s: 'Diego y Juan' } },
      { id: 'n-tevez', tab: 'COLUMNA DEPORTIVA', izq: 'pelota', a: 'El partido despedida de <em>Carlos Tevez</em>',
        b: 'Columna deportiva · <span>Diego Ojeda</span> y <span>Juan Carnez</span>', card: { k: 'Columna · 21:22', n: 'Despedida de Carlos Tevez', s: 'Diego y Juan' } },
      { id: 'n-copa', tab: 'COLUMNA DEPORTIVA', izq: 'pelota', a: 'Final de la Copa Argentina: <em>River vs Belgrano</em>',
        b: 'Se jugó el sábado 19/12 a las 19:30 · <span>Diego y Juan</span>', card: { k: 'Columna · 21:30', n: 'Final Copa Argentina: River vs Belgrano', s: 'Resumen del sábado 19.30' } },
      { id: 'n-reel', tab: 'ANALIZANDO EL REEL', izq: 'reel', a: 'Analizando el reel: <em>especial navideño</em>',
        b: 'Con <span>Nico «Cuervo» Lahargou</span> · participan todos', card: { k: 'Sección · 21:35', n: 'Analizando el reel navideño', s: 'Nico «Cuervo» Lahargou y todos' } },
      { id: 'n-tema', tab: 'TEMA PRINCIPAL', izq: 'navi', a: 'Tema principal: <em>la Navidad</em>',
        b: 'Recuerdos de chicos, Papá Noel y cómo la vivimos de grandes · Participan todos', card: { k: 'Tema · 21:45', n: 'La Navidad', s: 'Participan todos' } },
      { id: 'n-intervalo', tab: 'SPONSOR DE TERCER TIEMPO', izq: 'tostado', sep: '#3ff02a', sangria: true, a: '{pin}Av. Cabildo 2700', b: 'Esquina Pedro Rivera',
        card: { k: 'Intervalo · 22:10', n: 'Sponsor: Tostado Café Club', s: 'El mismo zócalo de sponsor · Av. Cabildo 2700' } },
      { id: 'n-masherr', tab: 'SPONSOR DE TERCER TIEMPO', izq: 'masherr', sep: '#4a6fd1', sangria: true, a: '{ig}@masherrferreteria', b: 'masherrferreteria.com.ar · Hipólito Yrigoyen 4335, Villa Lynch',
        card: { k: 'Intervalo · 22:10', n: 'Sponsor: Masherr Ferretería', s: '@masherrferreteria · Villa Lynch, San Martín' } },
      { id: 'sorteo-nav', tab: '¡SORTEO NAVIDEÑO!', izq: 'masherr', sep: '#e8303c', sangria: true, a: 'Ganate un <em>kit de herramientas</em>',
        b: 'Seguí a {ig}@tercertiempo.nx @masherrferreteria @nexo.studios.ar · comentá y compartí la publicación', card: { k: 'Intervalo · 22:10', n: 'Sorteo navideño: kit de herramientas', s: 'Seguir 3 cuentas · comentar · compartir' } },
      { id: 'n-hp', tab: 'JUEGO DEL DÍA', izq: 'rayo', a: 'Juego del día: <em>El Trofeo de los Tres Vagos</em>',
        b: 'Conduce <span>Guido Arellano</span>', card: { k: 'Juego · 22:15', n: 'Juego: El Trofeo de los Tres Vagos', s: 'Guido · temática Harry Potter' } },
      { id: 'n-amigo', tab: 'JUEGO DEL DÍA', izq: 'regalo', a: 'Amigo <em>invisible</em>',
        b: 'Con <span>el Mago</span> y todo el equipo de Tercer Tiempo', card: { k: 'Juego · 22:30', n: 'Amigo invisible', s: 'El Mago y todos' } },
      { id: 'n-standup', tab: 'STAND UP', izq: 'mic', a: 'Sketch: <em>Harry</em>',
        b: '<span>Guido Arellano</span> y <span>Nico «Cuervo» Lahargou</span>', card: { k: 'Stand up · 22:45', n: 'Sketch Harry', s: 'Guido y Nico «Cuervo» Lahargou' } },
      { id: 'n-brindis', tab: '¡BRINDIS!', izq: 'copas', a: 'Brindamos con sidra: <em>¡Feliz Navidad!</em>',
        b: 'Gracias por acompañarnos cada domingo', card: { k: 'Brindis · 22:52', n: 'Brindis con sidra', s: '¡Feliz Navidad!' } },
      { id: 'feliz-navidad', tab: '¡FELIZ NAVIDAD!', izq: 'navi', a: '¡Feliz Navidad <em>les desea Tercer Tiempo</em>!',
        b: 'Gracias por acompañarnos cada domingo', card: { k: 'Brindis · 22:53', n: '¡Feliz Navidad!', s: 'Saludo del Especial de Navidad' } },
      { id: 'n-monami', tab: 'ANUNCIO', izq: 'nota', a: 'Cerramos el año con <em>Monami</em>',
        b: 'Banda de cumbia <span>en vivo</span> · Domingo 27/12 · 21 h · IG @monamicumbia', card: { k: 'Anuncio · 22:55', n: 'Monami en el cierre del año', s: 'Domingo 27/12 · banda de cumbia' } },
      { id: 'desp-27', tab: '¡GRACIAS POR ACOMPAÑARNOS!', izq: 'cal:DIC:27', a: 'Los esperamos <em>el domingo que viene</em>',
        b: '<span>Domingo 27/12 · 21 h</span> · Especial de Fin de Año · YouTube · Kick · Twitch', card: { k: 'Cierre · 22:57', n: 'Próximo: Domingo 27/12', s: 'Especial de Fin de Año · 21 h' } },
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
    { titulo: 'Fechas especiales', items: [
      { id: 'feliz-2027', tab: '¡FELIZ AÑO NUEVO!', izq: 'fa', a: 'Brindamos con ustedes: <em>¡Feliz 2027!</em>',
        b: 'Gracias por acompañarnos este año · <span>Se viene la Temporada Summer 2027</span>', card: { k: 'Domingo 27/12', n: '¡Feliz 2027!', s: 'Saludo del Especial de Fin de Año' } },
    ] },
    { titulo: 'Cierre: próximo programa', items: [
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
