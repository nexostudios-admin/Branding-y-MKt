# Guía de impresión y fichas técnicas (A3 apaisado) · El Natural / Vital Grass · Nexo Social Media
# Usa las artes ya exportadas por render.js (build/out). Salida: build/guia.html -> render_guia.js
from pathlib import Path

R = Path(__file__).resolve().parent
O = 'out/'
FONTS = '../../manual/fonts/'
N = '../../manual/img/n/'
C = dict(bosque='#123F2B', hoja='#397D3A', brote='#88C34A', arena='#EBD091', tierra='#6C4A28', marfil='#F4EFDF', crudo='#FBF8F0')
PRENDA = {'verde': C['bosque'], 'arena': '#E6D3A3', 'cruda': '#EFE6CF'}

CSS = f'''
@font-face{{font-family:Cormorant;src:url({FONTS}cormorant-garamond-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Cormorant;src:url({FONTS}cormorant-garamond-latin-500-italic.woff2);font-weight:500;font-style:italic}}
@font-face{{font-family:Montserrat;src:url({FONTS}montserrat-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Montserrat;src:url({FONTS}montserrat-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Montserrat;src:url({FONTS}montserrat-latin-600-normal.woff2);font-weight:600}}
@page{{size:420mm 297mm;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Montserrat,sans-serif;color:#1B2A21;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{width:420mm;height:297mm;position:relative;overflow:hidden;background:{C["crudo"]};padding:18mm 20mm 16mm;break-after:page;display:flex;flex-direction:column}}
.pg:last-child{{break-after:auto}}
.cab{{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:0.3mm solid {C["bosque"]};padding-bottom:5mm;margin-bottom:9mm}}
.cab h1{{font:600 30pt/1 Cormorant;color:{C["bosque"]}}}
.cab span{{font:500 8.5pt Montserrat;color:{C["hoja"]};text-align:right;line-height:1.5}}
.pie{{position:absolute;left:20mm;right:20mm;bottom:8mm;display:flex;justify-content:space-between;font:500 7pt Montserrat;color:#6b766e}}
.grid{{display:grid;gap:8mm;flex:1;min-height:0}}
.grid>*{{min-width:0;min-height:0}}
.fig{{background:#fff;border:0.25mm solid #ddd3b8;border-radius:2mm;padding:6mm;display:flex;flex-direction:column;gap:4mm;min-height:0;min-width:0;overflow:hidden}}
.fig .im{{flex:1;display:flex;align-items:center;justify-content:center;gap:5mm;min-height:0;position:relative}}
.fig .im>svg{{position:absolute;inset:0}}
.fig .im img{{flex:1 1 0;min-width:0;height:100%;object-fit:contain;filter:drop-shadow(0 0.8mm 1.6mm rgba(0,0,0,.18))}}
.fig h3{{font:600 13pt/1.1 Cormorant;color:{C["bosque"]}}}
.fig p{{font:400 7.6pt/1.45 Montserrat;color:#3c4a40}}
.fig b{{font-weight:600;color:{C["bosque"]}}}
table{{border-collapse:collapse;width:100%;font:400 8pt/1.4 Montserrat}}
td,th{{text-align:left;padding:2mm 3mm;border-bottom:0.2mm solid #ddd3b8;vertical-align:top}}
th{{font-weight:600;color:{C["hoja"]};font-size:7pt;letter-spacing:.06em}}
.sw{{display:grid;grid-template-columns:repeat(6,1fr);gap:5mm}}
.sw div{{border-radius:2mm;overflow:hidden;border:0.25mm solid #ddd3b8;background:#fff}}
.sw i{{display:block;height:34mm}}
.sw p{{padding:3mm;font:400 7.5pt/1.5 Montserrat}}
.sw b{{display:block;font:600 12pt Cormorant;color:{C["bosque"]}}}
.nota{{font:400 8pt/1.5 Montserrat;color:#3c4a40}}
.nota b{{color:{C["bosque"]}}}
'''

paginas = []


def pagina(titulo, sub, cuerpo):
    n = len(paginas) + 1
    paginas.append(f'''<section class="pg"><div class="cab"><h1>{titulo}</h1><span>{sub}</span></div>{cuerpo}
<div class="pie"><span>El Natural · Vital Grass · Guía de impresión y packaging</span><span>Nexo Social Media · {n:02d}</span></div></section>''')


def fig(imgs, titulo, texto, estilo=''):
    ims = ''.join(f'<img src="{O}{i}" alt="">' for i in imgs)
    return f'<div class="fig" style="{estilo}"><div class="im">{ims}</div><h3>{titulo}</h3><p>{texto}</p></div>'


