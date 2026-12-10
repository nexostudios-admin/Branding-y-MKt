/* Calendario de eventos 2027. Para sumar o editar un evento, cambiá esta lista:
   mes (1-12), dia (número o '' si falta confirmar), tipo, titulo, texto, lugar, img, estado ('confirmado' | 'a confirmar') */
window.EVENTOS = [
  { mes: 3, dia: '', tipo: 'Lanzamiento', titulo: 'Presentación de El Natural', texto: 'Lanzamiento de la marca, la web y la comunidad. Degustación de Vital Grass y recorrido por el cultivo.', lugar: 'Nordelta', img: 'local', estado: 'a confirmar' },
  { mes: 4, dia: '', tipo: 'Coffee rave', titulo: 'Coffee rave de otoño', texto: 'Una mañana con DJ, café de especialidad y el shot verde para arrancar el día. Música, comunidad y degustación.', lugar: 'Locales de Tostado', img: 'botella', estado: 'a confirmar' },
  { mes: 5, dia: '', tipo: 'Taller', titulo: 'Cultivá tu pasto de trigo', texto: 'Taller práctico para cultivar en casa: semillas, riego, cosecha y cómo preparar tu propio shot. Con kit incluido.', lugar: 'Nordelta', img: 'local', estado: 'a confirmar' },
  { mes: 6, dia: '', tipo: 'Holístico', titulo: 'Encuentro holístico en el Delta', texto: 'Jornada de bienestar con constelaciones familiares, respiración y alimentación consciente, rodeados de naturaleza.', lugar: 'Delta de Tigre', img: 'tag', estado: 'a confirmar' },
  { mes: 7, dia: '', tipo: 'Feria', titulo: 'Feria de bienestar', texto: 'Stand de Vital Grass con degustación de shots, suscripción y kits. Vení a probarlo.', lugar: 'Zona norte · a definir', img: 'sachet', estado: 'a confirmar' },
  { mes: 8, dia: '', tipo: 'Comunidad', titulo: 'Reto 21 días verdes', texto: 'Tres semanas sumando el shot a tu mañana, con creadores invitados y la comunidad compartiendo el proceso en el foro.', lugar: 'Online · Instagram y foro', img: 'caja', estado: 'a confirmar' },
  { mes: 9, dia: '', tipo: 'Coffee rave', titulo: 'Coffee rave de primavera', texto: 'Llega la primavera: live session matinal, café y Vital Grass al aire libre.', lugar: 'Locales de Tostado', img: 'botella', estado: 'a confirmar' },
  { mes: 10, dia: '', tipo: 'Lanzamiento', titulo: 'Tienda El Natural Nordelta', texto: 'Apertura del espacio físico: cultivo a la vista, barra de degustación y la marca hecha lugar.', lugar: 'Nordelta', img: 'cartel', estado: 'a confirmar' },
  { mes: 11, dia: '', tipo: 'Holístico', titulo: 'Encuentro holístico de primavera', texto: 'Segunda jornada en el Delta: naturaleza, comunidad y prácticas de bienestar.', lugar: 'Delta de Tigre', img: 'tag', estado: 'a confirmar' },
  { mes: 12, dia: '', tipo: 'Comunidad', titulo: 'Cosecha de fin de año', texto: 'Cerramos el año con la comunidad: cosecha, brindis verde y lo que viene en 2028.', lugar: 'Nordelta', img: 'local', estado: 'a confirmar' }
];

(function () {
  const lista = document.getElementById('ev-lista');
  if (!lista) return;
  const MES = ['ENE', 'FEB', 'MAR', 'ABR', 'MAY', 'JUN', 'JUL', 'AGO', 'SEP', 'OCT', 'NOV', 'DIC'];
  const limite = +lista.dataset.limite || 0;
  const tipos = ['Todos', ...new Set(window.EVENTOS.map(e => e.tipo))];
  const fil = document.getElementById('ev-filtros');
  let actual = 'Todos';
  function pinta() {
    let evs = window.EVENTOS.filter(e => actual === 'Todos' || e.tipo === actual);
    if (limite) evs = evs.slice(0, limite);
    lista.innerHTML = evs.map(e => `
      <article class="ev">
        <div class="fecha"><b>${e.dia || MES[e.mes - 1]}</b><span>${e.dia ? MES[e.mes - 1] + ' 2027' : '2027'}</span></div>
        <div><span class="chip ${e.tipo === 'Holístico' ? 'tierra' : e.tipo === 'Comunidad' ? 'azul' : ''}">${e.tipo}</span>
          <h3>${e.titulo}</h3><p>${e.texto}</p>
          <div class="meta"><span><b>Lugar</b> ${e.lugar}</span><span><b>Fecha</b> ${e.dia ? e.dia + ' de ' + MES[e.mes - 1].toLowerCase() : 'a confirmar'}</span></div>
          <div class="acc"><a class="btn chico fill" data-ig-dm href="#">Quiero ir</a><a class="btn chico" data-ig href="#">Novedades en Instagram</a></div></div>
        <img src="img/${e.img}.jpg?v=3" alt="" loading="lazy">
      </article>`).join('');
    const C = window.SITIO, ig = C.instagram, wa = C.whatsapp;
    const dm = wa.numero ? 'https://wa.me/' + wa.numero : 'https://ig.me/m/' + ig.usuario;
    lista.querySelectorAll('[data-ig-dm]').forEach(a => { a.href = dm; a.target = '_blank'; a.rel = 'noopener'; });
    lista.querySelectorAll('[data-ig]').forEach(a => { a.href = ig.url; a.target = '_blank'; a.rel = 'noopener'; });
  }
  if (fil) {
    fil.innerHTML = tipos.map(t => `<button type="button" aria-pressed="${t === actual}">${t}</button>`).join('');
    fil.addEventListener('click', ev => {
      const b = ev.target.closest('button'); if (!b) return;
      actual = b.textContent;
      fil.querySelectorAll('button').forEach(x => x.setAttribute('aria-pressed', x === b));
      pinta();
    });
  }
  pinta();
})();
