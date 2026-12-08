/* Foro de la comunidad Vital Grass.
   Versión demo: guarda los aportes en este navegador (localStorage).
   Para pasarlo a producción se reemplaza el objeto `Datos` por un backend real
   (Supabase, Firebase o Discourse) con registro, perfiles y moderación. */
(function () {
  const raiz = document.getElementById('foro');
  if (!raiz) return;

  const CATS = [
    { id: 'rituales', nombre: 'Rituales y recetas' },
    { id: 'cultivo', nombre: 'Cultivo en casa' },
    { id: 'preguntas', nombre: 'Preguntas sobre Vital Grass' },
    { id: 'experiencias', nombre: 'Experiencias' },
    { id: 'eventos', nombre: 'Eventos' }
  ];
  const COLORES = ['#397d3a', '#8a6c33', '#2d6f8a', '#123f2b', '#6b8f2a', '#a0522d'];
  const color = n => COLORES[[...n].reduce((a, c) => a + c.charCodeAt(0), 0) % COLORES.length];
  const ini = n => n.trim().split(/\s+/).map(p => p[0]).slice(0, 2).join('').toUpperCase();
  const esc = s => s.replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const hace = t => { const d = Math.round((Date.now() - t) / 864e5); return d < 1 ? 'hoy' : d === 1 ? 'ayer' : `hace ${d} días`; };
  const dia = 864e5, ahora = Date.now();

  const SEMILLA = [
    { id: 's1', cat: 'rituales', autor: 'Equipo El Natural', equipo: true, t: ahora - 2 * dia, titulo: 'Bienvenidos al foro de Vital Grass 🌱', texto: 'Este es el espacio para compartir cómo sumás el shot verde a tu día, tus recetas y tus preguntas. Leé las reglas de la comunidad antes de publicar. ¡Gracias por estar!', likes: 12, resp: [
      { autor: 'Equipo El Natural', equipo: true, t: ahora - 2 * dia, texto: 'Arrancamos con tres categorías fuertes: rituales, cultivo en casa y preguntas. Proponé las que quieras.', likes: 3 }] },
    { id: 's2', cat: 'rituales', autor: 'Equipo El Natural', equipo: true, t: ahora - 3 * dia, titulo: '¿Cómo es tu ritual de la mañana?', texto: 'Algunos lo toman solo y de una, otros con jugo de naranja o en un licuado. ¿Vos cómo lo tomás? Contanos tu combinación.', likes: 8, resp: [] },
    { id: 's3', cat: 'cultivo', autor: 'Equipo El Natural', equipo: true, t: ahora - 5 * dia, titulo: 'Guía rápida: cultivá pasto de trigo en casa', texto: 'Semillas en remojo, bandeja con sustrato, riego suave y luz indirecta. En pocos días ya tenés brotes. Subí fotos de tu bandeja y vamos ajustando juntos.', likes: 15, resp: [] },
    { id: 's4', cat: 'preguntas', autor: 'Equipo El Natural', equipo: true, t: ahora - 6 * dia, titulo: '¿Cómo se conserva Vital Grass?', texto: 'Dejá acá tus preguntas sobre conservación, presentaciones y envíos. Respondemos desde el equipo. Para consultas de salud, siempre hablá con tu profesional.', likes: 6, resp: [] },
    { id: 's5', cat: 'eventos', autor: 'Equipo El Natural', equipo: true, t: ahora - 1 * dia, titulo: 'Calendario 2027: ¿qué evento querés que hagamos primero?', texto: 'Coffee raves, encuentros holísticos en el Delta, talleres de cultivo y ferias. Votá con un like o comentá tu idea.', likes: 9, resp: [] }
  ];

  // Adaptador de datos: hoy localStorage, mañana una API
  const CLAVE = 'elnatural-foro-v1';
  const Datos = {
    leer() { try { const d = JSON.parse(localStorage.getItem(CLAVE)); if (d && d.hilos) return d; } catch (e) {} return { hilos: SEMILLA, likes: {} }; },
    guardar(d) { try { localStorage.setItem(CLAVE, JSON.stringify(d)); } catch (e) {} }
  };
  let db = Datos.leer();
  let cat = 'todas', abierto = null;

  // Moderación básica: sin promesas médicas ni datos de contacto en los mensajes
  const PROHIBIDO = /(^|[^\p{L}])(cura|curas|curar|curó|cure|curan|curación|sanar|sanó|adelgaz\p{L}*|c[aá]ncer|diabetes|reemplaza(r)? (la |el )?(medicaci[oó]n|medicamento|tratamiento))(?![\p{L}])/iu;
  function revisar(txt) {
    if (txt.trim().length < 3) return 'Escribí un poco más.';
    if (PROHIBIDO.test(txt)) return 'Tu mensaje menciona temas médicos. En la comunidad compartimos experiencias, sin promesas de salud. Revisalo y volvé a enviar.';
    return '';
  }

  const cuenta = id => db.hilos.filter(h => id === 'todas' || h.cat === id).length;
  function pintaCats() {
    const el = document.getElementById('foro-cats');
    el.innerHTML = [{ id: 'todas', nombre: 'Todas' }, ...CATS].map(c =>
      `<button type="button" data-cat="${c.id}" aria-pressed="${c.id === cat}">${c.nombre}<small>${cuenta(c.id)}</small></button>`).join('');
  }
  const avatar = (n, eq) => `<span class="av" style="background:${eq ? '#123f2b' : color(n)}">${eq ? '<img src="img/isotipo_brote.svg" alt="" style="width:24px">' : esc(ini(n))}</span>`;
  const nombreCat = id => (CATS.find(c => c.id === id) || {}).nombre || '';

  function pintaLista() {
    const hs = db.hilos.filter(h => cat === 'todas' || h.cat === cat).sort((a, b) => b.t - a.t);
    document.getElementById('foro-main').innerHTML = `
      <div class="cab" style="margin-bottom:20px"><h2 style="font-size:34px">${cat === 'todas' ? 'Conversaciones' : nombreCat(cat)}</h2>
        <a class="btn fill chico" href="#nuevo">Nueva conversación</a></div>
      <div class="hilos">${hs.map(h => `
        <button type="button" class="hilo" data-hilo="${h.id}">
          ${avatar(h.autor, h.equipo)}
          <div><span class="chip">${nombreCat(h.cat)}</span><h3>${esc(h.titulo)}</h3><p>${esc(h.texto)}</p>
            <div class="small muted" style="margin-top:8px">${esc(h.autor)} · ${hace(h.t)}</div></div>
          <div class="stats"><b>${h.resp.length}</b>respuestas<br><b>${h.likes + (db.likes[h.id] ? 1 : 0)}</b>me gusta</div>
        </button>`).join('') || '<p class="muted">Todavía no hay conversaciones en esta categoría. ¡Empezá la primera!</p>'}</div>
      ${formNuevo()}`;
  }
  function formNuevo() {
    return `<form class="form" id="nuevo" style="margin-top:28px">
      <h3>Nueva conversación</h3>
      <label>Tu nombre<input name="autor" required maxlength="40" autocomplete="name"></label>
      <label>Categoría<select name="cat">${CATS.map(c => `<option value="${c.id}" ${c.id === cat ? 'selected' : ''}>${c.nombre}</option>`).join('')}</select></label>
      <label>Título<input name="titulo" required maxlength="90"></label>
      <label>Mensaje<textarea name="texto" required maxlength="1500"></textarea></label>
      <p class="alerta" role="alert" hidden></p>
      <div><button class="btn fill" type="submit">Publicar</button></div>
      <p class="aviso">Versión de prueba: lo que publiques se guarda solo en este navegador hasta que activemos el registro de usuarios.</p>
    </form>`;
  }
  function pintaHilo(id) {
    const h = db.hilos.find(x => x.id === id); if (!h) return pintaLista();
    const lk = (k, base) => `<button type="button" class="like" data-like="${k}" aria-pressed="${!!db.likes[k]}">♥ ${base + (db.likes[k] ? 1 : 0)}</button>`;
    document.getElementById('foro-main').innerHTML = `
      <button type="button" class="volver" data-volver>← Volver a las conversaciones</button>
      <span class="chip">${nombreCat(h.cat)}</span>
      <h2 style="font-size:clamp(30px,3.4vw,42px);margin:10px 0 6px">${esc(h.titulo)}</h2>
      <div class="msg">${avatar(h.autor, h.equipo)}<div><div class="quien"><b>${esc(h.autor)}</b> <span>· ${hace(h.t)}</span></div><p>${esc(h.texto)}</p>${lk(h.id, h.likes)}</div></div>
      ${h.resp.map((r, i) => `<div class="msg">${avatar(r.autor, r.equipo)}<div><div class="quien"><b>${esc(r.autor)}</b> <span>· ${hace(r.t)}</span></div><p>${esc(r.texto)}</p>${lk(h.id + ':' + i, r.likes || 0)}</div></div>`).join('')}
      <form class="form" id="responder" style="margin-top:24px">
        <h3>Responder</h3>
        <label>Tu nombre<input name="autor" required maxlength="40" autocomplete="name"></label>
        <label>Respuesta<textarea name="texto" required maxlength="1500"></textarea></label>
        <p class="alerta" role="alert" hidden></p>
        <div><button class="btn fill" type="submit">Enviar respuesta</button></div>
      </form>`;
    window.scrollTo({ top: raiz.offsetTop - 80, behavior: 'smooth' });
  }
  const pinta = () => { pintaCats(); abierto ? pintaHilo(abierto) : pintaLista(); };

  raiz.addEventListener('click', e => {
    const c = e.target.closest('[data-cat]'), h = e.target.closest('[data-hilo]'), l = e.target.closest('[data-like]');
    if (c) { cat = c.dataset.cat; abierto = null; pinta(); }
    else if (h) { abierto = h.dataset.hilo; pinta(); }
    else if (e.target.closest('[data-volver]')) { abierto = null; pinta(); }
    else if (l) { const k = l.dataset.like; db.likes[k] = !db.likes[k]; Datos.guardar(db); pinta(); }
  });
  raiz.addEventListener('submit', e => {
    e.preventDefault();
    const f = e.target, d = Object.fromEntries(new FormData(f)), al = f.querySelector('.alerta');
    const err = revisar((d.titulo || '') + ' ' + d.texto);
    if (err) { al.textContent = err; al.hidden = false; return; }
    const autor = d.autor.trim().slice(0, 40);
    if (f.id === 'nuevo') {
      const h = { id: 'u' + Date.now(), cat: d.cat, autor, t: Date.now(), titulo: d.titulo.trim(), texto: d.texto.trim(), likes: 0, resp: [] };
      db.hilos.unshift(h); cat = d.cat; abierto = h.id;
    } else {
      db.hilos.find(x => x.id === abierto).resp.push({ autor, t: Date.now(), texto: d.texto.trim(), likes: 0 });
    }
    Datos.guardar(db); pinta();
  });
  pinta();
})();