# ---------- dibujos técnicos de prendas (SVG) ----------
def gorra(prenda, arte):
    col = PRENDA[prenda]
    lin = '#0b2a1c' if prenda != 'verde' else '#0a2518'
    sea = 'rgba(0,0,0,.25)' if prenda != 'verde' else 'rgba(255,255,255,.18)'
    return f'''<svg viewBox="0 0 400 330" style="width:100%;height:100%">
<path d="M58,250 C58,118 140,62 200,62 C260,62 342,118 342,250 Z" fill="{col}" stroke="{lin}" stroke-width="1.2"/>
<path d="M200,62 L200,250 M200,62 C150,90 120,170 118,250 M200,62 C250,90 280,170 282,250" fill="none" stroke="{sea}" stroke-width="1" stroke-dasharray="3 3"/>
<circle cx="200" cy="63" r="6" fill="{col}" stroke="{lin}" stroke-width="1.2"/>
<circle cx="150" cy="120" r="3" fill="none" stroke="{sea}"/><circle cx="250" cy="120" r="3" fill="none" stroke="{sea}"/>
<path d="M40,246 Q200,286 360,246 L366,262 Q200,330 34,262 Z" fill="{col}" stroke="{lin}" stroke-width="1.2"/>
<path d="M48,258 Q200,312 352,258" fill="none" stroke="{sea}" stroke-dasharray="3 3"/>
<image href="{O}{arte}" x="161" y="110" width="78" height="95" preserveAspectRatio="xMidYMid meet"/>
</svg>'''


TEE = 'M140,40 Q200,62 260,40 L338,68 L392,160 L336,186 L318,150 L318,430 L82,430 L82,150 L64,186 L8,160 L62,68 Z'


def remera(prenda, arte, espalda=False):
    col = PRENDA[prenda]
    lin = '#0a2518'
    sea = 'rgba(0,0,0,.25)' if prenda != 'verde' else 'rgba(255,255,255,.18)'
    cuello = 'M140,40 Q200,60 260,40' if espalda else 'M140,40 Q200,102 260,40'
    art = (f'<image href="{O}{arte}" x="135" y="85" width="130" height="135" preserveAspectRatio="xMidYMin meet"/>' if espalda else
           f'<image href="{O}{arte}" x="222" y="100" width="44" height="30" preserveAspectRatio="xMidYMid meet"/>')
    return f'''<svg viewBox="0 0 400 440" style="width:100%;height:100%">
<path d="{TEE}" fill="{col}" stroke="{lin}" stroke-width="1.2" stroke-linejoin="round"/>
<path d="{cuello}" fill="none" stroke="{lin}" stroke-width="1.2"/><path d="M134,38 Q200,{70 if espalda else 112} 266,38" fill="none" stroke="{sea}" stroke-dasharray="3 3"/>
<path d="M64,186 L82,150 M336,186 L318,150" stroke="{sea}" stroke-dasharray="3 3"/>
{art}</svg>'''


def delantal(prenda, pechera, bolsillo):
    col = PRENDA[prenda]
    lin = '#0a2518'
    sea = 'rgba(0,0,0,.25)' if prenda != 'verde' else 'rgba(255,255,255,.18)'
    return f'''<svg viewBox="0 0 400 540" style="width:100%;height:100%">
<path d="M146,40 Q200,-40 254,40" fill="none" stroke="{lin}" stroke-width="6"/>
<path d="M136,40 L264,40 L264,165 Q300,180 330,200 L330,525 L70,525 L70,200 Q100,180 136,165 Z" fill="{col}" stroke="{lin}" stroke-width="1.2"/>
<path d="M70,206 L20,232 M330,206 L380,232" stroke="{lin}" stroke-width="5" stroke-linecap="round"/>
<rect x="128" y="318" width="144" height="92" fill="none" stroke="{sea}" stroke-width="1.2" stroke-dasharray="3 3"/>
<image href="{O}{pechera}" x="148" y="62" width="104" height="70" preserveAspectRatio="xMidYMid meet"/>
<image href="{O}{bolsillo}" x="150" y="344" width="100" height="36" preserveAspectRatio="xMidYMid meet"/>
</svg>'''


