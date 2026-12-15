# Diseños de impresión y packaging · El Natural / Vital Grass · Nexo Social Media
# Genera los HTML a medida real (mm) y docs.json; render.js los exporta a PDF vectorial y PNG 300 dpi.
# Logos vectoriales: vec/*.svg (vectorizar.py). Iconos: marca/05 Iconografia/SVG.
import json, re, random, math, os
from pathlib import Path

R = Path(__file__).resolve().parent
OUT = R / 'build'
OUT.mkdir(exist_ok=True)
FONTS = '../../manual/fonts/'
PNG = '../../manual/img/n/'
ICO = R.parent / 'marca/05 Iconografia/SVG'

C = dict(bosque='#123F2B', hoja='#397D3A', brote='#88C34A', arena='#EBD091', tierra='#6C4A28',
         marfil='#F4EFDF', crudo='#FBF8F0', tinta='#1B2A21')
B, S = 3, 10  # sangrado y margen de marcas (mm)

CSS_BASE = f'''
@font-face{{font-family:Cormorant;src:url({FONTS}cormorant-garamond-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Cormorant;src:url({FONTS}cormorant-garamond-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Cormorant;src:url({FONTS}cormorant-garamond-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Cormorant;src:url({FONTS}cormorant-garamond-latin-500-italic.woff2);font-weight:500;font-style:italic}}
@font-face{{font-family:Montserrat;src:url({FONTS}montserrat-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Montserrat;src:url({FONTS}montserrat-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Montserrat;src:url({FONTS}montserrat-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Allura;src:url({FONTS}allura-latin-400-normal.woff2)}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:transparent}}
body{{font-family:Montserrat,sans-serif;color:{C['bosque']};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{position:relative;overflow:hidden;break-after:page}}
.pg:last-child{{break-after:auto}}
.abs{{position:absolute}}
.c{{left:0;right:0;display:flex;justify-content:center}}
svg{{display:block}}
'''

# ---------- recursos vectoriales ----------
VEC = {}
for f in (R / 'vec').glob('*.svg'):
    s = f.read_text()
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    inner = re.search(r'<svg[^>]*>(.*)</svg>', s, re.S).group(1)
    VEC[f.stem] = (vb, inner)


def logo(name, color, w=None, h=None, style=''):
    vb, inner = VEC[name]
    ar = vb[2] / vb[3]
    if w is None:
        w = h * ar
    if h is None:
        h = w / ar
    return (f'<svg viewBox="{" ".join(map(str, vb))}" style="width:{w:.2f}mm;height:{h:.2f}mm;color:{color};{style}" '
            f'xmlns="http://www.w3.org/2000/svg">{inner}</svg>')


def ar(name):
    vb = VEC[name][0]
    return vb[2] / vb[3]


def icono(name, color, size):
    s = (ICO / f'{name}_blanco.svg').read_text().replace('#FFFFFF', color)
    return re.sub(r'<svg ', f'<svg style="width:{size}mm;height:{size}mm" ', s, count=1)


def img(src, w=None, h=None, style=''):
    d = (f'width:{w}mm;' if w else '') + (f'height:{h}mm;' if h else '')
    return f'<img src="{PNG}{src}" style="{d}display:block;{style}" alt="">'


def pasto(w, h, seed=3, n=90, tonos=('bosque', 'hoja', 'brote'), alto=(0.45, 1.0)):
    """Franja de brotes de pasto de trigo, vectorial."""
    rnd = random.Random(seed)
    W, H = w * 10, h * 10
    grads, capas = [], {0: [], 1: []}
    pal = {'bosque': (C['bosque'], C['hoja']), 'hoja': (C['hoja'], C['brote']), 'brote': (C['hoja'], '#A9D46B')}
    for k, t in enumerate(tonos):
        a, b = pal[t]
        grads.append(f'<linearGradient id="g{seed}{k}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>')
    for i in range(n):
        capa = 0 if i < n * 0.45 else 1
        x = rnd.uniform(-0.02, 1.02) * W
        hh = rnd.uniform(*alto) * H * (0.8 if capa == 0 else 1)
        bw = rnd.uniform(0.006, 0.014) * W
        lean = rnd.uniform(-0.16, 0.16) * hh
        tx, ty = x + lean, H - hh
        c1x, c1y = x - bw * 0.3 + lean * 0.35, H - hh * 0.55
        c2x, c2y = x + bw * 0.6 + lean * 0.45, H - hh * 0.5
        k = rnd.randrange(len(tonos)) if capa else 0
        capas[capa].append(f'<path d="M{x - bw / 2:.1f},{H + 2:.1f} Q{c1x:.1f},{c1y:.1f} {tx:.1f},{ty:.1f} Q{c2x:.1f},{c2y:.1f} {x + bw / 2:.1f},{H + 2:.1f}Z" fill="url(#g{seed}{k})"/>')
    return (f'<svg viewBox="0 0 {W:.0f} {H:.0f}" preserveAspectRatio="none" style="width:{w}mm;height:{h}mm" xmlns="http://www.w3.org/2000/svg">'
            f'<defs>{"".join(grads)}</defs>{"".join(capas[0])}{"".join(capas[1])}</svg>')


