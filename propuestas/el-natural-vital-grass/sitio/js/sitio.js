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
  document.querySelectorAll('[data-email]').forEach(a => { a.href = 'mailto:' + C.contacto.email; a.textContent = C.contacto.email; });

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
      box.innerHTML = fotos.map(f => `<a href="${ig.url}" target="_blank" rel="noopener" aria-label="Ver en Instagram"><img src="img/${f}.jpg" alt="" loading="lazy"></a>`).join('');
    }
  }
  document.querySelectorAll('[data-anio]').forEach(e => e.textContent = new Date().getFullYear());
})();
