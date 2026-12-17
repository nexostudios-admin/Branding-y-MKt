/* BBM STORE · lógica de la tienda (catálogo, favoritos, carrito y pedido por WhatsApp) */
(() => {
  'use strict';

  /* ---------- Íconos ---------- */
  const ic = (d, extra = '') => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" ${extra}>${d}</svg>`;
  const ICONOS = {
    camion: ic('<path d="M3 6h11v10H3zM14 9h4l3 3.5V16h-7"/><circle cx="7" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>'),
    tarjeta: ic('<rect x="2.5" y="5" width="19" height="14" rx="2"/><path d="M2.5 10h19M6 15h4"/>'),
    escudo: ic('<path d="M12 3l8 3v6c0 4.5-3.4 8-8 9-4.6-1-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/>'),
    candado: ic('<rect x="4.5" y="10" width="15" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3M12 14.5v2.5"/>'),
    caja: ic('<path d="M3.5 7.5L12 3l8.5 4.5v9L12 21l-8.5-4.5z"/><path d="M3.5 7.5L12 12l8.5-4.5M12 12v9"/>'),
    wa: ic('<path d="M20.5 11.6a8.5 8.5 0 0 1-12.6 7.5L3.5 20.5l1.4-4.2A8.5 8.5 0 1 1 20.5 11.6z"/><path d="M9 8.2c.3-.6.6-.6.9-.6h.5c.2 0 .4.1.5.4l.7 1.7c.1.2 0 .4-.1.6l-.5.6c-.1.1-.1.3 0 .5.6 1 1.4 1.8 2.4 2.3.2.1.4.1.5-.1l.6-.7c.1-.2.4-.2.6-.1l1.6.8c.2.1.3.3.3.5 0 .7-.4 1.6-1.4 1.9-1 .3-2.4-.1-4-1.4-1.7-1.4-2.6-3-2.8-4-.1-.8.1-1.6.6-2.4z" fill="currentColor" stroke="none"/>'),
    menu: ic('<path d="M4 6.5h16M4 12h16M4 17.5h16"/>'),
    lupa: ic('<circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5L20 20"/>', 'stroke-width="2.2"'),
    corazon: ic('<path d="M12 20s-7.5-4.6-7.5-10.2A4.3 4.3 0 0 1 12 7.4a4.3 4.3 0 0 1 7.5 2.4C19.5 15.4 12 20 12 20z"/>'),
    carrito: ic('<path d="M2.5 3.5h2.6l2.3 11.2h11l2.1-8H6.2"/><circle cx="9" cy="19" r="1.5"/><circle cx="17" cy="19" r="1.5"/>'),
    flecha: ic('<path d="M9 6l6 6-6 6"/>', 'stroke-width="2.2"'),
    atras: ic('<path d="M15 6l-6 6 6 6"/>', 'stroke-width="2.2"'),
    x: ic('<path d="M6 6l12 12M18 6L6 18"/>', 'stroke-width="2"'),
    mas: ic('<path d="M12 5v14M5 12h14"/>', 'stroke-width="2.4"'),
    menos: ic('<path d="M5 12h14"/>', 'stroke-width="2.4"'),
    tacho: ic('<path d="M4.5 7h15M10 7V4.5h4V7M6.5 7l1 13h9l1-13M10 11v5.5M14 11v5.5"/>'),
    lista: ic('<rect x="4.5" y="3.5" width="15" height="17" rx="2"/><path d="M8 8.5h8M8 12h8M8 15.5h5"/>'),
    usuario: ic('<circle cx="12" cy="8.5" r="4"/><path d="M4 20.5c1.2-4 4.3-6 8-6s6.8 2 8 6"/>'),
    check: ic('<rect x="3.5" y="3.5" width="17" height="17" rx="3"/><path d="M8 12.5l3 3 5.5-6.5"/>'),
    charla: ic('<path d="M4 5h11v8H9l-4 3v-3H4z"/><path d="M15 9h5v8h-1v3l-4-3h-4v-2"/>'),
    casa: ic('<path d="M4 11l8-7 8 7v9h-5.5v-6h-5v6H4z"/>'),
    grilla: ic('<rect x="4" y="4" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="4" width="6.5" height="6.5" rx="1"/><rect x="4" y="13.5" width="6.5" height="6.5" rx="1"/><rect x="13.5" y="13.5" width="6.5" height="6.5" rx="1"/>'),
    mail: ic('<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3.5 6l8.5 7 8.5-7"/>'),
    reloj: ic('<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>'),
    ig: ic('<rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".8" fill="currentColor"/>'),
    fb: ic('<path d="M14 8h2.5V4.5H14A3.5 3.5 0 0 0 10.5 8v2.5H8V14h2.5v6.5H14V14h2.5l.5-3.5h-3V8.5c0-.3.2-.5.5-.5z"/>'),
  };
  const pintarIconos = (raiz = document) => raiz.querySelectorAll('i[data-i]:empty').forEach(el => { el.innerHTML = ICONOS[el.dataset.i] || ''; });

  /* ---------- Utilidades ---------- */
  const $ = (s) => document.querySelector(s);
  const $$ = (s) => [...document.querySelectorAll(s)];
  const pesos = (n) => '$' + Math.round(n).toLocaleString('es-AR');
  const esc = (t) => String(t).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const sinTildes = (t) => t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
  const leer = (k, def) => { try { return JSON.parse(localStorage.getItem(k)) ?? def; } catch { return def; } };
  const guardar = (k, v) => { try { localStorage.setItem(k, JSON.stringify(v)); } catch {} };
  const porId = Object.fromEntries(PRODUCTOS.map(p => [p.id, p]));
  const imagen = (p) => p.foto ? `<img src="${esc(p.foto)}" alt="${esc(p.nombre)}" loading="lazy">` : (DIBUJOS[p.dibujo] || '');
  const linkWA = (texto) => `https://wa.me/${CONFIG.whatsapp}${texto ? '?text=' + encodeURIComponent(texto) : ''}`;

  let toastT;
  const toast = (msg) => { const t = $('#toast'); t.textContent = msg; t.classList.add('ver'); clearTimeout(toastT); toastT = setTimeout(() => t.classList.remove('ver'), 2200); };

  /* ---------- Estado ---------- */
  let carrito = leer('bbm-carrito', []).filter(l => porId[l.id]); // [{id, op, cant}]
  let favs = new Set(leer('bbm-favs', []));
  const vista = { modo: 'top', cat: null, q: '' };

  /* ---------- Datos fijos de contacto ---------- */
  $$('.js-wa').forEach(a => { a.href = linkWA('¡Hola BBM Store! Tengo una consulta.'); });
  $('#telTxt').textContent = CONFIG.telefonoVisible;
  $('#mailTxt').textContent = CONFIG.email; $('#mailTxt').href = 'mailto:' + CONFIG.email;
  $('#horarioTxt').textContent = CONFIG.horario;
  $('#lnkIg').href = CONFIG.instagram; $('#lnkFb').href = CONFIG.facebook;
  $('#anio').textContent = new Date().getFullYear();
  $('#selPago').innerHTML = CONFIG.mediosDePago.map(m => `<option>${esc(m)}</option>`).join('');

  /* ---------- Categorías y banner ---------- */
  $('#cats').innerHTML = CATEGORIAS.map(c => `
    <a href="#catalogo" class="cat" data-cat="${c.id}">
      <div class="cat__img">${DIBUJOS[c.dibujo] || ''}</div>
      <h3>${esc(c.nombre)}</h3><p>${esc(c.bajada)}</p><span class="btn">Ver más</span>
    </a>`).join('');
  $('#bannerArte').innerHTML = DIBUJOS.sillon;

  const chips = [{ k: 'top', t: 'Más vendidos' }, { k: 'todo', t: 'Todo' }, ...CATEGORIAS.map(c => ({ k: 'cat:' + c.id, t: c.nombre })), { k: 'ofertas', t: 'Ofertas' }, { k: 'novedades', t: 'Novedades' }, { k: 'favoritos', t: '♥ Favoritos' }];
  $('#chips').innerHTML = chips.map(c => `<button class="chip" data-chip="${c.k}">${c.t}</button>`).join('');

  /* ---------- Catálogo ---------- */
  function filtrar() {
    let lista = PRODUCTOS;
    if (vista.q) {
      const q = sinTildes(vista.q);
      const catNom = Object.fromEntries(CATEGORIAS.map(c => [c.id, c.nombre]));
      return lista.filter(p => sinTildes(`${p.nombre} ${p.detalle} ${catNom[p.cat]}`).includes(q));
    }
    switch (vista.modo) {
      case 'top': return lista.filter(p => p.top);
      case 'cat': return lista.filter(p => p.cat === vista.cat);
      case 'ofertas': return lista.filter(p => p.antes);
      case 'novedades': return lista.filter(p => p.nuevo);
      case 'favoritos': return lista.filter(p => favs.has(p.id));
      default: return lista;
    }
  }

  function titulo() {
    if (vista.q) return `Resultados para “${vista.q}”`;
    return { top: 'Los más vendidos', todo: 'Todos los productos', ofertas: 'Ofertas imperdibles', novedades: 'Novedades', favoritos: 'Mis favoritos', cat: CATEGORIAS.find(c => c.id === vista.cat)?.nombre }[vista.modo];
  }

  function tarjeta(p) {
    const off = p.antes ? Math.round((1 - p.precio / p.antes) * 100) : 0;
    return `
    <article class="prod" data-id="${p.id}">
      <div class="prod__img">${imagen(p)}
        ${off ? `<span class="desc">-${off}%</span>` : p.nuevo ? '<span class="nuevo">Nuevo</span>' : ''}
        <button class="fav ${favs.has(p.id) ? 'on' : ''}" data-fav="${p.id}" aria-label="Guardar en favoritos" aria-pressed="${favs.has(p.id)}"><i data-i="corazon"></i></button>
      </div>
      <div class="prod__info">
        <h3>${esc(p.nombre)}</h3><span class="prod__det">${esc(p.detalle || '')}</span>
        <div class="prod__precio"><strong>${pesos(p.precio)}</strong>${p.antes ? `<s>${pesos(p.antes)}</s>` : ''}</div>
        ${p.cuotas ? `<span class="cuotas">${p.cuotas} cuotas sin interés de ${pesos(p.precio / p.cuotas)}</span>` : ''}
        <div class="prod__acc">
          ${p.opciones ? `<select aria-label="Opción" data-op>${p.opciones.map(o => `<option>${esc(o)}</option>`).join('')}</select>` : ''}
          <button class="btn btn--azul btn--chico" data-agregar="${p.id}">Agregar</button>
        </div>
      </div>
    </article>`;
  }

  function pintarCatalogo() {
    const lista = filtrar();
    $('#grilla').innerHTML = lista.map(tarjeta).join('');
    $('#vacio').hidden = lista.length > 0;
    if (vista.modo === 'favoritos' && !lista.length && !vista.q) $('#vacio').innerHTML = 'Todavía no guardaste favoritos. Tocá el ♥ de un producto para guardarlo. <a href="#catalogo" data-ver="todo">Ver productos</a>.';
    else $('#vacio').innerHTML = 'No encontramos productos. Probá con otra búsqueda o <a href="#catalogo" data-ver="todo">mirá todo el catálogo</a>.';
    $('#catTitulo').textContent = titulo();
    $('#verTodos').hidden = vista.modo === 'todo' && !vista.q;
    const clave = vista.q ? '' : vista.modo === 'cat' ? 'cat:' + vista.cat : vista.modo;
    $$('.chip').forEach(c => c.classList.toggle('activo', c.dataset.chip === clave));
    $$('.nav__in a').forEach(a => a.classList.toggle('activo', !!vista.q === false && !! ((a.dataset.cat && vista.modo === 'cat' && a.dataset.cat === vista.cat) || (a.dataset.ver && a.dataset.ver === vista.modo))));
    pintarIconos($('#grilla'));
  }

  function irA(modo, cat = null) {
    vista.modo = modo; vista.cat = cat; vista.q = ''; $('#q').value = '';
    pintarCatalogo();
  }

  /* ---------- Favoritos ---------- */
  function alternarFav(id) {
    favs.has(id) ? favs.delete(id) : favs.add(id);
    guardar('bbm-favs', [...favs]);
    $('#favTxt').textContent = favs.size ? `${favs.size} guardado${favs.size > 1 ? 's' : ''}` : 'Guardados';
    if (vista.modo === 'favoritos') pintarCatalogo();
    else $$(`[data-fav="${id}"]`).forEach(b => { b.classList.toggle('on', favs.has(id)); b.setAttribute('aria-pressed', favs.has(id)); });
    toast(favs.has(id) ? 'Guardado en favoritos' : 'Quitado de favoritos');
  }

  /* ---------- Carrito ---------- */
  const totales = () => {
    const sub = carrito.reduce((s, l) => s + porId[l.id].precio * l.cant, 0);
    const gratis = CONFIG.envioGratisDesde > 0 && sub >= CONFIG.envioGratisDesde;
    const envio = sub === 0 || gratis ? 0 : CONFIG.costoEnvio;
    return { sub, envio, total: sub + envio, gratis };
  };
  const unidades = () => carrito.reduce((s, l) => s + l.cant, 0);
  const retiro = () => $('#paso2').entrega.value === 'retiro';

  function agregar(id, op) {
    const l = carrito.find(x => x.id === id && x.op === op);
    l ? l.cant++ : carrito.push({ id, op, cant: 1 });
    actualizarCarrito();
    $$('.burbuja').forEach(b => { b.classList.add('salta'); setTimeout(() => b.classList.remove('salta'), 250); });
    toast(`Agregaste ${porId[id].nombre}${op ? ' (' + op + ')' : ''}`);
  }

  function actualizarCarrito() {
    guardar('bbm-carrito', carrito);
    const t = totales();
    const n = unidades();
    $('#cantCarrito').textContent = n; $('#cantCarritoMovil').textContent = n;
    $('#totalCarrito').textContent = pesos(t.total);
    $('#items').innerHTML = carrito.map((l, i) => {
      const p = porId[l.id];
      return `<li class="item">
        <div class="item__img">${imagen(p)}</div>
        <div><h4>${esc(p.nombre)}</h4><small>${esc(p.detalle || '')}</small>${l.op ? `<small>Opción: ${esc(l.op)}</small>` : ''}<strong>${pesos(p.precio * l.cant)}</strong></div>
        <div class="item__der">
          <button class="icono-btn" data-quitar="${i}" aria-label="Quitar"><i data-i="tacho"></i></button>
          <div class="cant"><button data-menos="${i}" aria-label="Restar uno"><i data-i="menos"></i></button><span>${l.cant}</span><button data-mas="${i}" aria-label="Sumar uno"><i data-i="mas"></i></button></div>
        </div></li>`;
    }).join('');
    pintarIconos($('#items'));
    $('#carritoVacio').hidden = carrito.length > 0;
    const envio = paso > 1 && retiro() ? 0 : t.envio;
    $('#subtotal').textContent = pesos(t.sub);
    $('#envio').textContent = envio ? pesos(envio) : (t.sub ? 'Gratis' : '$0');
    $('#total').textContent = pesos(t.sub + envio);
    const falta = CONFIG.envioGratisDesde - t.sub;
    $('#envioGratis').textContent = !t.sub || !CONFIG.envioGratisDesde || (paso > 1 && retiro()) ? '' : t.gratis ? '¡Tenés envío gratis!' : `Te faltan ${pesos(falta)} para el envío gratis`;
    $('#carritoPie').hidden = carrito.length === 0;
    if (!carrito.length && paso > 1) mostrarPaso(1);
  }

  /* ---------- Pasos del checkout ---------- */
  let paso = 1;
  function mostrarPaso(n) {
    paso = n;
    [1, 2, 3].forEach(k => { $('#paso' + k).hidden = k !== n; });
    $('#carritoTitulo').textContent = ['Mi carrito', 'Tus datos', 'Confirmá tu pedido'][n - 1];
    $('#carritoAtras').hidden = n === 1;
    const b = $('#btnAvanzar');
    b.innerHTML = n === 1 ? 'Finalizar compra' : n === 2 ? 'Revisar pedido' : 'Enviar pedido por WhatsApp <i data-i="wa"></i>';
    b.style.background = n === 3 ? 'var(--verde-wa)' : '';
    pintarIconos(b);
    if (n === 3) $('#resumen').innerHTML = resumenHTML();
    actualizarCarrito();
    $('#carrito').querySelector('.carrito__paso:not([hidden])').scrollTop = 0;
  }

  function datos() { return Object.fromEntries(new FormData($('#paso2')).entries()); }

  function validar() {
    const f = $('#paso2'); const d = datos();
    const req = ['nombre', 'telefono', ...(d.entrega === 'envio' ? ['direccion', 'localidad', 'provincia'] : [])];
    let ok = true;
    $$('#paso2 input').forEach(i => i.classList.remove('mal'));
    req.forEach(k => { if (!String(d[k] || '').trim()) { f[k].classList.add('mal'); ok = false; } });
    if (ok && String(d.telefono).replace(/\D/g, '').length < 8) { f.telefono.classList.add('mal'); ok = false; }
    $('#errorDatos').hidden = ok;
    $('#errorDatos').textContent = 'Completá los campos marcados para poder seguir.';
    if (ok) guardar('bbm-datos', d);
    else f.querySelector('.mal')?.focus();
    return ok;
  }

  function lineasPedido() {
    return carrito.map(l => { const p = porId[l.id]; return { txt: `${l.cant} × ${p.nombre}${p.detalle ? ' · ' + p.detalle : ''}${l.op ? ' · ' + l.op : ''}`, monto: p.precio * l.cant }; });
  }

  function resumenHTML() {
    const d = datos();
    const entrega = d.entrega === 'retiro' ? 'Retiro / coordinar entrega' : `Envío a ${esc(d.direccion)}, ${esc(d.localidad)}, ${esc(d.provincia)}${d.cp ? ' (CP ' + esc(d.cp) + ')' : ''}`;
    return `<h5>Productos</h5><ul>${lineasPedido().map(l => `<li><span>${esc(l.txt)}</span><b>${pesos(l.monto)}</b></li>`).join('')}</ul>
      <h5>Tus datos</h5><p>${esc(d.nombre)} · ${esc(d.telefono)}</p>
      <h5>Entrega</h5><p>${entrega}</p>
      <h5>Forma de pago</h5><p>${esc(d.pago)}</p>${d.notas ? `<h5>Notas</h5><p>${esc(d.notas)}</p>` : ''}`;
  }

  function mensajeWA() {
    const d = datos(); const t = totales(); const envio = d.entrega === 'retiro' ? 0 : t.envio;
    const r = [];
    r.push('¡Hola BBM Store! 👋 Quiero hacer este pedido:', '');
    lineasPedido().forEach(l => r.push(`• ${l.txt} — ${pesos(l.monto)}`));
    r.push('', `Subtotal: ${pesos(t.sub)}`);
    r.push(`Envío: ${d.entrega === 'retiro' ? 'a coordinar' : envio ? pesos(envio) : 'gratis'}`);
    r.push(`*Total: ${pesos(t.sub + envio)}*`, '');
    r.push(`Nombre: ${d.nombre}`, `Teléfono: ${d.telefono}`);
    r.push(d.entrega === 'retiro' ? 'Entrega: retiro / coordinar' : `Entrega: ${d.direccion}, ${d.localidad}, ${d.provincia}${d.cp ? ' (CP ' + d.cp + ')' : ''}`);
    r.push(`Pago: ${d.pago}`);
    if (d.notas) r.push(`Notas: ${d.notas}`);
    return r.join('\n');
  }

  function avanzar() {
    if (paso === 1) return mostrarPaso(2);
    if (paso === 2) { if (validar()) mostrarPaso(3); return; }
    window.open(linkWA(mensajeWA()), '_blank', 'noopener');
    carrito = []; mostrarPaso(1); cerrarCarrito();
    toast('¡Listo! Enviá el mensaje en WhatsApp para confirmar tu pedido.');
  }

  /* Datos guardados de una compra anterior */
  const previos = leer('bbm-datos', null);
  if (previos) Object.entries(previos).forEach(([k, v]) => { const el = $('#paso2').elements[k]; if (el && !(el instanceof RadioNodeList)) el.value = v; else if (el) el.value = v; });
  const sincronizarEntrega = () => { $('#camposEnvio').hidden = retiro(); actualizarCarrito(); };
  $('#paso2').addEventListener('change', (e) => { if (e.target.name === 'entrega') sincronizarEntrega(); });
  $('#paso2').addEventListener('input', (e) => e.target.classList.remove('mal'));
  $('#paso2').addEventListener('submit', (e) => { e.preventDefault(); avanzar(); });
  $('#camposEnvio').hidden = retiro();

  /* ---------- Paneles ---------- */
  const abrir = (panel, capa) => { $(panel).hidden = false; $(capa).hidden = false; document.body.style.overflow = 'hidden'; };
  const cerrar = (panel, capa) => { $(panel).hidden = true; $(capa).hidden = true; document.body.style.overflow = ''; };
  const abrirCarrito = () => { mostrarPaso(1); abrir('#carrito', '#capaCarrito'); };
  const cerrarCarrito = () => cerrar('#carrito', '#capaCarrito');
  const cerrarMenu = () => cerrar('#menuMovil', '#capaMenu');

  $('#btnCarrito').onclick = abrirCarrito;
  $('#btnCarritoMovil').onclick = abrirCarrito;
  $('#btnMenu').onclick = () => abrir('#menuMovil', '#capaMenu');
  $('#capaCarrito').onclick = cerrarCarrito;
  $('#capaMenu').onclick = cerrarMenu;
  $('#carritoAtras').onclick = () => mostrarPaso(paso - 1);
  $('#btnAvanzar').onclick = avanzar;
  document.addEventListener('keydown', (e) => { if (e.key === 'Escape') { cerrarCarrito(); cerrarMenu(); } });

  /* Textos de información */
  const INFO = {
    envios: `<h3>Envíos</h3><p>Hacemos envíos a todo el país. El costo es de ${pesos(CONFIG.costoEnvio)}${CONFIG.envioGratisDesde ? ` y es gratis en compras desde ${pesos(CONFIG.envioGratisDesde)}` : ''}.</p><p>Los muebles grandes se coordinan aparte según la zona. Cuando recibimos tu pedido te escribimos por WhatsApp para confirmar el día de entrega.</p>`,
    pagos: `<h3>Formas de pago</h3><p>${CONFIG.mediosDePago.join(' · ')}.</p><p>Pagando con tarjeta de crédito tenés 3 y 6 cuotas sin interés en los productos indicados. Coordinamos el pago por WhatsApp después de recibir tu pedido.</p>`,
    cambios: `<h3>Cambios y devoluciones</h3><p>Tenés 30 días desde que recibís tu compra para hacer cambios, con el producto sin uso y en su empaque original.</p><p>Si te arrepentís de la compra, podés devolverla dentro de los 10 días. Escribinos por WhatsApp y te ayudamos.</p>`,
  };

  /* ---------- Delegación de clics ---------- */
  document.addEventListener('click', (e) => {
    const t = e.target.closest('[data-agregar],[data-fav],[data-mas],[data-menos],[data-quitar],[data-cat],[data-ver],[data-chip],[data-cerrar],[data-cerrar-info],.js-info');
    if (!t) return;
    const ds = t.dataset;
    if (ds.agregar) { const sel = t.closest('.prod').querySelector('[data-op]'); agregar(ds.agregar, sel ? sel.value : null); return; }
    if (ds.fav) { alternarFav(ds.fav); return; }
    if (ds.mas) { carrito[+ds.mas].cant++; actualizarCarrito(); return; }
    if (ds.menos) { const l = carrito[+ds.menos]; if (--l.cant < 1) carrito.splice(+ds.menos, 1); actualizarCarrito(); return; }
    if (ds.quitar) { carrito.splice(+ds.quitar, 1); actualizarCarrito(); return; }
    if ('cerrar' in ds) { cerrarCarrito(); cerrarMenu(); if (t.closest('.carrito__vacio')) location.hash = 'catalogo'; return; }
    if ('cerrarInfo' in ds) { $('#info').close(); return; }
    if (t.classList.contains('js-info')) { e.preventDefault(); $('#infoTxt').innerHTML = INFO[t.dataset.tema]; $('#info').showModal(); return; }
    if (ds.chip) { const [m, c] = ds.chip.split(':'); irA(m, c || null); return; }
    if (ds.cat) irA('cat', ds.cat);
    else if (ds.ver) irA(ds.ver);
    cerrarMenu();
  });

  /* ---------- Buscador ---------- */
  let buscaT;
  const buscar = (saltar) => {
    vista.q = $('#q').value.trim();
    if (!vista.q && vista.modo === 'top') vista.modo = 'todo';
    pintarCatalogo();
    if (saltar) $('#catalogo').scrollIntoView({ behavior: 'smooth' });
  };
  $('#q').addEventListener('input', () => { clearTimeout(buscaT); buscaT = setTimeout(() => buscar(false), 200); });
  $('#buscador').addEventListener('submit', (e) => { e.preventDefault(); buscar(true); $('#q').blur(); });

  /* ---------- Novedades por WhatsApp ---------- */
  $('#news').addEventListener('submit', (e) => {
    e.preventDefault();
    const n = $('#newsNombre').value.trim();
    window.open(linkWA(`¡Hola BBM Store! ${n ? 'Soy ' + n + '. ' : ''}Quiero recibir las ofertas y novedades por WhatsApp.`), '_blank', 'noopener');
  });

  /* ---------- Inicio ---------- */
  pintarIconos();
  $('#favTxt').textContent = favs.size ? `${favs.size} guardado${favs.size > 1 ? 's' : ''}` : 'Guardados';
  pintarCatalogo();
  actualizarCarrito();
})();
