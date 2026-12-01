"""Catálogo institucional de productos de Masherr por sectores e industrias, sin precios (PDF vertical).
Uso: python3 generar_catalogo_sectores.py && node exportar_pdf.js catalogo_sectores.html Masherr_Catalogo_Institucional.pdf
Pensado para ventas corporativas, industria y organismos públicos: tono institucional, referencias por producto.
Toma los productos publicados en masherrferreteria.com.ar (data/productos.json) y sus fotos con el marco Masherr.
La asignación de cada producto a un sector está en sectores.py (una sola vez cada producto).
Lo marcado con [[...]] es un dato a completar antes de enviarlo (se resalta en amarillo).
"""
import html, io, json, re, urllib.request
from pathlib import Path
from collections import defaultdict, Counter
from PIL import Image
from sectores import SECT, sector

AQUI = Path(__file__).parent
WEB = 'https://masherrferreteria.com.ar/'
ANIO = 2026
e = lambda s: html.escape(s or '', quote=True)
mark = lambda t: re.sub(r'\[\[(.+?)\]\]', r'<mark>\1</mark>', e(t))

INDUSTRIAS = {
 'metal': 'Talleres metalúrgicos · Herrerías · Estructuras metálicas · Carpintería metálica',
 'const': 'Empresas constructoras · Contratistas · Obra pública · Mantenimiento edilicio',
 'mant': 'Plantas industriales · Áreas de mantenimiento · Logística · Talleres de servicio',
 'mec': 'Talleres mecánicos · Flotas y transporte · Maquinaria agrícola',
 'madera': 'Carpinterías · Aberturas · Montajes · Obra en seco',
 'elec': 'Instaladores eléctricos · Mantenimiento eléctrico · Armado de tableros',
 'limp': 'Servicios generales · Municipios · Establecimientos educativos · Espacios verdes',
 'org': 'Todas las industrias · Organización de pañol y taller · Medición',
}
CORTO = {'metal': 'Metalúrgica y soldadura', 'const': 'Construcción y obra', 'mant': 'Mantenimiento industrial', 'mec': 'Mecánica y automotor',
         'madera': 'Carpintería y madera', 'elec': 'Electricidad', 'limp': 'Limpieza y servicios', 'org': 'Organización y medición'}
CAT_NOMBRE = {'herramientas-electricas': 'Herramientas eléctricas', 'inalambricas': 'Inalámbricas a batería', 'maquinas': 'Soldadura y compresores',
              'accesorios': 'Discos, brocas y puntas', 'herramientas-manuales': 'Herramientas manuales', 'medicion': 'Medición y nivelación',
              'fijaciones': 'Fijaciones y bulonería', 'agua-jardin': 'Agua, limpieza y jardín', 'adhesivos': 'Adhesivos y selladores',
              'almacenamiento': 'Cajas y almacenamiento', 'seguridad': 'Seguridad industrial', 'ferreteria': 'Ferretería industrial', 'otros': 'Otros'}
CAT_ORDEN = list(CAT_NOMBRE)

