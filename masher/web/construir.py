"""Genera el sitio estático de Masherr en ./sitio a partir del catálogo y de config.json.

Uso: python3 construir.py
Entradas: catalogo/snapshot_tiendanube.json (o un CSV convertido al mismo formato), config.json,
          ../catalogo/productos.json (solo para la lista de marcas conocidas).
Salidas: sitio/index.html, sitio/tienda/, sitio/producto/<slug>/, sitio/carrito/, sitio/empresas/,
         sitio/nosotros/, sitio/404.html, sitio/data/productos.json, sitio/assets/js/config.js, sitemap.
"""
import html, json, os, re, shutil, unicodedata
from pathlib import Path

AQUI = Path(__file__).parent
SITIO = AQUI / 'sitio'
CFG = json.load(open(AQUI / 'config.json'))
SNAP = json.load(open(AQUI / 'catalogo' / 'snapshot_tiendanube.json'))
MARCAS_PDF = json.load(open(AQUI.parent / 'catalogo' / 'productos.json'))
e = lambda s: html.escape(str(s or ''), quote=True)

def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', (s or '').lower()) if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^a-z0-9]+', ' ', s).strip()

def precio(n):
    return '$' + f'{round(n):,}'.replace(',', '.')

# ---------------------------------------------------------------- Catálogo
CATEGORIAS = [
    ('herramientas-electricas', 'Herramientas eléctricas', 'Taladros, amoladoras, sierras, rotomartillos y más'),
    ('inalambricas', 'Inalámbricas a batería', 'Taladros, atornilladores y llaves de impacto'),
    ('herramientas-manuales', 'Herramientas manuales', 'Llaves, pinzas, destornilladores y sets'),
    ('medicion', 'Medición y nivelación', 'Niveles, cintas y medidores láser'),
    ('accesorios', 'Discos, brocas y puntas', 'Corte, perforación y atornillado'),
    ('maquinas', 'Soldadura y compresores', 'Soldadoras, compresores y máquinas'),
    ('agua-jardin', 'Agua, limpieza y jardín', 'Bombas, hidrolavadoras, aspiradoras'),
    ('adhesivos', 'Adhesivos y selladores', 'Adhesivos de contacto, colas y espumas'),
    ('almacenamiento', 'Cajas y almacenamiento', 'Cajas, bolsos y sistemas modulares'),
    ('seguridad', 'Seguridad industrial', 'Guantes, cascos, calzado y protección'),
    ('fijaciones', 'Fijaciones y bulonería', 'Tornillos, bulones, tarugos y anclajes'),
    ('ferreteria', 'Ferretería industrial', 'Candados, cerraduras, ruedas, lubricantes y más'),
    ('otros', 'Otros productos', 'Escaleras, calefacción y más'),
]
POR_CRUMB = {
    'herramientas electricas': 'herramientas-electricas', 'inalambricas a bateria': 'inalambricas',
    'herramientas manuales': 'herramientas-manuales', 'de medicion': 'medicion', 'cajas de herramientas': 'almacenamiento',
    'bolsos': 'almacenamiento', 'puntas y adaptadores': 'accesorios', 'discos de corte': 'accesorios', 'mechas brocas': 'accesorios',
    'cinceles': 'accesorios', 'maquinas': 'maquinas', 'agua limpieza': 'agua-jardin', 'jardin': 'agua-jardin',
    'adhesivos y selladores': 'adhesivos', 'espumas': 'adhesivos', 'escaleras': 'otros', 'equipos de pintar': 'otros',
    'calefactor': 'otros', 'muebles para el hogar': 'otros',
}
PALABRAS = [  # para productos cargados solo en "Productos", "Ofertas" o "Herramientas"
    ('inalambricas', ['inalambric', 'bateria', 'one power']),
    ('maquinas', ['soldadora', 'compresor', 'electrodo', 'alambre mig', 'hormigonera']),
    ('accesorios', ['disco', 'broca', 'mecha', 'punta', 'copa', 'cincel', 'adaptador']),
    ('medicion', ['nivel', 'cinta metrica', 'medidor', 'escuadra']),
    ('agua-jardin', ['bomba', 'hidrolavadora', 'aspiradora', 'cesped', 'bordeadora', 'sopladora', 'manguera']),
    ('adhesivos', ['adhesivo', 'espuma', 'cola ', 'sellador', 'diluyente']),
    ('almacenamiento', ['caja de herramientas', 'bolso', 'packout', 'carro de herramientas']),
    ('herramientas-electricas', ['taladro', 'amoladora', 'sierra', 'rotomartillo', 'lijadora', 'cepillo', 'minitorno', 'mini torno', 'pistola de calor', 'atornillador', 'fresadora', 'lustra', 'termofusora']),
    ('herramientas-manuales', ['llave', 'pinza', 'destornillador', 'juego', 'set ', 'alicate', 'martillo', 'morsa', 'remachadora', 'crimpeadora', 'lima']),
]

def categoria(p):
    crumbs = [norm(c) for c in (p['categorias'] or [])]
    for c in reversed(crumbs):
        if c in POR_CRUMB: return POR_CRUMB[c]
    n = norm(p['nombre'])
    for slug, kws in PALABRAS:
        if any(k in n for k in kws): return slug
    return 'otros'

MARCAS = sorted({re.sub(r'\s*\(.*\)$', '', x['marca']) for x in MARCAS_PDF} | {'Aliafor', 'Venturo', 'Milwaukee', 'Makita', 'Gamma', 'Einhell'}, key=len, reverse=True)
def marca(nombre):
    n = ' ' + norm(nombre) + ' '
    for m in MARCAS:
        if ' ' + norm(m) + ' ' in n: return m
    return None

import urllib.request
FOTOS = SITIO / 'img' / 'productos'
def base_img(u, slug, i):
    """Descarga la foto (480 y 1024 px) una sola vez y devuelve la ruta local sin sufijo."""
    remoto = re.sub(r'-\d+-\d+\.webp$', '', u)
    local = f'img/productos/{slug}-{i}'
    for suf in ('-480-0.webp', '-1024-1024.webp'):
        dest = SITIO / (local + suf)
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            req = urllib.request.Request(remoto + suf, headers={'User-Agent': 'Mozilla/5.0 (compatible; sitio-masherr/1.0)'})
            dest.write_bytes(urllib.request.urlopen(req, timeout=40).read())
    return local

def resumen(t, n=160):
    t = re.sub(r'\s+', ' ', t or '').strip()
    if len(t) <= n: return t
    return t[:n].rsplit(' ', 1)[0].rstrip(',;:') + '…'

productos = []
for p in SNAP['productos']:
    vs = [{
        'id': v['id'], 'sku': v['sku'], 'nombre': ' / '.join(v['opciones'] or []) or None,
        'precio': v['precio'], 'stock': v['stock'],
        'disponible': bool(v['disponible']) and (v['stock'] is None or v['stock'] > 0) and bool(v['precio']),
    } for v in p['variantes']]
    if not vs: continue
    cat = categoria(p)
    sub = (p['categorias'] or [None])[-1] if p['categorias'] and len(p['categorias']) > 1 else None
    productos.append({
        'id': p['id_tiendanube'], 'slug': p['slug'], 'nombre': p['nombre'], 'marca': p['marca'] or marca(p['nombre']),
        'cat': cat, 'catNombre': next(c[1] for c in CATEGORIAS if c[0] == cat), 'sub': sub,
        'precio': min(v['precio'] for v in vs if v['precio']), 'imgs': [base_img(u, p['slug'], i) for i, u in enumerate(p['imagenes'])],
        'disponible': any(v['disponible'] for v in vs), 'variantes': vs,
        '_desc': p['descripcion'] or '', '_peso': p['peso_kg'], '_url_tn': p['url'],
    })
# Fuente de verdad: la planilla de Google (si está configurada). Si no se puede leer, se usa la última copia.
import sys
sys.path.insert(0, str(AQUI / 'planilla'))
from planilla import desde_planilla
FUENTE = os.environ.get('PLANILLA_CSV') or (f"https://docs.google.com/spreadsheets/d/{CFG['planilla_id']}/export?format=csv" if CFG.get('planilla_id') else '')
# Segunda planilla (catálogo ampliado): se suma a la principal con las mismas columnas.
if FUENTE and not os.environ.get('PLANILLA_CSV'):
    # Catálogo ampliado: la planilla de Google si está compartida; si no, la copia guardada en planilla/catalogo_ampliado.csv
    _amp = f"https://docs.google.com/spreadsheets/d/{CFG['planilla_ampliada_id']}/export?format=csv" if CFG.get('planilla_ampliada_id') else ''
    _local = str(AQUI / 'planilla' / 'catalogo_ampliado.csv')
    FUENTE = [FUENTE, (_amp, _local) if _amp else _local]
    # Consumibles e insumos (lista armada con Masherr): planilla/consumibles.csv
    if (AQUI / 'planilla' / 'consumibles.csv').exists(): FUENTE.append(str(AQUI / 'planilla' / 'consumibles.csv'))
elif '|' in FUENTE:  # pruebas locales: PLANILLA_CSV="principal.csv|ampliada.csv"
    FUENTE = FUENTE.split('|')
if FUENTE:
    try:
        productos = desde_planilla(FUENTE, productos, CATEGORIAS, lambda n: categoria({'categorias': None, 'nombre': n}), marca, SITIO)
        print(f'Planilla leída: {len(productos)} productos publicados')
    except Exception as ex:
        print(f'  ! No se pudo leer la planilla ({ex}). Se publica con los datos anteriores.', file=sys.stderr)
# Fotos reales del local (planilla/fotos_reales.json): "agregar_a" suma esas fotos a productos que ya tienen foto.
try:
    from planilla import norm as _norm
    _REALES = json.loads((AQUI / 'planilla' / 'fotos_reales.json').read_text(encoding='utf-8'))
    _fotos = lambda d: [f"img/productos/real-{d['slug']}-{i}" for i in range(len(d['fotos']))]
    _destinos = {_norm(n): _fotos(d) for d in _REALES.values() for n in d.get('agregar_a', [])}
    _reemplazos = {_norm(n): _fotos(d) for d in _REALES.values() for n in d.get('reemplazar_en', [])}  # la foto actual no es de ese modelo
    for p in productos:
        extra = _destinos.get(_norm(p['nombre']))
        if extra: p['imgs'] = p['imgs'] + [b for b in extra if b not in p['imgs']]
        if _norm(p['nombre']) in _reemplazos: p['imgs'] = _reemplazos[_norm(p['nombre'])]
except FileNotFoundError:
    pass
# Precios ocultos: la web no publica valores y la disponibilidad depende solo del stock (se cotiza por WhatsApp).
MP = CFG.get('mostrar_precios', True)
if not MP:
    for p in productos:
        for v in p['variantes']:
            v['disponible'] = v['stock'] is None or v['stock'] > 0
            v['precio'] = None
        p['precio'] = None
        p['disponible'] = any(v['disponible'] for v in p['variantes'])

# Fotos con marco Masherr (img/marca/…): se generan una sola vez por foto; si algo falla se usa la original.
try:
    from marco import generar as _marco
except Exception:
    _marco = None
_nuevas = 0
for p in productos:
    fotos = []
    for b in p['imgs']:
        dst = 'img/marca/' + b.rsplit('/', 1)[-1]
        if not (SITIO / (dst + '-480-0.webp')).exists():
            try:
                _marco(SITIO / (b + '-1024-1024.webp'), SITIO / dst, SITIO / 'assets/img/masher-logo-azul.webp'); _nuevas += 1
            except Exception as ex:
                print(f'  ! Sin marco para {b}: {ex}', file=sys.stderr); dst = b
        fotos.append(dst)
    p['imgs'] = fotos
