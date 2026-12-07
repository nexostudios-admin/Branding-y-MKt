"""Presentación corporativa de Masherr para empresas, industria y sector público (PDF vertical).
Uso: python3 generar_corporativa.py && node exportar_pdf.js corporativa.html Masherr_Presentacion_Corporativa.pdf
Sin precios. Lo marcado con [[...]] son datos a completar o confirmar antes de enviarla (se resalta en amarillo).
Fotos: productos publicados en masherrferreteria.com.ar, con el marco Masherr (img/corporativa/).
"""
import html, json, re, io, base64
from pathlib import Path
import qrcode

AQUI = Path(__file__).parent
e = lambda s: html.escape(s, quote=True)
mark = lambda t: re.sub(r'\[\[(.+?)\]\]', r'<mark>\1</mark>', e(t))
PROD = json.loads((AQUI / 'corporativa_productos.json').read_text())

def qr(url):
    img = qrcode.make(url, border=1, box_size=8)
    b = io.BytesIO(); img.save(b, format='PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()

WEB, WEB_EMP, WA = 'https://masherrferreteria.com.ar', 'https://masherrferreteria.com.ar/empresas/', 'https://wa.me/5491131826166'

CATALOGO = [
 ('electricas', 'Herramientas eléctricas', 'Amoladoras de 115 a 230 mm, rotomartillos SDS Plus y SDS Max, taladros percutores, sierras circulares, caladoras y sensitivas, amoladoras de banco y rectas.'),
 ('inalambricas', 'Inalámbricas a batería', 'Líneas completas Milwaukee M12 y M18 FUEL: taladros, llaves de impacto, amoladoras, remachadoras, iluminación de obra y baterías compatibles entre sí.'),
 ('soldadura', 'Soldadura, compresores y máquinas', 'Soldadoras inverter Pegaso y Braber, máscaras fotosensibles, compresores de 25 a 100 litros y herramientas neumáticas Bremen.'),
 ('abrasivos', 'Discos, mechas y accesorios', 'Discos de corte y flap, mechas para metal, hormigón y madera, sierras copa bimetálicas, puntas de impacto y accesorios para cada máquina.'),
 ('fijaciones', 'Fijaciones y anclajes', 'Línea Fischer: anclajes químicos y mecánicos, bulones de expansión, tornillos para hormigón y tarugos para cada tipo de pared.'),
 ('manuales', 'Herramientas manuales y medición', 'Juegos de llaves y tubos, destornilladores aislados 1000 V, medidores láser, niveles, cintas métricas y escuadras.'),
 ('almacenamiento', 'Almacenamiento y trabajo en obra', 'Sistemas Packout de Milwaukee, cajas y mochilas, cajas metálicas y plásticas, escaleras y equipamiento para obra.'),
 ('limpieza', 'Limpieza, mantenimiento y adhesivos', 'Hidrolavadoras, aspiradoras de sólidos y líquidos, lubricantes WD-40, adhesivos de contacto y espumas.'),
]

CONSUMIBLES = [
 ('Soldadura', 'Electrodos punta azul Conarco y Esab, electrodos para inoxidable y fundición, alambre MIG 0,8 y 0,9 mm con y sin gas, en rollos de 5, 15 y 18 kg.'),
 ('Abrasivos', 'Discos de corte y desbaste de 115 a 400 mm y piedras abrasivas grises y de widia de 150 a 250 mm, en distintos granos.'),
 ('Bulonería', 'Bulones de hierro, acero y acero inoxidable; Allen cabeza cilíndrica, botón y fresada; carroceros; autoperforantes punta mecha y punta aguja; varillas roscadas; tuercas métricas, en pulgadas y autofrenantes; clavos.'),
 ('Adhesivos y selladores', 'Cianoacrilatos y traba roscas, fijadores de bujes, siliconas comunes, acéticas, neutras y de alta temperatura, poliuretano PU40 y selladores para zinguería.'),
 ('Izaje y amarre', 'Cable de acero 6×19+1 en varias medidas, sogas de polipropileno y nylon, alambre galvanizado y de fardo.'),
]

MARCAS = ['Milwaukee', 'Bosch', 'DeWalt', 'Stanley', 'Bremen', 'Fischer', 'Bahco', 'Kärcher', 'Black+Decker', 'Dremel', 'Esab · Conarco',
          'Pegaso', 'Foxtter', 'Nebraska', 'Emtop', 'Aliafor', 'Braber', 'Lusqtoff', 'WD-40', 'Fortex', 'Evel', 'Lara', 'Dorf', 'Wembley', 'Isard', 'Venturo']

TOTAL = 14
def hoja(n, cab, cuerpo):
    return f'''<section class="hoja"><div class="cab"><img src="../catalogo/img/masher-logo-azul.png" alt="Masherr"><span>{e(cab)}</span></div>
<div class="cuerpo">{cuerpo}</div><div class="pie"><span>Masherr · Ferretería industrial · Villa Lynch, San Martín</span><b>{n:02d} / {TOTAL:02d}</b></div></section>'''

def grilla(sec):
    return '<div class="grilla">' + ''.join(f'<figure><img src="{p["img"]}" alt=""><figcaption>{e(p["n"])}</figcaption></figure>' for p in PROD[sec]) + '</div>'

pags = []
# 1 · Portada
pags.append(f'''<section class="hoja oscura"><div class="barra"></div><div class="sup">MASHERR / PRESENTACIÓN CORPORATIVA</div>
<img class="logo" src="../catalogo/img/masher-logo-blanco.png" alt="Masherr máquinas - herramientas"><div class="rayas"></div>
<div class="eyebrow rotulo">Empresas · Industria · Sector público</div>
<h1>TU PROVEEDOR<br>INDUSTRIAL EN<br>SAN MARTÍN.</h1>
<p class="bajada">Herramientas, máquinas e insumos para industrias, talleres, obras y organismos públicos. Proveedores del Estado nacional y provincial.</p>
<div class="pie-t"><span>masherrferreteria.com.ar</span><b>WhatsApp 11 3182-6166</b></div></section>''')

# 2 · Quiénes somos
pags.append(hoja(2, 'Quiénes somos', f'''<div class="rotulo">Quiénes somos</div><h2>FERRETERÍA INDUSTRIAL MASHERR.</h2>
<p class="lead">Somos una ferretería industrial de Villa Lynch, partido de San Martín, que abastece a industrias, talleres, empresas constructoras, profesionales y organismos públicos.</p>
<p class="lead">Trabajamos con las principales marcas del mercado y con un equipo que asesora antes de comprar: la herramienta correcta para cada trabajo, con la cantidad y el plazo que el cliente necesita.</p>
<div class="cifras">
  <div><b>400+</b><span>productos de marcas líderes publicados en la web</span></div>
  <div><b>55</b><span>marcas con las que trabajamos</span></div>
  <div><b>Nación<br>y Provincia</b><span>proveedores del Estado</span></div>
</div>
<div class="ficha2">
  <div><b>Dirección</b>Calle 38 (ex Hipólito Yrigoyen) 4335, Villa Lynch, San Martín, Buenos Aires</div>
  <div><b>Horario</b>Lunes a viernes de 8 a 12 y de 14 a 17 · Sábados de 8 a 12:30</div>
  <div><b>Contacto</b>WhatsApp 11 3182-6166 · Teléfono 011 4752-5210</div>
  <div><b>Web</b>masherrferreteria.com.ar</div>
</div>'''))

# 3 · Empresas e industria
SERV = [('Cotización por lista', 'Nos mandan el listado de productos y cantidades por WhatsApp, por mail o desde la web, y respondemos con disponibilidad y cotización.'),
        ('Cuenta empresa', 'Alta con razón social y CUIT, historial de pedidos y condiciones comerciales acordadas para cada cliente.'),
        ('Facturación', 'Factura en cada operación, con los datos de la empresa cargados una sola vez.'),
        ('Entrega o retiro', 'Pedidos preparados para retirar en el local o envío a planta, obra o depósito (se coordina en cada caso).'),
        ('Reposición de insumos', 'Discos, electrodos, bulonería, lubricantes y consumibles para que la producción no se frene. Pedidos repetitivos con un toque desde la web.'),
        ('Asesoramiento técnico', 'Recomendamos la herramienta y el insumo adecuados para cada tarea, con alternativas de distintas marcas y equivalencias.')]
pags.append(hoja(3, 'Empresas e industria', f'''<div class="rotulo">Empresas e industria</div><h2>CÓMO TRABAJAMOS CON EMPRESAS.</h2>
<div class="serv">{''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in SERV)}</div>
<div class="nota" style="margin-top:14px"><span><b>Para quién:</b> industrias metalúrgicas, talleres mecánicos y de mantenimiento, herrerías, empresas constructoras, contratistas, instaladores y comercios del rubro.</span></div>'''))

# 4 · Sector público
PUB = ['Somos proveedores del Estado nacional y del Estado de la provincia de Buenos Aires.',
       'Cotizamos para compras directas, contrataciones y licitaciones, respetando las especificaciones técnicas de cada pliego.',
       'Ofrecemos marcas reconocidas y, cuando el pliego lo permite, alternativas equivalentes con su ficha técnica.',
       'Entregamos en dependencias y organismos, con remito y factura, y coordinamos plazos con el área de compras.',
       'Abastecemos a áreas de mantenimiento, servicios generales, obras, talleres y escuelas técnicas.']
DOC = [('CUIT', '[[completar]]'), ('Condición frente al IVA', '[[completar]]'),
       ('Registro de proveedores · Nación', '[[N.º de inscripción en el SIPRO / COMPR.AR]]'),
       ('Registro de proveedores · Provincia de Buenos Aires', '[[N.º de inscripción en el registro provincial]]'),
       ('Email para órdenes de compra', '[[completar]]')]
pags.append(hoja(4, 'Sector público', f'''<div class="rotulo">Sector público</div><h2>PROVEEDORES DEL ESTADO.</h2>
<ul class="check">{''.join(f'<li>{e(x)}</li>' for x in PUB)}</ul>
<div class="rotulo" style="margin-top:14px">Datos para organismos</div>
<table class="datos">{''.join(f'<tr><th>{e(a)}</th><td>{mark(b)}</td></tr>' for a, b in DOC)}</table>
<p class="ayuda" style="margin-top:10px">Documentación fiscal y de inscripción disponible para presentar en cada contratación.</p>'''))

# 5-8 · Catálogo (2 categorías por página)
for i in range(0, len(CATALOGO), 2):
    bloques = ''
    for sec, tit, txt in CATALOGO[i:i + 2]:
        bloques += f'<div class="cat"><h3>{e(tit)}</h3><p>{e(txt)}</p>{grilla(sec)}</div>'
    pags.append(hoja(5 + i // 2, 'Qué ofrecemos', f'<div class="rotulo">Qué ofrecemos</div>{bloques}'))

# 9 · Consumibles
pags.append(hoja(9, 'Consumibles', f'''<div class="rotulo">Insumos de producción y mantenimiento</div><h2>CONSUMIBLES.</h2>
<p class="lead">Lo que una planta usa todos los días y no puede faltar. Trabajamos por cantidad y armamos pedidos de reposición.</p>
<div class="cons">{''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in CONSUMIBLES)}</div>'''))

# 10-11 · Clientes (de web/config.json; logos en web/sitio/img/clientes/)
CFGW = json.loads((AQUI.parent / 'web' / 'config.json').read_text())
CLI = CFGW.get('clientes', [])
LOGOS = AQUI.parent / 'web' / 'sitio' / 'img' / 'clientes'
def _norm(t):
    import unicodedata
    return ''.join(c for c in unicodedata.normalize('NFD', t.lower()) if unicodedata.category(c) != 'Mn')
def logo_de(c):
    sl = re.sub(r'[^a-z0-9]+', '-', _norm(c['nombre'])).strip('-')
    return next((LOGOS / f'{sl}.{x}' for x in ('svg', 'png', 'webp') if (LOGOS / f'{sl}.{x}').exists()), None)
con_logo = [(c, logo_de(c)) for c in CLI if logo_de(c)]
sin_logo = [c for c in CLI if not logo_de(c)]
TIPOS = [t for t in ['Industria', 'Sector público', 'Construcción', 'Automotor', 'Comercio', 'Logística', 'Ingeniería', 'Educación', 'Tecnología', 'Institución'] if any(c.get('tipo') == t for c in CLI)]
pags.append(hoja(10, 'Clientes', f"""<div class="rotulo">Clientes</div><h2>EMPRESAS E INSTITUCIONES QUE CONFÍAN EN MASHERR.</h2>
<div class="cifras"><div><b>{len(CLI)}+</b><span>empresas e instituciones clientes</span></div><div><b>{len(TIPOS)}</b><span>rubros: {', '.join(t.lower() for t in TIPOS)}</span></div><div><b>Nación y<br>Provincia</b><span>proveedores del Estado</span></div></div>
<div class="logos">{''.join(f'<figure><img src="{l.relative_to(AQUI.parent).as_posix() and "../" + l.relative_to(AQUI.parent).as_posix()}" alt="{e(c["nombre"])}"><figcaption>{e(c.get("corto") or c["nombre"])}</figcaption></figure>' for c, l in con_logo)}</div>
<p class="ayuda" style="margin-top:10px">Industrias, constructoras, comercios, organismos públicos e instituciones de San Martín, el Gran Buenos Aires y la Ciudad de Buenos Aires.</p>"""))
pags.append(hoja(11, 'Clientes', f"""<div class="rotulo">Clientes</div><h2>TAMBIÉN TRABAJARON CON NOSOTROS.</h2>
<ul class="cli-lista">{''.join(f'<li><b>{e(c["nombre"])}</b>{f"<span>{e(c.get(chr(116)+chr(105)+chr(112)+chr(111)))}</span>" if c.get("tipo") and c.get("tipo") != "Empresa" else ""}</li>' for c in sorted(sin_logo, key=lambda c: _norm(c["nombre"])))}</ul>"""))

# 12 · Marcas
pags.append(hoja(12, 'Marcas', f'''<div class="rotulo">Marcas</div><h2>TRABAJAMOS CON LAS MARCAS LÍDERES.</h2>
<ul class="marcas">{''.join(f'<li>{e(m)}</li>' for m in MARCAS)}</ul>
<p class="lead" style="margin-top:14px">Y muchas más. Si una marca o un modelo no está en el listado, lo conseguimos o proponemos una alternativa equivalente.</p>'''))

# 13 · Cómo pedir
PASOS = [('Mandanos el pedido', 'Por WhatsApp, por teléfono o desde masherrferreteria.com.ar/empresas con productos, cantidades y plazo.'),
         ('Cotizamos', 'Confirmamos disponibilidad, precio, forma de pago y plazo de entrega.'),
         ('Preparamos', 'Armamos el pedido completo y emitimos la factura.'),
         ('Entregamos', 'Retiro en el local o entrega en planta, obra u organismo.')]
pags.append(hoja(13, 'Cómo pedir', f'''<div class="rotulo">Cómo pedir</div><h2>DE LA LISTA A LA ENTREGA.</h2>
<ol class="flujo">{''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in PASOS)}</ol>
<div class="qrs"><figure><img src="{qr(WEB_EMP)}" alt=""><figcaption><b>Pedidos para empresas</b>masherrferreteria.com.ar/empresas</figcaption></figure>
<figure><img src="{qr(WA)}" alt=""><figcaption><b>WhatsApp de ventas</b>11 3182-6166</figcaption></figure></div>'''))

# 14 · Contacto (oscura)
pags.append(f'''<section class="hoja oscura"><div class="barra"></div><div class="sup">MASHERR / CONTACTO</div>
<img class="logo" src="../catalogo/img/masher-logo-blanco.png" alt="Masherr"><div class="rayas"></div>
<div class="eyebrow rotulo">Hablemos de tu próximo pedido</div>
<h1>ESCRIBINOS Y<br>ARMAMOS TU<br>PEDIDO.</h1>
<p class="bajada">WhatsApp 11 3182-6166 · Teléfono 011 4752-5210<br>Calle 38 (ex Hipólito Yrigoyen) 4335, Villa Lynch, San Martín<br>Lunes a viernes de 8 a 12 y de 14 a 17 · Sábados de 8 a 12:30</p>
<div class="pie-t"><span>masherrferreteria.com.ar</span><b>@masherrferreteria</b></div></section>''')

CSS = (AQUI / 'estilo.css').read_text() + '''
mark { background: #FFE58A; color: inherit; padding: 0 3px; }
.lead { font-size: 17px; line-height: 1.5; margin: 6px 0 10px; }
.cifras { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin: 14px 0; }
.cifras div { background: var(--azul); color: #fff; padding: 16px 14px; border-radius: 4px; }
.cifras b { display: block; font-family: "Cond"; font-size: 30px; line-height: 1.05; color: var(--celeste); }
.cifras span { font-size: 13px; line-height: 1.35; }
.ficha2 { display: grid; gap: 8px; margin-top: 8px; }
.ficha2 div { background: var(--gris); padding: 10px 14px; font-size: 15px; line-height: 1.4; }
.ficha2 b { display: block; font-family: "Cond"; color: var(--azul); font-size: 13px; letter-spacing: .08em; text-transform: uppercase; }
.serv { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 8px; }
.serv div, .cons div { border-top: 4px solid var(--azul); background: var(--gris); padding: 12px 14px; }
.serv b, .cons b { display: block; font-family: "Cond"; font-size: 19px; color: var(--negro); margin-bottom: 4px; }
.serv span, .cons span { font-size: 14.5px; line-height: 1.45; }
.cons { display: grid; gap: 10px; margin-top: 8px; }
.check { list-style: none; } .check li { position: relative; padding: 0 0 10px 30px; font-size: 16px; line-height: 1.45; }
.check li::before { content: "✓"; position: absolute; left: 0; top: 0; width: 20px; height: 20px; background: var(--azul); color: #fff; border-radius: 50%;
  font-size: 13px; display: flex; align-items: center; justify-content: center; }
.datos { width: 100%; border-collapse: collapse; font-size: 15px; }
.datos th, .datos td { text-align: left; padding: 9px 10px; border-bottom: 1px solid var(--linea); vertical-align: top; }
.datos th { width: 46%; font-family: "Cond"; color: var(--azul); font-weight: normal; }
.cat { margin-bottom: 18px; } .cat h3 { font-family: "Cond"; font-size: 26px; text-transform: uppercase; margin: 4px 0 4px; }
.cat p { font-size: 15px; line-height: 1.45; color: #3A4052; margin-bottom: 10px; }
.grilla { display: grid; grid-template-columns: repeat(4, 1fr); gap: 10px; }
.grilla figure { margin: 0; } .grilla img { width: 100%; aspect-ratio: 1; object-fit: cover; display: block; border: 1px solid var(--linea); }
.grilla figcaption { font-size: 10.5px; line-height: 1.3; color: #3A4052; margin-top: 4px; }
.marcas { list-style: none; display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; margin-top: 8px; }
.marcas li { border: 1px solid var(--linea); padding: 14px 8px; text-align: center; font-family: "Cond"; font-size: 18px; color: var(--azul); }
.flujo { list-style: none; counter-reset: f; margin-top: 6px; }
.flujo li { counter-increment: f; position: relative; padding: 12px 0 12px 54px; border-bottom: 1px solid var(--linea); }
.flujo li::before { content: counter(f); position: absolute; left: 0; top: 10px; width: 38px; height: 38px; background: var(--azul); color: #fff;
  font-family: "Cond"; font-size: 20px; display: flex; align-items: center; justify-content: center; border-radius: 50%; }
.flujo b { display: block; font-family: "Cond"; font-size: 19px; } .flujo span { font-size: 15px; line-height: 1.45; }
.qrs { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; margin-top: 22px; }
.qrs figure { margin: 0; text-align: center; border: 1px solid var(--linea); padding: 16px; }
.qrs img { width: 170px; height: 170px; } .qrs figcaption { font-size: 13px; color: #3A4052; margin-top: 8px; }
.qrs figcaption b { display: block; font-family: "Cond"; font-size: 17px; color: var(--azul); }
.logos { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 6px; }
.logos figure { margin: 0; border: 1px solid var(--linea); padding: 14px 10px 8px; text-align: center; }
.logos img { height: 64px; max-width: 100%; object-fit: contain; display: block; margin: 0 auto 6px; }
.logos figcaption { font-size: 11px; color: #5A6072; }
.cli-lista { list-style: none; columns: 2; column-gap: 26px; border-top: 2px solid var(--negro); }
.cli-lista li { break-inside: avoid; padding: 4px 0; border-bottom: 1px solid var(--linea); font-size: 13px; line-height: 1.25; }
.cli-lista b { font-weight: 700; } .cli-lista span { display: block; font-size: 10.5px; color: var(--azul); text-transform: uppercase; letter-spacing: .06em; }
'''
(AQUI / 'corporativa.html').write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Masherr · Presentación corporativa</title><style>{CSS}</style></head><body>{"".join(pags)}</body></html>')
print(len(pags), 'páginas')