# ---------- documentos con sangrado y marcas de corte ----------
DOCS = []


def marcas(tw, th):
    W, H = tw + 2 * (B + S), th + 2 * (B + S)
    x0, y0, x1, y1 = S + B, S + B, S + B + tw, S + B + th
    L, g = 6, B + 1
    ln = []
    for x in (x0, x1):
        ln += [(x, y0 - g - L, x, y0 - g), (x, y1 + g, x, y1 + g + L)]
    for y in (y0, y1):
        ln += [(x0 - g - L, y, x0 - g, y), (x1 + g, y, x1 + g + L, y)]
    p = ''.join(f'<line x1="{a}" y1="{b}" x2="{c}" y2="{d}"/>' for a, b, c, d in ln)
    return (f'<svg class="abs" style="left:0;top:0;width:{W}mm;height:{H}mm" viewBox="0 0 {W} {H}">'
            f'<g stroke="#000" stroke-width="0.1">{p}</g></svg>')


def doc(carpeta, nombre, titulo, tw, th, paginas, troquel=None, nota=''):
    """paginas: lista de (etiqueta, fondo, html en coordenadas del corte)."""
    W, H = tw + 2 * (B + S), th + 2 * (B + S)
    pgs = []
    for et, bg, html in paginas:
        slug = (f'<div class="abs" style="left:{S + B}mm;bottom:1.5mm;width:{W - 2 * (S + B)}mm;font:500 4.6pt/1.3 Montserrat;color:#444">'
                f'EL NATURAL · {titulo} · {et} · {tw} × {th} mm al corte · sangrado {B} mm{(" · " + nota) if nota else ""} · Nexo Social Media</div>')
        pgs.append(f'''<section class="pg" style="width:{W}mm;height:{H}mm">
<div class="abs bleed" style="left:{S}mm;top:{S}mm;width:{tw + 2 * B}mm;height:{th + 2 * B}mm;overflow:hidden;background:{bg}">
<div class="abs t" style="left:{B}mm;top:{B}mm;width:{tw}mm;height:{th}mm">{html}</div></div>{marcas(tw, th)}{slug}</section>''')
    if troquel:
        pgs.append(f'''<section class="pg" style="width:{W}mm;height:{H}mm">
<svg class="abs" style="left:{S + B}mm;top:{S + B}mm;width:{tw}mm;height:{th}mm;overflow:visible" viewBox="0 0 {tw} {th}">
<path d="{troquel}" fill="none" stroke="#EC008C" stroke-width="0.25"/></svg>{marcas(tw, th)}
<div class="abs" style="left:{S + B}mm;bottom:1.5mm;width:{W - 2 * (S + B)}mm;font:500 4.6pt/1.3 Montserrat;color:#EC008C">TROQUEL · {titulo} · línea de corte, no se imprime</div></section>''')
    escribir(carpeta, nombre, W, H, pgs, png=[('.t', len(paginas))], transparente=False)


def arte(carpeta, nombre, w, h, html, fondo_prueba, svg=None):
    """Arte de una tinta, tamaño real, fondo transparente (serigrafía, bordado, DTF)."""
    pg = f'<section class="pg" style="width:{w}mm;height:{h}mm">{html}</section>'
    escribir(carpeta, nombre, w, h, [pg], png=[('.pg', 1)], transparente=True, fondo=fondo_prueba)
    DOCS[-1]['svg'] = svg  # (logo, color, ancho mm) para exportar SVG de una tinta


