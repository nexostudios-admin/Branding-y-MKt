/* Panel de usuario: ingreso y registro, publicar (texto, fotos, videos, enlaces), mis publicaciones, perfil y moderación */
(function () {
  const N = window.Nube, box = document.getElementById('panel');
  if (!box) return;
  if (!N || !N.listo) { box.innerHTML = '<p class="aviso">El registro se está configurando. Volvé en unos minutos.</p>'; return; }
  const { sb, esc } = N;
  const volverA = location.origin + location.pathname;
  let yo = null, editando = null;

  const msg = (f, t, ok) => { const a = f.querySelector('.alerta'); a.textContent = t; a.hidden = !t; a.style.color = ok ? 'var(--hoja)' : ''; };
  const ocupado = (f, on) => f.querySelectorAll('button,input,textarea,select').forEach(x => x.disabled = on);

  // ---------- Ingreso ----------
  function pintaIngreso(modo) {
    modo = modo || 'entrar';
    box.innerHTML = `
      <div class="dos" style="align-items:start">
        <div><p class="eyebrow">Comunidad</p><h1 style="font-size:clamp(38px,5vw,60px)">${modo === 'crear' ? 'Sumate a la comunidad.' : modo === 'olvide' ? 'Recuperá tu cuenta.' : 'Hola de nuevo.'}</h1>
          <p class="lead" style="margin-top:16px">Con tu cuenta podés publicar textos, fotos y videos, compartir tus redes, comentar y guardar lo que te gusta.</p>
          <ul class="reglas muted" style="padding-left:18px;margin-top:20px"><li>Respeto siempre.</li><li>Compartimos experiencias, no promesas de salud.</li><li>El equipo modera las conversaciones.</li></ul></div>
        <form class="form" id="f-auth" data-modo="${modo}">
          <div class="filtros" style="margin:0" role="group" aria-label="Elegí una opción">
            <button type="button" data-modo="entrar" aria-pressed="${modo === 'entrar'}">Ingresar</button>
            <button type="button" data-modo="crear" aria-pressed="${modo === 'crear'}">Crear cuenta</button></div>
          ${modo === 'crear' ? '<label>Tu nombre<input id="a-nombre" name="nombre" required maxlength="60" autocomplete="name"></label>' : ''}
          <label>Email<input id="a-email" name="email" type="email" required autocomplete="email"></label>
          ${modo !== 'olvide' ? `<label>Contraseña<input id="a-pass" name="pass" type="password" required minlength="8" autocomplete="${modo === 'crear' ? 'new-password' : 'current-password'}"></label>` : ''}
          ${modo === 'crear' ? '<label style="display:flex;gap:10px;align-items:flex-start;font-weight:500"><input type="checkbox" required style="width:auto;margin-top:4px"> Acepto las reglas de la comunidad.</label>' : ''}
          <p class="alerta" role="alert" hidden></p>
          <div><button class="btn fill" type="submit">${modo === 'crear' ? 'Crear cuenta' : modo === 'olvide' ? 'Enviarme el link' : 'Ingresar'}</button></div>
          ${modo === 'entrar' ? '<button type="button" class="volver" data-modo="olvide" style="margin:0">Olvidé mi contraseña</button>' : ''}
        </form>
      </div>`;
  }
  function pintaNuevaClave() {
    box.innerHTML = `<form class="form" id="f-clave" style="max-width:480px"><h2 style="font-size:32px">Nueva contraseña</h2>
      <label>Contraseña nueva<input id="c-pass" name="pass" type="password" required minlength="8" autocomplete="new-password"></label>
      <p class="alerta" role="alert" hidden></p><div><button class="btn fill" type="submit">Guardar</button></div></form>`;
  }

  // ---------- Panel ----------
  const TABS = [['publicar', 'Publicar'], ['mias', 'Mis publicaciones'], ['perfil', 'Mi perfil']];
  function tabActual() { const h = location.hash.slice(1); return [...TABS.map(t => t[0]), 'moderacion'].includes(h) ? h : 'publicar'; }
  function pintaPanel() {
    const mod = yo.rol === 'admin' || yo.rol === 'moderador', tab = tabActual();
    const tabs = mod ? [...TABS, ['moderacion', 'Moderación']] : TABS;
    box.innerHTML = `
      <div class="perfil-cab">${N.avatar({ nombre: yo.nombre, avatar: yo.avatar_url, rol: yo.rol }, 72)}
        <div style="flex:1"><h1 style="font-size:clamp(32px,4vw,46px)">Hola, ${esc(yo.nombre.split(' ')[0])}</h1>
          <p class="muted small">${esc(yo.email)}${yo.usuario ? ` · <a href="perfil.html?u=${encodeURIComponent(yo.usuario)}">Ver mi perfil público</a>` : ''}</p></div>
        <button class="btn chico" type="button" data-salir>Salir</button></div>
      <nav class="filtros" aria-label="Panel" style="margin-top:24px">${tabs.map(([id, t]) => `<a href="#${id}" class="tab" aria-current="${id === tab ? 'page' : 'false'}">${t}</a>`).join('')}</nav>
      <div id="tab"></div>`;
    ({ publicar: tabPublicar, mias: tabMias, perfil: tabPerfil, moderacion: tabModeracion })[tab]();
  }

  // Publicar o editar
  function tabPublicar(p) {
    p = p || null; editando = p;
    const enl = p ? (p.enlaces || []).join('\n') : '';
    document.getElementById('tab').innerHTML = `
      <form class="form" id="f-post">
        <h2 style="font-size:30px">${p ? 'Editar publicación' : 'Nueva publicación'}</h2>
        <label>Categoría<select id="p-cat" name="categoria">${N.CATS.map(c => `<option value="${c.id}" ${p && p.categoria === c.id ? 'selected' : ''}>${c.nombre}</option>`).join('')}</select></label>
        <label>Título<input id="p-titulo" name="titulo" required minlength="3" maxlength="120" value="${p ? esc(p.titulo) : ''}"></label>
        <label>Texto<textarea id="p-texto" name="texto" maxlength="5000" style="min-height:160px">${p ? esc(p.texto) : ''}</textarea></label>
        <label>Fotos y videos <span class="muted" style="font-weight:400">· hasta 6 archivos, videos de hasta 50 MB</span>
          <input id="p-media" name="media" type="file" accept="image/jpeg,image/png,image/webp,image/gif,video/mp4,video/quicktime,video/webm" multiple></label>
        <div class="previas" id="previas">${p ? (p.media || []).map((m, i) => `<figure data-vieja="${i}">${m.tipo === 'video' ? `<video src="${esc(m.url)}" muted></video>` : `<img src="${esc(m.url)}" alt="">`}<button type="button" data-quitar-vieja="${i}" aria-label="Quitar">×</button></figure>`).join('') : ''}</div>
        <label>Links a videos o redes <span class="muted" style="font-weight:400">· uno por línea: YouTube, Instagram, TikTok, Vimeo, Spotify o cualquier web</span>
          <textarea id="p-enlaces" name="enlaces" style="min-height:80px" placeholder="https://www.instagram.com/reel/...">${esc(enl)}</textarea></label>
        <p class="alerta" role="alert" hidden></p>
        <div style="display:flex;gap:10px;flex-wrap:wrap"><button class="btn fill" type="submit">${p ? 'Guardar cambios' : 'Publicar'}</button>${p ? '<a class="btn" href="#mias">Cancelar</a>' : ''}</div>
      </form>`;
    const f = document.getElementById('f-post');
    f._quitadas = new Set();
    f.media.addEventListener('change', () => {
      const prev = document.getElementById('previas');
      prev.querySelectorAll('[data-nueva]').forEach(x => x.remove());
      [...f.media.files].slice(0, 6).forEach(file => {
        const u = URL.createObjectURL(file);
        prev.insertAdjacentHTML('beforeend', `<figure data-nueva>${file.type.startsWith('video/') ? `<video src="${u}" muted></video>` : `<img src="${u}" alt="">`}</figure>`);
      });
    });
  }
  async function guardarPost(f) {
    const titulo = f.titulo.value.trim(), texto = f.texto.value.trim();
    const err = N.revisar(titulo + ' ' + texto); if (err) return msg(f, err);
    const enlaces = f.enlaces.value.split(/\s+/).map(N.urlOk).filter(Boolean).slice(0, 6);
    const viejas = editando ? (editando.media || []).filter((_, i) => !f._quitadas.has(i)) : [];
    const nuevos = [...f.media.files];
    if (viejas.length + nuevos.length > 6) return msg(f, 'Podés subir hasta 6 fotos o videos por publicación.');
    ocupado(f, true);
    try {
      const subidas = [];
      for (let i = 0; i < nuevos.length; i++) { msg(f, `Subiendo ${i + 1} de ${nuevos.length}…`, true); subidas.push(await N.subir(yo.id, nuevos[i])); }
      const fila = { categoria: f.categoria.value, titulo, texto, enlaces, media: [...viejas, ...subidas] };
      let r;
      if (editando) {
        r = await sb.from('publicaciones').update({ ...fila, editado: new Date().toISOString() }).eq('id', editando.id).select('id').single();
        const borrar = (editando.media || []).filter((_, i) => f._quitadas.has(i)).map(m => m.ruta).filter(Boolean);
        if (!r.error && borrar.length) await sb.storage.from('media').remove(borrar);
      } else r = await sb.from('publicaciones').insert(fila).select('id').single();
      if (r.error) throw r.error;
      location.href = 'comunidad.html#p-' + r.data.id;
    } catch (e) { ocupado(f, false); msg(f, e.message || 'No se pudo publicar.'); }
  }

  async function tabMias() {
    const t = document.getElementById('tab');
    t.innerHTML = '<p class="muted">Cargando…</p>';
    const { data } = await sb.from('muro').select('*').eq('autor', yo.id).order('creado', { ascending: false });
    t.innerHTML = !data || !data.length ? '<p class="aviso">Todavía no publicaste nada. <a href="#publicar">Hacé tu primera publicación</a>.</p>'
      : `<div class="hilos">${data.map(p => `<div class="hilo" style="cursor:default">
          ${p.media && p.media[0] && p.media[0].tipo === 'imagen' ? `<img src="${esc(p.media[0].url)}" alt="" style="width:44px;height:44px;object-fit:cover;border-radius:6px">` : '<span class="av" style="background:var(--line)">✎</span>'}
          <div><span class="chip">${esc(N.nombreCat(p.categoria))}</span>${p.estado === 'oculto' ? ' <span class="alerta">Oculta por moderación</span>' : ''}
            <h3><a href="comunidad.html#p-${p.id}">${esc(p.titulo)}</a></h3><div class="small muted">${N.hace(p.creado)} · ♥ ${p.likes} · ${p.respuestas} respuestas</div></div>
          <div style="display:flex;gap:8px;flex-wrap:wrap"><button class="like" type="button" data-editar="${p.id}">Editar</button><button class="like" type="button" data-borrar="${p.id}">Borrar</button></div>
        </div>`).join('')}</div>`;
    t._datos = data;
  }

  function tabPerfil() {
    document.getElementById('tab').innerHTML = `
      <form class="form" id="f-perfil">
        <h2 style="font-size:30px">Mi perfil</h2>
        <div style="display:flex;align-items:center;gap:16px;flex-wrap:wrap">${N.avatar({ nombre: yo.nombre, avatar: yo.avatar_url }, 72)}
          <label style="flex:1">Foto de perfil<input id="pf-avatar" name="avatar" type="file" accept="image/jpeg,image/png,image/webp"></label></div>
        <div class="dos" style="gap:12px;align-items:start">
          <label>Nombre<input id="pf-nombre" name="nombre" required maxlength="60" value="${esc(yo.nombre)}"></label>
          <label>Usuario <span class="muted" style="font-weight:400">· para tu link público</span><input id="pf-usuario" name="usuario" pattern="[a-z0-9_.]{3,30}" maxlength="30" placeholder="ej: ana.verde" value="${esc(yo.usuario || '')}"></label></div>
        <label>Sobre vos<textarea id="pf-bio" name="bio" maxlength="400" style="min-height:90px">${esc(yo.bio || '')}</textarea></label>
        <h3 style="margin-top:6px">Tus redes</h3>
        <div class="dos" style="gap:12px;align-items:start">
          ${Object.entries(N.REDES).map(([k, r]) => `<label>${r.n}<input id="pf-${k}" name="${k}" maxlength="120" placeholder="${k === 'web' ? 'tusitio.com' : '@usuario'}" value="${esc(yo[k] || '')}"></label>`).join('')}</div>
        <p class="alerta" role="alert" hidden></p>
        <div><button class="btn fill" type="submit">Guardar perfil</button></div>
      </form>
      <form class="form" id="f-clave2" style="margin-top:20px"><h3>Cambiar contraseña</h3>
        <label>Contraseña nueva<input id="c2-pass" name="pass" type="password" required minlength="8" autocomplete="new-password"></label>
        <p class="alerta" role="alert" hidden></p><div><button class="btn" type="submit">Cambiar</button></div></form>`;
  }
  async function guardarPerfil(f) {
    const usuario = f.usuario.value.trim().toLowerCase();
    if (usuario && !/^[a-z0-9_.]{3,30}$/.test(usuario)) return msg(f, 'El usuario lleva de 3 a 30 letras minúsculas, números, punto o guion bajo.');
    ocupado(f, true);
    try {
      const fila = { nombre: f.nombre.value.trim(), usuario: usuario || null, bio: f.bio.value.trim() };
      Object.keys(N.REDES).forEach(k => fila[k] = f[k].value.trim());
      if (f.avatar.files[0]) fila.avatar_url = (await N.subir(yo.id, f.avatar.files[0], 'avatar')).url;
      const { data, error } = await sb.from('perfiles').update(fila).eq('id', yo.id).select().single();
      if (error) throw new Error(error.code === '23505' ? 'Ese usuario ya está en uso. Probá con otro.' : error.message);
      Object.assign(yo, data); pintaPanel(); msg(document.getElementById('f-perfil'), 'Perfil guardado.', true);
    } catch (e) { ocupado(f, false); msg(f, e.message); }
  }

  async function tabModeracion() {
    const t = document.getElementById('tab');
    t.innerHTML = '<p class="muted">Cargando…</p>';
    const [{ data: reps }, { data: ocultas }] = await Promise.all([
      sb.from('reportes').select('*, publicaciones(id,titulo), comentarios(id,texto,publicacion), perfiles(nombre)').eq('resuelto', false).order('creado', { ascending: false }),
      sb.from('muro').select('id,titulo,autor_nombre,creado').eq('estado', 'oculto').order('creado', { ascending: false })]);
    t.innerHTML = `<h2 style="font-size:30px;margin-bottom:12px">Reportes pendientes</h2>
      ${!reps || !reps.length ? '<p class="aviso">No hay reportes pendientes.</p>' : `<div class="hilos">${reps.map(r => {
        const pid = r.publicaciones ? r.publicaciones.id : r.comentarios ? r.comentarios.publicacion : null;
        return `<div class="hilo" style="cursor:default;grid-template-columns:minmax(0,1fr) auto"><div>
          <div class="small muted">${esc(r.perfiles?.nombre)} · ${N.hace(r.creado)}</div>
          <h3 style="font-size:20px">${r.publicaciones ? 'Publicación: ' + esc(r.publicaciones.titulo) : r.comentarios ? 'Comentario: “' + esc(r.comentarios.texto.slice(0, 120)) + '”' : 'Contenido borrado'}</h3>
          <p>Motivo: ${esc(r.motivo)}</p></div>
          <div style="display:flex;gap:8px;flex-wrap:wrap;align-items:start">${pid ? `<a class="like" href="comunidad.html#p-${pid}">Revisar</a>` : ''}<button class="like" type="button" data-resolver="${r.id}">Resuelto</button></div></div>`; }).join('')}</div>`}
      <h2 style="font-size:30px;margin:28px 0 12px">Publicaciones ocultas</h2>
      ${!ocultas || !ocultas.length ? '<p class="aviso">No hay publicaciones ocultas.</p>' : `<div class="hilos">${ocultas.map(p => `<a class="hilo" style="grid-template-columns:minmax(0,1fr)" href="comunidad.html#p-${p.id}"><div><h3 style="font-size:20px">${esc(p.titulo)}</h3><div class="small muted">${esc(p.autor_nombre)} · ${N.hace(p.creado)}</div></div></a>`).join('')}</div>`}`;
  }

  // ---------- Eventos ----------
  box.addEventListener('click', async e => {
    const b = e.target.closest('button'); if (!b) return;
    const d = b.dataset;
    if (d.modo) pintaIngreso(d.modo);
    else if ('salir' in d) { await sb.auth.signOut(); yo = null; location.hash = ''; pintaIngreso(); }
    else if (d.quitarVieja) { const f = document.getElementById('f-post'); f._quitadas.add(+d.quitarVieja); b.closest('figure').remove(); }
    else if (d.editar) { const p = document.getElementById('tab')._datos.find(x => x.id === +d.editar); history.replaceState(null, '', '#publicar'); pintaPanel(); tabPublicar(p); }
    else if (d.borrar) {
      if (!b.dataset.seguro) { b.dataset.seguro = 1; b.textContent = '¿Seguro? Tocá de nuevo'; return; }
      const p = document.getElementById('tab')._datos.find(x => x.id === +d.borrar);
      const rutas = (p.media || []).map(m => m.ruta).filter(Boolean);
      const { error } = await sb.from('publicaciones').delete().eq('id', p.id);
      if (!error && rutas.length) await sb.storage.from('media').remove(rutas);
      tabMias();
    }
    else if (d.resolver) { await sb.from('reportes').update({ resuelto: true }).eq('id', +d.resolver); tabModeracion(); }
  });
  box.addEventListener('submit', async e => {
    e.preventDefault();
    const f = e.target;
    if (f.id === 'f-auth') {
      const modo = f.dataset.modo, email = f.email.value.trim();
      ocupado(f, true); msg(f, '');
      let r;
      if (modo === 'entrar') r = await sb.auth.signInWithPassword({ email, password: f.pass.value });
      else if (modo === 'crear') r = await sb.auth.signUp({ email, password: f.pass.value, options: { data: { nombre: f.nombre.value.trim() }, emailRedirectTo: volverA } });
      else r = await sb.auth.resetPasswordForEmail(email, { redirectTo: volverA });
      ocupado(f, false);
      if (r.error) return msg(f, r.error.message === 'Invalid login credentials' ? 'Email o contraseña incorrectos.' : r.error.message);
      if (modo === 'olvide') return msg(f, 'Listo. Revisá tu mail: te mandamos un link para crear una contraseña nueva.', true);
      if (modo === 'crear' && !r.data.session) return msg(f, 'Cuenta creada. Revisá tu mail y confirmá tu dirección para entrar.', true);
      iniciar();
    }
    else if (f.id === 'f-post') guardarPost(f);
    else if (f.id === 'f-perfil') guardarPerfil(f);
    else if (f.id === 'f-clave' || f.id === 'f-clave2') {
      ocupado(f, true);
      const { error } = await sb.auth.updateUser({ password: f.pass.value });
      ocupado(f, false);
      if (error) return msg(f, error.message);
      if (f.id === 'f-clave') { history.replaceState(null, '', location.pathname); iniciar(); } else { f.reset(); msg(f, 'Contraseña actualizada.', true); }
    }
  });
  window.addEventListener('hashchange', () => { if (yo && !location.hash.startsWith('#access_token')) pintaPanel(); });

  let recuperando = false;
  sb.auth.onAuthStateChange(ev => { if (ev === 'PASSWORD_RECOVERY') { recuperando = true; pintaNuevaClave(); } });
  async function iniciar() {
    if (recuperando) return;
    yo = await N.miPerfil();
    if (location.hash.includes('access_token') || location.hash.includes('error')) history.replaceState(null, '', location.pathname);
    yo ? pintaPanel() : pintaIngreso();
  }
  iniciar();
})();
