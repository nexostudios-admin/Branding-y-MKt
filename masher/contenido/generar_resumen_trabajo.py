"""Resumen del trabajo realizado para Masherr (web + redes + material comercial).
Uso: python3 generar_resumen_trabajo.py && node exportar_pdf.js resumen_trabajo.html Masherr_Resumen_Trabajo_Realizado.pdf
"""
import json
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).parent
WEB = AQUI.parent / 'web'
IMG = 'img/resumen/'

prods = json.loads((WEB / 'sitio/data/productos.json').read_text())
prods = prods['productos'] if isinstance(prods, dict) else prods
TOTAL = len(prods)
CATS = Counter(p['catNombre'] for p in prods).most_common()
PLACA = sum(1 for p in prods if any('/placa-' in i for i in p['imgs']))
MARCAS = len({p['marca'] for p in prods if p.get('marca')})
CONSU = sum(1 for p in prods if any('/consumible-' in i for i in p['imgs']))

CSS = (AQUI / 'estilo.css').read_text() + '''
.num4 { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 6px 0 18px; }
.num4 div { background: var(--gris); border-top: 5px solid var(--azul); padding: 14px 16px; }
.num4 b { display: block; font-family: "Cond"; font-size: 54px; line-height: 1; color: var(--azul); }
.num4 span { font-size: 15.5px; color: var(--texto2); line-height: 1.35; display: block; margin-top: 6px; }
.num4 .osc { background: var(--negro); border-top-color: var(--celeste); } .num4 .osc b { color: #fff; } .num4 .osc span { color: #B9BDC8; }
.lista { list-style: none; margin: 4px 0 12px; }
.lista li { position: relative; padding: 0 0 9px 26px; font-size: 16.5px; line-height: 1.42; }
.lista li::before { content: ""; position: absolute; left: 0; top: 8px; width: 12px; height: 12px; background: var(--azul); }
.lista li b { font-family: "Cond"; color: var(--negro); }
.fotos { display: flex; gap: 12px; align-items: flex-start; margin: 6px 0 14px; }
.fotos img { border: 1px solid var(--linea); box-shadow: 0 6px 18px rgba(0,0,0,.12); display: block; }
.fotos figure { flex: none; } .fotos figcaption { font-family: "Cond"; font-size: 12px; letter-spacing: .06em; color: var(--texto2); margin-top: 5px; text-transform: uppercase; }
.barras-cat { margin: 4px 0 12px; }
.barras-cat div { display: grid; grid-template-columns: 230px 1fr 46px; align-items: center; gap: 10px; font-size: 15px; padding: 4px 0; }
.barras-cat i { display: block; height: 14px; background: var(--azul); }
.barras-cat b { font-family: "Cond"; color: var(--azul); font-size: 17px; text-align: right; }
.pdfs { display: grid; grid-template-columns: 1fr 1fr; gap: 8px; margin: 6px 0 12px; }
.pdfs div { border: 1px solid var(--linea); border-left: 5px solid var(--azul); padding: 9px 12px; font-size: 14px; line-height: 1.35; color: var(--texto2); }
.pdfs b { display: block; font-family: "Cond"; color: var(--negro); font-size: 16px; }
.sheet { width: 100%; display: block; border: 1px solid var(--linea); margin: 6px 0 12px; }
'''

e = lambda s: s
def hoja(n, total, cab, cuerpo):
    return f'''<section class="hoja"><div class="cab"><img src="../catalogo/img/masher-logo-azul.png" alt="Masherr"><span>{cab}</span></div>
<div class="cuerpo">{cuerpo}</div><div class="pie"><span>Masherr · Resumen del trabajo realizado</span><b>{n:02d} / {total:02d}</b></div></section>'''

tapa = f'''<section class="hoja oscura"><div class="barra"></div><div class="sup">MASHERR / RESUMEN · DICIEMBRE 2026</div>
<img class="logo" src="../catalogo/img/masher-logo-blanco.png" alt="Masherr máquinas - herramientas"><div class="rayas"></div>
<div class="eyebrow rotulo">Web, redes sociales y material comercial</div>
<h1>TRABAJO<br>REALIZADO<br>PARA MASHERR.</h1>
<p class="bajada">Página web con catálogo de {TOTAL} productos, cuentas de clientes y panel de ventas; contenido para Instagram y TikTok; SEO local y material para ventas corporativas.</p>
<div class="pie-t"><span>masherrferreteria.com.ar</span><b>@masherrferreteria</b></div></section>'''