with urllib.request.urlopen(urllib.request.Request(WEB + 'data/productos.json', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r:
    datos = json.loads(r.read())
prods = [p for p in datos['productos'] if p['imgs'] and p['imgs'][0] != 'img/marca/sin-foto']
grupos = defaultdict(list)
for p in prods:
    grupos[sector(p)].append(p)
for k in grupos:
    grupos[k].sort(key=lambda p: (CAT_ORDEN.index(p['cat']) if p['cat'] in CAT_ORDEN else 99, (p['marca'] or 'zz').lower(), p['nombre'].lower()))

# Fotos: se bajan una vez a img/cache_sectores/ como JPEG livianos (el PDF queda chico).
CACHE = AQUI / 'img' / 'cache_sectores'; CACHE.mkdir(parents=True, exist_ok=True)
def foto(p):
    base = p['imgs'][0]; dst = CACHE / (base.rsplit('/', 1)[-1] + '.jpg')
    if not dst.exists():
        with urllib.request.urlopen(urllib.request.Request(WEB + base + '-480-0.webp', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r:
            im = Image.open(io.BytesIO(r.read())).convert('RGB')
        im.thumbnail((360, 360)); im.save(dst, quality=78, optimize=True)
    return dst.relative_to(AQUI).as_posix()

def tarjeta(p, ref):
    return f'''<figure><img src="{foto(p)}" alt=""><figcaption><span class="ref">Ref. {ref}</span><b>{e(p['marca'] or '')}</b>{e(p['nombre'])}</figcaption></figure>'''

# ---------------------------------------------------------------- armado de páginas
POR_PAG = 20
cuerpo_pags = []          # (tipo, cabecera, html)
indice = []
sectores_usados = [(k, t, b) for k, t, b, _ in SECT if grupos.get(k)]
for num, (k, tit, bajada) in enumerate(sectores_usados, 1):
    lista = grupos[k]
    refs = [f'{num:02d}-{i:03d}' for i in range(1, len(lista) + 1)]
    familias = Counter(CAT_NOMBRE.get(p['cat'], 'Otros') for p in lista)
    pag_inicio = len(cuerpo_pags) + 4
    indice.append((num, k, tit, len(lista), refs[0], refs[-1], pag_inicio))
    cuerpo_pags.append(('sector', tit, f'''<div class="div-num">{num:02d}</div><div class="div-rot">Sector</div>
<h1 class="div-tit">{e(tit.upper())}</h1><p class="div-baj">{e(bajada)}</p>
<div class="div-bloques"><div><b>Industrias</b><span>{e(INDUSTRIAS[k])}</span></div>
<div><b>Líneas de producto</b><span>{' · '.join(e(f) for f, _ in familias.most_common())}</span></div>
<div><b>Productos</b><span>{len(lista)} productos · referencias {refs[0]} a {refs[-1]}</span></div></div>'''))
    for i in range(0, len(lista), POR_PAG):
        t = lista[i:i + POR_PAG]
        cuerpo_pags.append(('prod', CORTO[k], f'<div class="grid">' + ''.join(tarjeta(p, refs[i + j]) for j, p in enumerate(t)) + '</div>'))

TOTAL = 3 + len(cuerpo_pags) + 1
def pagina(n, cab, cuerpo):
    return f'''<section class="hoja"><div class="cab"><img src="../catalogo/img/masher-logo-azul.png" alt="Masherr"><span>{e(cab)}</span></div>
<div class="cuerpo">{cuerpo}</div><div class="pie"><span>Masherr · Catálogo de productos {ANIO}</span><b>{n:02d}</b></div></section>'''
def divisoria(n, cuerpo):
    return f'''<section class="hoja oscura divisoria"><div class="barra"></div><div class="sup">MASHERR / CATÁLOGO DE PRODUCTOS {ANIO}</div>
<div class="rayas"></div>{cuerpo}<div class="pie-t"><span>Ferretería Industrial Masherr</span><b>{n:02d}</b></div></section>'''

pags = [f'''<section class="hoja oscura"><div class="barra"></div><div class="sup">MASHERR / CATÁLOGO DE PRODUCTOS</div>
<img class="logo" src="../catalogo/img/masher-logo-blanco.png" alt="Masherr máquinas - herramientas"><div class="rayas"></div>
<div class="eyebrow rotulo">Edición {ANIO}</div>
<h1>CATÁLOGO DE<br>PRODUCTOS.</h1>
<p class="bajada">Herramientas, máquinas e insumos para la industria, las empresas y los organismos públicos, organizados por sector de actividad.</p>
<div class="pie-t"><span>Ferretería Industrial Masherr</span><b>Villa Lynch · San Martín</b></div></section>''']

SECTORES_TXT = ' · '.join(CORTO[k] for k, _, _ in sectores_usados)
pags.append(pagina(2, 'Presentación', f'''<div class="rotulo">Presentación</div><h2>FERRETERÍA INDUSTRIAL MASHERR.</h2>
<p class="lead">Masherr es una ferretería industrial ubicada en Villa Lynch, partido de San Martín, provincia de Buenos Aires. Abastece a industrias, talleres, empresas constructoras, profesionales y organismos públicos con herramientas, máquinas e insumos de las principales marcas del mercado.</p>
<p class="lead">Este catálogo reúne {len(prods)} productos organizados por sector de actividad. Cada producto tiene un número de referencia para facilitar la solicitud de cotizaciones y la elaboración de pedidos.</p>
<div class="inst">
  <div><b>Sector público</b><span>Proveedores del Estado nacional y del Estado de la provincia de Buenos Aires.</span></div>
  <div><b>Empresas e industria</b><span>Cotizaciones formales, cuentas corporativas, facturación y entregas coordinadas.</span></div>
  <div><b>Asesoramiento técnico</b><span>Selección de productos según la tarea, alternativas equivalentes y fichas técnicas del fabricante.</span></div>
  <div><b>Marcas</b><span>Milwaukee · Bosch · DeWalt · Stanley · Bremen · Fischer · Bahco · Kärcher · Pegaso · Foxtter · Nebraska · Emtop, entre otras.</span></div>
</div>
<p class="ayuda" style="margin-top:12px">Sectores: {e(SECTORES_TXT)}.</p>'''))

pags.append(pagina(3, 'Índice', f'''<div class="rotulo">Contenido</div><h2>ÍNDICE POR SECTOR.</h2>
<table class="idx"><thead><tr><th></th><th>Sector</th><th>Productos</th><th>Referencias</th><th>Pág.</th></tr></thead><tbody>
{''.join(f'<tr><td class="n">{n:02d}</td><td><b>{e(t)}</b><small>{e(INDUSTRIAS[k])}</small></td><td>{c}</td><td>{a} a {z}</td><td class="n">{pg:02d}</td></tr>' for n, k, t, c, a, z, pg in indice)}
</tbody></table>
<p class="ayuda" style="margin-top:12px">Para solicitar una cotización, indique la referencia, la marca y la cantidad de cada producto.</p>'''))

for i, (tipo, cab, html_) in enumerate(cuerpo_pags, 4):
    pags.append(divisoria(i, html_) if tipo == 'sector' else pagina(i, cab, html_))

pags.append(pagina(TOTAL, 'Contacto', f'''<div class="rotulo">Contacto comercial</div><h2>VENTAS CORPORATIVAS.</h2>
<table class="contacto">
<tr><th>Teléfono</th><td>011 4752-5210</td></tr>
<tr><th>Celular comercial</th><td>+54 9 11 3182-6166</td></tr>
<tr><th>Correo electrónico</th><td>{mark('[[completar email de ventas]]')}</td></tr>
<tr><th>Sitio web</th><td>masherrferreteria.com.ar</td></tr>
<tr><th>Dirección</th><td>Calle 38 (ex Hipólito Yrigoyen) 4335, Villa Lynch, San Martín, provincia de Buenos Aires</td></tr>
<tr><th>Horario de atención</th><td>Lunes a viernes de 8 a 12 y de 14 a 17 · Sábados de 8 a 12:30</td></tr>
</table>
<p class="legal">Las imágenes son ilustrativas. Las especificaciones técnicas, la disponibilidad y las condiciones comerciales se confirman en cada cotización.
Si un producto no figura en este catálogo, puede solicitarse igualmente: Masherr gestiona su provisión o propone una alternativa equivalente.</p>'''))

CSS = (AQUI / 'estilo.css').read_text() + '''
mark { background: #FFE58A; color: inherit; padding: 0 3px; }
.cab span { max-width: 300px; text-align: right; font-size: 15px; }
.pie { font-size: 15px; }
.lead { font-size: 17px; line-height: 1.55; color: #2A2E3A; }
.inst { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin-top: 8px; }
.inst div { border-top: 3px solid var(--azul); padding-top: 10px; }
.inst b { display: block; font-family: "Cond"; font-size: 18px; color: var(--negro); margin-bottom: 4px; }
.inst span { font-size: 14.5px; line-height: 1.5; color: #3A4052; }
.idx { width: 100%; border-collapse: collapse; margin-top: 4px; }
.idx th { font-family: "Cond"; font-size: 13px; letter-spacing: .06em; text-transform: uppercase; color: var(--azul); text-align: left; padding: 8px 6px; border-bottom: 2px solid var(--negro); }
.idx td { padding: 11px 6px; border-bottom: 1px solid var(--linea); font-size: 14px; vertical-align: top; }
.idx td b { display: block; font-family: "Cond"; font-size: 18px; } .idx td small { display: block; font-size: 11.5px; color: #5A6072; margin-top: 2px; }
.idx td.n { font-family: "Cond"; color: var(--azul); font-size: 17px; }
.idx td:nth-child(4) { white-space: nowrap; }
/* divisorias de sector */
.divisoria .rayas { color: var(--azul); right: 0; top: 150px; width: 300px; height: 260px; clip-path: polygon(30% 0, 100% 0, 100% 100%, 0 100%); }
.div-num { position: absolute; left: var(--m); top: 190px; font-family: "Cond"; font-size: 150px; line-height: 1; color: var(--celeste); }
.div-rot { position: absolute; left: var(--m); top: 400px; font-family: "Cond"; font-size: 18px; letter-spacing: .12em; text-transform: uppercase; color: #C9CCD6; }
.divisoria h1.div-tit { position: absolute; left: var(--m); right: var(--m); top: 432px; font-size: 54px; line-height: 1.04; }
.div-baj { position: absolute; left: var(--m); right: 90px; top: 660px; font-size: 20px; line-height: 1.5; color: #B9BDC8; }
.div-bloques { position: absolute; left: var(--m); right: var(--m); top: 800px; display: grid; gap: 0; border-top: 1px solid #2A2F3D; }
.div-bloques div { display: grid; grid-template-columns: 190px 1fr; gap: 14px; padding: 14px 0; border-bottom: 1px solid #2A2F3D; }
.div-bloques b { font-family: "Cond"; font-size: 14px; letter-spacing: .08em; text-transform: uppercase; color: var(--celeste); }
.div-bloques span { font-size: 15px; line-height: 1.5; color: #E4E6EC; }
/* grilla de productos */
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 8px 12px; }
.grid figure { margin: 0; }
.grid img { width: 100%; aspect-ratio: 1; object-fit: cover; display: block; border: 1px solid var(--linea); }
.grid figcaption { font-size: 10.3px; line-height: 1.3; color: #1C2030; margin-top: 4px; height: 5.2em; overflow: hidden; }
.grid .ref { display: block; font-family: "Cond"; font-size: 10px; color: #6B7186; letter-spacing: .05em; }
.grid figcaption b { display: block; font-family: "Cond"; font-size: 11px; color: var(--azul); text-transform: uppercase; letter-spacing: .04em; }
.contacto { width: 100%; border-collapse: collapse; margin-top: 4px; }
.contacto th { width: 34%; text-align: left; font-family: "Cond"; font-weight: normal; color: var(--azul); font-size: 15px; letter-spacing: .04em; padding: 13px 0; border-bottom: 1px solid var(--linea); vertical-align: top; }
.contacto td { font-size: 16px; line-height: 1.45; padding: 13px 0; border-bottom: 1px solid var(--linea); }
.legal { font-size: 13px; line-height: 1.55; color: #5A6072; margin-top: 22px; }
'''
(AQUI / 'catalogo_sectores.html').write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Masherr · Catálogo de productos {ANIO}</title><style>{CSS}</style></head><body>{"".join(pags)}</body></html>')
print(TOTAL, 'páginas ·', len(prods), 'productos ·', {k: len(v) for k, v in grupos.items()})
