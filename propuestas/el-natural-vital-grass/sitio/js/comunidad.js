/* Muro de la comunidad: publicaciones, detalle con comentarios, me gusta, reportes y moderación */
(function () {
  const N = window.Nube, raiz = document.getElementById('foro');
  if (!raiz) return;
  const main = document.getElementById('foro-main'), catsEl = document.getElementById('foro-cats');
  if (!N || !N.listo) { vital(); return; }
  function vital() {
    // Mientras el foro no está conectado: grupo Comunidad Vital por WhatsApp o Instagram
    const C = window.SITIO || {}, ig = C.instagram || {}, wa = C.whatsapp || {};
    const grupo = wa.grupo || '', dm = 'https://ig.me/m/' + (ig.usuario || '');
    catsEl.parentElement.querySelector('.cats').remove();
    main.innerHTML = `
      <div class="nota" style="gap:16px">
        <p class="eyebrow">Comunidad Vital</p>
        <h2 style="font-size:clamp(30px,3.6vw,44px)">Un espacio para quienes eligen lo natural, lo simple y lo que hace bien.</h2>
        <p class="lead">Nos acompañamos en el ritual de lo natural y, sobre todo, nos motivamos para sostener el hábito día a día. Respetamos el silencio, valoramos la escucha y nos hablamos desde el corazón.</p>
        <div class="dos" style="gap:20px;align-items:start;margin-top:6px">
          <div><h3>Qué vas a recibir</h3><ul class="lista" style="margin-top:10px"><li>Tips y formas de tomar Vital Grass.</li><li>Mini rituales semanales.</li><li>Ideas de alimentación consciente.</li><li>Un espacio para compartir y preguntar.</li></ul></div>
          <div><h3>Cómo sumarte</h3><p class="muted" style="margin-top:10px">${grupo ? 'Entrá al grupo de WhatsApp y contanos desde dónde te sumás.' : 'Escribinos por Instagram y te pasamos el link del grupo de WhatsApp.'}</p>
            <div class="acc" style="margin-top:16px">${grupo ? `<a class="btn fill" href="${grupo}" target="_blank" rel="noopener">Sumarme al grupo</a>` : `<a class="btn fill" href="${dm}" target="_blank" rel="noopener">Quiero sumarme</a>`}<a class="btn" href="${ig.url}" target="_blank" rel="noopener">Seguir en Instagram</a></div></div>
        </div>
        <p class="aviso" style="margin-top:6px">Muy pronto: el foro de la web, con tu perfil, publicaciones, fotos y videos.</p>
      </div>`;
  }
  if (!N || !N.listo) return;
  const { sb, esc } = N;
  let cat = 'todas', yo = null, pagina = 0, gustos = new Set(), cargando = false;
  const POR = 15;

  function pintaCats() {
    catsEl.innerHTML = [{ id: 'todas', nombre: 'Todas' }, ...N.CATS].map(c =>
      `<button type="button" data-cat="${c.id}" aria-pressed="${c.id === cat}">${c.nombre}</button>`).join('');
  }
  function cabecera() {
    return `<div class="cab" style="margin-bottom:20px"><h2 style="font-size:34px">${cat === 'todas' ? 'Conversaciones' : esc(N.nombreCat(cat))}</h2>
      ${yo ? `<a class="btn fill chico" href="cuenta.html#publicar">Publicar</a>` : `<a class="btn fill chico" href="cuenta.html">Ingresar para publicar</a>`}</div>`;
  }
  async function misGustos(ids) {
    if (!yo || !ids.length) return;
    const { data } = await sb.from('me_gusta').select('publicacion').eq('usuario', yo.id).in('publicacion', ids);
    (data || []).forEach(r => gustos.add(r.publicacion));
  }
  async function lista(mas) {
    if (cargando) return; cargando = true;
    if (!mas) { pagina = 0; main.innerHTML = cabecera() + '<div class="posts" id="posts"><p class="muted">Cargando…</p></div>'; }
    let q = sb.from('muro').select('*').order('fijado', { ascending: false }).order('creado', { ascending: false }).range(pagina * POR, pagina * POR + POR - 1);
    if (cat !== 'todas') q = q.eq('categoria', cat);
    if (!(yo && (yo.rol === 'admin' || yo.rol === 'moderador'))) q = q.eq('estado', 'publicado');
    const { data, error } = await q; cargando = false;
    const cont = document.getElementById('posts'); if (!cont) return;
    if (!mas) cont.innerHTML = '';
    document.getElementById('mas')?.remove();
    if (error) { cont.innerHTML = `<p class="alerta">No pudimos cargar el foro: ${esc(error.message)}</p>`; return; }
    if (!data.length && !mas) { cont.innerHTML = '<p class="aviso">Todavía no hay publicaciones acá. ¡Sé la primera persona en compartir algo!</p>'; return; }
    await misGustos(data.map(p => p.id));
    cont.insertAdjacentHTML('beforeend', data.map(p => N.tarjeta(p, gustos.has(p.id))).join(''));
    if (data.length === POR) cont.insertAdjacentHTML('afterend', '<div style="text-align:center;margin-top:20px" id="mas"><button class="btn" type="button" data-mas>Ver más</button></div>');
    N.activarEmbeds();
  }

  async function detalle(id) {
    main.innerHTML = '<p class="muted">Cargando…</p>';
    const [{ data: p }, { data: com }] = await Promise.all([
      sb.from('muro').select('*').eq('id', id).maybeSingle(),
      sb.from('comentarios').select('*, perfiles(nombre,usuario,avatar_url,rol)').eq('publicacion', id).order('creado')]);
    if (!p) { main.innerHTML = '<button type="button" class="volver" data-volver>← Volver</button><p class="aviso">Esta publicación no existe o fue ocultada.</p>'; return; }
    await misGustos([p.id]);
    const a = N.autorDe(p), mod = yo && (yo.rol === 'admin' || yo.rol === 'moderador'), mio = yo && yo.id === p.autor;
    const redes = '';
    main.innerHTML = `
      <button type="button" class="volver" data-volver>← Volver a las conversaciones</button>
      <article class="post grande">
        <header class="post-cab">${N.avatar(a, 52)}<div><div class="quien">${N.linkPerfil(a.usuario, a.nombre)}${N.insignia(a.rol)}</div>
          <div class="small muted">${N.hace(p.creado)}${p.editado ? ' · editado' : ''} · ${esc(N.nombreCat(p.categoria))}${p.estado === 'oculto' ? ' · <span class="alerta">Oculto</span>' : ''}</div></div></header>
        <h2 style="font-size:clamp(28px,3.4vw,40px);margin:6px 0 4px">${esc(p.titulo)}</h2>
        ${p.texto ? `<p class="post-txt">${esc(p.texto)}</p>` : ''}
        ${N.galeria(p.media)}
        ${(p.enlaces || []).map(N.embed).join('')}${redes}
        <footer class="post-pie"><button type="button" class="like" data-like="${p.id}" aria-pressed="${gustos.has(p.id)}">♥ ${p.likes}</button>
          ${yo && !mio ? `<button type="button" class="like" data-reportar="${p.id}">Reportar</button>` : ''}
          ${mio ? `<a class="like" href="cuenta.html#mias">Editar o borrar</a>` : ''}
          ${mod ? `<button type="button" class="like" data-estado="${p.id}" data-a="${p.estado === 'oculto' ? 'publicado' : 'oculto'}">${p.estado === 'oculto' ? 'Mostrar' : 'Ocultar'}</button>
                   <button type="button" class="like" data-fijar="${p.id}" data-a="${!p.fijado}">${p.fijado ? 'Desfijar' : 'Fijar'}</button>` : ''}</footer>
      </article>
      <h3 style="margin:28px 0 4px">${com.length} ${com.length === 1 ? 'respuesta' : 'respuestas'}</h3>
      ${(com || []).map(c => { const ca = { nombre: c.perfiles?.nombre, usuario: c.perfiles?.usuario, avatar: c.perfiles?.avatar_url, rol: c.perfiles?.rol };
        return `<div class="msg">${N.avatar(ca)}<div><div class="quien">${N.linkPerfil(ca.usuario, ca.nombre)}${N.insignia(ca.rol)} <span>· ${N.hace(c.creado)}</span>${c.estado === 'oculto' ? ' <span class="alerta">Oculto</span>' : ''}</div>
          <p>${esc(c.texto)}</p>
          <div style="display:flex;gap:8px;flex-wrap:wrap">${yo && yo.id !== c.autor ? `<button type="button" class="like" data-reportar-c="${c.id}">Reportar</button>` : ''}
          ${yo && (yo.id === c.autor || mod) ? `<button type="button" class="like" data-borrar-c="${c.id}">Borrar</button>` : ''}
          ${mod ? `<button type="button" class="like" data-estado-c="${c.id}" data-a="${c.estado === 'oculto' ? 'publicado' : 'oculto'}">${c.estado === 'oculto' ? 'Mostrar' : 'Ocultar'}</button>` : ''}</div></div></div>`; }).join('')}
      ${yo ? `<form class="form" id="responder" style="margin-top:24px"><h3>Responder</h3>
          <label for="r-texto">Tu respuesta</label><textarea id="r-texto" name="texto" required maxlength="2000"></textarea>
          <p class="alerta" role="alert" hidden></p><div><button class="btn fill" type="submit">Enviar respuesta</button></div></form>`
        : `<p class="aviso" style="margin-top:24px"><a href="cuenta.html">Ingresá o creá tu cuenta</a> para responder.</p>`}`;
    N.activarEmbeds();
    window.scrollTo({ top: raiz.offsetTop - 80, behavior: 'smooth' });
  }

  const ruta = () => { const m = location.hash.match(/^#p-(\d+)$/); return m ? +m[1] : null; };
  const pinta = () => { pintaCats(); const id = ruta(); id ? detalle(id) : lista(); };

  raiz.addEventListener('click', async e => {
    const t = e.target.closest('button,a'); if (!t) return;
    const d = t.dataset;
    if (d.cat) { cat = d.cat; if (location.hash) history.pushState(null, '', location.pathname); pinta(); }
    else if ('volver' in d) { history.pushState(null, '', location.pathname); pinta(); }
    else if ('mas' in d) { pagina++; lista(true); }
    else if (d.like) {
      if (!yo) return location.href = 'cuenta.html';
      const id = +d.like, on = gustos.has(id);
      t.disabled = true;
      const r = on ? await sb.from('me_gusta').delete().eq('publicacion', id).eq('usuario', yo.id) : await sb.from('me_gusta').insert({ publicacion: id });
      t.disabled = false;
      if (r.error) return;
      on ? gustos.delete(id) : gustos.add(id);
      const n = +t.textContent.replace(/\D/g, '') + (on ? -1 : 1);
      t.textContent = '♥ ' + n; t.setAttribute('aria-pressed', !on);
    }
    else if (d.reportar || d.reportarC) {
      const box = document.createElement('form'); box.className = 'form'; box.style.marginTop = '12px';
      box.innerHTML = `<label for="rep">¿Por qué lo reportás?</label><input id="rep" name="motivo" required minlength="3" maxlength="500">
        <div style="display:flex;gap:8px"><button class="btn chico fill" type="submit">Enviar reporte</button><button class="btn chico" type="button" data-cancelar>Cancelar</button></div>`;
      box.dataset.rep = d.reportar ? 'p' + d.reportar : 'c' + d.reportarC;
      t.closest('footer,div').after(box); box.querySelector('input').focus();
    }
    else if ('cancelar' in d) t.closest('form').remove();
    else if (d.borrarC) { if (!t.dataset.seguro) { t.dataset.seguro = 1; t.textContent = '¿Seguro? Tocá de nuevo'; return; }
      await sb.from('comentarios').delete().eq('id', +d.borrarC); detalle(ruta()); }
    else if (d.estado) { await sb.from('publicaciones').update({ estado: d.a }).eq('id', +d.estado); detalle(ruta()); }
    else if (d.estadoC) { await sb.from('comentarios').update({ estado: d.a }).eq('id', +d.estadoC); detalle(ruta()); }
    else if (d.fijar) { await sb.from('publicaciones').update({ fijado: d.a === 'true' }).eq('id', +d.fijar); detalle(ruta()); }
  });

  raiz.addEventListener('submit', async e => {
    e.preventDefault();
    const f = e.target, btn = f.querySelector('[type=submit]');
    if (f.dataset.rep) {
      const r = f.dataset.rep, motivo = f.motivo.value.trim();
      btn.disabled = true;
      const { error } = await sb.from('reportes').insert(r[0] === 'p' ? { publicacion: +r.slice(1), motivo } : { comentario: +r.slice(1), motivo });
      f.innerHTML = error ? `<p class="alerta">${esc(error.message)}</p>` : '<p>Gracias. El equipo de moderación lo va a revisar.</p>';
      return;
    }
    if (f.id === 'responder') {
      const al = f.querySelector('.alerta'), texto = f.texto.value.trim(), err = N.revisar(texto);
      if (err) { al.textContent = err; al.hidden = false; return; }
      btn.disabled = true;
      const { error } = await sb.from('comentarios').insert({ publicacion: ruta(), texto });
      if (error) { al.textContent = error.message; al.hidden = false; btn.disabled = false; return; }
      detalle(ruta());
    }
  });

  window.addEventListener('hashchange', pinta);
  window.addEventListener('popstate', pinta);
  (async () => { yo = await N.miPerfil(); pinta(); })();
})();