def escribir(carpeta, nombre, W, H, pgs, png, transparente, fondo=None):
    f = OUT / f'{nombre}.html'
    f.write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{nombre}</title><style>{CSS_BASE}'
                 f'@page{{size:{W}mm {H}mm;margin:0}}</style></head><body>{"".join(pgs)}</body></html>')
    DOCS.append(dict(html=f.name, carpeta=carpeta, nombre=nombre, w=W, h=H, png=png, transparente=transparente, fondo=fondo))


# ================= 01 · ETIQUETAS Y PACKAGING =================
E = '01 Etiquetas y packaging'
ig = f'<span style="display:inline-flex;align-items:center;gap:1mm"><svg viewBox="0 0 24 24" style="width:2.2mm;height:2.2mm"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>@elnaturalvitalgrass</span>'

# Etiqueta de botella · frente (forma de arco) y dorso
tw, th = 70, 100
arco = f'M0,{th} L0,30 C0,10 14,0 35,0 C56,0 70,10 70,30 L70,{th} Z'
frente = f'''
<div class="abs c" style="top:9mm">{img("isotipo.png", h=22)}</div>
<div class="abs c" style="top:33mm">{logo("el-natural", C["bosque"], w=54)}</div>
<div class="abs c" style="top:46.5mm">{logo("vital-grass-bajada", C["hoja"], w=44)}</div>
<div class="abs c" style="top:62mm;font:500 6pt Montserrat;color:{C["bosque"]}">{ig}</div>
<div class="abs" style="left:-{B}mm;bottom:-{B}mm">{pasto(tw + 2 * B, 33, seed=7, n=150)}</div>'''
fila = lambda k, v='': f'<div style="display:flex;gap:1.5mm;align-items:flex-end;border-bottom:0.15mm solid {C["bosque"]}55;padding:1.1mm 0 0.6mm"><b style="font-weight:600;white-space:nowrap">{k}</b><span style="flex:1">{v}</span></div>'
dorso = f'''
<div class="abs" style="left:6mm;right:6mm;top:7mm">
 <div style="font:600 13pt/1 Cormorant;color:{C["bosque"]}">Jugo de pasto de trigo</div>
 <div style="font:italic 500 9pt/1.2 Cormorant;color:{C["hoja"]};margin-top:1mm">prensado en frío</div>
 <div style="font:400 6pt/1.4 Montserrat;color:{C["tinta"]};margin-top:2.5mm"><b style="font-weight:600">Ingredientes:</b> jugo de brotes de pasto de trigo. Sin agua ni aditivos.</div>
 <div style="font:600 6.5pt/1.3 Montserrat;color:{C["bosque"]};margin-top:2mm;letter-spacing:.04em">CONSERVAR REFRIGERADO</div>
 <div style="margin-top:2.5mm;border:0.2mm dashed {C["hoja"]};border-radius:1.2mm;height:17mm;display:flex;align-items:center;justify-content:center;text-align:center;font:400 5.5pt/1.35 Montserrat;color:{C["hoja"]};padding:0 3mm">Información nutricional<br>(completar con el análisis de laboratorio de Vital Grass)</div>
 <div style="font:400 5.8pt/1.2 Montserrat;color:{C["tinta"]};margin-top:2mm">{fila("Contenido neto:")}{fila("Lote:")}{fila("Vencimiento:")}{fila("RNE N°:")}{fila("RNPA N°:")}</div>
 <div style="font:400 5.2pt/1.4 Montserrat;color:{C["tinta"]};margin-top:2mm">Elaborado por: ____________________ · Nordelta, Buenos Aires, Argentina.</div>
 <div style="font:400 5pt/1.4 Montserrat;color:#46564B;margin-top:1.2mm">Vital Grass es un alimento. No reemplaza una alimentación variada ni la consulta con un profesional de la salud.</div>
</div>
<div class="abs" style="left:6mm;right:6mm;bottom:5mm;display:flex;justify-content:space-between;align-items:center;font:500 5.5pt Montserrat;color:{C["bosque"]}">
 {logo("isotipo", C["bosque"], h=7)}{ig}</div>'''
redondeado = f'M3,0 H{tw - 3} Q{tw},0 {tw},3 V{th - 3} Q{tw},{th} {tw - 3},{th} H3 Q0,{th} 0,{th - 3} V3 Q0,0 3,0 Z'
doc(E, 'etiqueta-botella-frente', 'Etiqueta botella · frente', tw, th, [('frente', C['marfil'], frente)], troquel=arco,
    nota='medida de referencia: ajustar al envase')
