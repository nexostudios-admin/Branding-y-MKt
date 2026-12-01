"""Catálogo de productos de Masherr dividido por sectores e industrias, sin precios (PDF vertical).
Uso: python3 generar_catalogo_sectores.py && node exportar_pdf.js catalogo_sectores.html Masherr_Catalogo_por_Sectores.pdf
Toma los productos publicados en masherrferreteria.com.ar (data/productos.json) y sus fotos con el marco Masherr.
La asignación de cada producto a un sector está en sectores.py (una sola vez cada producto).
"""
import html, json, urllib.request
from pathlib import Path
from collections import defaultdict
from sectores import SECT, sector

AQUI = Path(__file__).parent
WEB = 'https://masherrferreteria.com.ar/'
e = lambda s: html.escape(s or '', quote=True)

INDUSTRIAS = {
 'metal': 'Talleres metalúrgicos, herrerías, estructuras metálicas, carpintería metálica.',
 'const': 'Empresas constructoras, contratistas, obras públicas, instaladores, mantenimiento edilicio.',
 'mant': 'Plantas industriales, áreas de mantenimiento, logística, talleres de servicio.',
 'mec': 'Talleres mecánicos, flotas, transporte, maquinaria agrícola.',
 'madera': 'Carpinterías, mueblerías, aberturas, montajes y obra en seco.',
 'elec': 'Electricistas, instaladores, mantenimiento eléctrico, armado de tableros.',
 'limp': 'Servicios generales, municipios, escuelas, clubes, espacios verdes.',
 'org': 'Todas las industrias: organización del taller, medición, insumos generales.',
}
CAT_ORDEN = ['herramientas-electricas', 'inalambricas', 'maquinas', 'accesorios', 'herramientas-manuales', 'medicion',
             'fijaciones', 'agua-jardin', 'adhesivos', 'almacenamiento', 'seguridad', 'ferreteria', 'otros']

