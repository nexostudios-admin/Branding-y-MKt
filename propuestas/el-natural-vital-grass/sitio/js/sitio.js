/* Comportamiento común: menú, botones de compra, Instagram. Lee la configuración de config.js */
(function () {
  const C = window.SITIO || {};
  const ig = C.instagram || {};
  const wa = C.whatsapp || {};
  const compra = C.compra || {};
  const igDM = 'https://ig.me/m/' + (ig.usuario || '');
  const waURL = wa.numero ? 'https://wa.me/' + wa.numero + '?text=' + encodeURIComponent(wa.mensaje || '') : '';
  const liberty = compra.destino === 'liberty' && compra.libertyUrl;

  // Sin base de datos todavía: se ocultan cuenta y publicación
  if (!(C.supabase && C.supabase.url && C.supabase.anonKey)) document.documentElement.classList.add('sin-nube');

  // Menú móvil
  const btn = document.querySelector('.menu-btn'), links = document.querySelector('.links');
  if (btn && links) btn.addEventListener('click', () => {
    const open = links.classList.toggle('abierto');
    btn.setAttribute('aria-expanded', open);
    btn.textContent = open ? 'Cerrar' : 'Menú';
  });

  // Botones de compra: Instagram / WhatsApp hoy, Liberty cuando esté activo
  document.querySelectorAll('[data-compra]').forEach(a => {
    const txt = a.querySelector('[data-compra-txt]') || a;
    if (liberty) { a.href = compra.libertyUrl; txt.textContent = a.dataset.compraLiberty || 'Comprar en Liberty'; }
    else if (waURL) { a.href = waURL; txt.textContent = a.dataset.compraWa || 'Pedí por WhatsApp'; }
    else { a.href = igDM; txt.textContent = a.dataset.compraIg || 'Pedí por Instagram'; }
    a.target = '_blank'; a.rel = 'noopener';
  });
  document.querySelectorAll('[data-ig]').forEach(a => { a.href = ig.url; a.target = '_blank'; a.rel = 'noopener'; });
  document.querySelectorAll('[data-ig-dm]').forEach(a => { a.href = waURL || igDM; a.target = '_blank'; a.rel = 'noopener'; });
  document.querySelectorAll('[data-ig-user]').forEach(e => e.textContent = '@' + ig.usuario);
  document.querySelectorAll('[data-liberty-estado]').forEach(e => {
    e.textContent = liberty ? 'Tienda activa en Liberty' : 'Próximamente en Liberty';
    e.classList.toggle('on', !!liberty);
  });
  document.querySelectorAll('[data-liberty]').forEach(a => {
    if (liberty) { a.href = compra.libertyUrl; a.target = '_blank'; a.rel = 'noopener'; }
    else { a.href = ig.url; a.target = '_blank'; a.rel = 'noopener'; a.querySelector('[data-liberty-txt]') && (a.querySelector('[data-liberty-txt]').textContent = 'Seguinos para el lanzamiento'); }
  });
  // WhatsApp: se muestra solo cuando hay número cargado en config.js
  document.querySelectorAll('[data-wa]').forEach(a => {
    if (waURL) { a.href = waURL; a.hidden = false; a.target = '_blank'; a.rel = 'noopener'; } else a.remove();
  });

  // Encabezado: transparente sobre la portada, sólido al bajar
  const top = document.querySelector('.top');
  const alBajar = () => top && top.classList.toggle('solido', scrollY > 40);
  addEventListener('scroll', alBajar, { passive: true }); alBajar();
  document.querySelectorAll('.links a').forEach(a => a.addEventListener('click', () => {
    links.classList.remove('abierto'); btn.setAttribute('aria-expanded', false); btn.textContent = 'Menú';
  }));

  // Formulario de contacto (Netlify Forms) sin salir de la página
  document.querySelectorAll('form[data-netlify]').forEach(f => f.addEventListener('submit', ev => {
    ev.preventDefault();
    const b = f.querySelector('button[type=submit]'); b.disabled = true;
    fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: new URLSearchParams(new FormData(f)).toString() })
      .then(r => { if (!r.ok) throw 0; f.classList.add('enviado'); f.reset(); })
      .catch(() => { f.submit(); });
  }));

  // Instagram: posts reales (embed oficial) o grilla de marca con link al perfil
  const box = document.getElementById('ig-feed');
  if (box) {
    if (ig.posts && ig.posts.length) {
      box.className = 'ig-embeds';
      box.innerHTML = ig.posts.slice(0, 6).map(u =>
        `<blockquote class="instagram-media" data-instgrm-permalink="${u}" data-instgrm-version="14" style="margin:0;width:100%;min-width:0"></blockquote>`).join('');
      const s = document.createElement('script'); s.async = true; s.src = 'https://www.instagram.com/embed.js'; document.body.appendChild(s);
    } else {
      const fotos = ['botella', 'local', 'kit', 'sachet', 'tag', 'caja'];
      box.innerHTML = fotos.map(f => `<a href="${ig.url}" target="_blank" rel="noopener" aria-label="Ver en Instagram"><img src="img/${f}.jpg?v=3" alt="" loading="lazy"></a>`).join('');
    }
  }
  // Aparición suave al hacer scroll y cifras que cuentan
  const auto = '.band h2:not(.rv), .card:not(.rv), .nota:not(.rv), .pasos li, .compra-box>div:not(.rv), .ev, .post, .galeria-h figure, .cabeza, .portada .arco';
  document.querySelectorAll(auto).forEach(e => { if (!e.classList.contains('cabeza')) e.classList.add('rv'); });
  const cuenta = el => {
    const fin = +el.dataset.num, t0 = performance.now(), dur = 1400;
    const paso = t => { const k = Math.min(1, (t - t0) / dur); el.textContent = Math.round(fin * (1 - Math.pow(1 - k, 3))); if (k < 1) requestAnimationFrame(paso); };
    requestAnimationFrame(paso);
  };
  const quieto = matchMedia('(prefers-reduced-motion: reduce)').matches;
  if ('IntersectionObserver' in window && !quieto) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (!e.isIntersecting) return;
      e.target.classList.add('visto');
      e.target.querySelectorAll('[data-num]').forEach(cuenta);
      if (e.target.matches('[data-num]')) cuenta(e.target);
      io.unobserve(e.target);
    }), { rootMargin: '0px 0px -8% 0px', threshold: .08 });
    const mira = () => document.querySelectorAll('.rv:not(.visto), .cabeza:not(.visto)').forEach(e => io.observe(e));
    mira();
    new MutationObserver(() => { document.querySelectorAll(auto).forEach(e => { if (!e.classList.contains('cabeza') && !e.classList.contains('rv')) e.classList.add('rv'); }); mira(); })
      .observe(document.querySelector('main'), { childList: true, subtree: true });
  } else document.querySelectorAll('.rv, .cabeza').forEach(e => e.classList.add('visto'));

  document.querySelectorAll('[data-anio]').forEach(e => e.textContent = new Date().getFullYear());
})();