doc(E, 'etiqueta-botella-dorso', 'Etiqueta botella · dorso', tw, th, [('dorso', C['crudo'], dorso)], troquel=redondeado,
    nota='completar datos legales antes de imprimir')

# Etiqueta para sachet (autoadhesiva, fondo verde)
tw, th = 80, 110
sellos = [('prensado-en-frio', 'Prensado<br>en frío'), ('100-natural', '100 %<br>natural'), ('sin-aditivos', 'Sin<br>aditivos'), ('organico', 'Cultivo<br>propio')]
filas = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:1.2mm;width:15mm">{icono(i, C["arena"], 9)}<span style="font:500 5.3pt/1.2 Montserrat;color:{C["marfil"]};text-align:center">{t}</span></div>' for i, t in sellos)
sachet = f'''
<div class="abs c" style="top:9mm">{img("isotipo-crema.png", h=24)}</div>
<div class="abs c" style="top:35mm">{logo("el-natural", C["marfil"], w=62)}</div>
<div class="abs c" style="top:50mm">{logo("vital-grass-bajada", C["arena"], w=50)}</div>
<div class="abs c" style="top:70mm;gap:2.5mm">{filas}</div>
<div class="abs" style="left:-{B}mm;bottom:-{B}mm;opacity:.95">{pasto(tw + 2 * B, 16, seed=11, n=140, tonos=("bosque", "hoja", "brote"), alto=(0.3, 1))}</div>'''
doc(E, 'etiqueta-sachet', 'Etiqueta sachet', tw, th, [('frente', C['bosque'], sachet)], troquel=redondeado.replace('70', '80').replace('100', '110') if False else
    f'M3,0 H{tw - 3} Q{tw},0 {tw},3 V{th - 3} Q{tw},{th} {tw - 3},{th} H3 Q0,{th} 0,{th - 3} V3 Q0,0 3,0 Z')

# Faja para caja y caja regalo
tw, th = 300, 60
faja = f'''
<div class="abs" style="left:0;right:0;top:0;bottom:0;display:flex;align-items:center;justify-content:center;gap:9mm">
 {img("isotipo-crema.png", h=38)}
 <div style="display:flex;flex-direction:column;align-items:center;gap:4mm">{logo("el-natural", C["marfil"], w=96)}</div>
 <div style="width:0.25mm;height:36mm;background:{C["arena"]}88"></div>
 {logo("vital-grass-bajada", C["arena"], w=78)}
</div>
<div class="abs" style="left:8mm;top:0;bottom:0;display:flex;align-items:center;font:500 6pt Montserrat;color:{C["arena"]};writing-mode:vertical-rl;transform:rotate(180deg)">{ig}</div>
<div class="abs" style="right:8mm;top:0;bottom:0;display:flex;align-items:center;font:500 6pt Montserrat;color:{C["arena"]};writing-mode:vertical-rl">Nordelta · Buenos Aires</div>'''
doc(E, 'faja-caja', 'Faja para caja', tw, th, [('faja', C['bosque'], faja)], troquel=f'M0,0 H{tw} V{th} H0 Z',
    nota='largo de referencia: ajustar al perímetro de la caja + 2 cm de cierre')

# Sticker de cierre circular
d = 50
txt = 'VOLVER A LA TIERRA ES VOLVER A VOS · SALUD VIVA, TODOS LOS DÍAS · '
sticker = f'''
<svg class="abs" style="left:0;top:0;width:{d}mm;height:{d}mm" viewBox="0 0 {d} {d}">
 <defs><path id="circ" d="M{d / 2},{d / 2} m-19.2,0 a19.2,19.2 0 1,1 38.4,0 a19.2,19.2 0 1,1 -38.4,0"/></defs>
 <circle cx="{d / 2}" cy="{d / 2}" r="23.2" fill="none" stroke="{C["hoja"]}" stroke-width="0.25"/>
 <circle cx="{d / 2}" cy="{d / 2}" r="15.6" fill="none" stroke="{C["hoja"]}" stroke-width="0.2"/>
 <text font-family="Montserrat" font-weight="600" font-size="2.35" letter-spacing="0.42" fill="{C["bosque"]}"><textPath href="#circ" textLength="118.5">{txt}</textPath></text>
</svg>
<div class="abs c" style="top:13.2mm">{img("isotipo.png", h=15)}</div>
<div class="abs c" style="top:29.5mm">{logo("el-natural-palabra", C["bosque"], w=22)}</div>'''
doc(E, 'sticker-cierre', 'Sticker de cierre', d, d, [('sticker', C['marfil'], sticker)],
    troquel=f'M{d / 2},0 a{d / 2},{d / 2} 0 1,1 -0.01,0 Z')