with urllib.request.urlopen(urllib.request.Request(WEB + 'data/productos.json', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r:
    datos = json.loads(r.read())
prods = [p for p in datos['productos'] if p['imgs'] and p['imgs'][0] != 'img/marca/sin-foto']
grupos = defaultdict(list)
for p in prods:
    grupos[sector(p)].append(p)
for k in grupos:
    grupos[k].sort(key=lambda p: (CAT_ORDEN.index(p['cat']) if p['cat'] in CAT_ORDEN else 99, (p['marca'] or 'zz').lower(), p['nombre'].lower()))

# Fotos: se bajan una vez a img/cache_sectores/ como JPEG livianos (el PDF queda chico).
import io
from PIL import Image
CACHE = AQUI / 'img' / 'cache_sectores'; CACHE.mkdir(parents=True, exist_ok=True)
def foto(p):
    base = p['imgs'][0]; dst = CACHE / (base.rsplit('/', 1)[-1] + '.jpg')
    if not dst.exists():
        with urllib.request.urlopen(urllib.request.Request(WEB + base + '-480-0.webp', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60) as r:
            im = Image.open(io.BytesIO(r.read())).convert('RGB')
        im.thumbnail((360, 360)); im.save(dst, quality=78, optimize=True)
    return dst.relative_to(AQUI).as_posix()

POR_PAG, PRIMERA = 20, 16
def tarjeta(p):
    return f'''<figure><img src="{foto(p)}" alt=""><figcaption><b>{e(p['marca'] or '')}</b>{e(p['nombre'])}</figcaption></figure>'''

hojas, indice = [], []
def hoja(cab, cuerpo):
    hojas.append((cab, cuerpo))

for k, tit, bajada, _ in SECT:
    lista = grupos.get(k, [])
    if not lista: continue
    indice.append((k, tit, len(lista), len(hojas) + 3))
    trozos = [lista[:PRIMERA]] + [lista[i:i + POR_PAG] for i in range(PRIMERA, len(lista), POR_PAG)]
    for j, t in enumerate(trozos):
        cab = f'<div class="sect"><div class="rotulo">Sector · {len(lista)} productos</div><h2>{e(tit.upper())}</h2><p class="baj">{e(bajada)}</p><p class="ind"><b>Ideal para:</b> {e(INDUSTRIAS[k])}</p></div>' if j == 0 else f'<div class="sect2">{e(tit)} <span>(continuación)</span></div>'
        hoja('Catálogo', cab + '<div class="grid">' + ''.join(tarjeta(p) for p in t) + '</div>')

TOTAL = len(hojas) + 3
def pagina(n, cab, cuerpo):
    return f'''<section class="hoja"><div class="cab"><img src="../catalogo/img/masher-logo-azul.png" alt="Masherr"><span>{e(cab)}</span></div>
<div class="cuerpo">{cuerpo}</div><div class="pie"><span>Masherr · Catálogo por sectores · Cotizá por WhatsApp 11 3182-6166</span><b>{n:02d} / {TOTAL:02d}</b></div></section>'''

pags = [f'''<section class="hoja oscura"><div class="barra"></div><div class="sup">MASHERR / CATÁLOGO</div>
<img class="logo" src="../catalogo/img/masher-logo-blanco.png" alt="Masherr máquinas - herramientas"><div class="rayas"></div>
<div class="eyebrow rotulo">Empresas · Industria · Sector público</div>
<h1>CATÁLOGO<br>POR SECTORES<br>E INDUSTRIAS.</h1>
<p class="bajada">{len(prods)} productos de marcas líderes, ordenados según el trabajo de cada industria. Sin precios: cotizamos cada pedido por WhatsApp.</p>
<div class="pie-t"><span>masherrferreteria.com.ar</span><b>WhatsApp 11 3182-6166</b></div></section>''']
pags.append(pagina(2, 'Índice', f'''<div class="rotulo">Contenido</div><h2>SECTORES.</h2>
<ul class="indice">{''.join(f'<li><i>{i:02d}</i><span class="t">{e(t)}<small>{e(INDUSTRIAS[k])}</small></span><span class="c">{n} productos</span><span class="dur">pág. {pg}</span></li>' for i, (k, t, n, pg) in enumerate(indice, 1))}</ul>
<div class="nota" style="margin-top:14px"><span><b>Cómo cotizar.</b> Anotá el producto y la marca de este catálogo y mandanos la lista con cantidades por WhatsApp o desde masherrferreteria.com.ar/empresas. Respondemos con disponibilidad y cotización. Si no está en el catálogo, lo conseguimos o te proponemos una alternativa.</span></div>'''))
for i, (cab, cuerpo) in enumerate(hojas, 3):
    pags.append(pagina(i, cab, cuerpo))
pags.append(pagina(TOTAL, 'Contacto', '''<div class="rotulo">Contacto</div><h2>PEDÍ TU COTIZACIÓN.</h2>
<div class="ficha2">
  <div><b>WhatsApp de ventas</b>11 3182-6166</div><div><b>Teléfono</b>011 4752-5210</div>
  <div><b>Pedidos para empresas</b>masherrferreteria.com.ar/empresas</div>
  <div><b>Local</b>Calle 38 (ex Hipólito Yrigoyen) 4335, Villa Lynch, San Martín, Buenos Aires</div>
  <div><b>Horario</b>Lunes a viernes de 8 a 12 y de 14 a 17 · Sábados de 8 a 12:30</div></div>
<p class="ayuda" style="margin-top:14px">Catálogo sin precios. Imágenes ilustrativas. Disponibilidad y precio se confirman en cada cotización.</p>'''))

CSS = (AQUI / 'estilo.css').read_text() + '''
.sect { border-bottom: 2px solid var(--negro); padding-bottom: 6px; margin-bottom: 10px; }
.sect h2 { margin: 2px 0 4px; } .sect .baj { font-size: 15px; line-height: 1.4; color: #3A4052; }
.sect .ind { font-size: 13.5px; margin-top: 4px; color: #3A4052; } .sect .ind b { color: var(--azul); }
.sect2 { font-family: "Cond"; font-size: 18px; text-transform: uppercase; border-bottom: 2px solid var(--negro); padding-bottom: 6px; margin-bottom: 12px; }
.sect2 span { font-family: "Sans"; font-size: 13px; text-transform: none; color: #5A6072; }
.grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 9px 10px; }
.grid figure { margin: 0; break-inside: avoid; }
.grid img { width: 100%; aspect-ratio: 1; object-fit: cover; display: block; border: 1px solid var(--linea); }
.grid figcaption { font-size: 10.5px; line-height: 1.28; color: #1C2030; margin-top: 4px; height: 4.1em; overflow: hidden; }
.grid figcaption b { display: block; font-family: "Cond"; font-size: 11px; color: var(--azul); text-transform: uppercase; letter-spacing: .04em; }
.indice .t small { display: block; font-family: "Sans"; font-weight: normal; font-size: 12px; color: #5A6072; margin-top: 2px; }
.indice .c { width: 110px; } .indice .dur { font-family: "Cond"; color: var(--azul); width: 64px; text-align: right; }
.ficha2 { display: grid; gap: 8px; margin-top: 8px; }
.ficha2 div { background: var(--gris); padding: 12px 14px; font-size: 16px; line-height: 1.4; }
.ficha2 b { display: block; font-family: "Cond"; color: var(--azul); font-size: 13px; letter-spacing: .08em; text-transform: uppercase; }
'''
(AQUI / 'catalogo_sectores.html').write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Masherr · Catálogo por sectores</title><style>{CSS}</style></head><body>{"".join(pags)}</body></html>')
print(TOTAL, 'páginas ·', len(prods), 'productos ·', {k: len(v) for k, v in grupos.items()})