def tote(prenda, arte):
    col = PRENDA[prenda]
    lin = '#0a2518'
    return f'''<svg viewBox="0 0 400 470" style="width:100%;height:100%">
<path d="M130,140 C130,30 170,20 170,140 M230,140 C230,20 270,30 270,140" fill="none" stroke="{lin}" stroke-width="9" stroke-linecap="round"/>
<path d="M130,140 C130,40 165,32 165,140 M235,140 C235,32 270,40 270,140" fill="none" stroke="{col}" stroke-width="6"/>
<rect x="70" y="130" width="260" height="320" rx="3" fill="{col}" stroke="{lin}" stroke-width="1.2"/>
<image href="{O}{arte}" x="118" y="175" width="164" height="170" preserveAspectRatio="xMidYMid meet"/>
</svg>'''


def caja_svg(svg, titulo, texto):
    return f'<div class="fig"><div class="im">{svg}</div><h3>{titulo}</h3><p>{texto}</p></div>'


# ---------- 01 · portada, paleta y cómo usar ----------
pal = [('Verde bosque', C['bosque'], 'C91 M50 Y81 K56', 'Fondos, logo, textos'),
       ('Verde hoja', C['hoja'], 'C80 M24 Y92 K28', 'Vital Grass, detalles'),
       ('Verde brote', C['brote'], 'C53 M0 Y87 K0', 'Brotes, acentos'),
       ('Arena', C['arena'], 'C6 M16 Y50 K0', 'Estampas sobre verde'),
       ('Marfil', C['marfil'], 'C3 M5 Y14 K0 · ref.', 'Fondo de etiquetas'),
       ('Tierra', C['tierra'], 'C20 M61 Y86 K45', 'Kraft, madera')]
sw = ''.join(f'<div><i style="background:{h}"></i><p><b>{n}</b>{h}<br>{cm}<br><span style="color:#6b766e">{u}</span></p></div>' for n, h, cm, u in pal)
cuerpo = f'''<div style="display:grid;grid-template-columns:1.05fr 1fr;gap:14mm;flex:1">
<div style="display:flex;flex-direction:column;gap:8mm">
 <img src="{N}el-natural-apilado.png" style="width:120mm" alt="">
 <p style="font:600 22pt/1.15 Cormorant;color:{C["bosque"]}">Todo lo necesario para imprimir etiquetas, tarjetas, gorras, remeras, delantales y bolsas con la identidad de El Natural.</p>
 <div class="nota">
 <p><b>Archivos por pieza.</b> PDF vectorial en RGB y en CMYK (para imprenta) con sangrado de 3 mm y marcas de corte; el troquel va en la última página, en magenta, y no se imprime. PNG a 300 dpi para revisar o para impresión digital.</p><br>
 <p><b>Indumentaria.</b> Artes de una tinta a tamaño real, fondo transparente, en PDF vectorial, SVG y PNG 300 dpi: listas para serigrafía, DTF, vinilo o bordado. Dos combinaciones: prenda verde con estampa arena, y prenda arena o cruda con estampa verde.</p><br>
 <p><b>Logos vectoriales.</b> En la carpeta 07: isotipo, logo apilado, logo con bajada, palabra y Vital Grass, en seis colores, en SVG y PDF.</p><br>
 <p><b>Antes de imprimir.</b> Pedir prueba de color (los Pantone se definen con la imprenta sobre la prueba). Las medidas de etiquetas y faja son de referencia: ajustarlas al envase y a la caja finales. El dorso de la etiqueta tiene los datos legales en blanco (RNE, RNPA, contenido neto, lote, vencimiento e información nutricional): completarlos antes de imprimir.</p>
 </div>
</div>
<div style="display:flex;flex-direction:column;gap:7mm">
 <div style="font:600 7pt Montserrat;color:{C["hoja"]};letter-spacing:.08em">PALETA DE IMPRESIÓN</div>
 <div class="sw" style="grid-template-columns:repeat(3,1fr)">{sw}</div>
 <table><tr><th>CARPETA</th><th>CONTENIDO</th></tr>
 <tr><td>01 Etiquetas y packaging</td><td>Etiqueta botella frente y dorso, etiqueta sachet, faja para caja, sticker de cierre, tag de caja regalo</td></tr>
 <tr><td>02 Tarjetas personales</td><td>Plantilla personal (nombre, cargo, contacto) y tarjeta institucional lista para imprimir</td></tr>
 <tr><td>03 Gorras</td><td>Frente (isotipo) y trasera (palabra), verde/arena y arena/verde</td></tr>
 <tr><td>04 Remeras</td><td>Pecho y espalda, dos combinaciones</td></tr>
 <tr><td>05 Delantales</td><td>Pechera y bolsillo, dos combinaciones</td></tr>
 <tr><td>06 Tote bag</td><td>Bolsa cruda con estampa verde y bolsa verde con estampa arena</td></tr>
 <tr><td>07 Logos vectoriales</td><td>SVG y PDF en bosque, hoja, arena, marfil, negro y blanco</td></tr></table>
</div></div>'''
pagina('Guía de impresión y packaging', 'El Natural · Vital Grass<br>Diciembre 2026', cuerpo)