if _nuevas: print(f'Fotos con marco nuevas: {_nuevas}')
# Productos todavía sin foto: imagen de marca "foto próximamente" (no se indexa como foto del producto).
for p in productos:
    p['_sinfoto'] = not p['imgs']
    if not p['imgs']: p['imgs'] = ['img/marca/sin-foto']
# "ocultar_sin_foto": true -> los productos sin foto no se publican (vuelven solos cuando tengan foto).
if CFG.get('ocultar_sin_foto'):
    _ocultos = sum(1 for p in productos if p['_sinfoto'])
    productos = [p for p in productos if not p['_sinfoto']]
    if _ocultos: print(f'Ocultos por no tener foto: {_ocultos}')
# Categorías con pocos productos (con foto) no se muestran: sus productos pasan a "Otros productos" hasta llegar al mínimo.
_MIN = CFG.get('min_productos_categoria', 0)
if _MIN:
    from collections import Counter as _C
    _n = _C(p['cat'] for p in productos)
    _chicas = {c for c, k in _n.items() if k < _MIN and c != 'otros'}
    for p in productos:
        if p['cat'] in _chicas:
            p['cat'], p['catNombre'], p['sub'] = 'otros', next(c[1] for c in CATEGORIAS if c[0] == 'otros'), None
    if _chicas: print(f'Categorías ocultas por tener menos de {_MIN} productos: {", ".join(sorted(_chicas))}')

# Orden de "Relevancia": rubros principales primero y, dentro de cada rubro, los productos más buscados.
ORDEN_CAT = ['herramientas-electricas', 'inalambricas', 'maquinas', 'medicion', 'accesorios', 'agua-jardin', 'herramientas-manuales', 'almacenamiento', 'adhesivos', 'seguridad', 'fijaciones', 'ferreteria', 'otros']
CLAVES = {'herramientas-electricas': ['amoladora', 'taladro', 'rotomartillo', 'sierra', 'atornillador', 'lijadora'], 'inalambricas': ['taladro', 'amoladora', 'atornillador'],
          'maquinas': ['soldadora', 'compresor', 'mascara'], 'medicion': ['cinta', 'nivel laser', 'medidor', 'nivel'], 'accesorios': ['disco', 'juego de mechas', 'mecha', 'broca', 'copa'],
          'agua-jardin': ['hidrolavadora', 'aspiradora', 'bomba'], 'herramientas-manuales': ['juego', 'set', 'pinza', 'llave'], 'almacenamiento': ['caja', 'bolso', 'carro'],
          'adhesivos': ['adhesivo', 'espuma'], 'otros': ['escalera']}
MARCAS_TOP_ORDEN = ['DeWalt', 'Bosch', 'Milwaukee', 'Stanley', 'Karcher', 'Makita', 'Black+Decker', 'Bahco', 'Emtop', 'Nebraska', 'Pegaso']
def _puntaje(p):
    n = norm(p['nombre']); ks = CLAVES.get(p['cat'], [])
    kw = next((i for i, k in enumerate(ks) if k in n), len(ks))
    mk = MARCAS_TOP_ORDEN.index(p['marca']) if p['marca'] in MARCAS_TOP_ORDEN else len(MARCAS_TOP_ORDEN)
    return (ORDEN_CAT.index(p['cat']) if p['cat'] in ORDEN_CAT else 99, not p['disponible'], p.get('_sinfoto', False), any(t in (p['imgs'][0] if p['imgs'] else '') for t in ('/placa-', '/consumible-')), kw, mk, n)
productos.sort(key=_puntaje)
cats_usadas = [c for c in CATEGORIAS if any(p['cat'] == c[0] for p in productos)]

# ---------------------------------------------------------------- Plantillas
SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="i-buscar" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/></symbol>
<symbol id="i-carrito" viewBox="0 0 24 24"><path d="M3 4h2l2.4 11.2a1 1 0 0 0 1 .8h9.2a1 1 0 0 0 1-.8L21 8H6.2"/><circle cx="9" cy="20" r="1.4"/><circle cx="18" cy="20" r="1.4"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-cerrar" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6 6 18"/></symbol>
<symbol id="i-mas" viewBox="0 0 24 24"><path d="M12 5v14M5 12h14"/></symbol>
<symbol id="i-menos" viewBox="0 0 24 24"><path d="M5 12h14"/></symbol>
<symbol id="i-papelera" viewBox="0 0 24 24"><path d="M4 7h16M9 7V4h6v3M6 7l1 13h10l1-13"/></symbol>
<symbol id="i-flecha" viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></symbol>
<symbol id="i-anterior" viewBox="0 0 24 24"><path d="M15 6l-6 6 6 6"/></symbol>
<symbol id="i-siguiente" viewBox="0 0 24 24"><path d="M9 6l6 6-6 6"/></symbol>
<symbol id="i-filtro" viewBox="0 0 24 24"><path d="M4 6h16M7 12h10M10 18h4"/></symbol>
<symbol id="i-lupa" viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21M11 8v6M8 11h6"/></symbol>
<symbol id="i-ubicacion" viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-12a7 7 0 0 1 14 0c0 5.8-7 12-7 12z"/><circle cx="12" cy="9" r="2.5"/></symbol>
<symbol id="i-telefono" viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></symbol>
<symbol id="i-info" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 11v5M12 8h.01"/></symbol>
<symbol id="i-whatsapp" viewBox="0 0 24 24"><path d="M3.5 20.5l1.4-4.2A8.5 8.5 0 1 1 8 19.3z"/><path d="M9 8.6c.2 2.9 2.6 5.4 5.6 6l1.3-1.4-2-1.1-1 .7c-.9-.4-2-1.5-2.4-2.4l.7-1-1-2z"/></symbol>
<symbol id="i-instagram" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><path d="M17.5 6.5h.01"/></symbol>
<symbol id="i-facebook" viewBox="0 0 24 24"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8z"/></symbol>
<symbol id="i-linkedin" viewBox="0 0 24 24"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M8 10v7M8 7v.01M12 17v-4a2 2 0 0 1 4 0v4M12 10v7"/></symbol>
<symbol id="i-tiktok" viewBox="0 0 24 24"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.5 2.6 2.4 4.5 5 4.8"/></symbol>
<symbol id="i-grupo" viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><circle cx="17" cy="9" r="2.6"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/></symbol>
<symbol id="i-usuario" viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21c0-4.4 3.6-8 8-8s8 3.6 8 8"/></symbol>
<symbol id="i-corazon" viewBox="0 0 24 24"><path d="M12 20s-7.5-4.6-9.2-9.4C1.7 7.4 3.9 4.5 7 4.5c2 0 3.4 1.2 5 3 1.6-1.8 3-3 5-3 3.1 0 5.3 2.9 4.2 6.1C19.5 15.4 12 20 12 20z"/></symbol>
<symbol id="i-tienda" viewBox="0 0 24 24"><path d="M3 9l1.5-5h15L21 9M3 9h18M3 9v2a3 3 0 0 0 6 0 3 3 0 0 0 6 0 3 3 0 0 0 6 0V9M5 13v8h14v-8M10 21v-5h4v5"/></symbol>
<symbol id="i-escudo" viewBox="0 0 24 24"><path d="M12 3l8 3v6c0 4.5-3.4 8.3-8 9-4.6-.7-8-4.5-8-9V6z"/><path d="M8.5 12l2.5 2.5 4.5-5"/></symbol>
<symbol id="i-estrella" viewBox="0 0 24 24"><path d="M12 3l2.8 5.8 6.2.9-4.5 4.4 1 6.3L12 17.4 6.5 20.4l1-6.3L3 9.7l6.2-.9z"/></symbol>
<symbol id="i-pedido" viewBox="0 0 24 24"><path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 12h7M9 16h7"/></symbol>
<symbol id="i-empresa" viewBox="0 0 24 24"><path d="M3 21h18M5 21V9l5-3v15M10 21V4l9 4v13M14 10h2M14 14h2M7 12h1M7 16h1"/></symbol>
</svg>"""

def ic(i):
    return f'<svg class="icono" aria-hidden="true" focusable="false"><use href="#i-{i}"></use></svg>'

REDES = [('instagram', 'Instagram'), ('tiktok', 'TikTok'), ('linkedin', 'LinkedIn'), ('facebook', 'Facebook')]
redes_activas = [(k, n, CFG['redes'][k]) for k, n in REDES if CFG['redes'].get(k, {}).get('url')]

import datetime
GENERADO = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d %H:%M UTC')

# Medición: Google Tag Manager (GTM-…) y/o etiqueta de Google directa (GA4 G-… y Google Ads AW-…).
_ids = [CFG.get('gtm_id'), CFG.get('ga4_id'), CFG.get('google_ads_id')]
GTM = next((i for i in _ids if i and i.startswith('GTM-')), '')
TAGS = [i for i in _ids if i and (i.startswith('G-') or i.startswith('AW-'))]
MED_HEAD = ('<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}</script>'
            + (f"<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s);j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','{GTM}');</script>" if GTM else '')
            + (f'<script async src="https://www.googletagmanager.com/gtag/js?id={TAGS[0]}"></script><script>gtag("js",new Date());' + ''.join(f'gtag("config","{i}");' for i in TAGS) + '</script>' if TAGS else ''))
MED_BODY = f'<noscript><iframe src="https://www.googletagmanager.com/ns.html?id={GTM}" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>' if GTM else ''
MEDICION = ''

def pagina(ruta, titulo, desc, cuerpo, actual='', jsonld=None, scripts=(), indexar=True, imagen=None, tipo='website'):
    prof = ruta.count('/')
    r = '../' * prof
    canon = (CFG['dominio'].rstrip('/') + '/' + ruta.replace('index.html', '')) if CFG['dominio'] else ''
    nav = [('', 'Inicio'), ('tienda/', 'Tienda'), ('empresas/', 'Empresas'), ('nosotros/', 'Nosotros')]
    navhtml = lambda: ''.join(f'<a href="{r}{h}"{" aria-current=\"page\"" if actual == h else ""}>{t}</a>' for h, t in nav)
    base_abs = (CFG['dominio'].rstrip('/') + '/') if CFG['dominio'] else r
    og_img = base_abs + (imagen or 'assets/img/compartir.jpg')
    ld = f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ''
    redes_pie = ''.join(f'<a href="{e(x["url"])}" target="_blank" rel="noopener" aria-label="{n}">{ic(k)}</a>' for k, n, x in redes_activas)
    doc = f"""<!doctype html>
