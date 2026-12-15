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
    { titulo: 'Sorteos y anuncios', items: [
      { id: 'sorteo-av', tab: '¡SORTEO EN EL VIVO!', izq: 'ticket', av: true, oro: true, a: 'Sorteamos <em>2 entradas</em> para Avengers: Doomsday',
        b: 'Comentá en el chat del vivo y participá · En cines desde el <span>16/12</span>', card: { k: 'Sorteo', n: '2 entradas Avengers: Doomsday', s: 'Comentá en el chat y participá' } },
      { id: 'gan-malvi', tab: '¡TENEMOS GANADOR!', izq: 'trofeo', av: true, oro: true, a: '<span>¡Felicitaciones <em class="g">MALVI</em>!</span>',
        b: 'Ganó <span>2 entradas</span> para Avengers: Doomsday · En cines desde el <span>16/12</span>', card: { k: 'Ganador', n: 'MALVI', s: '2 entradas Avengers: Doomsday' } },
      { id: 'gan-franquito', tab: '¡TENEMOS GANADOR!', izq: 'birras', sep: '#e8301c', a: '<span>¡Felicitaciones <em class="g">FRANQUITO</em>!</span>',
        b: 'Ganó el premio de <span>Birras León</span> · Seguilos en <span>@birrasleon</span>', card: { k: 'Ganador', n: 'FRANQUITO', s: 'Premio de Birras León' } },
      { id: 'despedida', tab: '¡GRACIAS POR ACOMPAÑARNOS!', izq: 'cal', a: 'Los esperamos <em>el domingo que viene</em>',
        b: '<span>Domingo 20/12 · 21 h</span> · Especial de Navidad · YouTube', card: { k: 'Cierre', n: 'Los esperamos el domingo', s: 'Domingo 20/12 · 21 h · Especial de Navidad' } },
    ] },
  ],
};
(async () => {
  const u = process.env.BOT_USER, p = process.env.BOT_PASS;
  if (!u || !p) { console.error('Faltan BOT_USER / BOT_PASS'); process.exit(1); }
  const salt = c.getRandomValues(new Uint8Array(16)), iv = c.getRandomValues(new Uint8Array(12));
  const base = await c.subtle.importKey('raw', new TextEncoder().encode(u.trim().toLowerCase() + ':' + p), 'PBKDF2', false, ['deriveBits']);
  const raw = new Uint8Array(await c.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: 200000 }, base, 256));
  const k = await c.subtle.importKey('raw', raw, 'AES-GCM', false, ['encrypt']);
  const ct = new Uint8Array(await c.subtle.encrypt({ name: 'AES-GCM', iv }, k, new TextEncoder().encode(JSON.stringify(DATA))));
  const html = fs.readFileSync(path.join(AQUI, 'plantilla.html'), 'utf8').replace('__CIF__', Buffer.concat([salt, iv, ct]).toString('base64'));
  fs.writeFileSync(path.join(AQUI, 'index.html'), html);
  console.log('ok index.html', html.length);
})();