# Tag colgante para caja regalo (frente y dorso)
tag_f = f'''
<div class="abs c" style="top:11mm">{img("isotipo-crema.png", h=17)}</div>
<div class="abs c" style="top:30mm">{logo("el-natural", C["marfil"], w=40)}</div>
<div class="abs c" style="top:40.5mm">{logo("vital-grass-bajada", C["arena"], w=30)}</div>'''
lin = lambda k: f'<div style="display:flex;gap:1.5mm;align-items:flex-end;width:36mm;font:500 6.5pt Montserrat;color:{C["bosque"]}"><span>{k}</span><span style="flex:1;border-bottom:0.2mm solid {C["hoja"]}"></span></div>'
tag_d = f'''
<div class="abs c" style="top:13mm;font:italic 500 15pt/1 Cormorant;color:{C["bosque"]}">Un regalo vivo.</div>
<div class="abs c" style="top:20mm;font:500 5.6pt Montserrat;color:{C["hoja"]};letter-spacing:.06em">SALUD VIVA, TODOS LOS DÍAS</div>
<div class="abs" style="left:0;right:0;top:28mm;display:flex;flex-direction:column;align-items:center;gap:3.2mm">{lin("Para")}{lin("De")}</div>
<div class="abs c" style="bottom:5mm">{logo("isotipo", C["hoja"], h=6)}</div>'''
d = 60
circ = f'M{d / 2},0 a{d / 2},{d / 2} 0 1,1 -0.01,0 Z M{d / 2},4.5 m-2,0 a2,2 0 1,0 4,0 a2,2 0 1,0 -4,0'
doc(E, 'tag-caja-regalo', 'Tag colgante caja regalo', d, d, [('frente', C['bosque'], tag_f), ('dorso', C['marfil'], tag_d)], troquel=circ,
    nota='perforación Ø 4 mm')

# ================= 02 · TARJETAS PERSONALES =================
T = '02 Tarjetas personales'
tw, th = 90, 50
t_frente = f'''<div class="abs" style="inset:0;display:flex;align-items:center;justify-content:center">{logo("el-natural-apilado", C["arena"], w=50)}</div>'''
dato = lambda k, v: f'<div style="display:grid;grid-template-columns:13mm 1fr;gap:1mm;font:400 6.4pt/1.55 Montserrat;color:{C["tinta"]}"><span style="color:{C["hoja"]};font-weight:600;font-size:5.4pt;letter-spacing:.04em">{k}</span><span>{v}</span></div>'
t_dorso = f'''
<div class="abs" style="left:7mm;top:7.5mm">
 <div style="font:600 13pt/1 Cormorant;color:{C["bosque"]}">Nombre Apellido</div>
 <div style="font:500 6.2pt Montserrat;color:{C["hoja"]};margin-top:1.4mm;letter-spacing:.05em">CARGO</div>
</div>
<div class="abs" style="left:7mm;bottom:6.5mm">{dato("TEL.", "+54 9 11 XXXX XXXX")}{dato("E-MAIL", "nombre@dominio")}{dato("IG", "@elnaturalvitalgrass")}{dato("", "Nordelta, Buenos Aires")}</div>
<div class="abs" style="right:7mm;top:7.5mm">{img("isotipo.png", h=19)}</div>
<div class="abs" style="right:0;bottom:0;left:0;height:1.6mm;background:{C["bosque"]}"></div>'''
t_inst = f'''
<div class="abs" style="left:7mm;top:6.5mm">
 <div style="font:600 13pt/1.05 Cormorant;color:{C["bosque"]}">Jugo de pasto de trigo<br><i style="font-weight:500;color:{C["hoja"]}">prensado en frío.</i></div>
 <div style="font:500 6.2pt Montserrat;color:{C["tinta"]};margin-top:2mm">Cultivo propio en Nordelta.</div>
</div>
<div class="abs" style="left:7mm;bottom:6.5mm">{dato("WHATSAPP", "+54 9 223 669-2345")}{dato("E-MAIL", "elnaturaltalvitalgrass@gmail.com")}{dato("IG", "@elnaturalvitalgrass")}{dato("WEB", "elnatural.netlify.app")}</div>
<div class="abs" style="right:7mm;top:5.5mm;display:flex;flex-direction:column;align-items:center;gap:1.2mm">{img("isotipo.png", h=15)}{logo("vital-grass-bajada", C["hoja"], w=21)}</div>
<div class="abs" style="right:0;bottom:0;left:0;height:1.6mm;background:{C["bosque"]}"></div>'''
rect = lambda w, h: f'M0,0 H{w} V{h} H0 Z'
doc(T, 'tarjeta-personal-PLANTILLA', 'Tarjeta personal (plantilla)', tw, th,
    [('frente', C['bosque'], t_frente), ('dorso', C['marfil'], t_dorso)], nota='completar nombre, cargo y contacto')