<html lang="es-AR" data-root="{r}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(titulo)}</title>
<meta name="description" content="{e(desc)}">
{'' if indexar else '<meta name="robots" content="noindex">'}
{f'<link rel="canonical" href="{e(canon)}">' if canon else ''}
<meta property="og:site_name" content="Masherr">
<meta property="og:type" content="{tipo}">
<meta property="og:title" content="{e(titulo)}">
{f'<meta property="og:url" content="{e(canon)}">' if canon else ''}
<meta property="og:image" content="{e(og_img)}">
<meta property="og:image:alt" content="Masherr máquinas - herramientas">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{e(og_img)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:locale" content="es_AR">
<meta name="theme-color" content="#08090B">
<meta name="generado" content="{GENERADO}">
{f'<meta name="google-site-verification" content="{e(CFG["google_site_verification"])}">' if CFG.get('google_site_verification') else ''}
<link rel="icon" href="{r}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{r}manifest.webmanifest">
<link rel="preload" href="{r}assets/fonts/DejaVuSansCondensed-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/estilos.css">
{MED_HEAD}
{ld}
</head>
<body>
{MED_BODY}
{SPRITE}
<a class="saltar" href="#contenido">Saltar al contenido</a>
<div class="topbar"><div class="contenedor topbar-fila">
  <a href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">{ic('whatsapp')}Pedidos por WhatsApp <b>{e(CFG['whatsapp_visible'])}</b></a>
  <span class="tb-2">{ic('tienda')}Retiro en el local · Villa Lynch, San Martín</span>
  {f'<a class="tb-3" href="{r}comunidad/">{ic("grupo")}Comunidad Masherr: descuentos, promos y rifas <u>Sumate</u></a>' if COM.get('url') else ''}
</div></div>
<header class="cabecera">
  <div class="contenedor cab-fila">
    <button class="icono-boton solo-movil" type="button" data-menu aria-expanded="false" aria-controls="menu-movil">{ic('menu')}<span class="sr">Abrir menú</span></button>
    <a class="marca-logo" href="{r}" aria-label="Masherr, ir al inicio"><img src="{r}assets/img/masher-logo-azul.webp" alt="Masherr máquinas - herramientas" width="473" height="97"></a>
    <form class="cab-buscar" action="{r}tienda/" role="search"><div class="buscador"><label class="sr" for="q-cab">Buscar productos</label>
      <input id="q-cab" name="q" type="search" placeholder="Buscá productos, marcas o categorías" autocomplete="off"><button type="submit" aria-label="Buscar">{ic('buscar')}</button></div></form>
    <div class="cab-acciones">
      <a class="cab-accion" href="{r}cuenta/">{ic('usuario')}<span class="solo-escritorio"><small data-hola>Ingresá</small>Mi cuenta</span></a>
      <a class="cab-accion" href="{r}cuenta/#favoritos" aria-label="Favoritos">{ic('corazon')}<span class="burbuja" data-fav-burbuja hidden>0</span></a>
      <a class="cab-accion" href="{r}carrito/" data-carrito-label aria-label="Carrito">{ic('carrito')}<span class="burbuja" data-burbuja hidden>0</span><span class="solo-escritorio"><small>Tu</small>Pedido</span></a>
    </div>
  </div>
  <div class="contenedor cab-buscar-movil"><form action="{r}tienda/" role="search"><div class="buscador"><label class="sr" for="q-movil">Buscar productos</label>
    <input id="q-movil" name="q" type="search" placeholder="Buscá productos o marcas" autocomplete="off"><button type="submit" aria-label="Buscar">{ic('buscar')}</button></div></form></div>
  <nav class="nav-cat" aria-label="Categorías"><div class="contenedor nav-fila">
    <div class="megamenu"><button class="mm-boton" type="button" aria-expanded="false" data-mm>{ic('menu')}Categorías</button>
      <div class="mm-panel"><ul>{''.join(f'<li><a href="{r}categoria/{c[0]}/"><b>{e(c[1])}</b><span>{e(c[2])}</span></a></li>' for c in cats_usadas)}<li><a href="{r}consumibles/"><b>Consumibles e insumos</b><span>Electrodos, abrasivos, bulonería, selladores</span></a></li></ul>
      <a class="mm-todo" href="{r}tienda/">Ver toda la tienda {ic('flecha')}</a></div></div>
    <div class="nav-links">{''.join(f'<a href="{r}categoria/{c[0]}/">{e(c[1])}</a>' for c in [x for x in cats_usadas if x[0] in ('herramientas-electricas', 'maquinas', 'medicion', 'accesorios')])}</div>
    <div class="nav-der"><a href="{r}empresas/"{' aria-current="page"' if actual == 'empresas/' else ''}>{ic('empresa')}Empresas</a><a href="{r}nosotros/"{' aria-current="page"' if actual == 'nosotros/' else ''}>Nosotros</a></div>
  </div></nav>
  <nav id="menu-movil" class="menu-movil" aria-label="Menú"><div class="contenedor">
    <p class="mm-titulo">Categorías</p>{''.join(f'<a href="{r}categoria/{c[0]}/">{e(c[1])}</a>' for c in cats_usadas)}<a href="{r}consumibles/">Consumibles e insumos</a>
    <p class="mm-titulo">Masherr</p><a href="{r}tienda/">Toda la tienda</a><a href="{r}cuenta/">Mi cuenta</a><a href="{r}empresas/">Empresas</a><a href="{r}nosotros/">Nosotros</a><a href="{r}comunidad/">Comunidad</a><a href="#contacto">Contacto</a>
  </div></nav>
</header>
<main id="contenido">
{cuerpo}
</main>
<footer class="pie" id="contacto">
  <div class="pie-cta"><div class="contenedor pie-cta-fila">
    <div><b>¿No encontrás lo que buscás?</b><span>Escribinos: lo conseguimos o te recomendamos una alternativa.</span></div>
    <a class="boton wa" href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">{ic('whatsapp')}Escribinos por WhatsApp</a>
  </div></div>
  <div class="contenedor">
    <div class="pie-grid">
      <div class="pie-marca">
        <a class="logo-bloque" href="{r}"><img src="{r}assets/img/masher-logo-blanco.webp" alt="Masherr máquinas - herramientas" width="473" height="97" loading="lazy"></a>
        <p>Ferretería industrial en Villa Lynch, San Martín. Herramientas, máquinas e insumos para industria, talleres, mantenimiento, obra y hogar.</p>
        <div class="redes-pie">{redes_pie}</div>
      </div>
      <div><h2>Categorías</h2><ul>{''.join(f'<li><a href="{r}categoria/{c[0]}/">{e(c[1])}</a></li>' for c in cats_usadas[:7])}</ul></div>
      <div><h2>Comprar</h2><ul>
        <li><a href="{r}tienda/">Tienda</a></li><li><a href="{r}cuenta/">Mi cuenta</a></li><li><a href="{r}carrito/">Mi pedido</a></li>
        <li><a href="{r}empresas/">Pedidos para empresas</a></li><li><a href="{r}nosotros/#como-comprar">Cómo comprar</a></li>
        {f'<li><a href="{r}comunidad/">Comunidad Masherr</a></li>' if COM.get('url') else ''}<li><a href="{r}ferreteria-san-martin/">Ferretería en San Martín</a></li></ul></div>
      <div><h2>Contacto</h2><ul class="pie-contacto">
        <li>{ic('ubicacion')}<a href="{e(CFG['mapa'])}" target="_blank" rel="noopener">{e(CFG['direccion'])}<br>{e(CFG['localidad'])}</a></li>
        <li>{ic('whatsapp')}<a href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">{e(CFG['whatsapp_visible'])}</a></li>
        <li>{ic('telefono')}<a href="tel:+541147525210">{e(CFG['telefono'])}</a></li>
        {f'<li>{ic("info")}<span>{e(CFG["horarios"])}</span></li>' if CFG['horarios'] else ''}</ul></div>
    </div>
    <div class="pie-legal"><span>© Ferretería Industrial Masherr</span><span>{f"Precios en pesos argentinos, publicados al {e(CFG['fecha_precios'])}. Se confirman por WhatsApp antes de cobrar." if MP else 'Consultá precios y stock por WhatsApp: te cotizamos al momento.'}</span></div>
  </div>
</footer>
<a class="wa-flotante" href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener" aria-label="Escribinos por WhatsApp">{ic('whatsapp')}</a>
<script src="{r}assets/js/config.js"></script>
{MEDICION}<script src="{r}assets/js/app.js"></script>
<script src="{r}assets/js/auth.js"></script>
{''.join(f'<script src="{r}assets/js/{s}"></script>' for s in scripts)}
</body>
</html>
"""
    destino = SITIO / ruta
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(re.sub(r'\n\s*\n', '\n', doc))

def og_producto(base):
    """JPG 1200x630 con la foto centrada sobre blanco, para previsualizar en WhatsApp y redes (no aceptan bien webp)."""
    destino = SITIO / (base + '-og.jpg')
    if not destino.exists():
        from PIL import Image
        foto = Image.open(SITIO / (base + '-1024-1024.webp')).convert('RGB')
        foto.thumbnail((560, 560))
        lienzo = Image.new('RGB', (1200, 630), (255, 255, 255))
        lienzo.paste(foto, ((1200 - foto.width) // 2, (630 - foto.height) // 2))
        lienzo.save(destino, quality=85, optimize=True)
    return base + '-og.jpg'

def tarjeta(p, r):
    v = p['variantes'][0]
    img = f'<img src="{r}{p["imgs"][0]}-480-0.webp" alt="" width="480" height="480" loading="lazy" decoding="async">' if p['imgs'] else ''
    if not p['disponible']:
        boton = '<button class="boton agregar" type="button" disabled>Sin stock</button>'
    elif len(p['variantes']) > 1:
        boton = f'<a class="boton secundario agregar" href="{r}producto/{p["slug"]}/">Elegir opción</a>'
    else:
        boton = f'<button class="boton agregar" type="button" data-agregar="{v["id"]}" data-nombre="{e(p["nombre"])}">{ic("carrito")}Agregar</button>'
    consulta = __import__('urllib.parse').parse.quote(f'Hola Masherr, quiero consultar por: {p["nombre"]}.')
    return f"""<article class="tarjeta"><div class="foto">{img}<button class="fav" type="button" data-fav="{p['id']}" aria-pressed="false" aria-label="Guardar {e(p['nombre'])} en favoritos">{ic('corazon')}</button>
      {'' if p['disponible'] else '<span class="sello">Sin stock</span>'}</div><div class="cuerpo">
      {f'<span class="marca">{e(p["marca"])}</span>' if p['marca'] else ''}
      <h3><a href="{r}producto/{p['slug']}/">{e(p['nombre'])}</a></h3>
      <span class="precio{'' if p['precio'] else ' consultar'}">{'<span style="font-size:.6em">desde </span>' if len(p['variantes']) > 1 and p['precio'] else ''}{precio(p['precio']) if p['precio'] else 'Consultá precio'}</span>
      <div class="t-acciones">{boton}<a class="t-wa" href="https://wa.me/{CFG['whatsapp']}?text={consulta}" target="_blank" rel="noopener" aria-label="Consultar por WhatsApp">{ic('whatsapp')}</a></div></div></article>"""

COM = CFG.get('comunidad') or {}
def btn_comunidad(clase='boton wa', texto='Unirme a la comunidad'):
    return f'<a class="{clase}" href="{e(COM['url'])}" target="_blank" rel="noopener" data-evento="unirse_comunidad">{ic('whatsapp')}{texto}</a>'

def bloque_comunidad(r, h='h2', id_t='t-com'):
    if not COM.get('url'): return ''
    return f"""<section class="seccion oscuro banda comunidad" aria-labelledby="{id_t}">
  <div class="rayas" aria-hidden="true"></div>
  <div class="contenedor dos-col">
    <div><p class="rotulo">{ic('grupo')}Comunidad Masherr</p>
      <{h} class="titulo-seccion" id="{id_t}">Sumate a la comunidad.</{h}>
      <p class="bajada">Descuentos, promos, rifas y mucho más. Enterate primero desde nuestro grupo de WhatsApp.</p>
      <p class="com-acciones">{btn_comunidad()}</p>
      <p class="com-nota">Es gratis y podés salir cuando quieras.</p></div>
    <ul class="com-beneficios">
      <li><b>Descuentos</b><span>Beneficios exclusivos para los que están en el grupo.</span></li>
      <li><b>Promos</b><span>Ofertas de la semana y novedades antes que nadie.</span></li>
      <li><b>Rifas</b><span>Sorteos entre los miembros de la comunidad.</span></li>
      <li><b>Y mucho más</b><span>Consejos, lanzamientos y avisos del local.</span></li>
    </ul>
  </div>
</section>"""

def bloque_redes(r):
    tarjetas = ''.join(f"""<li><a class="red" href="{e(x['url'])}" target="_blank" rel="noopener">{ic(k)}<span><b>{n}</b><span>{e(x['usuario'])}</span></span></a></li>"""
                       for k, n, x in redes_activas if k != 'facebook')
    return f"""<section class="seccion suave" aria-labelledby="t-redes">
  <div class="contenedor">
    <div class="cabeza-seccion"><div><p class="rotulo">Redes</p><h2 class="titulo-seccion" id="t-redes">Lo que mostramos en el mostrador, también online.</h2></div>
      <p class="bajada">Demostraciones, comparativas y consejos para elegir bien. Seguinos y escribinos cuando quieras.</p></div>
    <ul class="redes-grid">{tarjetas}</ul>
    <div data-bloque-pubs>
      <div id="publicaciones" class="publicaciones"></div>
      <p class="aviso-terceros">Las publicaciones se cargan desde cada red social solo cuando tocás “Ver publicación”.</p>
    </div>
  </div>
</section>"""

# ---------------------------------------------------------------- Limpiar y copiar
for sub in ['tienda', 'producto', 'categoria', 'carrito', 'empresas', 'nosotros', 'ferreteria-san-martin', 'comunidad', 'cuenta', 'admin', 'consumibles', 'data']:  # img/ se conserva como caché
    shutil.rmtree(SITIO / sub, ignore_errors=True)
(SITIO / 'data').mkdir(parents=True)

publico = [{k: v for k, v in p.items() if not k.startswith('_')} for p in productos]
json.dump({'actualizado': CFG['fecha_precios'], 'categorias': [{'slug': c[0], 'nombre': c[1]} for c in cats_usadas], 'productos': publico},
          open(SITIO / 'data' / 'productos.json', 'w'), ensure_ascii=False, separators=(',', ':'))
cfg_pub = {k: CFG[k] for k in ['whatsapp', 'whatsapp_visible', 'telefono', 'direccion', 'localidad', 'fecha_precios', 'redes', 'publicaciones']}
cfg_pub['mostrar_precios'] = MP
cfg_pub['ads_conversion'] = CFG.get('google_ads_conversion', {})
cfg_pub['gtag'] = bool(TAGS)
cfg_pub['supabase'] = CFG.get('supabase') or {}
(SITIO / 'assets' / 'js' / 'config.js').write_text('window.MASHERR = ' + json.dumps(cfg_pub, ensure_ascii=False, indent=1) + ';\n')

# ---------------------------------------------------------------- Inicio
r = ''
conteo = {c[0]: sum(1 for p in productos if p['cat'] == c[0]) for c in cats_usadas}
destacados = []
for c in cats_usadas:  # uno o dos por categoría, con stock y foto
    destacados += [p for p in productos if p['cat'] == c[0] and p['disponible'] and p['imgs']][:1]
destacados = destacados[:8]
def riel(slug, titulo, r=''):
    cand = [p for p in productos if p['cat'] == slug and p['disponible'] and p['imgs']]
    vistos, lista, resto = set(), [], []
    for p in cand:
        tipo = ' '.join(norm(p['nombre']).split()[:2])
        (resto if tipo in vistos else lista).append(p); vistos.add(tipo)
    lista = (lista + resto)[:12]
    if len(lista) < 4: return ''
    return f"""<section class="seccion-riel" aria-labelledby="t-{slug}"><div class="contenedor">
  <div class="cabeza-riel"><h2 id="t-{slug}">{e(titulo)}</h2><a href="{r}categoria/{slug}/">Ver todo {ic('flecha')}</a>
    <div class="riel-nav"><button type="button" data-riel="-1" aria-label="Anteriores">{ic('anterior')}</button><button type="button" data-riel="1" aria-label="Siguientes">{ic('siguiente')}</button></div></div>
  <ul class="riel">{''.join(f'<li>{tarjeta(p, r)}</li>' for p in lista)}</ul></div></section>"""

# Consumibles e insumos: los de planilla/consumibles.csv + insumos ya publicados (discos, flap, lubricantes, tarugos, mechas…)
import csv as _csv
_CONS_CSV = AQUI / 'planilla' / 'consumibles.csv'
CONS_NOMBRES = {norm(f['Producto']) for f in _csv.DictReader(open(_CONS_CSV, encoding='utf-8'))} if _CONS_CSV.exists() else set()
_CONS_PAL = ['disco', 'flap', 'electrodo', 'wd-40', 'lubricante', 'tarugo', 'mecha', 'broca', 'puntas', 'anclaje', 'ampolla', 'espuma', 'adhesivo']
def es_consumible(p):
    n = norm(p['nombre'])
    return n in CONS_NOMBRES or any(k in n for k in _CONS_PAL)
consumibles = [p for p in productos if es_consumible(p) and p['imgs'] and not p.get('_sinfoto')]
consumibles.sort(key=lambda p: (norm(p['nombre']) not in CONS_NOMBRES, not p['disponible']))
# ---------------------------------------------------------------- Empresas que confían en Masherr
def _slug(t): return re.sub(r'[^a-z0-9]+', '-', norm(t)).strip('-')
def _iniciales(t):
    ws = [w for w in re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñ]+", t) if w.lower() not in ('de', 'del', 'la', 'sa', 'srl', 'sas', 's', 'a', 'r', 'l')]
    return (ws[0][0] + (ws[1][0] if len(ws) > 1 else ws[0][1:2])).upper() if ws else '·'
def _cliente(c, r):
    sl = _slug(c['nombre']); logo = next((f'img/clientes/{sl}.{x}' for x in ('svg', 'png', 'webp') if (SITIO / 'img' / 'clientes' / f'{sl}.{x}').exists()), None)
    if logo:
        return f'<li class="cli con-logo" title="{e(c["nombre"])}"><div class="cli-logo"><img src="{r}{logo}" alt="{e(c["nombre"])}" loading="lazy"></div><span>{e(c.get("tipo", ""))}</span></li>'
    vis = f'<span class="cli-mono" aria-hidden="true">{_iniciales(c.get("corto") or c["nombre"])}</span>'
    return f'<li class="cli"><div class="cli-vis">{vis}</div><div class="cli-txt"><b>{e(c.get("corto") or c["nombre"])}</b><span>{e(c.get("tipo", ""))}</span></div></li>'
def clientes_html(r='', id_t='t-clientes'):
    cl = CFG.get('clientes') or []
    if len(cl) < 4: return ''
    nf = 1 if len(cl) < 8 else 2 if len(cl) < 30 else 3
    filas = [cl[i::nf] for i in range(nf)]  # reparte alternando para mezclar rubros
    def fila(xs, inv):
        dur = max(30, round(len(xs) * 3.2))  # misma velocidad aunque cambie la cantidad
        st = f' style="--dur:{dur}s"'
        return f'<div class="cli-fila{" inv" if inv else ""}"{st}><ul class="cli-pista">{"".join(_cliente(c, r) for c in xs)}</ul><ul class="cli-pista" aria-hidden="true">{"".join(_cliente(c, r) for c in xs)}</ul></div>'
    tipos = [t for t in ['Industria', 'Sector público', 'Construcción', 'Automotor', 'Comercio', 'Logística', 'Ingeniería', 'Educación', 'Tecnología', 'Institución'] if any(c.get('tipo') == t for c in cl)]
    return f"""<section class="seccion clientes-sec oscuro" aria-labelledby="{id_t}"><div class="rayas" aria-hidden="true"></div><div class="contenedor">
  <div class="cli-cab"><div><p class="rotulo">Clientes</p><h2 class="titulo-seccion" id="{id_t}">Empresas e instituciones que ya confían en nosotros.</h2></div>
    <div class="cli-datos"><div><b>{len(cl)}+</b><span>empresas e instituciones</span></div><div><b>Nación y Provincia</b><span>proveedores del Estado</span></div></div></div>
  <ul class="cli-tipos">{''.join(f'<li>{e(t)}</li>' for t in tipos)}</ul>
</div>
<div class="cli-marquesina" role="list" aria-label="Empresas que confían en Masherr">{''.join(fila(f, k % 2 == 1) for k, f in enumerate(filas))}</div></section>"""

def riel_consumibles(r=''):
    vistos, lista, resto = set(), [], []
    for p in consumibles:
        clave = p['imgs'][0]  # una tarjeta por familia/foto primero
        (resto if clave in vistos else lista).append(p); vistos.add(clave)
    lista = (lista + resto)[:14]
    if len(lista) < 4: return ''
    return f"""<section class="seccion-riel consumibles-riel" aria-labelledby="t-consumibles"><div class="contenedor">
  <div class="cabeza-riel"><h2 id="t-consumibles">Consumibles e insumos</h2><a href="{r}consumibles/">Ver todos {ic('flecha')}</a>
    <div class="riel-nav"><button type="button" data-riel="-1" aria-label="Anteriores">{ic('anterior')}</button><button type="button" data-riel="1" aria-label="Siguientes">{ic('siguiente')}</button></div></div>
  <p class="bajada riel-bajada">Electrodos, alambres, discos y piedras, bulonería, adhesivos y selladores para que tu taller o tu planta no se frene.</p>
  <ul class="riel">{''.join(f'<li>{tarjeta(p, r)}</li>' for p in lista)}</ul></div></section>"""

def foto_cat(slug):
    p = next((p for p in productos if p['cat'] == slug and p['imgs']), None)
    return f'<img src="{p["imgs"][0]}-480-0.webp" alt="" width="480" height="480" loading="lazy">' if p else ''

from collections import Counter
MARCAS_TOP = [m for m, n in Counter(p['marca'] for p in productos if p['marca']).most_common(14)]
ESTRELLAS = ''.join(ic('estrella').replace('class="icono"', 'class="icono relleno"') for _ in range(5))
SLIDES = [
    ('oscuro', 'Ferretería industrial · San Martín', 'Herramientas &amp; máquinas para trabajar bien.', 'Asesoramiento técnico para industria, talleres, obra y hogar. Armá tu pedido y lo cerramos por WhatsApp.',
     [('tienda/', 'Ver la tienda', 'boton claro'), (f"https://wa.me/{CFG['whatsapp']}", 'Pedir por WhatsApp', 'boton wa')], 'hero-kit.webp'),
    ('azul', 'Comunidad Masherr', 'Descuentos. Promos. Rifas.', 'Sumate gratis a nuestro grupo de WhatsApp y enterate antes que nadie.',
     [('comunidad/', 'Unirme a la comunidad', 'boton wa')], 'hero-amoladora.webp'),
    ('oscuro', 'Empresas · talleres · obras', '¿Comprás para tu empresa? Te cotizamos.', 'Mandanos la lista con productos y cantidades y te respondemos con la cotización.',
     [('empresas/', 'Pedir cotización', 'boton claro')], 'hero-soldadora.webp'),
]
def slide(k, d):
    fondo, rot, tit, baj, btns, img = d
    h = 'h1' if k == 0 else 'p'
    return f"""<div class="slide {fondo}" data-slide="{k}" {'' if k == 0 else 'hidden'}><div class="rayas" aria-hidden="true"></div><div class="contenedor slide-fila">
  <div class="slide-txt"><p class="rotulo">{rot}</p><{h} class="slide-titulo">{tit}</{h}><p class="bajada">{baj}</p>
  <p class="slide-btns">{''.join(f'<a class="{c}" href="{u}"{" target=\"_blank\" rel=\"noopener\"" if u.startswith("http") else ""}>{t}</a>' for u, t, c in btns)}</p></div>
  <img class="slide-img" src="assets/img/hero/{img}" alt="" width="900" height="760" {'fetchpriority="high"' if k == 0 else 'loading="lazy"'}></div></div>"""

inicio = f"""
<section class="hero-slider" aria-label="Destacados" data-slider>
  {''.join(slide(k, d) for k, d in enumerate(SLIDES))}
  <div class="slider-dots">{''.join(f'<button type="button" data-ir="{k}" aria-label="Ver destacado {k + 1}" {"aria-current=\"true\"" if k == 0 else ""}></button>' for k in range(len(SLIDES)))}</div>
</section>
<section class="beneficios" aria-label="Beneficios"><div class="contenedor"><ul>
  <li>{ic('escudo')}<div><b>Asesoramiento técnico</b><span>Te ayudamos a elegir lo justo</span></div></li>
  <li>{ic('whatsapp')}<div><b>Pedidos por WhatsApp</b><span>Armá el carrito y envialo</span></div></li>
  <li>{ic('tienda')}<div><b>Retiro en el local</b><span>Calle 38 4335, Villa Lynch</span></div></li>
  <li>{ic('empresa')}<div><b>Cuentas para empresas</b><span>Cotizaciones y pedidos grandes</span></div></li>
</ul></div></section>
<section class="seccion" aria-labelledby="t-cat"><div class="contenedor">
  <div class="cabeza-riel"><h2 id="t-cat">Comprá por categoría</h2><a href="tienda/">Ver toda la tienda {ic('flecha')}</a></div>
  <ul class="grilla-cat2">{''.join(f'<li><a class="cat2" href="categoria/{c[0]}/"><span class="cat2-foto">{foto_cat(c[0])}</span><b>{e(c[1])}</b><span>{conteo[c[0]]} productos</span></a></li>' for c in cats_usadas)}</ul>
</div></section>
{riel_consumibles()}
{riel('herramientas-electricas', 'Herramientas eléctricas')}
{riel('maquinas', 'Soldadura y compresores')}
<section class="seccion-duo"><div class="contenedor duo">
  <a class="duo-banner oscuro" href="comunidad/"><div class="rayas" aria-hidden="true"></div><p class="rotulo">Comunidad Masherr</p><b>Descuentos, promos y rifas en WhatsApp.</b><span class="boton wa">{ic('whatsapp')}Sumarme gratis</span></a>
  <a class="duo-banner azul" href="empresas/"><div class="rayas" aria-hidden="true"></div><p class="rotulo">Empresas</p><b>Cotizamos pedidos para industria, talleres y obras.</b><span class="boton claro">{ic('empresa')}Pedir cotización</span></a>
</div></section>
{riel('accesorios', 'Discos, brocas y puntas')}
{riel('medicion', 'Medición y nivelación')}
<section class="seccion marcas-sec" aria-labelledby="t-marcas"><div class="contenedor">
  <div class="cabeza-riel"><h2 id="t-marcas">Marcas que trabajamos</h2><span class="nota">Más de 40 marcas</span></div>
  <ul class="marcas">{''.join(f'<li><a href="tienda/?marca={__import__("urllib.parse").parse.quote(m)}">{e(m)}</a></li>' for m in MARCAS_TOP)}</ul>
</div></section>
{riel('agua-jardin', 'Agua, limpieza y jardín')}
{clientes_html()}
<section class="seccion resenas-sec oscuro" aria-labelledby="t-res"><div class="rayas" aria-hidden="true"></div><div class="contenedor resenas">
  <div class="nota-google"><b class="num">4,7</b><span class="estrellas">{ESTRELLAS}</span><span>131 opiniones en Google</span></div>
  <div><p class="rotulo">Lo que dicen de nosotros</p><h2 id="t-res" class="cita">“Se tomaron el tiempo para buscar la que yo necesitaba.”</h2><p class="bajada">— Lorena, reseña en Google</p>
    <p class="slide-btns"><a class="boton claro" href="https://g.page/r/CSTh9aafPrTYEBE/review" target="_blank" rel="noopener">{ic('estrella')}Dejanos tu reseña</a><a class="boton borde-claro" href="nosotros/">Conocé Masherr</a></p></div>
</div></section>
<section class="seccion" aria-labelledby="t-como" id="como-comprar"><div class="contenedor">
  <p class="rotulo">Cómo comprar</p><h2 class="titulo-seccion" id="t-como">Armá el pedido online, lo cerramos por WhatsApp.</h2>
  <ol class="pasos">
    <li><b>Elegí</b><p>Buscá en la tienda y agregá al pedido lo que necesitás, con la cantidad.</p></li>
    <li><b>Envianos el pedido</b><p>Desde "Tu pedido", el detalle llega armado a nuestro WhatsApp.</p></li>
    <li><b>Confirmamos y cerramos</b><p>Te pasamos precio, stock, entrega y forma de pago antes de cobrar.</p></li>
  </ol></div></section>"""
DOM = CFG['dominio'].rstrip('/') if CFG['dominio'] else ''
NEGOCIO = {'@context': 'https://schema.org', '@type': 'HardwareStore', '@id': (DOM + '/#negocio') if DOM else None,
           'name': CFG.get('nombre_ficha', 'Masherr Ferretería Industrial'), 'url': (DOM + '/') if DOM else None,
           'logo': (DOM + '/assets/img/icono-512.png') if DOM else None, 'image': (DOM + '/assets/img/compartir.jpg') if DOM else None,
           'description': 'Ferretería industrial en Villa Lynch, San Martín. Herramientas eléctricas e inalámbricas, máquinas, soldadura, discos y abrasivos, fijaciones, bulonería e insumos para industria, talleres, obra, organismos públicos y hogar. Presupuestos para empresas y envíos a toda la Argentina. Proveedores del Estado nacional y provincial.',
           'slogan': 'Herramientas, máquinas e insumos para trabajar bien.',
           'knowsAbout': ['Herramientas eléctricas', 'Herramientas inalámbricas', 'Soldadura', 'Abrasivos', 'Bulonería', 'Fijaciones', 'Insumos industriales', 'Mantenimiento industrial'],
           'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Productos', 'itemListElement': [
               {'@type': 'OfferCatalog', 'name': c[1], 'url': (DOM + f'/categoria/{c[0]}/') if DOM else None} for c in cats_usadas] + [
               {'@type': 'OfferCatalog', 'name': 'Consumibles e insumos', 'url': (DOM + '/consumibles/') if DOM else None}]},
           'makesOffer': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': n, 'description': d}} for n, d in [
               ('Presupuestos para empresas', 'Cotización por lista, planilla o pliego para empresas, industria y obra.'),
               ('Envíos a toda la Argentina', 'Despacho por transporte o expreso a todas las provincias.'),
               ('Ventas al sector público', 'Proveedores del Estado nacional y provincial: compras directas y licitaciones.'),
               ('Asesoramiento técnico', 'Selección de herramientas e insumos según el trabajo.')]],
           'telephone': '+54 11 4752-5210',
           'address': {'@type': 'PostalAddress', 'streetAddress': CFG['direccion'], 'addressLocality': 'Villa Lynch', 'postalCode': CFG.get('codigo_postal'), 'addressRegion': 'Buenos Aires', 'addressCountry': 'AR'},
           'areaServed': [{'@type': 'City', 'name': z} for z in CFG.get('zona', [])] + [{'@type': 'Country', 'name': 'Argentina'}],
           'hasMap': CFG['mapa'],
           'contactPoint': [{'@type': 'ContactPoint', 'contactType': 'sales', 'telephone': '+' + CFG['whatsapp'], 'availableLanguage': 'es', 'areaServed': 'AR'},
                            {'@type': 'ContactPoint', 'contactType': 'customer service', 'telephone': '+54 11 4752-5210', 'availableLanguage': 'es'}],
           'sameAs': [x['url'] for _, _, x in redes_activas]}
if CFG.get('horarios_schema'): NEGOCIO['openingHours'] = CFG['horarios_schema']
NEGOCIO = {k: v for k, v in NEGOCIO.items() if v}

pagina('index.html', 'Masherr · Ferretería industrial en Villa Lynch, San Martín', 'Ferretería industrial en Villa Lynch, San Martín: herramientas, máquinas, consumibles e insumos. Presupuestos para empresas, envíos a toda la Argentina y compra online.', inicio, actual='',
       jsonld=NEGOCIO)

# ---------------------------------------------------------------- Tienda
tienda = f"""
<div class="contenedor">
  <nav class="migas" aria-label="Ruta"><ol><li><a href="../">Inicio</a></li><li aria-current="page">Tienda</li></ol></nav>
  <div class="tienda-cab"><h1 id="titulo-tienda">Tienda</h1>
    <form id="form-buscar-tienda" role="search"><div class="buscador" style="max-width:640px"><label class="sr" for="buscar-tienda">Buscar en la tienda</label>
      <input id="buscar-tienda" name="q" type="search" placeholder="Buscá por producto, marca o código" autocomplete="off"><button type="submit" aria-label="Buscar">{ic('buscar')}</button></div></form></div>
  <div class="tienda-layout">
    <aside class="filtros" aria-labelledby="t-filtros"><h2 id="t-filtros">Filtrar</h2><form id="form-filtros"></form></aside>
    <section aria-labelledby="titulo-tienda">
      <div class="barra-resultados">
        <span class="cuenta" id="cuenta" aria-live="polite">Cargando…</span>
        <button class="boton secundario boton-filtros" type="button" data-abrir-filtros>{ic('filtro')}Filtrar</button>
        <label class="select-orden">Ordenar <select id="orden"><option value="relevancia">Relevancia</option>{'<option value="precio-asc">Menor precio</option><option value="precio-desc">Mayor precio</option>' if MP else ''}<option value="nombre">Nombre A-Z</option></select></label>
      </div>
      <div id="activos" class="activos"></div>
      <div id="resultados"><ul class="grilla-prod" aria-hidden="true">{'<li><div class="esqueleto" style="aspect-ratio:.62"></div></li>' * 8}</ul></div>
      <ul id="paginacion" class="paginacion"></ul>
      <noscript><h2>Todos los productos</h2><ul>{''.join(f'<li><a href="../producto/{p["slug"]}/">{e(p["nombre"])}</a>{" · " + precio(p["precio"]) if p["precio"] else ""}</li>' for p in productos)}</ul></noscript>
    </section>
  </div>
</div>
<dialog id="panel-filtros" class="panel-filtros" aria-labelledby="t-panel">
  <div class="panel-cab"><h2 id="t-panel" style="margin:0">Filtrar</h2><button class="icono-boton" type="button" data-cerrar-filtros aria-label="Cerrar filtros">{ic('cerrar')}</button></div>
  <form id="form-filtros-movil"><div class="panel-cuerpo"></div></form>
  <div class="panel-pie"><button class="boton ancho" type="submit" form="form-filtros-movil">Ver resultados</button></div>
</dialog>"""
pagina('tienda/index.html', 'Tienda · Masherr', 'Catálogo de herramientas, máquinas e insumos de Masherr. Buscá por producto o marca y armá tu pedido.', tienda, actual='tienda/', scripts=['tienda.js'])

# ---------------------------------------------------------------- Fichas
for p in productos:
    r = '../../'
    v0 = p['variantes'][0]
    imgs = p['imgs']
    principal = f'<img id="foto-principal" src="{r}{imgs[0]}-1024-1024.webp" srcset="{r}{imgs[0]}-480-0.webp 480w, {r}{imgs[0]}-1024-1024.webp 1024w" sizes="(min-width:1024px) 600px, 100vw" alt="{e(p["nombre"])}" width="640" height="640">' if imgs else ''
    minis = ''.join(f'<li><button type="button" data-foto="{i}" aria-label="Ver foto {i + 1}" {"aria-current=\"true\"" if i == 0 else ""}><img src="{r}{u}-480-0.webp" alt="" width="72" height="72" loading="lazy"></button></li>' for i, u in enumerate(imgs)) if len(imgs) > 1 else ''
    selector = ''
    if len(p['variantes']) > 1:
        selector = '<div class="campo"><label for="variante">Opción</label><select id="variante">' + ''.join(
            f'<option value="{v["id"]}" {"disabled" if not v["disponible"] else ""}>{e(v["nombre"])} · {precio(v["precio"]) if v["precio"] else "consultá precio"}{" · sin stock" if not v["disponible"] else ""}</option>' for v in p['variantes']) + '</select></div>'
    stock_txt = ('Sin stock' if not v0['disponible'] else ('Disponible' if v0['stock'] is None else f'Disponible · {v0["stock"]} en stock' if v0['stock'] <= 5 else 'Disponible'))
    relacionados = [x for x in productos if x['cat'] == p['cat'] and x['slug'] != p['slug'] and x['disponible']]
    relacionados = sorted(relacionados, key=lambda x: (x['sub'] != p['sub'], x['marca'] != p['marca']))[:4]
    consulta = f'Hola Masherr, quiero consultar por: {p["nombre"]}{f" ({precio(p['precio'])})" if p["precio"] else ""}. '
    datos_js = json.dumps({'nombre': p['nombre'], 'variantes': p['variantes'], 'imgs': imgs}, ensure_ascii=False)
    ficha = f"""
<div class="contenedor">
  <nav class="migas" aria-label="Ruta"><ol><li><a href="{r}">Inicio</a></li><li><a href="{r}tienda/">Tienda</a></li><li><a href="{r}categoria/{p['cat']}/">{e(p['catNombre'])}</a></li><li aria-current="page">{e(p['nombre'])}</li></ol></nav>
  <div class="ficha">
    <div class="galeria">
      <button class="galeria-principal" type="button" data-ampliar aria-label="Ampliar foto">{principal}<span class="lupa">{ic('lupa')}</span></button>
      <ul class="miniaturas">{minis}</ul>
    </div>
    <div class="ficha-info">
      {f'<p class="rotulo">{e(p["marca"])}</p>' if p['marca'] else f'<p class="rotulo">{e(p["catNombre"])}</p>'}
      <div class="ficha-titulo"><h1>{e(p['nombre'])}</h1><button class="fav fav-ficha" type="button" data-fav="{p['id']}" aria-pressed="false" aria-label="Guardar en favoritos">{ic('corazon')}</button></div>
      <div class="ficha-meta">{f'<span>Marca: {e(p["marca"])}</span>' if p['marca'] else ''}<span>Categoría: {e(p['sub'] or p['catNombre'])}</span><span id="sku">{f'SKU: {e(v0["sku"])}' if v0['sku'] else ''}</span></div>
      <p class="ficha-precio{'' if v0['precio'] else ' consultar'}" id="precio">{precio(v0['precio']) if v0['precio'] else 'Consultá precio por WhatsApp'}</p>
      <p class="nota-precio">{f"Precio publicado al {e(CFG['fecha_precios'])}. Te lo confirmamos por WhatsApp antes de cobrar." if MP else 'Agregalo al carrito o escribinos: te pasamos el precio actualizado por WhatsApp.'}</p>
      <div class="compra">
        {selector}
        <p id="stock" class="{'stock-ok' if v0['disponible'] else 'stock-no'}" style="margin:0;font-weight:700">{stock_txt}</p>
        <div class="fila-compra">
          <div class="cantidad"><button type="button" data-cant="-1" aria-label="Restar uno">{ic('menos')}</button><label class="sr" for="cant">Cantidad</label><input id="cant" type="number" inputmode="numeric" min="1" max="999" value="1"><button type="button" data-cant="1" aria-label="Sumar uno">{ic('mas')}</button></div>
          <button class="boton" type="button" id="agregar" {'disabled' if not p['disponible'] else ''}>{ic('carrito')}{'Agregar al carrito' if p['disponible'] else 'Sin stock'}</button>
        </div>
        <a class="boton wa" href="https://wa.me/{CFG['whatsapp']}?text={e(__import__('urllib.parse').parse.quote(consulta))}" target="_blank" rel="noopener">{ic('whatsapp')}Consultar por WhatsApp</a>
      </div>
      <div class="aviso">{ic('info')}<span>El pedido se cierra por WhatsApp: confirmamos stock, entrega y forma de pago. Retiro en {e(CFG['direccion'])}, {e(CFG['localidad'])}.</span></div>
      <section class="ficha-seccion" aria-labelledby="t-desc"><h2 id="t-desc">Descripción</h2><div class="descripcion">{e(p['_desc'])}</div></section>
    </div>
  </div>
  {f'<section class="seccion" style="padding-top:0" aria-labelledby="t-rel"><h2 class="titulo-seccion" id="t-rel" style="font-size:32px">También te puede servir</h2><ul class="grilla-prod">' + ''.join(f'<li>{tarjeta(x, r)}</li>' for x in relacionados) + '</ul></section>' if relacionados else ''}
</div>
<dialog class="lightbox" id="lightbox" aria-label="Foto ampliada"><img id="lb-img" alt="{e(p['nombre'])}"><button class="icono-boton cerrar" type="button" data-cerrar-lb aria-label="Cerrar">{ic('cerrar')}</button>
  {f'<button class="icono-boton nav-lb ant" type="button" data-lb="-1" aria-label="Foto anterior">{ic("anterior")}</button><button class="icono-boton nav-lb sig" type="button" data-lb="1" aria-label="Foto siguiente">{ic("siguiente")}</button>' if len(imgs) > 1 else ''}</dialog>
<script>window.PRODUCTO = {datos_js};</script>"""
    oferta = {'@type': 'Offer', 'price': str(v0['precio'] or ''), 'priceCurrency': 'ARS',
              'availability': 'https://schema.org/' + ('InStock' if p['disponible'] else 'OutOfStock')}
    if CFG['dominio']: oferta['url'] = CFG['dominio'].rstrip('/') + f'/producto/{p["slug"]}/'
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Product', 'name': p['nombre'], 'image': [((CFG['dominio'].rstrip('/') + '/') if CFG['dominio'] else '') + u + '-1024-1024.webp' for u in ([] if p.get('_sinfoto') else imgs)], 'description': resumen(p['_desc'], 300),
         **({'brand': {'@type': 'Brand', 'name': p['marca']}} if p['marca'] else {}), **({'sku': v0['sku']} if v0['sku'] else {}), 'offers': oferta},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Tienda', 'item': (CFG['dominio'].rstrip('/') + '/tienda/') if CFG['dominio'] else 'tienda/'},
            {'@type': 'ListItem', 'position': 2, 'name': p['catNombre']}, {'@type': 'ListItem', 'position': 3, 'name': p['nombre']}]}]}
    if not MP: ld['@graph'] = ld['@graph'][1:]  # sin precio, Google no acepta la ficha de producto: solo migas de pan
    pagina(f'producto/{p["slug"]}/index.html', f'{p["nombre"]} · Masherr', (resumen(p['_desc'], 120) or p['nombre']) + ' En Masherr, Villa Lynch, San Martín.', ficha, actual='tienda/', jsonld=ld, scripts=['producto.js'],
           imagen=og_producto(imgs[0]) if imgs and not p.get('_sinfoto') else None, tipo='product')

# ---------------------------------------------------------------- Carrito
carrito = f"""
<div class="contenedor">
  <nav class="migas" aria-label="Ruta"><ol><li><a href="../">Inicio</a></li><li aria-current="page">Carrito</li></ol></nav>
  <div class="tienda-cab"><h1>Tu carrito</h1></div>
  <div id="carrito-app"><p class="cargando">Cargando tu carrito…</p></div>
</div>"""
pagina('carrito/index.html', 'Carrito · Masherr', 'Revisá tu pedido y envialo por WhatsApp a Masherr.', carrito, scripts=['carrito.js'], indexar=False)

# ---------------------------------------------------------------- Empresas
empresas = f"""
<section class="hero oscuro" style="padding-bottom:56px" aria-labelledby="t-emp">
  <div class="rayas" aria-hidden="true"></div>
  <div class="contenedor"><p class="rotulo">Empresas, industria y sector público</p><h1 id="t-emp" style="font-size:clamp(36px,7vw,64px)">Presupuestos para empresas, con envío a toda la Argentina.</h1>
    <p class="bajada">Recibimos tu lista de productos, tu planilla o el pliego de la compra y te enviamos un presupuesto con disponibilidad, marcas y plazo de entrega.</p>
    <p style="margin-top:20px"><a class="boton claro" href="#pedir-presupuesto">Pedir presupuesto</a></p></div>
</section>
{clientes_html('../', 't-clientes-emp')}
<section class="seccion" aria-labelledby="t-recep"><div class="contenedor">
  <p class="rotulo">Recepción de presupuestos</p>
  <h2 class="titulo-seccion" id="t-recep">Mandanos el pedido como lo tengas.</h2>
  <p class="bajada" style="max-width:760px">No hace falta que cargues producto por producto: tomamos tu pedido en el formato que use tu empresa y lo convertimos en un presupuesto.</p>
  <ul class="canales">
    <li><b>Formulario</b><span>Completá el formulario de esta página con los productos y las cantidades.</span></li>
    <li><b>Planilla o lista</b><span>Excel, PDF o una foto de la lista escrita: la mandás por WhatsApp y la pasamos nosotros.</span></li>
    <li><b>Pliego o solicitud</b><span>Para organismos públicos: pliegos de licitación, compras directas y solicitudes de cotización.</span></li>
    <li><b>Códigos y marcas</b><span>Si tenés códigos de fabricante o marcas definidas, cotizamos exacto. Si no, proponemos alternativas equivalentes.</span></li>
  </ul>
</div></section>
<section class="seccion suave" aria-labelledby="t-proc"><div class="contenedor">
  <p class="rotulo">Cómo trabajamos</p><h2 class="titulo-seccion" id="t-proc">Del pedido a la entrega.</h2>
  <ol class="pasos pasos-4">
    <li><b>Recibimos</b><p>Tu lista, planilla o pliego, con cantidades, plazo y lugar de entrega.</p></li>
    <li><b>Presupuestamos</b><p>Disponibilidad, marcas, alternativas equivalentes y plazo, con los datos de facturación de tu empresa.</p></li>
    <li><b>Confirmás</b><p>Aprobás el presupuesto, acordamos la forma de pago y emitimos la factura.</p></li>
    <li><b>Despachamos</b><p>Retiro en Villa Lynch o envío a tu planta, obra u organismo en cualquier provincia.</p></li>
  </ol>
</div></section>
<section class="seccion azul banda" aria-labelledby="t-pais"><div class="rayas" aria-hidden="true"></div><div class="contenedor">
  <div><p class="rotulo">Envíos</p><h2 class="titulo-seccion" id="t-pais">Llegamos a toda la Argentina.</h2>
  <p class="bajada">Despachamos a todas las provincias por transporte o expreso, o con la logística de tu empresa. El medio y el costo del envío se coordinan en cada presupuesto. En San Martín y alrededores también podés retirar en el local.</p>
  <p class="bajada" style="margin-top:8px">Somos proveedores del Estado nacional y provincial.</p></div>
  <a class="boton claro" href="#pedir-presupuesto">Pedir presupuesto</a>
</div></section>
<section class="seccion" id="pedir-presupuesto" aria-labelledby="t-form"><div class="contenedor" style="max-width:860px">
  <p class="rotulo">Pedido de presupuesto</p><h2 class="titulo-seccion" id="t-form">Completá tu pedido.</h2>
  <p class="bajada" style="margin-bottom:20px">Te respondemos por WhatsApp con el presupuesto. Cada presupuesto se confirma según stock y condiciones vigentes.</p>
  <form id="form-empresas" class="form-grid dos" novalidate>
    <div class="campo"><label for="emp-nombre">Nombre y apellido *</label><input id="emp-nombre" name="nombre" autocomplete="name" required></div>
    <div class="campo"><label for="emp-empresa">Empresa</label><input id="emp-empresa" name="empresa" autocomplete="organization"></div>
    <div class="campo"><label for="emp-cuit">CUIT (si necesitás factura)</label><input id="emp-cuit" name="cuit" inputmode="numeric"></div>
    <div class="campo"><label for="emp-mail">Email</label><input id="emp-mail" name="email" type="email" autocomplete="email"></div>
    <div class="campo entero"><label for="emp-tarea">¿Qué tarea o trabajo tienen que resolver? *</label><textarea id="emp-tarea" name="tarea" required aria-describedby="emp-tarea-ayuda"></textarea><span class="ayuda" id="emp-tarea-ayuda">Ej.: mantenimiento de planta, corte de perfiles, obra en seco.</span></div>
    <div class="campo entero"><label for="emp-productos">Productos y cantidades *</label><textarea id="emp-productos" name="productos" required aria-describedby="emp-prod-ayuda"></textarea><span class="ayuda" id="emp-prod-ayuda">Uno por línea. Ej.: 20 discos de corte 115 mm.</span></div>
    <div class="campo"><label for="emp-plazo">¿Para cuándo lo necesitás?</label><input id="emp-plazo" name="plazo" placeholder="Ej.: esta semana"></div>
    <div class="campo"><label for="emp-entrega">Entrega</label><select id="emp-entrega" name="entrega"><option>Retiro en el local</option><option>Envío en San Martín y alrededores</option><option>Envío al interior del país</option></select></div>
    <div class="campo entero"><label for="emp-destino">Lugar de entrega (localidad y provincia)</label><input id="emp-destino" name="destino" placeholder="Ej.: Rafaela, Santa Fe"></div>
    <div class="entero"><button class="boton wa" type="submit">{ic('whatsapp')}Enviar consulta por WhatsApp</button>
      <p class="ayuda" style="margin-top:10px">Se abre WhatsApp con tu consulta armada. No guardamos estos datos en la web.</p></div>
  </form>
</div></section>"""
pagina('empresas/index.html', 'Presupuestos para empresas con envío a toda la Argentina · Masherr', 'Recepción de presupuestos para empresas, industria y organismos públicos. Mandanos tu lista o pliego: cotizamos y despachamos a todo el país.', empresas, actual='empresas/', scripts=['empresas.js'])

# ---------------------------------------------------------------- Nosotros
nosotros = f"""
<section class="hero oscuro" aria-labelledby="t-nos">
  <div class="rayas" aria-hidden="true"></div>
  <div class="contenedor"><p class="rotulo">Nosotros</p><h1 id="t-nos">Una ferretería con historia.</h1>
    <p class="bajada">Masherr es una ferretería industrial de Villa Lynch, San Martín. Abastecemos a industrias, talleres, profesionales y particulares con herramientas, máquinas e insumos, y con el criterio para elegirlos.</p></div>
</section>
<section class="seccion"><div class="contenedor dos-col">
  <div><p class="rotulo">Cómo trabajamos</p><h2 class="titulo-seccion">Primero entendemos el trabajo. Después elegimos la herramienta.</h2>
    <p class="bajada">Preguntamos qué material vas a trabajar, con qué frecuencia y en qué condiciones. Con eso comparamos opciones y te recomendamos la que conviene, no la más cara.</p></div>
  <ul class="pasos" style="grid-template-columns:1fr">
    <li><b>Escuchamos</b><p>Qué tenés que resolver, en qué material y con qué intensidad de uso.</p></li>
    <li><b>Comparamos</b><p>Opciones por potencia, prestaciones, repuestos y presupuesto.</p></li>
    <li><b>Acompañamos</b><p>Antes y después de la compra, en el local o por WhatsApp.</p></li>
  </ul>
</div></section>
<section class="seccion suave" id="como-comprar" aria-labelledby="t-cc"><div class="contenedor">
  <p class="rotulo">Cómo comprar</p><h2 class="titulo-seccion" id="t-cc">Del carrito a WhatsApp.</h2>
  <ol class="pasos">
    <li><b>Armá tu carrito</b><p>Elegí productos y cantidades en la tienda.</p></li>
    <li><b>Envialo por WhatsApp</b><p>Desde el carrito, completá tus datos y enviá el pedido armado al {e(CFG['whatsapp_visible'])}.</p></li>
    <li><b>Confirmamos</b><p>Revisamos precio y stock, coordinamos retiro o envío y la forma de pago.</p></li>
  </ol>
</div></section>
{bloque_redes('../')}
<section class="seccion" aria-labelledby="t-local"><div class="contenedor dos-col">
  <div><p class="rotulo">El local</p><h2 class="titulo-seccion" id="t-local">Vení a vernos.</h2>
    <p class="bajada">{e(CFG['direccion'])}<br>{e(CFG['localidad'])}</p>
    <p><a class="boton" href="{e(CFG['mapa'])}" target="_blank" rel="noopener">{ic('ubicacion')}Cómo llegar</a></p></div>
  <ul class="valores" style="border-color:var(--linea)">
    <li style="border-color:var(--linea)"><b>Teléfono</b><a href="tel:+541147525210">{e(CFG['telefono'])}</a></li>
    <li style="border-color:var(--linea)"><b>WhatsApp</b><a href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">{e(CFG['whatsapp_visible'])}</a></li>
    {f'<li style="border-color:var(--linea)"><b>Horarios</b>{e(CFG["horarios"])}</li>' if CFG['horarios'] else ''}
  </ul>
</div></section>"""
nosotros += f"""
<section class="seccion suave" aria-labelledby="t-zona"><div class="contenedor dos-col">
  <div><p class="rotulo">Zona</p><h2 class="titulo-seccion" id="t-zona">Ferretería industrial en San Martín y alrededores.</h2>
    <p class="bajada">Estamos en Villa Lynch, partido de General San Martín. Atendemos a industrias, talleres, profesionales y vecinos de {', '.join(CFG.get('zona', [])[:-1])} y {CFG.get('zona', [''])[-1]}.</p>
    <p class="bajada">Retirá en el local o consultanos por WhatsApp por envíos.</p></div>
  <div class="mapa" id="mapa"><button class="boton secundario" type="button" onclick="this.parentNode.innerHTML='&lt;iframe title=&quot;Mapa de Masherr&quot; src=&quot;https://www.google.com/maps?q=Ferreteria+Industrial+Masherr,+Calle+38+4335,+Villa+Lynch&amp;output=embed&quot; loading=&quot;lazy&quot; referrerpolicy=&quot;no-referrer-when-downgrade&quot;&gt;&lt;/iframe&gt;'">{ic('ubicacion')}Ver mapa</button>
    <p class="aviso-terceros">El mapa se carga desde Google Maps al tocar el botón.</p></div>
</div></section>"""
pagina('nosotros/index.html', 'Nosotros · Masherr Ferretería Industrial en Villa Lynch', 'Masherr, ferretería industrial de Villa Lynch, San Martín. Asesoramiento técnico, local en Calle 38 4335 y pedidos por WhatsApp.', nosotros, actual='nosotros/', jsonld=NEGOCIO)

# ---------------------------------------------------------------- Categorías (páginas propias para buscadores)
for slug, nombre, bajada in cats_usadas:
    r = '../../'
    lista = [p for p in productos if p['cat'] == slug]
    lista.sort(key=lambda p: not p['disponible'])
    marcas_cat = [m for m, _ in __import__('collections').Counter(p['marca'] for p in lista if p['marca']).most_common(5)]
    intro = (f'{bajada}. ' + (f'Marcas: {", ".join(marcas_cat)}. ' if marcas_cat else '') +
             'Comprá online y retirá en nuestro local de Villa Lynch, San Martín, o consultanos por WhatsApp para elegir el que conviene a tu trabajo.')
    cuerpo = f"""
<div class="contenedor">
  <nav class="migas" aria-label="Ruta"><ol><li><a href="{r}">Inicio</a></li><li><a href="{r}tienda/">Tienda</a></li><li aria-current="page">{e(nombre)}</li></ol></nav>
  <div class="tienda-cab"><h1>{e(nombre)} en San Martín</h1><p class="bajada">{e(intro)}</p>
    <p><a class="boton secundario" href="{r}tienda/?cat={slug}">{ic('filtro')}Filtrar y ordenar</a></p></div>
  <section class="seccion" style="padding-top:8px" aria-label="Productos"><ul class="grilla-prod">{''.join(f'<li>{tarjeta(p, r)}</li>' for p in lista)}</ul></section>
</div>
<section class="seccion azul banda"><div class="rayas" aria-hidden="true"></div><div class="contenedor">
  <div><p class="rotulo">Asesoramiento</p><h2 class="titulo-seccion">¿No sabés cuál elegir?</h2>
  <p class="bajada">Contanos qué trabajo vas a hacer y te recomendamos la herramienta justa.</p></div>
  <a class="boton claro" href="https://wa.me/{CFG['whatsapp']}?text={__import__('urllib.parse').parse.quote(f'Hola Masherr, quiero consultar por {nombre.lower()}.')}" target="_blank" rel="noopener">{ic('whatsapp')}Consultar por WhatsApp</a>
</div></section>"""
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', 'name': f'{nombre} en San Martín', 'url': f'{DOM}/categoria/{slug}/' if DOM else None,
         'about': nombre, 'isPartOf': {'@id': DOM + '/#negocio'} if DOM else None},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': DOM + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Tienda', 'item': DOM + '/tienda/'},
            {'@type': 'ListItem', 'position': 3, 'name': nombre}]}]}
    pagina(f'categoria/{slug}/index.html', f'{nombre} en San Martín · Masherr', f'{bajada}. {len(lista)} productos en Masherr, ferretería industrial de Villa Lynch, San Martín. Comprá online o en el local.', cuerpo, actual='tienda/', jsonld=ld)

# ---------------------------------------------------------------- Consumibles e insumos
if consumibles:
    r = '../'
    _fams = []
    for f in ['Soldadura', 'Abrasivos', 'Bulonería y fijaciones', 'Adhesivos y selladores', 'Izaje y amarre']: _fams.append(f)
    cuerpo = f"""
<div class="contenedor">
  <nav class="migas" aria-label="Ruta"><ol><li><a href="{r}">Inicio</a></li><li><a href="{r}tienda/">Tienda</a></li><li aria-current="page">Consumibles e insumos</li></ol></nav>
  <div class="tienda-cab"><h1>Consumibles e insumos industriales</h1>
    <p class="bajada">Electrodos y alambres de soldadura, discos y piedras abrasivas, bulonería, tornillos y tuercas, cianoacrilatos, traba roscas, siliconas y selladores, cable de acero y sogas. Abastecemos a talleres, industrias y organismos públicos: armamos pedidos por cantidad y de reposición.</p></div>
  <section class="seccion" style="padding-top:8px" aria-label="Productos"><ul class="grilla-prod">{''.join(f'<li>{tarjeta(p, r)}</li>' for p in consumibles)}</ul></section>
</div>
<section class="seccion azul banda"><div class="rayas" aria-hidden="true"></div><div class="contenedor">
  <div><p class="rotulo">Empresas</p><h2 class="titulo-seccion">¿Necesitás reponer insumos por cantidad?</h2>
  <p class="bajada">Mandanos tu lista con medidas y cantidades y te cotizamos el pedido completo.</p></div>
  <a class="boton claro" href="{r}empresas/">Pedido para empresas</a>
</div></section>"""
    pagina('consumibles/index.html', 'Consumibles e insumos industriales en San Martín · Masherr',
           f'Electrodos, alambres MIG, discos abrasivos, bulonería, adhesivos y selladores: {len(consumibles)} consumibles en Masherr, ferretería industrial de Villa Lynch, San Martín.',
           cuerpo, actual='tienda/')

# ---------------------------------------------------------------- Ferretería en San Martín (búsqueda local)
PREGUNTAS = [
 ('¿Dónde queda Masherr?', f"En {CFG['direccion']}, Villa Lynch, partido de General San Martín, provincia de Buenos Aires."),
 ('¿Qué horario tiene la ferretería?', CFG['horarios'] + '. Domingos y feriados, cerrado.'),
 ('¿Puedo comprar sin ir al local?', 'Sí. Armá el pedido en la tienda de la web y envialo por WhatsApp. Te confirmamos precio, stock, retiro o envío y forma de pago.'),
 ('¿Venden a empresas y talleres?', 'Sí. Cotizamos pedidos para industrias, talleres, mantenimiento y obra: mandanos tu lista, planilla o pliego desde la sección Empresas o por WhatsApp.'),
 ('¿Hacen envíos al interior?', 'Sí, despachamos a toda la Argentina por transporte o expreso. El costo se coordina en cada presupuesto. En San Martín y alrededores también podés retirar en el local.'),
 ('¿Venden al sector público?', 'Sí. Somos proveedores del Estado nacional y provincial y cotizamos compras directas, contrataciones y licitaciones según pliego.'),
 ('¿Tienen electrodos, discos y bulonería?', 'Sí: electrodos, alambre MIG, discos de corte y desbaste, piedras abrasivas, bulonería, tuercas, cianoacrilatos, siliconas y selladores. Pedidos por cantidad y de reposición.'),
 ('¿Qué marcas trabajan?', 'Bosch, DeWalt, Stanley, Bremen, Fischer, Bahco, Kärcher, Black+Decker, Pegaso, Foxtter, Nebraska, Emtop y más de 40 marcas.'),
]
r = '../'
cats_txt = ''.join(f'<li><a class="tile-cat" href="{r}categoria/{c[0]}/"><b>{e(c[1])}</b><span>{conteo[c[0]]} productos {ic("flecha")}</span></a></li>' for c in cats_usadas)
local = f"""
<section class="hero oscuro" aria-labelledby="t-fsm">
  <div class="rayas" aria-hidden="true"></div>
  <div class="contenedor"><p class="rotulo">Villa Lynch · General San Martín</p>
    <h1 id="t-fsm">Ferretería en San Martín.</h1>
    <p class="bajada">Ferretería industrial con local en Villa Lynch y tienda online. Herramientas eléctricas y de mano, soldadoras, compresores, discos, brocas, medición y artículos de ferretería, con asesoramiento técnico.</p>
    <p style="display:flex;flex-wrap:wrap;gap:10px;margin-top:22px"><a class="boton claro" href="{e(CFG['mapa'])}" target="_blank" rel="noopener" data-evento="como_llegar">{ic('ubicacion')}Cómo llegar</a>
      <a class="boton wa" href="https://wa.me/{CFG['whatsapp']}" target="_blank" rel="noopener">{ic('whatsapp')}WhatsApp</a>
      <a class="boton borde-claro" href="tel:+541147525210">{ic('telefono')}Llamar</a></p></div>
</section>
<section class="seccion"><div class="contenedor dos-col">
  <div><p class="rotulo">El local</p><h2 class="titulo-seccion">{e(CFG['direccion'])}, Villa Lynch.</h2>
    <p class="bajada">{e(CFG['horarios'])}. Teléfono {e(CFG['telefono'])} · WhatsApp {e(CFG['whatsapp_visible'])}.</p>
    <p class="bajada">Atendemos a vecinos, profesionales, talleres e industrias de {', '.join(CFG.get('zona', [])[:-1])} y {CFG.get('zona', [''])[-1]}.</p></div>
  <div class="mapa"><button class="boton secundario" type="button" onclick="this.parentNode.innerHTML='&lt;iframe title=&quot;Mapa de Masherr&quot; src=&quot;https://www.google.com/maps?q=Ferreteria+Industrial+Masherr,+Calle+38+4335,+Villa+Lynch&amp;output=embed&quot; loading=&quot;lazy&quot;&gt;&lt;/iframe&gt;'">{ic('ubicacion')}Ver mapa</button></div>
</div></section>
<section class="seccion azul banda" aria-labelledby="t-fsm-emp"><div class="rayas" aria-hidden="true"></div><div class="contenedor">
  <div><p class="rotulo">Empresas, industria y sector público</p><h2 class="titulo-seccion" id="t-fsm-emp">Proveedor industrial de San Martín, con envíos a todo el país.</h2>
  <p class="bajada">Presupuestos por lista, planilla o pliego, consumibles por cantidad y cuentas para empresas. Proveedores del Estado nacional y provincial.</p></div>
  <p style="display:flex;flex-wrap:wrap;gap:10px"><a class="boton claro" href="{r}empresas/">Pedir presupuesto</a><a class="boton borde-claro" href="{r}consumibles/">Ver consumibles</a></p>
</div></section>
<section class="seccion suave" aria-labelledby="t-fsm-cat"><div class="contenedor">
  <p class="rotulo">Qué vas a encontrar</p><h2 class="titulo-seccion" id="t-fsm-cat">Todo para el taller, la obra y la casa.</h2>
  <ul class="grilla-cat">{cats_txt}</ul></div></section>
<section class="seccion" aria-labelledby="t-fsm-faq"><div class="contenedor" style="max-width:860px">
  <p class="rotulo">Preguntas frecuentes</p><h2 class="titulo-seccion" id="t-fsm-faq">Lo que más nos preguntan.</h2>
  {''.join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in PREGUNTAS)}
