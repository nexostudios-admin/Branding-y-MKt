# Lámina de identidad El Natural × Vital Grass (A4 vertical, una hoja). Uso: python3 gen_lamina.py
import os
D = os.path.dirname(os.path.abspath(__file__))
N, R, S = 'img/n/', 'img/mock/', 'img/svg/'

PAL = [('Verde bosque', '#122F18', 'C90 M44 Y100 K56'), ('Verde hoja', '#3D7D24', 'C74 M18 Y100 K8'),
       ('Verde brote', '#8BC34A', 'C56 M0 Y97 K0'), ('Arena clara', '#EDE6D9', 'C7 M9 Y15 K0'),
       ('Tierra', '#D9C9A3', 'C14 M20 Y36 K0')]
ICO = [('100-natural', 'Natural'), ('organico', 'Orgánico'), ('prensado-en-frio', 'Prensado<br>en frío'),
       ('sin-aditivos', 'Sin<br>aditivos'), ('fuente-de-vida', 'Fuente<br>de vida')]
L = f'<img src="{N}el-natural.png" alt=""'
MAL = [(L + ' style="filter:hue-rotate(150deg) saturate(1.6)">', 'No alterar<br>los colores'),
       (L + ' style="transform:scaleX(1.35);width:70%">', 'No distorsionar<br>proporciones'),
       (L + ' style="filter:drop-shadow(.8mm .8mm .6mm rgba(0,0,0,.6))">', 'No agregar<br>efectos'),
       (L + '>', 'No usar fondos<br>sin contraste', f'background:url({R}pasto.jpg) center/cover'),
       (f'<img src="{N}el-natural_contorno.png" alt="">', 'No convertir<br>en contorno')]