doc(T, 'tarjeta-institucional', 'Tarjeta institucional', tw, th,
    [('frente', C['bosque'], t_frente), ('dorso', C['marfil'], t_inst)])

# ================= 03-06 · INDUMENTARIA (artes de una tinta) =================
VAR = [('verde', 'arena', C['arena'], C['bosque']), ('arena', 'verde', C['bosque'], C['arena'])]  # prenda, estampa, color tinta, fondo prueba


def centro(html):
    return f'<div class="abs" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center">{html}</div>'


for prenda, est, tinta, fondo in VAR:
    suf = f'prenda-{prenda}_estampa-{est}'
    # Gorra
    arte('03 Gorras', f'gorra-frente_{suf}', 46, 56, centro(logo('isotipo', tinta, h=55)), fondo, svg=('isotipo', tinta, 55 * ar('isotipo')))
    arte('03 Gorras', f'gorra-trasera_{suf}', 62, 9, centro(logo('el-natural-palabra', tinta, w=60)), fondo, svg=('el-natural-palabra', tinta, 60))
    # Remera
    arte('04 Remeras', f'remera-pecho_{suf}', 92, round(90 / ar('el-natural-apilado')) + 2, centro(logo('el-natural-apilado', tinta, w=90)), fondo, svg=('el-natural-apilado', tinta, 90))
    arte('04 Remeras', f'remera-espalda_{suf}', 280, 290, centro(
        logo('isotipo', tinta, h=165) +
        f'<div style="font:600 76pt/1 Cormorant;color:{tinta};text-align:center;margin-top:10mm;white-space:nowrap">Volver a la tierra<br><i style="font-weight:500">es volver a vos.</i></div>'), fondo)
    # Delantal
    arte('05 Delantales', f'delantal-pechera_{suf}', 202, round(200 / ar('el-natural-apilado')) + 2, centro(logo('el-natural-apilado', tinta, w=200)), fondo, svg=('el-natural-apilado', tinta, 200))
    arte('05 Delantales', f'delantal-bolsillo_{suf}', 112, round(110 / ar('vital-grass-bajada')) + 2, centro(logo('vital-grass-bajada', tinta, w=110)), fondo, svg=('vital-grass-bajada', tinta, 110))

# Tote: bolsa cruda con estampa verde, y bolsa verde con estampa arena
for prenda, est, tinta, fondo in [('cruda', 'verde', C['bosque'], '#EFE6CF'), ('verde', 'arena', C['arena'], C['bosque'])]:
    arte('06 Tote bag', f'tote_prenda-{prenda}_estampa-{est}', 242, 250, centro(
        logo('el-natural-apilado', tinta, w=240) + f'<div style="height:14mm"></div>' + logo('vital-grass-bajada', tinta, w=150)), fondo)

# ================= 07 · LOGOS VECTORIALES =================
for nombre in ['isotipo', 'el-natural-apilado', 'el-natural', 'el-natural-palabra', 'vital-grass-bajada']:
    for cn in ['bosque', 'hoja', 'arena', 'marfil', 'negro', 'blanco']:
        col = {'negro': '#000000', 'blanco': '#FFFFFF'}.get(cn, C.get(cn))
        w = 150 if nombre != 'isotipo' else 120
        h = w / ar(nombre)
        if nombre == 'isotipo':
            h, w = 150, 150 * ar(nombre)
        fondo = C['bosque'] if cn in ('arena', 'marfil', 'blanco') else C['marfil']
        arte('07 Logos vectoriales', f'{nombre}_{cn}', round(w + 2, 1), round(h + 2, 1), centro(logo(nombre, col, w=w)), fondo, svg=(nombre, col, w))

json.dump(DOCS, open(OUT / 'docs.json', 'w'), ensure_ascii=False, indent=1)
print(len(DOCS), 'documentos')