</div></section>"""
ld = {'@context': 'https://schema.org', '@graph': [NEGOCIO, {'@type': 'FAQPage', 'mainEntity': [
      {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in PREGUNTAS]}]}
pagina('ferreteria-san-martin/index.html', 'Ferretería en San Martín · Masherr, Villa Lynch',
       'Ferretería industrial en San Martín: local en Calle 38 4335, Villa Lynch. Herramientas, máquinas, consumibles e insumos para empresas e industria. Horario, cómo llegar y envíos a todo el país.',
       local, jsonld=ld)

# ---------------------------------------------------------------- Comunidad
if COM.get('url'):
    pagina('comunidad/index.html', 'Comunidad Masherr · Descuentos, promos y rifas', 'Sumate gratis a la Comunidad Masherr en WhatsApp: descuentos, promos, rifas y novedades de la ferretería industrial de Villa Lynch, San Martín.',
           bloque_comunidad('../', h='h1', id_t='t-com-p') + f"""
<section class="seccion"><div class="contenedor" style="max-width:860px">
  <p class="rotulo">Cómo funciona</p><h2 class="titulo-seccion">Entrás con un toque.</h2>
  <ol class="pasos">
    <li><b>Tocá el botón</b><p>Se abre WhatsApp con la invitación al grupo.</p></li>
    <li><b>Unite</b><p>Tocá "Unirse al grupo". Es gratis.</p></li>
    <li><b>Listo</b><p>Te llegan las promos, los descuentos y las rifas de Masherr.</p></li>
  </ol>
  <p style="margin-top:28px">{btn_comunidad()}</p>
