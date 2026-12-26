// Arma index.html de la botonera cifrando la lista de pads con el usuario y la clave del operador.
// Uso: BOT_USER=... BOT_PASS=... node build.js   (la clave no se guarda en el repo)
const fs = require('fs'), path = require('path'), { webcrypto: c } = require('crypto');
const AQUI = __dirname;
const C = { rosa: ['#ff6aa8', '#e2357f', '#8e1a4c'], sol: ['#ffd23f', '#f0a21a', '#9a6206'], mar: ['#2fd0dc', '#139aa8', '#0a5a63'], nar: ['#ff9e5c', '#f06a2a', '#93360c'],
  azul: ['#4f8cff', '#2a5fd6', '#173477'], verde: ['#5ee07a', '#2fae4c', '#17652a'], lila: ['#b07cff', '#7f49e0', '#43207f'], gris: ['#7d8a96', '#56636f', '#2b343c'], rojo: ['#ff5a63', '#e0303c', '#7c1018'] };
const ESCALETA = JSON.parse(fs.readFileSync(path.join(AQUI, '..', 'plan-maestro', 'escaleta-27-12.json'), 'utf8'));
const DATA = {
  escaleta: ESCALETA,
  media: [
    { id: 'cancion', tipo: 'audio', titulo: 'Canción oficial', sub: 'Tercer Tiempo · 2:46', src: 'cancion-oficial-tercer-tiempo.mp3', ico: '🎵', c: C.rosa, key: '1' },
    { id: 'intro', tipo: 'video', titulo: 'Intro Summer 2027', sub: 'Loop 15 s · sin sonido', src: '../summer-2027/Intro_Summer2027_v2_loop_1920x1080.mp4', loop: true, ico: '🌅', c: C.sol, key: '2' },
    { id: 'trailerh', tipo: 'video', titulo: 'Tráiler horizontal', sub: '38 s · con música', src: '../summer-2027/Trailer_Summer2027_v2_horizontal_1920x1080.mp4', sonido: true, ico: '🎬', c: C.nar, key: '3' },
    { id: 'trailerv', tipo: 'video', titulo: 'Tráiler vertical', sub: '38 s · para celular', src: '../summer-2027/Trailer_Summer2027_v2_vertical_1080x1920.mp4', sonido: true, ico: '📱', c: C.mar, key: '4' },
    { id: 'creditos', tipo: 'video', titulo: 'Créditos finales', sub: '28 s · cierre del programa', src: '../zocalos-vmix/Creditos_TercerTiempo_vMix.mp4', ico: '🎞', c: C.azul, key: '5' },
    { id: 'crnav', tipo: 'video', titulo: 'Créditos navideños', sub: '28 s · cierre del 20/12', src: '../zocalos-vmix/Creditos_Navidad_vMix.mp4', ico: '🎄', c: C.rojo, key: '6' },
    { id: 'crfa', tipo: 'video', titulo: 'Créditos fin de año', sub: '28 s · cierre del 27/12', src: '../zocalos-vmix/Creditos_FinDeAno_vMix.mp4', ico: '🥂', c: C.sol, key: '7' },
    { id: 'monami', tipo: 'video', titulo: 'Anuncio Monami 27/12', sub: '0:50 · cierre del 20/12', src: '../monami/Anuncio_Monami_27-12_TercerTiempo.mp4', sonido: true, queda: true, ico: '🎺', c: C.lila, key: '8' },
    { id: 'sorteo-bl', tipo: 'video', titulo: 'Sorteo Birras León', sub: 'Camisetas Boca y River + bebidas · loop', src: '../sorteo-birras/Sorteo_BirrasLeon_TercerTiempo.mp4', loop: true, ico: '⚽', c: C.rojo, key: '9' },
    { id: 'sorteo', tipo: 'video', titulo: 'Sorteo navideño Masherr', sub: 'Para anunciar el ganador · loop', src: '../sorteo-navidad/Sorteo_Navidad_TercerTiempo.mp4', loop: true, ico: '🎄', c: C.verde, key: '0' },
  ],
  // Analizando el reel con Nico · Especial de Fin de Año (27/12): videos con el marco de Tercer Tiempo (ver ../reels-findeano)
  reels: [
    { id: 'reel1', tipo: 'video', titulo: 'Reel 1 · Desbloqueó un baile nuevo', sub: '0:43 · @back_to_comedy', src: '../reels-findeano/Reel_01_AnalizandoElReel_FinDeAno.mp4', sonido: true, queda: true, ico: '🕺', c: C.sol, key: 'A' },
    { id: 'reel2', tipo: 'video', titulo: 'Reel 2 · Abuela, ¿qué tomaste?', sub: '1:20 · @clubdelasrisass', src: '../reels-findeano/Reel_02_AnalizandoElReel_FinDeAno.mp4', sonido: true, queda: true, ico: '👵', c: C.verde, key: 'S' },
    { id: 'reel3', tipo: 'video', titulo: 'Reel 3 · Una vuelta por el súper', sub: '1:35 · @busti_oficial1', src: '../reels-findeano/Reel_03_AnalizandoElReel_FinDeAno.mp4', sonido: true, queda: true, ico: '🛒', c: C.sol, key: 'D' },
    { id: 'reel4', tipo: 'video', titulo: 'Reel 4 · El llanto post facto', sub: '0:55 · Franco Casella', src: '../reels-findeano/Reel_04_AnalizandoElReel_FinDeAno.mp4', sonido: true, queda: true, ico: '🎙', c: C.verde, key: 'F' },
    { id: 'reel5', tipo: 'video', titulo: 'Reel 5 · Antes faltaban sillas', sub: '2:12 · La Alemana Regionales', src: '../reels-findeano/Reel_05_AnalizandoElReel_FinDeAno.mp4', sonido: true, queda: true, ico: '🪑', c: C.sol, key: 'G' },
    { id: 'reel6', tipo: 'video', titulo: 'Reel 6 · Basta de pirotecnia', sub: '1:00 · pue!', src: '../reels-findeano/Reel_06_AnalizandoElReel_FinDeAno.mp4', sonido: true, queda: true, ico: '🐕', c: C.verde, key: 'H' },
    { id: 'reel-wally', tipo: 'video', titulo: 'Reel viral de Wally', sub: '0:15 · Radiofónica 100.7 · con Birras León', src: '../reels-findeano/Reel_Wally_Viral_FinDeAno.mp4', sonido: true, queda: true, ico: '🎤', c: C.sol, key: 'J' },
  ],
  fx: [
    { id: 'corneta', titulo: 'Corneta', sub: 'Fin de tiempo', ico: '📯', c: C.rojo, key: 'Q', dur: 1.4 },
    { id: 'redoble', titulo: 'Redoble', sub: '+ platillo', ico: '🥁', c: C.nar, key: 'W', dur: 3.6 },
    { id: 'badum', titulo: 'Ba-dum-tss', sub: 'Chiste malo', ico: '😆', c: C.sol, key: 'E', dur: 1.8 },
    { id: 'correcto', titulo: 'Correcto', sub: 'Ding ding', ico: '✅', c: C.verde, key: 'R', dur: 0.7 },
    { id: 'error', titulo: 'Error', sub: 'Chicharra', ico: '❌', c: C.lila, key: 'T', dur: 0.9 },
    { id: 'impacto', titulo: 'Impacto', sub: 'Golpe grave', ico: '💥', c: C.azul, key: 'Y', dur: 1.4 },
    { id: 'suspenso', titulo: 'Suspenso', sub: 'Latidos', ico: '💓', c: C.rosa, key: 'U', dur: 3.2 },
    { id: 'aplausos', titulo: 'Aplausos', sub: '3 s', ico: '👏', c: C.mar, key: 'I', dur: 2.7 },
    { id: 'grillos', titulo: 'Grillos', sub: 'Silencio incómodo', ico: '🦗', c: C.gris, key: 'O', dur: 3.3 },
    { id: 'cuenta', titulo: 'Cuenta 3-2-1', sub: 'Pitidos', ico: '⏱', c: C.verde, key: 'P', dur: 3.7 },
  ],
};
if (require.main !== module) { module.exports = DATA; return; }
// La botonera ahora vive dentro de la consola (../consola/): este index solo redirige.
(async () => {
  fs.writeFileSync(path.join(AQUI, 'index.html'), `<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Botonera · Tercer Tiempo</title>
<meta http-equiv="refresh" content="0; url=../consola/"><meta name="viewport" content="width=device-width,initial-scale=1"></head>
<body style="background:#0b0f0c;color:#f2f5f0;font:16px system-ui;text-align:center;padding:40px">La botonera ahora está dentro de la consola del vivo. <a style="color:#3ff02a" href="../consola/">Abrir la consola</a></body></html>`);
  console.log('ok index.html (redirige a ../consola/)');
  return;

  const u = process.env.BOT_USER, p = process.env.BOT_PASS;
  if (!u || !p) { console.error('Faltan BOT_USER / BOT_PASS'); process.exit(1); }
  const salt = c.getRandomValues(new Uint8Array(16)), iv = c.getRandomValues(new Uint8Array(12));
  const base = await c.subtle.importKey('raw', new TextEncoder().encode(u.trim().toLowerCase() + ':' + p), 'PBKDF2', false, ['deriveBits']);
  const raw = new Uint8Array(await c.subtle.deriveBits({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: 200000 }, base, 256));
  const k = await c.subtle.importKey('raw', raw, 'AES-GCM', false, ['encrypt']);
  const ct = new Uint8Array(await c.subtle.encrypt({ name: 'AES-GCM', iv }, k, new TextEncoder().encode(JSON.stringify(DATA))));
  const cif = Buffer.concat([salt, iv, ct]).toString('base64');
  const html = fs.readFileSync(path.join(AQUI, 'plantilla.html'), 'utf8').replace('__CIF__', cif);
  fs.writeFileSync(path.join(AQUI, 'index.html'), html);
  console.log('ok index.html', html.length);
})();