CSS = '''
@font-face{font-family:Cormorant;src:url(fonts/cormorant-garamond-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Montserrat;src:url(fonts/montserrat-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Montserrat;src:url(fonts/montserrat-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:Montserrat;src:url(fonts/montserrat-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Montserrat;src:url(fonts/montserrat-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Allura;src:url(fonts/allura-latin-400-normal.woff2)}
@font-face{font-family:Cinzel;src:url(fonts/cinzel-latin-500-normal.woff2);font-weight:500}
@page{size:210mm 297mm;margin:0}
:root{--b:#122F18;--h:#3D7D24;--br:#8BC34A;--a:#EDE6D9;--t:#D9C9A3;--c:#F7F3EA;--l:#d4c9ad;--mut:#4f6457;--mal:#b3261e}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#777}
body{font:400 7.6pt/1.4 Montserrat,sans-serif;color:var(--b);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.hoja{width:210mm;height:297mm;background:var(--c);display:grid;grid-template-rows:84mm 112mm 1fr;overflow:hidden;position:relative}
.et{font:700 6.6pt Montserrat;letter-spacing:.08em;text-transform:uppercase;color:var(--b)}
.et.l{display:block;padding-bottom:1.6mm;border-bottom:.3mm solid var(--h);margin-bottom:2.2mm}
.sub{font:600 5.6pt Montserrat;letter-spacing:.06em;text-transform:uppercase;color:var(--b);display:flex;align-items:center;gap:1.5mm;margin:2.6mm 0 1.4mm}
.sub::before{content:"";width:3mm;height:.3mm;background:var(--b)}
/* portada */
.top{position:relative;display:grid;grid-template-columns:1.12fr 1fr}
.top .ph{position:absolute;right:0;top:0;bottom:0;width:58%;background:url(img/mock/pasto.jpg) center/cover}
.top .ph::before{content:"";position:absolute;inset:0;background:linear-gradient(90deg,var(--c) 0%,rgba(247,243,234,.6) 22%,rgba(247,243,234,0) 50%)}
.top .mk{position:relative;z-index:1;padding:8mm 0 6mm 9mm;display:flex;flex-direction:column}
.top .mk .et{border-bottom:.3mm solid var(--h);padding-bottom:1.5mm;width:30mm;line-height:1.35}
.firma{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3.5mm}
.firma .le{width:104mm}.firma .vg{width:72mm}
.ig{display:flex;align-items:center;gap:2mm;font:600 8pt Montserrat}
.ig svg{width:4.6mm;height:4.6mm}
/* medio */
.medio{display:grid;grid-template-columns:50mm 47mm 1fr;padding:5mm 8mm 0;gap:0;border-top:.3mm solid var(--l)}
.col{padding:0 5mm;min-width:0}.col+.col{border-left:.3mm solid var(--l)}.col:first-child{padding-left:0}.col:last-child{padding-right:0}
.lg{display:flex;align-items:center;gap:2.5mm}.lg img{display:block}
.sep{width:.3mm;align-self:stretch;background:var(--l)}
.ty{display:grid;grid-template-columns:11mm 1fr;align-items:center;gap:2mm;margin-bottom:1.5mm}
.ty b{font-weight:600;font-size:6.8pt;display:block}
.dot{display:grid;grid-template-columns:8.5mm 1fr;gap:2.5mm;align-items:center;margin-bottom:2.8mm}
.dot i{width:8.5mm;height:8.5mm;border-radius:50%;display:block}
.dot b{display:block;font:700 6.6pt Montserrat;letter-spacing:.06em;text-transform:uppercase}
.dot span{font-size:6pt;line-height:1.35;color:#333;white-space:nowrap}
.ic{display:grid;grid-template-columns:repeat(5,1fr);gap:2mm;text-align:center;font:600 5.6pt/1.25 Montserrat;text-transform:uppercase;letter-spacing:.03em;margin-bottom:3mm}
.ic img{width:12mm;height:12mm;display:block;margin:0 auto 1.2mm}
.uc{display:grid;grid-template-columns:1fr 1.15fr .7fr;margin-bottom:3mm}
.uc>div{display:flex;flex-direction:column;align-items:center;gap:1.5mm;padding:0 2mm;text-align:center;font:600 5.6pt Montserrat;color:var(--mut)}
.uc>div+div{border-left:.3mm solid var(--l)}
.uc .bx{height:17mm;display:flex;align-items:center;justify-content:center;gap:1.5mm;flex-direction:column}
.ui{display:grid;grid-template-columns:repeat(5,1fr)}
.ui>div{text-align:center;font:500 5.4pt/1.25 Montserrat;padding:0 1mm}.ui>div+div{border-left:.3mm solid var(--l)}
.ui .x{position:relative;height:9mm;display:flex;align-items:center;justify-content:center;margin-bottom:1mm;overflow:hidden;border-radius:1mm}
.ui .x img{max-width:92%;max-height:8mm}
.ui .x::after{content:"";position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - .2mm),var(--mal) calc(50% - .2mm),var(--mal) calc(50% + .2mm),transparent calc(50% + .2mm))}
/* aplicaciones */
.apl{display:grid;grid-template-columns:repeat(12,1fr);grid-template-rows:1.45fr 1fr;gap:1.2mm;padding:1.2mm 0 0;position:relative}
.apl>div{position:relative;min-height:0;overflow:hidden;background-size:cover;background-position:center}
.apl .et{position:absolute;left:3mm;top:2.5mm;z-index:2;background:rgba(247,243,234,.85);padding:1mm 2mm;border-radius:1mm}
.redes{background:var(--b)!important;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2.5mm;color:var(--a);padding:3mm}
.redes .ig{color:var(--a);font-size:6.4pt}.redes .ig svg{width:3.6mm;height:3.6mm}
.apl>.pie{position:absolute;left:8mm;right:8mm;bottom:2.2mm;display:flex;justify-content:space-between;font:500 5.4pt Montserrat;color:rgba(247,243,234,.9);z-index:3;text-shadow:0 0 2mm rgba(0,0,0,.6)}
'''
IG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'

def sw(n, h, c):
    rgb = ' '.join(str(int(h[i:i+2], 16)) for i in (1, 3, 5))
    bd = 'box-shadow:inset 0 0 0 .3mm #cfc6b0;' if h == '#EDE6D9' else ''
    return f'<div class="dot"><i style="background:{h};{bd}"></i><div><b>{n}</b><span>{h}<br>RGB {rgb}<br>{c}</span></div></div>'

def mal(t):
    inner, cap = t[0], t[1]; st = t[2] if len(t) > 2 else ''
    return f'<div><div class="x" style="{st}">{inner}</div>{cap}</div>'

H = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><title>El Natural · Lámina de identidad</title><style>{CSS}</style></head><body>
<section class="hoja">
 <div class="top"><div class="mk"><span class="et">Manual de marca<br>Lámina de identidad</span>
  <div class="firma"><img class="le" src="{N}el-natural.png" alt="El Natural"><img class="vg" src="{N}vital-grass-bajada.png" alt="Vital Grass"><div class="ig">{IG}@elnaturalvitalgrass</div></div></div>
  <div class="ph"></div></div>

 <div class="medio">
  <div class="col"><span class="et l">Sistema de identidad</span>
   <div class="sub">Logo principal</div>
   <div class="lg" style="flex-direction:column;gap:1.5mm"><img src="{N}el-natural.png" style="width:40mm" alt=""><img src="{N}vital-grass-bajada.png" style="width:28mm" alt=""></div>
   <div class="sub">Versión horizontal</div>
   <div class="lg"><img src="{N}el-natural-palabra.png" style="width:21mm" alt=""><span class="sep"></span><img src="{N}vital-grass.png" style="width:18mm" alt=""></div>
   <div class="sub">Una tinta</div>
   <div class="lg"><img src="{N}el-natural-palabra_negro.png" style="width:21mm" alt=""><span class="sep"></span><img src="{N}vital-grass-bajada_negro.png" style="width:18mm" alt=""></div>
   <div class="sub">Tipografías</div>
   <div class="ty"><span style="font:600 17pt/1 Cormorant,serif">Aa</span><span><b>Cormorant Garamond</b>Títulos · Regular a Bold</span></div>
   <div class="ty"><span style="font:400 20pt/1 Allura,cursive;color:var(--h)">Aa</span><span><b>Allura</b>Frases cortas</span></div>
   <div class="ty"><span style="font:600 15pt/1 Montserrat">Aa</span><span><b>Montserrat</b>Textos · Light a Bold</span></div>
   <div class="ty"><span style="font:500 12pt/1 Cinzel,serif">AA</span><span><b>Cinzel</b>Bajadas y etiquetas</span></div>
  </div>
  <div class="col"><span class="et l">Paleta cromática</span>{''.join(sw(*p) for p in PAL)}
   <p style="font-size:6.2pt;line-height:1.4;color:var(--mut);margin-top:1mm">Se dice <b style="color:var(--b)">El NÁtural</b>: la hoja sobre la A es el acento.</p></div>
  <div class="col"><span class="et l">Iconografía</span>
   <div class="ic">{''.join(f'<div><img src="{S}{f}_bosque.svg" alt="">{t}</div>' for f, t in ICO)}</div>
   <span class="et l">Usos correctos</span>
   <div class="uc">
    <div>Versión principal<div class="bx"><img src="{N}el-natural.png" style="width:27mm" alt=""><img src="{N}vital-grass-bajada.png" style="width:18mm" alt=""></div></div>
    <div>Versión horizontal<div class="bx" style="flex-direction:row;gap:2mm"><img src="{N}isotipo.png" style="width:10mm" alt=""><span style="display:flex;flex-direction:column;gap:1mm;align-items:center"><img src="{N}el-natural.png" style="width:25mm" alt=""><img src="{N}vital-grass.png" style="width:15mm" alt=""></span></div></div>
    <div>Isotipo<div class="bx"><img src="{N}isotipo.png" style="width:16mm" alt=""></div></div></div>
   <span class="et l">Usos incorrectos</span>
   <div class="ui">{''.join(mal(m) for m in MAL)}</div>
  </div></div>

 <div class="apl">
  <div style="grid-column:span 3;background-image:url({R}botella.jpg)"><span class="et">Aplicaciones</span></div>
  <div style="grid-column:span 3;background-image:url({R}pouch.jpg)"></div>
  <div style="grid-column:span 2;background-image:url({R}caja.jpg)"></div>
  <div style="grid-column:span 4;background-image:url({R}local.jpg)"></div>
  <div style="grid-column:span 3;background-image:url({R}tote.jpg)"></div>
  <div style="grid-column:span 2;background-image:url({R}gorra.jpg)"></div>
  <div style="grid-column:span 2;background-image:url({R}tag.jpg)"></div>
  <div style="grid-column:span 3;background-image:url({R}tarjetas.jpg)"></div>
  <div class="redes" style="grid-column:span 2"><img src="{N}isotipo-crema.png" style="width:11mm" alt=""><img src="{N}el-natural-palabra-crema.png" style="width:24mm" alt=""><div class="ig">{IG}@elnaturalvitalgrass</div></div>
  <div class="pie"><span>El Natural × Vital Grass · Nordelta</span><span>Nexo Social Media · diciembre 2026</span></div>
 </div>
</section></body></html>'''
open(os.path.join(D, 'lamina-identidad.html'), 'w').write(H)
print('ok')