</div></section>""", actual='comunidad/')

# ---------------------------------------------------------------- Mi cuenta
pagina('cuenta/index.html', 'Mi cuenta · Masherr', 'Tus datos, tus pedidos y tus productos favoritos en Masherr.', f"""
<section class="cuenta-cab oscuro"><div class="rayas" aria-hidden="true"></div><div class="contenedor"><p class="rotulo">Mi cuenta</p><h1 id="cuenta-hola">Hola.</h1>
  <p class="bajada">Guardá tus datos para pedir más rápido, revisá tus pedidos y tus favoritos.</p></div></section>
<div class="contenedor cuenta" id="cuenta-app">
  <nav class="cuenta-tabs" aria-label="Secciones de la cuenta"><a href="#datos" data-tab="datos">{ic('usuario')}Mis datos</a><a href="#pedidos" data-tab="pedidos">{ic('pedido')}Mis pedidos</a><a href="#favoritos" data-tab="favoritos">{ic('corazon')}Favoritos</a><a href="#empresa" data-tab="empresa">{ic('empresa')}Cuenta empresa</a></nav>
  <div class="cuenta-panel" id="panel"></div>
</div>""", scripts=['cuenta.js'], indexar=False)

# ---------------------------------------------------------------- Panel de administración (acceso controlado por Supabase)
pagina('admin/index.html', 'Panel · Masherr', 'Panel de administración de Masherr.', """
<section class="cuenta-cab oscuro"><div class="rayas" aria-hidden="true"></div><div class="contenedor"><p class="rotulo">Administración</p><h1>Panel de ventas</h1>
  <p class="bajada">Pedidos, ventas, clientes y cuentas empresa.</p></div></section>
