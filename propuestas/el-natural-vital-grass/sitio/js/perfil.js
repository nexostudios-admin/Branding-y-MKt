/* Perfil público de un miembro: foto, bio, redes y sus publicaciones */
(function () {
  const N = window.Nube, box = document.getElementById('perfil');
  if (!box) return;
  if (!N || !N.listo) { box.innerHTML = '<p class="aviso">La comunidad se está configurando.</p>'; return; }
  const { sb, esc } = N;
  const u = new URLSearchParams(location.search).get('u');
  (async () => {
    const { data: p } = u ? await sb.from('perfiles').select('*').eq('usuario', u.toLowerCase()).maybeSingle() : { data: null };
    if (!p) { box.innerHTML = '<p class="aviso">No encontramos este perfil. <a href="comunidad.html">Volver a la comunidad</a>.</p>'; return; }
    document.title = p.nombre + ' · Comunidad El Natural';
    const { data: posts } = await sb.from('muro').select('*').eq('autor', p.id).eq('estado', 'publicado').order('creado', { ascending: false }).limit(30);
    const redes = Object.entries(N.REDES).map(([k, r]) => { const url = N.redUrl(k, p[k]); return url ? `<a class="btn chico" href="${esc(url)}" target="_blank" rel="noopener nofollow ugc">${r.n}</a>` : ''; }).join('');
    box.innerHTML = `
      <div class="perfil-cab">${N.avatar({ nombre: p.nombre, avatar: p.avatar_url, rol: p.rol }, 96)}
        <div style="flex:1"><h1 style="font-size:clamp(34px,4.4vw,52px)">${esc(p.nombre)}</h1>
          <p class="muted">@${esc(p.usuario)}${N.insignia(p.rol)} · miembro desde ${new Date(p.creado).toLocaleDateString('es-AR', { month: 'long', year: 'numeric' })}</p>
          ${p.bio ? `<p class="lead" style="margin-top:12px">${esc(p.bio)}</p>` : ''}
          ${redes ? `<div class="acc" style="margin-top:16px">${redes}</div>` : ''}</div></div>
      <h2 style="font-size:32px;margin:40px 0 16px">Publicaciones</h2>
      <div class="posts">${posts && posts.length ? posts.map(x => N.tarjeta(x, false)).join('') : '<p class="aviso">Todavía no publicó nada.</p>'}</div>`;
    box.querySelectorAll('.post-tit,.post-pie a').forEach(a => a.href = 'comunidad.html' + a.getAttribute('href'));
    box.querySelectorAll('[data-like]').forEach(b => b.replaceWith(Object.assign(document.createElement('span'), { className: 'like', textContent: b.textContent })));
    N.activarEmbeds();
  })();
})();