maxc = CATS[0][1]
P = [
 ('En números', f'''<div class="rotulo">Resumen general</div><h2>Lo que hicimos,<br>en números.</h2>
<div class="num4">
<div><b>{TOTAL}</b><span>productos publicados en la web, en {len(CATS)} categorías y {MARCAS} marcas.</span></div>
<div><b>149</b><span>consumibles e insumos con página propia, sumando la lista de Alberto.</span></div>
<div class="osc"><b>29</b><span>carruseles para Instagram (15 de noviembre y 14 de diciembre), con 156 placas.</span></div>
<div class="osc"><b>118</b><span>historias diseñadas (diarias y fijas) y 15 posteos, todo con el branding de Masherr.</span></div>
<div><b>12</b><span>imágenes nuevas para la ficha de Google, con textos de SEO local.</span></div>
<div><b>14</b><span>documentos PDF: propuestas de video, guiones, tutoriales y presentaciones corporativas.</span></div>
</div>
<div class="nota"><b>Sin precios en ningún lado.</b> La web y las redes llevan al cliente a pedir por WhatsApp o a solicitar presupuesto: ustedes confirman precio, stock y entrega.</div>'''),

 ('1 · Página web', f'''<div class="rotulo">1 · Página web · formato y estilo</div><h2>masherrferreteria.com.ar</h2>
<p class="lead">Web propia, rápida y pensada primero para el celular, con la identidad de Masherr: azul, negro, blanco y gris, tipografía condensada y fotos con el marco de la marca.</p>
<div class="fotos"><figure><img src="{IMG}home-pc.jpg" style="width:400px"><figcaption>Inicio · computadora</figcaption></figure>
<figure><img src="{IMG}home-cel.jpg" style="width:200px"><figcaption>Inicio · celular</figcaption></figure></div>
<ul class="lista">
<li><b>Catálogo conectado a una planilla de Google:</b> se agrega o edita un producto en la planilla y la web se actualiza sola.</li>
<li><b>Buscador</b> por producto, marca o categoría, filtros y productos destacados en el inicio.</li>
<li><b>Botón de WhatsApp</b> siempre visible y barra superior con el teléfono de pedidos.</li>
<li><b>Fotos con marco Masherr</b> en todos los productos; los que no tienen foto real llevan una placa de marca que dice qué es.</li>
</ul>'''),

 ('1 · Página web', f'''<div class="rotulo">1 · Página web · catálogo</div><h2>{TOTAL} productos<br>publicados.</h2>
<p class="lead">{TOTAL - PLACA} con foto real (oficial de cada marca o propia) y {PLACA} con placa Masherr, hasta tener su foto.</p>
<div class="barras-cat">{''.join(f'<div><span>{c}</span><i style="width:{n / maxc * 100:.0f}%"></i><b>{n}</b></div>' for c, n in CATS)}</div>
<div class="fotos"><figure><img src="{IMG}tienda-pc.jpg" style="width:400px"><figcaption>Tienda con filtros</figcaption></figure>
<figure><img src="{IMG}consumibles-cel.jpg" style="width:200px"><figcaption>Consumibles e insumos</figcaption></figure></div>'''),

 ('1 · Página web', f'''<div class="rotulo">1 · Página web · empresas y clientes</div><h2>Ventas a empresas,<br>industria y Estado.</h2>
<div class="fotos"><figure><img src="{IMG}empresas-cel.jpg" style="width:200px"><figcaption>Presupuestos</figcaption></figure>
<div><ul class="lista">
<li><b>Página Empresas:</b> pedido de presupuesto con formulario (lista, planilla o pliego) y lugar de entrega.</li>
<li><b>"Llegamos a toda la Argentina":</b> retiro en Villa Lynch o envío por transporte.</li>
<li><b>Proveedores del Estado</b> nacional y de la Provincia: compras directas y licitaciones.</li>
<li><b>Cuentas para empresas</b> con aprobación desde el panel.</li>
</ul></div></div>
<figure class="fotos" style="display:block"><img src="{IMG}clientes-pc.jpg" style="width:100%"><figcaption>Franja de clientes animada · +68 empresas e instituciones</figcaption></figure>'''),

 ('1 · Página web', f'''<div class="rotulo">1 · Página web · usuarios y ventas</div><h2>Cuentas de clientes<br>y panel de ventas.</h2>
<div class="fotos"><figure><img src="img/admin/resumen.jpg" style="width:196px"><figcaption>Panel · resumen</figcaption></figure>
<figure><img src="img/admin/pedidos.jpg" style="width:196px"><figcaption>Panel · pedidos</figcaption></figure>
<figure><img src="img/admin/graficos.jpg" style="width:196px"><figcaption>Panel · estadísticas</figcaption></figure></div>
<ul class="lista">
<li><b>Carrito de compra:</b> el cliente arma el pedido y lo envía por WhatsApp, ya armado.</li>
<li><b>Cuentas de clientes:</b> registro e ingreso a su cuenta y lista de favoritos.</li>
<li><b>Mails de la marca:</b> confirmación de cuenta, recuperación de clave y avisos enviados desde cuentas@masherrferreteria.com.ar, con diseño Masherr.</li>
<li><b>Panel de administrador</b> (también desde el celular): pedidos, carga de ventas, clientes, aprobación de empresas y estadísticas.</li>
<li><b>Tutorial en PDF</b> del panel, paso a paso.</li>
</ul>'''),

 ('1 · Página web', f'''<div class="rotulo">1 · Página web · Google y SEO local</div><h2>Para que nos<br>encuentren en Google.</h2>
<ul class="lista">
<li><b>Datos estructurados del negocio:</b> ferretería industrial, dirección, contacto, catálogo, servicios, envíos a todo el país y sector público.</li>
<li><b>Página "Ferretería en San Martín"</b> y preguntas frecuentes, pensadas para búsquedas locales.</li>
<li><b>Mapa del sitio</b> con las {TOTAL} fichas de producto y las 13 categorías, listo para Google.</li>
<li><b>Ficha de Google (Perfil de Empresa):</b> 12 imágenes nuevas y texto actualizado con todo lo nuevo.</li>
<li><b>Guía de SEO local</b> y <b>estrategia SEO / Google Ads</b> en PDF.</li>
</ul>
<img class="sheet" src="{IMG}ficha-google.jpg" alt="">
<p class="ayuda">Set de imágenes para la ficha de Google.</p>'''),

 ('2 · Redes sociales', f'''<div class="rotulo">2 · Contenido para redes · noviembre</div><h2>15 carruseles +<br>15 posteos + historias.</h2>
<p class="lead">Del 16 al 30 de noviembre: un carrusel y un posteo por día, historias diarias con animación (video MP4) y 9 historias fijas que se reutilizan.</p>
<img class="sheet" src="{IMG}carruseles-nov.jpg" alt="">
<p class="ayuda">Portadas de los carruseles de noviembre: guías de discos, taladros, brocas, amoladoras, soldadoras, medición, orden, marcas, limpieza, inalámbricas, reseñas, compra online y Comunidad Masherr.</p>'''),

 ('2 · Redes sociales', f'''<div class="rotulo">2 · Contenido para redes · diciembre</div><h2>14 carruseles nuevos,<br>portadas en 4 colores.</h2>
<p class="lead">Del 9 al 22 de diciembre. Las portadas rotan blanco, gris, azul y negro para que el feed no se vea igual. Cada día tiene su historia para compartir el carrusel.</p>
<img class="sheet" src="{IMG}carruseles-dic.jpg" alt="">
<p class="ayuda">Consumibles, fijaciones, empresas, Milwaukee M18, Packout, sensitiva o amoladora, proveedores del Estado, seguridad, pinzas, clientes, medición láser, mantenimiento, regalos de Navidad y pedidos por WhatsApp. Todo en el Drive con copys y horarios.</p>'''),

 ('Videos y material comercial', '''<div class="rotulo">Videos y ventas corporativas</div><h2>Documentos<br>entregados.</h2>
<div class="pdfs">
<div><b>Propuesta de videos</b>TikTok e Instagram: ideas, guiones y calendario.</div>
<div><b>Videos para empresas</b>20 videos para industria (10 para grabar hoy y 10 para la semana siguiente).</div>
<div><b>Plan de 15 reels</b>Ideas y estructura de cada video.</div>
<div><b>Guiones de rodaje</b>Dos guiones con tomas, textos y productos.</div>
<div><b>Resúmenes de videos</b>Versión corta de diciembre y de empresas.</div>
<div><b>Tutorial de la web</b>Explicado por Guido: cómo comprar online.</div>
<div><b>Tutorial del panel</b>Cómo atender pedidos y usar el administrador.</div>
<div><b>Presentación corporativa</b>Quiénes somos, servicios y clientes.</div>
<div><b>Catálogo institucional</b>Productos por sectores e industrias, sin precios.</div>
<div><b>Estrategia SEO / SEM</b>Y guía de SEO local.</div>
</div>
<div class="nota"><b>Comunidad Masherr:</b> página en la web y piezas para sumar clientes al grupo de WhatsApp (descuentos, promos y rifas).</div>'''),

 ('Próximos pasos', '''<div class="rotulo">Pendientes</div><h2>Lo que falta<br>para completar.</h2>
<ol class="pasos">
<li><b>Logos de clientes:</b> hoy hay 10 de 68. Con el resto la franja de clientes queda completa.</li>
<li><b>Fotos reales</b> para los productos que hoy tienen placa (Buljac y otros proveedores): se reemplazan solas al cargarlas.</li>
<li><b>Medidas de bulonería</b> (Guido) para detallar esos productos.</li>
<li><b>Datos para los PDFs corporativos:</b> CUIT, condición de IVA, números de registro de proveedor y mail de ventas.</li>
<li><b>Ficha de Google:</b> terminar de cargar imágenes y textos, y pedir reseñas a clientes con el QR.</li>
</ol>
<div class="nota"><b>Para publicar cambios en la web:</b> cada actualización usa unos 3 minutos de construcción del plan de Netlify. Conviene juntar cambios y publicarlos juntos.</div>'''),
]

total = len(P) + 1
pags = [tapa] + [hoja(i, total, cab, c) for i, (cab, c) in enumerate(P, 2)]
(AQUI / 'resumen_trabajo.html').write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Masherr · Resumen del trabajo</title><style>{CSS}</style></head><body>{"".join(pags)}</body></html>')
print('páginas', total, '· productos', TOTAL, '· placas', PLACA, '· consumibles', CONSU)