<div class="contenedor adm" id="admin-app"><p class="ayuda">Cargando…</p></div>""", scripts=['admin.js'], indexar=False)

# ---------------------------------------------------------------- 404, sitemap
pagina('404.html', 'Página no encontrada · Masherr', 'No encontramos esta página.', f"""<section class="seccion"><div class="contenedor"><h1>No encontramos esta página.</h1>
<p class="bajada">Puede que el producto ya no esté publicado. Buscalo en la tienda o consultanos.</p>
<p><a class="boton" href="/tienda/">Ir a la tienda</a></p></div></section>""", indexar=False)
if CFG['dominio']:
    d = CFG['dominio'].rstrip('/')
    urls = ['', 'ferreteria-san-martin/', 'comunidad/', 'tienda/', 'empresas/', 'nosotros/', 'consumibles/'] + [f'categoria/{c[0]}/' for c in cats_usadas] + [f'producto/{p["slug"]}/' for p in productos]
    (SITIO / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'<url><loc>{d}/{u}</loc></url>\n' for u in urls) + '</urlset>\n')
    (SITIO / 'robots.txt').write_text(f'User-agent: *\nDisallow: /carrito/\nDisallow: /cuenta/\nDisallow: /admin/\nSitemap: {d}/sitemap.xml\n')
(SITIO / 'manifest.webmanifest').write_text(json.dumps({'name': 'Masherr Ferretería Industrial', 'short_name': 'Masherr', 'start_url': './', 'display': 'browser',
    'background_color': '#FFFFFF', 'theme_color': '#08090B', 'icons': [{'src': 'assets/img/icono-192.png', 'sizes': '192x192', 'type': 'image/png'}, {'src': 'assets/img/icono-512.png', 'sizes': '512x512', 'type': 'image/png'}]}, ensure_ascii=False))
print(f'{len(productos)} productos · {len(cats_usadas)} categorías · {sum(1 for p in productos if p["marca"])} con marca detectada')
