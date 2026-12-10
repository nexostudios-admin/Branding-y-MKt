/* Conexión con Supabase y piezas comunes del foro (tarjetas, embeds, subida de archivos).
   Necesita config.js (SITIO.supabase) y la librería supabase-js cargada antes. */
(function () {
  const cfg = (window.SITIO || {}).supabase || {};
  const listo = !!(cfg.url && cfg.anonKey && window.supabase);
  const sb = listo ? window.supabase.createClient(cfg.url, cfg.anonKey) : null;

  const CATS = [
    { id: 'rituales', nombre: 'Rituales y recetas' },
    { id: 'cultivo', nombre: 'Cultivo en casa' },
    { id: 'preguntas', nombre: 'Preguntas sobre Vital Grass' },
    { id: 'experiencias', nombre: 'Experiencias' },
    { id: 'eventos', nombre: 'Eventos' }
  ];
  const nombreCat = id => (CATS.find(c => c.id === id) || {}).nombre || id;
  const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const urlOk = u => { try { const x = new URL(u); return /^https?:$/.test(x.protocol) ? x.href : ''; } catch (e) { return ''; } };
  const COLORES = ['#3D7D24', '#8a6c33', '#2d6f8a', '#122F18', '#6b8f2a', '#a0522d'];
  const color = n => COLORES[[...String(n)].reduce((a, c) => a + c.charCodeAt(0), 0) % COLORES.length];
  const ini = n => String(n || '?').trim().split(/\s+/).map(p => p[0]).slice(0, 2).join('').toUpperCase();
  function hace(t) {
    const s = (Date.now() - new Date(t)) / 1000;
    if (s < 60) return 'recién'; if (s < 3600) return `hace ${Math.floor(s / 60)} min`;
    if (s < 86400) return `hace ${Math.floor(s / 3600)} h`; const d = Math.floor(s / 86400);
    return d === 1 ? 'ayer' : d < 30 ? `hace ${d} días` : new Date(t).toLocaleDateString('es-AR', { day: 'numeric', month: 'short', year: 'numeric' });
  }
  function avatar(p, tam) {
    const st = tam ? `width:${tam}px;height:${tam}px` : '';
    if (p.avatar && urlOk(p.avatar)) return `<span class="av" style="${st};background:var(--line)"><img src="${esc(p.avatar)}" alt="" style="width:100%;height:100%;object-fit:cover;border-radius:50%"></span>`;
    if (p.rol === 'admin' || p.rol === 'moderador') return `<span class="av" style="${st};background:#122F18"><img src="img/marca/isotipo-crema.png?v=679ea22f" alt="" style="width:80%"></span>`;
    return `<span class="av" style="${st};background:${color(p.nombre)}">${esc(ini(p.nombre))}</span>`;
  }
  const insignia = rol => rol === 'admin' ? ' <span class="chip" style="font-size:11px;padding:1px 8px">Equipo El Natural</span>' : rol === 'moderador' ? ' <span class="chip azul" style="font-size:11px;padding:1px 8px">Moderación</span>' : '';
  const linkPerfil = (u, nombre) => u ? `<a href="perfil.html?u=${encodeURIComponent(u)}"><b>${esc(nombre)}</b></a>` : `<b>${esc(nombre)}</b>`;

  // Redes sociales del perfil: acepta @usuario o URL
  const REDES = {
    instagram: { n: 'Instagram', u: v => 'https://www.instagram.com/' + v + '/' },
    tiktok: { n: 'TikTok', u: v => 'https://www.tiktok.com/@' + v },
    youtube: { n: 'YouTube', u: v => 'https://www.youtube.com/@' + v },
    web: { n: 'Web', u: v => 'https://' + v }
  };
  function redUrl(tipo, v) {
    v = String(v || '').trim(); if (!v) return '';
    if (/^https?:\/\//i.test(v)) return urlOk(v);
    return urlOk(REDES[tipo].u(v.replace(/^@/, '')));
  }

  // Enlaces a videos y redes: se ven dentro de la publicación
  function embed(u) {
    const url = urlOk(u); if (!url) return '';
    const x = new URL(url), h = x.hostname.replace(/^www\.|^m\./, '');
    let m;
    if (h === 'youtu.be' || h.endsWith('youtube.com')) {
      const id = h === 'youtu.be' ? x.pathname.slice(1) : x.searchParams.get('v') || ((m = x.pathname.match(/\/(shorts|embed|live)\/([\w-]+)/)) && m[2]);
      if (id && /^[\w-]{6,20}$/.test(id)) return `<div class="embed ${x.pathname.includes('/shorts/') ? 'vertical' : ''}"><iframe src="https://www.youtube-nocookie.com/embed/${id}" title="Video de YouTube" loading="lazy" allowfullscreen allow="encrypted-media; picture-in-picture"></iframe></div>`;
    }
    if (h === 'vimeo.com' && (m = x.pathname.match(/^\/(\d+)/))) return `<div class="embed"><iframe src="https://player.vimeo.com/video/${m[1]}" title="Video de Vimeo" loading="lazy" allowfullscreen></iframe></div>`;
    if (h === 'tiktok.com' && (m = x.pathname.match(/\/video\/(\d+)/))) return `<div class="embed vertical"><iframe src="https://www.tiktok.com/embed/v2/${m[1]}" title="Video de TikTok" loading="lazy" allowfullscreen></iframe></div>`;
    if (h === 'instagram.com' && (m = x.pathname.match(/^\/(p|reel|tv)\/([\w-]+)/))) return `<div class="embed-ig"><blockquote class="instagram-media" data-instgrm-permalink="https://www.instagram.com/${m[1]}/${m[2]}/" data-instgrm-version="14" style="margin:0;width:100%;min-width:0"><a href="${esc(url)}" target="_blank" rel="noopener">Ver en Instagram</a></blockquote></div>`;
    if (h === 'open.spotify.com' && (m = x.pathname.match(/^\/(track|episode|show|playlist|album)\/(\w+)/))) return `<div class="embed audio"><iframe src="https://open.spotify.com/embed/${m[1]}/${m[2]}" title="Spotify" loading="lazy"></iframe></div>`;
    return `<a class="enlace" href="${esc(url)}" target="_blank" rel="noopener nofollow ugc"><b>${esc(h)}</b><span>${esc(url.length > 70 ? url.slice(0, 70) + '…' : url)}</span></a>`;
  }
  function activarEmbeds() {
    if (!document.querySelector('blockquote.instagram-media')) return;
    if (window.instgrm) return window.instgrm.Embeds.process();
    const s = document.createElement('script'); s.async = true; s.src = 'https://www.instagram.com/embed.js'; document.body.appendChild(s);
  }
  function galeria(media) {
    const m = (media || []).filter(x => urlOk(x.url)); if (!m.length) return '';
    return `<div class="galeria n${Math.min(m.length, 4)}">${m.map(x => x.tipo === 'video'
      ? `<video src="${esc(x.url)}" controls preload="metadata" playsinline></video>`
      : `<a href="${esc(x.url)}" target="_blank" rel="noopener"><img src="${esc(x.url)}" alt="" loading="lazy"></a>`).join('')}</div>`;
  }
  const autorDe = p => ({ nombre: p.autor_nombre, usuario: p.autor_usuario, avatar: p.autor_avatar, rol: p.autor_rol });

  // Tarjeta de publicación en el muro
  function tarjeta(p, gusta) {
    const a = autorDe(p);
    return `<article class="post" data-post="${p.id}">
      <header class="post-cab">${avatar(a)}<div><div class="quien">${linkPerfil(a.usuario, a.nombre)}${insignia(a.rol)}</div>
        <div class="small muted">${hace(p.creado)} · ${esc(nombreCat(p.categoria))}${p.fijado ? ' · 📌 Fijado' : ''}${p.estado === 'oculto' ? ' · <span class="alerta">Oculto</span>' : ''}</div></div></header>
      <a class="post-tit" href="#p-${p.id}"><h3>${esc(p.titulo)}</h3></a>
      ${p.texto ? `<p class="post-txt corto">${esc(p.texto)}</p>` : ''}
      ${galeria(p.media)}
      ${(p.enlaces || []).slice(0, 1).map(embed).join('')}
      <footer class="post-pie"><button type="button" class="like" data-like="${p.id}" aria-pressed="${!!gusta}">♥ ${p.likes}</button>
        <a class="like" href="#p-${p.id}">💬 ${p.respuestas} ${p.respuestas == 1 ? 'respuesta' : 'respuestas'}</a></footer>
    </article>`;
  }

  // Subida de archivos: fotos comprimidas a 1600 px, videos de hasta 50 MB
  async function comprimir(f) {
    if (!/^image\/(jpeg|png|webp)$/.test(f.type) || !window.createImageBitmap) return f;
    try {
      const bmp = await createImageBitmap(f), k = Math.min(1, 1600 / Math.max(bmp.width, bmp.height));
      if (k === 1 && f.size < 900000) return f;
      const c = document.createElement('canvas'); c.width = Math.round(bmp.width * k); c.height = Math.round(bmp.height * k);
      c.getContext('2d').drawImage(bmp, 0, 0, c.width, c.height);
      const b = await new Promise(r => c.toBlob(r, 'image/jpeg', .86));
      return b && b.size < f.size ? new File([b], f.name.replace(/\.\w+$/, '') + '.jpg', { type: 'image/jpeg' }) : f;
    } catch (e) { return f; }
  }
  async function subir(uid, archivo, prefijo) {
    const esVideo = archivo.type.startsWith('video/');
    if (esVideo && archivo.size > 50 * 1024 * 1024) throw new Error(`"${archivo.name}" pesa más de 50 MB. Subilo a YouTube o Instagram y pegá el link.`);
    const f = esVideo ? archivo : await comprimir(archivo);
    const ext = (f.name.match(/\.(\w+)$/) || [, esVideo ? 'mp4' : 'jpg'])[1].toLowerCase();
    const ruta = `${uid}/${prefijo || 'p'}-${Date.now()}-${Math.random().toString(36).slice(2, 8)}.${ext}`;
    const { error } = await sb.storage.from('media').upload(ruta, f, { contentType: f.type, cacheControl: '31536000' });
    if (error) throw new Error('No se pudo subir "' + archivo.name + '": ' + error.message);
    return { tipo: esVideo ? 'video' : 'imagen', url: sb.storage.from('media').getPublicUrl(ruta).data.publicUrl, ruta };
  }

  // Moderación automática suave: sin promesas de salud
  const PROHIBIDO = /(^|[^\p{L}])(cura|curas|curar|curó|cure|curan|curación|sanar|sanó|adelgaz\p{L}*|c[aá]ncer|diabetes|reemplaza(r)? (la |el )?(medicaci[oó]n|medicamento|tratamiento))(?![\p{L}])/iu;
  const revisar = t => PROHIBIDO.test(t) ? 'Tu mensaje menciona temas médicos. En la comunidad compartimos experiencias, sin promesas de salud. Revisalo y volvé a enviar.' : '';

  async function sesion() { if (!sb) return null; const { data } = await sb.auth.getSession(); return data.session; }
  async function miPerfil() {
    const s = await sesion(); if (!s) return null;
    const { data } = await sb.from('perfiles').select('*').eq('id', s.user.id).single();
    return data ? Object.assign(data, { email: s.user.email }) : null;
  }
  // Muestra "Mi cuenta" o el nombre en el menú
  async function pintaMenu() {
    const a = document.querySelector('[data-cuenta]'); if (!a || !sb) return;
    const p = await miPerfil(); if (p) a.textContent = p.nombre.split(' ')[0];
  }

  window.Nube = { sb, listo, CATS, nombreCat, esc, urlOk, hace, avatar, insignia, linkPerfil, REDES, redUrl, embed, activarEmbeds, galeria, tarjeta, autorDe, subir, revisar, sesion, miPerfil };
  if (sb) { pintaMenu(); sb.auth.onAuthStateChange(() => pintaMenu()); }
})();