# ---------- 02 · etiquetas ----------
E = '01 Etiquetas y packaging/'
cuerpo = f'''<div class="grid" style="grid-template-columns:1.25fr 1fr 1.25fr;grid-template-rows:minmax(0,1fr)">
{fig([E + "etiqueta-botella-frente.png", E + "etiqueta-botella-dorso.png"], "Etiqueta de botella · 70 × 100 mm", "<b>Frente</b> con troquel en arco y <b>dorso</b> rectangular con puntas redondeadas (r 3 mm). Papel autoadhesivo blanco o ilustración mate, apto para heladera y humedad (recomendado: film o papel con laminado). Datos legales del dorso a completar.")}
{fig([E + "etiqueta-sachet.png"], "Etiqueta de sachet · 80 × 110 mm", "Autoadhesiva sobre sachet o doypack. Fondo verde bosque al corte, con sangrado. Íconos: prensado en frío, 100 % natural, sin aditivos y cultivo propio.")}
<div style="display:grid;grid-template-rows:minmax(0,1fr) minmax(0,1fr);gap:8mm;min-height:0">
{fig([E + "faja-caja.png"], "Faja para caja · 300 × 60 mm", "Largo de referencia: perímetro de la caja + 2 cm de solapa. Papel ilustración 170–200 g mate.")}
{fig([E + "sticker-cierre.png", E + "tag-caja-regalo_frente.png", E + "tag-caja-regalo_dorso.png"], "Sticker Ø 50 mm y tag Ø 60 mm", "Sticker para cerrar la caja regalo. Tag colgante frente y dorso (“Para / De”) con perforación de 4 mm; cartulina 350 g.")}
</div></div>'''
pagina('Etiquetas y packaging', 'PDF RGB y CMYK · sangrado 3 mm · troquel en magenta<br>PNG 300 dpi', cuerpo)

# ---------- 03 · tarjetas ----------
T = '02 Tarjetas personales/'
cuerpo = f'''<div class="grid" style="grid-template-columns:1fr 1fr;grid-template-rows:minmax(0,1fr) auto">
{fig([T + "tarjeta-personal-PLANTILLA_frente.png", T + "tarjeta-personal-PLANTILLA_dorso.png"], "Tarjeta personal · plantilla", "90 × 50 mm. Se completa con nombre, cargo, teléfono y e-mail de cada persona (lo armamos al recibir los datos).")}
{fig([T + "tarjeta-institucional_frente.png", T + "tarjeta-institucional_dorso.png"], "Tarjeta institucional · lista para imprimir", "90 × 50 mm. Para entregar con cada pedido o en el local: Instagram, web y pedidos por mensaje.")}
<div class="nota" style="grid-column:1/-1"><b>Papel sugerido:</b> ilustración mate 350 g o algodón 300 g. Terminación opcional: laca sectorizada sobre el logo del frente o hot stamping dorado mate en arena (consultar con la imprenta). Frente verde bosque al corte: pedir sangrado y revisar el registro.</div>
</div>'''
pagina('Tarjetas', 'Frente y dorso · 90 × 50 mm · sangrado 3 mm', cuerpo)

# ---------- 04 · gorras ----------
G = '03 Gorras/'
cuerpo = f'''<div class="grid" style="grid-template-columns:1fr 1fr 0.9fr">
{caja_svg(gorra("verde", G + "gorra-frente_prenda-verde_estampa-arena.png"), "Gorra verde · bordado arena", "Frente: isotipo de 55 mm de alto, centrado en el panel delantero. Trasera: “EL NATURAL” de 60 mm de ancho sobre la abertura.")}
{caja_svg(gorra("arena", G + "gorra-frente_prenda-arena_estampa-verde.png"), "Gorra arena · bordado verde", "Misma ubicación y medidas. Hilo verde bosque, lo más cercano a #123F2B.")}
<div class="fig"><h3>Producción</h3><table>
<tr><th>PIEZA</th><th>MEDIDA</th><th>ARCHIVO</th></tr>
<tr><td>Frente</td><td>55 mm alto</td><td>gorra-frente_*.pdf / .svg</td></tr>
<tr><td>Trasera</td><td>60 mm ancho</td><td>gorra-trasera_*.pdf / .svg</td></tr></table>
<p style="margin-top:3mm"><b>Técnica sugerida:</b> bordado plano. El arco del isotipo mide cerca de 1 mm de espesor a 55 mm y se afina en las puntas: pedir al bordador el ponchado con prueba previa; si no resuelve bien, subir a 60 mm o resolver el arco en satén.</p>
<p><b>Color de prenda:</b> verde lo más cercano a bosque (#123F2B) y arena o beige cercano a #EBD091; validar con muestra de tela.</p></div>
</div>'''
pagina('Gorras', 'Verde con arena · Arena con verde', cuerpo)

# ---------- 05 · remeras ----------
Rm = '04 Remeras/'
cuerpo = f'''<div class="grid" style="grid-template-columns:1fr 1fr 1fr 1fr 0.95fr">
{caja_svg(remera("verde", Rm + "remera-pecho_prenda-verde_estampa-arena.png"), "Verde · frente", "Logo apilado de 90 mm en el pecho izquierdo.")}
{caja_svg(remera("verde", Rm + "remera-espalda_prenda-verde_estampa-arena.png", True), "Verde · espalda", "Isotipo y lema, 280 mm de ancho, a 8–10 cm del cuello.")}
{caja_svg(remera("arena", Rm + "remera-pecho_prenda-arena_estampa-verde.png"), "Arena · frente", "Misma ubicación, tinta verde bosque.")}
{caja_svg(remera("arena", Rm + "remera-espalda_prenda-arena_estampa-verde.png", True), "Arena · espalda", "Para remeras crudas o arena.")}
<div class="fig"><h3>Producción</h3><p><b>Técnica:</b> serigrafía a una tinta (tinta al agua o plastisol mate) o DTF. Sobre prenda verde, la tinta arena necesita base blanca.</p>
<p><b>Medidas:</b> pecho 90 mm de ancho; espalda 280 × 290 mm. Para talles chicos se puede reducir la espalda al 85 %.</p>
<p><b>Archivos:</b> remera-pecho_* y remera-espalda_* en PDF vectorial y PNG 300 dpi con fondo transparente; el pecho también en SVG.</p></div>
</div>'''
pagina('Remeras', 'Indumentaria · serigrafía o DTF a una tinta', cuerpo)

# ---------- 06 · delantales ----------
D = '05 Delantales/'
cuerpo = f'''<div class="grid" style="grid-template-columns:1fr 1fr 0.9fr">
{caja_svg(delantal("verde", D + "delantal-pechera_prenda-verde_estampa-arena.png", D + "delantal-bolsillo_prenda-verde_estampa-arena.png"), "Delantal verde · estampa arena", "Pechera: logo apilado de 200 mm de ancho. Bolsillo: Vital Grass de 110 mm.")}
{caja_svg(delantal("arena", D + "delantal-pechera_prenda-arena_estampa-verde.png", D + "delantal-bolsillo_prenda-arena_estampa-verde.png"), "Delantal arena · estampa verde", "Para gabardina cruda o lino arena.")}
<div class="fig"><h3>Producción</h3><p><b>Técnica:</b> serigrafía, DTF o bordado (en bordado, reducir la pechera a 120–140 mm).</p>
<p><b>Ubicación:</b> la pechera, centrada, a 6–7 cm del borde superior. El bolsillo, centrado sobre el bolsillo.</p>
<p><b>Archivos:</b> delantal-pechera_* y delantal-bolsillo_* en PDF, SVG y PNG 300 dpi transparente.</p></div>
</div>'''
pagina('Delantales', 'Indumentaria del local y eventos', cuerpo)

# ---------- 07 · tote ----------
Tb = '06 Tote bag/'
cuerpo = f'''<div class="grid" style="grid-template-columns:1fr 1fr 0.9fr">
{caja_svg(tote("cruda", Tb + "tote_prenda-cruda_estampa-verde.png"), "Bolsa cruda · estampa verde", "Logo apilado con Vital Grass, 240 mm de ancho.")}
{caja_svg(tote("verde", Tb + "tote_prenda-verde_estampa-arena.png"), "Bolsa verde · estampa arena", "Misma composición, tinta arena.")}
<div class="fig"><h3>Producción</h3><p><b>Técnica:</b> serigrafía a una tinta sobre lienzo o algodón.</p><p><b>Medida:</b> 240 × 250 mm, centrada, a 6 cm del borde superior en bolsas de 38 × 42 cm. Ajustar al tamaño de la bolsa.</p></div>
</div>'''
pagina('Tote bag', 'Bolsas para regalo y eventos', cuerpo)

(R / 'build' / 'guia.html').write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Guía de impresión</title><style>{CSS}</style></head><body>{"".join(paginas)}</body></html>')
print(len(paginas), 'páginas')
