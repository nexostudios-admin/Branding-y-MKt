# Genera el manual de marca El Natural × Vital Grass en A4 vertical y A4 horizontal desde un único contenido.
# Versión 2: sin páginas separadoras, dos temas por hoja, letra mediana.  Uso: python3 gen_manual.py
import os
D = os.path.dirname(os.path.abspath(__file__))
W = '../web/img/'
S = 'img/svg/'

CSS = r'''
@font-face{font-family:Cormorant;src:url(fonts/cormorant-garamond-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:Cormorant;src:url(fonts/cormorant-garamond-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Cormorant;src:url(fonts/cormorant-garamond-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Cormorant;src:url(fonts/cormorant-garamond-latin-500-italic.woff2);font-weight:500;font-style:italic}
@font-face{font-family:Montserrat;src:url(fonts/montserrat-latin-300-normal.woff2);font-weight:300}
@font-face{font-family:Montserrat;src:url(fonts/montserrat-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Montserrat;src:url(fonts/montserrat-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:Montserrat;src:url(fonts/montserrat-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Allura;src:url(fonts/allura-latin-400-normal.woff2)}
:root{--bosque:#123F2B;--hoja:#397D3A;--brote:#88C34A;--beige:#F4EFDF;--tierra:#EBD091;--crudo:#FBF8EE;--tx:#173628;--mut:#4f6457;--linea:#d8cdb0;--mal:#b3261e}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html,body{background:#777}
body{font:400 10.5pt/1.5 Montserrat,sans-serif;color:var(--tx);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pag{width:var(--W);height:var(--H);position:relative;overflow:hidden;background:var(--beige);padding:17mm 14mm 15mm;display:flex;flex-direction:column;page-break-after:always}
.pag.crudo{background:var(--crudo)}
.pag.verde{background:var(--bosque);color:#eef0e2}
.run{position:absolute;top:7mm;left:14mm;right:14mm;display:flex;justify-content:space-between;align-items:baseline;font-size:8pt;color:var(--mut);letter-spacing:.02em}
.run b{font-weight:600;color:var(--hoja)}
.folio{position:absolute;bottom:6mm;left:14mm;right:14mm;display:flex;justify-content:space-between;align-items:baseline;font-size:8pt;color:var(--mut)}
.folio b{font:600 13pt Cormorant,serif;color:var(--hoja)}
.verde .run,.verde .folio{color:#9fb79e}.verde .run b,.verde .folio b{color:var(--brote)}
/* módulos: dos temas por hoja */
.mods{flex:1;min-height:0;display:grid;gap:0}
.v .mods{grid-template-rows:var(--r,1fr 1fr)}
.h .mods{grid-template-columns:var(--c,1fr 1fr)}
.mod{display:grid;min-height:0;gap:7mm}
.v .mod{grid-template-columns:64mm minmax(0,1fr)}
.v .mod.st{grid-template-columns:none;grid-template-rows:auto minmax(0,1fr);gap:4mm}
.h .mod{grid-template-rows:auto minmax(0,1fr)}
.h .solo .mod{grid-template-columns:86mm minmax(0,1fr);grid-template-rows:none}
.v .mod+.mod{border-top:.3mm solid var(--linea);padding-top:7mm;margin-top:7mm}
.h .mod+.mod{border-left:.3mm solid var(--linea);padding-left:8mm;margin-left:8mm}
.verde .mod+.mod{border-color:#2c5a40}
.tx{display:flex;flex-direction:column}
.h .mod .tx{min-height:0}
.vs{min-height:0;display:flex;flex-direction:column;gap:3mm}
.num{font:600 11pt Cormorant,serif;color:var(--hoja);letter-spacing:.04em;margin-bottom:1mm}
.verde .num{color:var(--brote)}
h2{font:600 25pt/1.04 Cormorant,serif;color:var(--bosque);letter-spacing:-.005em;margin-bottom:3mm}
.verde h2{color:#f4efdf}
.lead{font-size:11.5pt;line-height:1.48;color:var(--mut);margin-bottom:3mm}
.verde .lead{color:#c9d8c2}
.tx p+p{margin-top:2mm}
.tx b{font-weight:600}
.cap{font-size:8.5pt;line-height:1.35;color:var(--mut)}
.cap b{color:var(--tx);font-weight:600}
.nota{margin-top:auto;padding-top:3mm;font-size:8.5pt;line-height:1.4;color:var(--mut);border-top:.25mm solid var(--linea)}
.nota::before{content:"Nota · ";font-weight:600;color:#a8874a}
.verde .nota{color:#a9bfa8;border-color:#2c5a40}
table{width:100%;border-collapse:collapse;font-size:9.5pt;line-height:1.35;margin:1mm 0 2mm}
th{text-align:left;font-size:8pt;font-weight:600;color:var(--mut);padding:0 2mm 1.5mm 0;border-bottom:.35mm solid var(--tx);text-transform:uppercase;letter-spacing:.06em}
td{padding:1.8mm 2mm 1.8mm 0;border-bottom:.25mm solid var(--linea);vertical-align:top}
.verde th{color:#a9bfa8;border-color:#eef0e2}.verde td{border-color:#2c5a40}
.gr{display:grid;gap:3mm;flex:1;min-height:0;grid-auto-rows:minmax(0,1fr)}
.gr>*{min-height:0}
.h .gr.arch{grid-template-columns:1fr!important;gap:4mm!important}.h .arch .pend li{break-inside:avoid}.h .arch>div:last-child{grid-column:auto!important}
.gr.duo{grid-template-columns:none!important;grid-template-rows:minmax(0,1fr) minmax(0,1fr)}
.fig{display:flex;flex-direction:column;gap:1.5mm;min-height:0}
.fig>.tile,.fig>img{flex:1;min-height:0}
.tile{background:var(--crudo);border-radius:2mm;display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative;min-height:0}
.crudo .tile{background:var(--beige)}
.tile.b{background:var(--bosque)}.tile.h{background:var(--hoja)}.tile.t{background:var(--tierra)}.tile.w{background:#fff;box-shadow:inset 0 0 0 .25mm var(--linea)}
.tile img{width:76%;height:76%;object-fit:contain;display:block}
img.ph{width:100%;height:100%;object-fit:cover;border-radius:2mm;display:block}
.lista{list-style:none;font-size:9.5pt}
.lista li{display:flex;justify-content:space-between;gap:4mm;padding:1.7mm 0;border-bottom:.25mm solid var(--linea)}
.verde .lista li{border-color:#2c5a40}
.lista li span+span{white-space:nowrap;color:var(--mut);font-size:8.5pt}
.si,.no{padding-left:5.5mm;position:relative;margin-top:1.2mm}
.tx .si+.si,.tx .no+.no,.tx .si+.no{margin-top:1.2mm}
.si::before,.no::before{position:absolute;left:0;font-weight:700}
.si::before{content:"✓";color:var(--hoja)}.no::before{content:"✕";color:var(--mal)}
.verde .si::before{color:var(--brote)}
.panel{background:var(--crudo);border-radius:2mm;padding:5mm;min-height:0}
.crudo .panel{background:var(--beige)}
.mal{position:relative;background:var(--crudo);border-radius:2mm;display:flex;align-items:center;justify-content:center;overflow:hidden;flex:1;min-height:0}
.crudo .mal{background:var(--beige)}
.mal::after{content:"";position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - .3mm),var(--mal) calc(50% - .3mm),var(--mal) calc(50% + .3mm),transparent calc(50% + .3mm));opacity:.85}
.mal img{width:74%;height:62%;object-fit:contain}
.sw{display:flex;flex-direction:column;border-radius:2mm;overflow:hidden;min-height:0}
.sw .m{flex:1;min-height:0}
.sw .d{background:var(--crudo);padding:2.5mm;font-size:8pt;line-height:1.45}
.crudo .sw .d{background:#fff}
.sw .d b{display:block;font:600 12.5pt/1.05 Cormorant,serif;margin-bottom:1mm}
.ico{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2mm;text-align:center;font-size:8.5pt;font-weight:600;background:var(--crudo);border-radius:2mm;padding:3mm}
.crudo .ico{background:var(--beige)}
.ico img{width:72%;max-width:30mm;height:auto}
.ico.neg{background:var(--bosque);color:#f4efdf}
/* portada */
.portada{padding:0;display:grid}
.v .portada{grid-template-rows:1fr auto}
.h .portada{grid-template-columns:1.15fr 1fr}
.portada .marca{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:9mm}
.v .portada .le{width:112mm}.h .portada .le{width:100mm}
.v .portada .vg{width:68mm}.h .portada .vg{width:60mm}
.portada .pie{background:var(--bosque);color:#eef0e2;padding:12mm 14mm;display:flex;flex-direction:column;gap:7mm}
.h .portada .pie{justify-content:space-between;padding:16mm 14mm 12mm}
.portada .pie .t{font:600 34pt/1 Cormorant,serif;color:#f4efdf}
.portada .pie .s{font-size:9pt;color:#a9bfa8;margin-top:2mm}
.portada .idx{display:grid;gap:0 8mm;font-size:9pt}
.portada .idx{grid-template-columns:1fr 1fr}
.h .portada .idx{font-size:8pt;gap:0 5mm}.h .portada .idx div{padding:1.1mm 0}.h .portada .idx b{font-size:9.5pt}
.h .portada .pie .t{font-size:30pt}
.portada .idx div{display:flex;justify-content:space-between;gap:3mm;padding:1.4mm 0;border-bottom:.25mm solid #2c5a40}
.portada .idx b{font:600 11pt Cormorant,serif;color:var(--brote)}
.portada .cred{display:flex;justify-content:space-between;align-items:end;font-size:8.5pt;color:#a9bfa8;gap:6mm}
.portada .cred strong{color:#fff;font-weight:600;font-size:10pt}
'''

ICONS = {'natural':('100-natural','100% natural'),'aditivos':('sin-aditivos','Sin aditivos'),'organico':('organico','Orgánico'),
         'frio':('prensado-en-frio','Prensado en frío'),'vida':('fuente-de-vida','Fuente de vida')}
def icon(k, col='bosque', cls='', label=None):
    f, l = ICONS[k]
    return f'<div class="ico {cls}"><img src="{S}{f}_{col}.svg" alt="">{label or l}</div>'
def fig(inner, cap, cls='tile', style=''):
    return f'<div class="fig"><div class="{cls}" style="{style}">{inner}</div><p class="cap">{cap}</p></div>'
def foto(src, cap, pos='center'):
    return f'<div class="fig"><img class="ph" src="{src}" style="object-position:{pos}" alt=""><p class="cap">{cap}</p></div>'
def mal(inner, cap, style=''):
    return f'<div class="fig"><div class="mal" style="{style}">{inner}</div><p class="cap">{cap}</p></div>'
def M(num, titulo, texto, vis, cls=''):
    return f'<div class="mod {cls}"><div class="tx"><div class="num">{num}</div><h2>{titulo}</h2>{texto}</div><div class="vs">{vis}</div></div>'

P = []   # (sección, tema, módulos, filas_v, cols_h, solo)
def pag(sec, mods, tema='', r='1fr 1fr', c='1fr 1fr'):
    solo = len(mods) == 1
    P.append(dict(sec=sec, mods=mods, tema=tema, r='1fr' if solo else r, c='1fr' if solo else c, solo=solo))

# ================= 01 · LA MARCA =================
pag('01 · La marca', [
 M('1.1', 'Volver a la tierra es volver a vos.',
  '''<p class="lead">El Natural cultiva su propio pasto de trigo y lo transforma en productos para el día a día. La promesa: volver a lo esencial, al origen, a la tierra.</p>
  <table><tr><td><b>Concepto</b></td><td>Volver a la tierra es volver a vos.</td></tr>
  <tr><td><b>Frase comercial</b></td><td>Salud viva, todos los días.</td></tr>
  <tr><td><b>Personalidad</b></td><td>Premium botánica: elegante y cercana.</td></tr>
  <tr><td><b>Instagram</b></td><td>@elnaturalvitalgrass</td></tr></table>''',
  f'''<div class="gr"><img class="ph" src="{W}local.jpg" alt=""></div><p class="cap"><b>Tienda de Nordelta.</b> El concepto hecho espacio. Render de referencia.</p>'''),
 M('1.2', 'Una marca madre, un producto insignia',
  '''<p class="lead">El Natural es la empresa. Vital Grass, su producto insignia: clorofila orgánica de brotes jóvenes de trigo.</p>
  <p class="si">Toda pieza lleva la firma El Natural.</p><p class="si">El Natural va arriba o a la izquierda.</p>
  <p class="si">El isotipo del brote es de El Natural.</p><p class="si">Las nuevas líneas siguen el esquema de Vital Grass.</p>''',
  f'''<div class="gr duo" style="grid-template-columns:1fr 1fr">
   {fig(f'<img src="{S}el-natural_color.svg" alt="">','<b>Marca madre.</b> Origen, confianza, transparencia.')}
   {fig(f'<img src="{S}vital-grass_color.svg" alt="">','<b>Producto insignia.</b> Vitalidad, frescura, pureza.')}</div>''')])

pag('01 · La marca', [
 M('1.3', 'Logotipo El Natural',
  '''<p class="lead">La firma principal: isotipo, nombre y concepto.</p>
  <p><b>Isotipo.</b> Un brote de trigo que nace de la semilla, abrazado por un arco: la tierra que lo contiene.</p>
  <p><b>Nombre.</b> EL NATURAL en Cormorant Garamond, mayúsculas, verde bosque.</p>
  <p><b>Bajada.</b> Montserrat Medium en mayúsculas espaciadas. Se omite en tamaños chicos.</p>''',
  f'<div class="gr"><div class="tile"><img src="{S}el-natural_color.svg" style="max-width:80%;max-height:80%" alt=""></div></div>'),
 M('1.4', 'Área de seguridad y tamaño mínimo',
  '''<p class="lead">La unidad x es la altura de la "E". Alrededor del logo queda libre siempre 1x.</p>
  <table><tr><th>Versión</th><th>Impreso</th><th>Digital</th></tr>
  <tr><td><b>Con bajada</b></td><td>35 mm</td><td>180 px</td></tr><tr><td><b>Sin bajada</b></td><td>25 mm</td><td>120 px</td></tr>
  <tr><td><b>Isotipo</b></td><td>8 mm</td><td>32 px</td></tr><tr><td><b>Vital Grass</b></td><td>25 mm</td><td>120 px</td></tr></table>''',
  f'''<div class="gr"><div class="tile" style="background-color:var(--crudo);background-image:linear-gradient(var(--linea) .2mm,transparent .2mm),linear-gradient(90deg,var(--linea) .2mm,transparent .2mm);background-size:5mm 5mm">
   <div style="position:relative;padding:9%;outline:.35mm dashed var(--hoja);height:80%;display:flex;justify-content:center;align-items:center"><img src="{S}el-natural_color.svg" style="max-width:none;max-height:100%;height:100%" alt="">
   <span style="position:absolute;top:-5mm;left:0;font-size:8pt;font-weight:600;color:var(--hoja)">1x</span><span style="position:absolute;bottom:-5mm;right:0;font-size:8pt;font-weight:600;color:var(--hoja)">x = altura de la "E"</span></div></div></div>''')], 'crudo')

pag('01 · La marca', [
 M('1.5', 'Versiones',
  '''<p class="lead">La vertical a color sobre beige es la principal. La horizontal va en espacios bajos y anchos: cabeceras, fachadas, firmas de mail.</p>
  <p class="nota">La horizontal es una propuesta de Nexo Social Media armada con las piezas aprobadas. Requiere aprobación de El Natural.</p>''',
  f'''<div class="gr duo" style="grid-template-columns:1fr 1.5fr">
   {fig(f'<img src="{S}el-natural_color.svg" alt="">','<b>Vertical</b> · principal')}
   {fig(f'<img src="{S}el-natural-horizontal_color.svg" style="max-width:86%" alt="">','<b>Horizontal</b> · isotipo a la izquierda, separado 1x')}</div>'''),
 M('1.6', 'Una tinta y negativos',
  '''<p class="lead">Con una sola tinta, fondo oscuro o grabado, el logo va entero en un color de la paleta.</p>
  <p class="si">Bosque sobre claro, beige sobre bosque.</p><p class="si">Negro solo en documentos y sellos.</p>
  <p class="si">Arena clara para sellos y etiquetas.</p><p class="no">Nunca dos colores mezclados en el isotipo.</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">
   {fig(f'<img src="{S}el-natural_bosque.svg" alt="">','<b>Bosque</b>')}
   {fig(f'<img src="{S}el-natural_beige.svg" alt="">','<b>Beige</b> sobre bosque','tile b')}
   {fig(f'<img src="{S}el-natural_blanco.svg" alt="">','<b>Blanco</b> sobre hoja','tile h')}
   {fig(f'<img src="{S}el-natural_negro.svg" alt="">','<b>Negro</b> · documentos','tile w')}
   {fig(f'<img src="{S}isotipo_brote.svg" style="max-height:62%" alt="">','<b>Isotipo</b> brote','tile b')}
   {fig(f'<img src="{S}isotipo_bosque.svg" style="max-height:62%" alt="">','<b>Isotipo</b> sobre arena clara','tile t')}</div>''')], r='0.8fr 1.2fr')

pag('01 · La marca', [
 M('1.7', 'Vital Grass',
  '''<p class="lead">Identidad cursiva, orgánica y fluida, con la hoja como remate. Verde hoja sobre claro; verde brote sobre bosque.</p>
  <p>La frase <b>"Salud viva, todos los días"</b> va debajo en mayúsculas espaciadas y se omite en tamaños chicos.</p>
  <p class="nota">Vital Grass no tiene isotipo propio: cuando necesita un símbolo usa el brote de El Natural.</p>''',
  f'''<div class="gr duo" style="grid-template-columns:1fr 1fr">
   {fig(f'<img src="{S}vital-grass_color.svg" alt="">','<b>Principal</b> · hoja sobre beige')}
   {fig(f'<img src="{S}vital-grass_brote.svg" alt="">','<b>Negativo</b> · brote sobre bosque','tile b')}</div>'''),
 M('1.8', 'Cómo conviven las dos marcas',
  '''<p class="lead">Tres combinaciones cubren todos los casos. Entre las dos marcas queda siempre una distancia mínima de 2x.</p>
  <p><b>Apilada.</b> Packaging, portadas y carteles.</p><p><b>Lado a lado.</b> Separadas por un filete; firmas y piezas anchas.</p>
  <p><b>Producto protagonista.</b> Campañas de Vital Grass con El Natural como firma.</p>''',
  f'''<div class="gr" style="grid-template-columns:1fr 1.3fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr)">
   <div class="fig" style="grid-row:span 2"><div class="tile" style="flex-direction:column;gap:7%"><img src="{S}el-natural_color.svg" style="max-height:42%" alt=""><img src="{S}vital-grass_color.svg" style="max-height:24%" alt=""></div><p class="cap"><b>Apilada</b></p></div>
   <div class="fig"><div class="tile" style="gap:6%"><img src="{S}el-natural_color.svg" style="max-width:36%" alt=""><span style="width:.3mm;align-self:stretch;margin:14% 0;background:var(--linea)"></span><img src="{S}vital-grass_color.svg" style="max-width:36%" alt=""></div><p class="cap"><b>Lado a lado</b></p></div>
   <div class="fig"><div class="tile" style="flex-direction:column;gap:4%"><img src="{S}vital-grass_color.svg" style="max-height:44%" alt=""><span style="font-size:6.5pt;font-weight:600;letter-spacing:.16em;color:var(--mut)">UN PRODUCTO DE</span><img src="{S}wordmark_color.svg" style="max-height:15%" alt=""></div><p class="cap"><b>Producto protagonista</b></p></div></div>''')], 'crudo', r='0.85fr 1.15fr')

L = f'<img src="{S}el-natural_color.svg" alt=""'
pag('01 · La marca', [
 M('1.9', 'Usos incorrectos',
  '''<p class="lead">El logo no se redibuja, no se deforma y no se recolorea. Siempre se usan los archivos oficiales de la marca.</p>
  <p class="no">Alterar los colores</p><p class="no">Estirar o deformar</p><p class="no">Rotar</p><p class="no">Agregar sombras o efectos</p>
  <p class="no">Cambiar la tipografía</p><p class="no">Usar fondos sin contraste</p><p class="no">Poner Vital Grass sobre El Natural</p>
  <p class="no">Invadir el área de seguridad</p><p class="no">Aplicar transparencias</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">
   {mal(L+' style="filter:hue-rotate(160deg) saturate(1.6)">','Colores alterados')}
   {mal(L+' style="transform:scaleX(1.45)">','Deformado')}
   {mal(L+' style="transform:rotate(-18deg)">','Rotado')}
   {mal(L+' style="filter:drop-shadow(1.2mm 1.2mm .8mm rgba(0,0,0,.55))">','Sombra')}
   {mal(f'<div style="display:flex;flex-direction:column;align-items:center;height:62%"><img src="{S}isotipo_color.svg" style="max-height:70%" alt=""><span style="font:800 12pt Arial,sans-serif;color:var(--bosque);margin-top:1.5mm">EL NATURAL</span></div>','Otra tipografía')}
   {mal(L+'>','Fondo sin contraste',f'background:url({W}local.jpg) center/cover')}
   {mal(f'<div style="display:flex;flex-direction:column;align-items:center;gap:2mm;height:70%;justify-content:center"><img src="{S}vital-grass_color.svg" style="max-height:40%" alt=""><img src="{S}el-natural_color.svg" style="max-height:45%" alt=""></div>','Orden invertido')}
   {mal(L+' style="max-height:50%;outline:1.5mm solid var(--brote);outline-offset:.5mm">','Marco en el área libre')}
   {mal(L+' style="opacity:.3">','Transparencia')}</div>''')])

# ================= 02 · SISTEMA VISUAL =================
SW = [('Verde bosque','#123F2B','18 63 43','C91 M0 Y81 K56','Textos, logo, fondos institucionales'),
      ('Verde hoja','#397D3A','57 125 58','C80 M24 Y97 K9','Vital Grass, botones, destacados'),
      ('Verde brote','#88C34A','136 195 74','C53 M0 Y87 K0','Acentos, textos grandes sobre bosque'),
      ('Beige natural','#F4EFDF','244 239 223','C6 M5 Y15 K0','Fondo principal'),
      ('Arena clara','#EBD091','235 208 145','C0 M11 Y38 K8','Sellos, etiquetas, detalles cálidos')]
sw = ''.join(f'<div class="sw"><div class="m" style="background:{h};{"box-shadow:inset 0 0 0 .25mm var(--linea)" if h=="#F4EFDF" else ""}"></div><div class="d"><b>{n}</b>{h}<br>RGB {r}<br>{c}</div></div>' for n,h,r,c,u in SW)
pag('02 · Sistema visual', [
 M('2.1', 'Paleta de color',
  '''<p class="lead">Cinco colores tomados del cultivo: el bosque, la hoja, el brote, la fibra natural y la arena.</p>
  <table>''' + ''.join(f'<tr><td><b>{n}</b></td><td>{u}</td></tr>' for n,h,r,c,u in SW) + '''</table>
  <p class="nota">Pantone de los tres verdes a definir. El CMYK del bosque se valida en prueba de color.</p>''',
  f'<div class="gr" style="grid-template-columns:repeat(5,1fr)">{sw}</div>'),
 M('2.2', 'Proporción y contraste',
  '''<p class="lead">Beige y bosque ocupan la mayor superficie. El brote es el acento: poco y en el lugar justo.</p>
  <p class="si">Bosque y beige entre sí: contraste AA para cualquier texto.</p><p class="si">Blanco sobre hoja para botones y titulares.</p>
  <p class="no">Brote sobre beige para textos: no se lee.</p><p class="no">Arena clara para textos sobre beige.</p>''',
  '''<div class="gr" style="grid-template-rows:minmax(0,1.1fr) minmax(0,1fr)">
   <div style="display:flex;border-radius:2mm;overflow:hidden;font-size:9pt;font-weight:600">
    <div style="flex:45;background:#F4EFDF;box-shadow:inset 0 0 0 .25mm var(--linea);padding:3mm;display:flex;align-items:flex-end">Beige 45%</div>
    <div style="flex:30;background:#123F2B;color:#f4efdf;padding:3mm;display:flex;align-items:flex-end">Bosque 30%</div>
    <div style="flex:13;background:#397D3A;color:#fff;padding:3mm 2mm;display:flex;align-items:flex-end">13%</div>
    <div style="flex:7;background:#88C34A"></div><div style="flex:5;background:#EBD091"></div></div>
   <div class="gr" style="grid-template-columns:repeat(4,1fr)">
    <div class="tile" style="background:#F4EFDF;box-shadow:inset 0 0 0 .25mm var(--linea);font:600 22pt Cormorant,serif;color:#123F2B">Aa</div>
    <div class="tile b" style="font:600 22pt Cormorant,serif;color:#F4EFDF">Aa</div>
    <div class="tile h" style="font:600 22pt Cormorant,serif;color:#fff">Aa</div>
    <div class="tile b" style="font:600 22pt Cormorant,serif;color:#88C34A">Aa</div></div></div>''')], 'crudo', r='1.1fr 0.9fr')

pag('02 · Sistema visual', [
 M('2.3', 'Tipografías',
  '''<p class="lead">Tres familias con roles claros, todas de Google Fonts, para impreso y web.</p>
  <p><b>Cormorant Garamond.</b> Institucional y títulos.</p><p><b>Allura.</b> Solo Vital Grass y frases de hasta cinco palabras.</p>
  <p><b>Montserrat.</b> Textos, interfaz y bajadas.</p>''',
  '''<div class="gr">
   <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Institucional · títulos · Medium a Bold</p><p style="font:600 30pt/1.05 Cormorant,serif;color:var(--bosque)">Cormorant Garamond</p><p style="font:500 14pt Cormorant,serif;color:var(--mut)">AaBbCcDdEeFfGgHhIiJj 0123456789</p></div>
   <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Producto · solo Vital Grass</p><p style="font:400 40pt/1 Allura,cursive;color:var(--hoja)">Allura</p><p style="font:400 18pt Allura,cursive;color:var(--mut)">AaBbCcDdEeFfGg 0123</p></div>
   <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Textos y comunicación · Light a SemiBold</p><p style="font:600 24pt/1.1 Montserrat;color:var(--bosque)">Montserrat</p><p style="font:400 11pt Montserrat;color:var(--mut)">AaBbCcDdEeFfGgHhIiJj 0123456789</p></div></div>'''),
 M('2.4', 'Jerarquías',
  '''<p class="lead">Cuatro niveles alcanzan para cualquier pieza.</p>
  <table><tr><th>Nivel</th><th>Impreso</th><th>Web</th></tr>
  <tr><td><b>Título</b></td><td>28–40 pt</td><td>56–88 px</td></tr><tr><td><b>Subtítulo</b></td><td>18–24 pt</td><td>34–54 px</td></tr>
  <tr><td><b>Cuerpo</b></td><td>9–11 pt</td><td>16–17 px</td></tr><tr><td><b>Lema</b></td><td>8–9 pt</td><td>12–13 px</td></tr></table>
  <p class="cap">Cuerpo con interlínea 1,5 y hasta 70 caracteres por línea.</p>''',
  '''<div class="panel" style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:2mm">
   <div><p class="cap">Título · Cormorant 600</p><p style="font:600 30pt/1 Cormorant,serif;color:var(--bosque)">Volver a la tierra</p></div>
   <div><p class="cap">Subtítulo · Cormorant 600</p><p style="font:600 19pt/1.1 Cormorant,serif;color:var(--bosque)">Del brote a la botella</p></div>
   <div><p class="cap">Cuerpo · Montserrat 400</p><p style="font:400 10.5pt/1.5 Montserrat">Cultivamos nuestro propio pasto de trigo y lo cosechamos joven, en su verde más intenso.</p></div>
   <div><p class="cap">Lema · Montserrat 500, tracking +22%</p><p style="font:500 9pt Montserrat;letter-spacing:.22em">SALUD VIVA, TODOS LOS DÍAS</p></div></div>''')], r='1.05fr 0.95fr')

pag('02 · Sistema visual', [
 M('2.5', 'Iconografía',
  '''<p class="lead">Cinco íconos de trazo orgánico dentro de un círculo. Funcionan como sello de calidad.</p>
  <p>Verde bosque sobre beige, o blanco y brote sobre bosque. Tamaño mínimo: 10 mm o 40 px.</p>
  <p class="nota">"Orgánico", "Prensado en frío" y "Sin aditivos" se usan solo validados por El Natural; orgánico, con certificación vigente.</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(5,1fr);grid-template-rows:minmax(0,1fr) minmax(0,1fr)">
   {icon("natural")}{icon("aditivos")}{icon("organico")}{icon("frio")}{icon("vida")}
   {icon("natural","blanco","neg")}{icon("aditivos","brote","neg")}{icon("organico","blanco","neg")}{icon("frio","brote","neg")}{icon("vida","blanco","neg")}</div>''', 'st'),
 M('2.6', 'Fotografía',
  '''<p class="lead">Botánica y realista: luz natural, texturas reales y el verde del pasto como protagonista.</p>
  <p class="si">Luz natural lateral; planos cerrados de brotes, gotas y manos.</p><p class="si">Beige, madera clara, lino, piedra.</p>
  <p class="no">Stock genérico, filtros saturados o fríos.</p><p class="no">Antes y después, imágenes médicas.</p>
  <p class="nota">Renders de referencia hasta la sesión de fotos real.</p>''',
  f'''<div class="gr" style="grid-template-columns:1.1fr 1fr 1fr"><img class="ph" src="{W}botella.jpg" alt=""><img class="ph" src="{W}kit.jpg" alt=""><img class="ph" src="{W}tag.jpg" alt=""></div>''')], 'crudo')

# ================= 03 · APLICACIONES =================
pag('03 · Aplicaciones', [
 M('3.1', 'Packaging y etiquetas',
  '''<p class="lead">El Natural firma arriba, Vital Grass es protagonista y los íconos funcionan como sello.</p>
  <table><tr><td><b>Frente</b></td><td>Isotipo, marcas, descriptor, íconos, contenido neto</td></tr>
  <tr><td><b>Dorso</b></td><td>Nutrición, ingredientes, uso, lote, RNE/RNPA, QR</td></tr>
  <tr><td><b>Materiales</b></td><td>Papel natural, tintas mate, tapa arena clara</td></tr></table>
  <p class="nota">Rotulado según el Código Alimentario Argentino; formatos y registros a validar.</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">{foto(W+'botella.jpg','<b>Botella</b> 250 ml')}{foto(W+'sachet.jpg','<b>Sachet</b> 200 g')}{foto(W+'caja.jpg','<b>Caja</b>')}</div>'''),
 M('3.2', 'Indumentaria y merchandising',
  '''<p class="lead">Telas naturales en bosque y crudo, bordado o serigrafía en una tinta.</p>
  <p><b>Uniforme de tienda.</b> Remera bosque con isotipo arena clara, delantal de lino crudo y credencial beige.</p>
  <p class="nota">Propuesta orientativa de Nexo Social Media. Tela, proveedor y talles a definir.</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">{foto(W+'tote.jpg','<b>Tote</b> · lona bosque')}{foto(W+'gorra.jpg','<b>Gorra</b> · bordado')}{foto(W+'tag.jpg','<b>Etiqueta</b> · cartulina y yute')}</div>''')])

pag('03 · Aplicaciones', [
 M('3.3', 'Tienda Nordelta',
  '''<p class="lead">La filosofía hecha espacio: cultivo a la vista, madera, ladrillo y verde.</p>
  <p><b>Fachada.</b> Marquesina bosque con letras corpóreas beige.</p><p><b>Interior.</b> Pared de marca, estanterías de cultivo, barra de degustación.</p>
  <p><b>Cartel.</b> Circular, beige, logo apilado, soporte de hierro.</p>''',
  f'''<div class="gr" style="grid-template-columns:1.6fr 1fr"><img class="ph" src="{W}local.jpg" alt=""><img class="ph" src="{W}cartel.jpg" alt=""></div>'''),
 M('3.4', 'Papelería',
  '''<p class="lead">Papel con textura natural, una o dos tintas.</p>
  <p><b>Tarjeta</b> 85 × 55 mm, frente bosque con logo en negativo.</p><p><b>Hoja A4</b> con logo arriba y pie arena clara.</p><p><b>Sticker</b> circular arena clara para cierres.</p>
  <p class="nota">Mail, teléfono y dominio son de ejemplo.</p>''',
  f'''<div class="gr" style="grid-template-columns:1fr 1fr 0.8fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr)">
   <div class="tile b" style="box-shadow:0 .6mm 2mm rgba(0,0,0,.2)"><img src="{S}el-natural_beige.svg" style="max-width:50%" alt=""></div>
   <div class="tile w" style="flex-direction:column;align-items:flex-start;justify-content:space-between;padding:6%;box-shadow:0 .6mm 2mm rgba(0,0,0,.12)"><div style="display:flex;justify-content:space-between;width:100%"><div><b style="font:600 13pt Cormorant,serif;color:var(--bosque)">Nombre Apellido</b><div style="font-size:7.5pt;color:var(--mut)">Rol · El Natural</div></div><img src="{S}isotipo_color.svg" style="height:10mm;max-width:none" alt=""></div><div style="font-size:7.5pt;line-height:1.45">+54 11 0000-0000<br>hola@elnatural.com.ar<br>@elnaturalvitalgrass</div></div>
   <div class="tile" style="background:transparent;grid-row:span 2;flex-direction:column;gap:5mm"><div style="width:86%;aspect-ratio:1;border-radius:50%;background:var(--tierra);display:flex;align-items:center;justify-content:center"><img src="{S}isotipo_bosque.svg" style="max-height:56%" alt=""></div><span class="cap"><b>Sticker</b> arena clara</span></div>
   <div class="tile w" style="grid-column:span 2;flex-direction:row;align-items:center;justify-content:flex-start;padding:5% 6%;gap:6%;box-shadow:0 .6mm 2mm rgba(0,0,0,.12)"><img src="{S}el-natural-horizontal_color.svg" style="max-width:34%" alt=""><div style="flex:1;display:grid;gap:2mm"><i style="height:1mm;background:#e8e1cc;width:70%"></i><i style="height:1mm;background:#e8e1cc"></i><i style="height:1mm;background:#e8e1cc"></i><i style="height:1mm;background:#e8e1cc;width:80%"></i><i style="height:1mm;background:var(--tierra);margin-top:2mm"></i></div></div></div>''')], 'crudo')

pag('03 · Aplicaciones', [
 M('3.5', 'Redes sociales',
  '''<p class="lead">Instagram es el canal diario: una grilla que alterna foto real, pieza editorial y producto.</p>
  <table><tr><td><b>Post y carrusel</b></td><td>1080 × 1350</td></tr><tr><td><b>Historia y reel</b></td><td>1080 × 1920</td></tr><tr><td><b>Destacadas</b></td><td>Ícono bosque sobre beige</td></tr></table>
  <p class="nota">Zona segura en historias: 250 px libres arriba y abajo.</p>''',
  f'''<div class="gr" style="grid-template-columns:1.6fr 1fr">
   <div class="gr" style="grid-template-columns:repeat(3,1fr);gap:1mm">
    <img class="ph" style="border-radius:0" src="{W}botella.jpg" alt=""><div class="tile" style="border-radius:0;font:600 12pt/1.1 Cormorant,serif;color:var(--bosque);text-align:center;padding:2mm;background:var(--beige)">Qué es el pasto de trigo</div><img class="ph" style="border-radius:0" src="{W}local.jpg" alt="">
    <div class="tile b" style="border-radius:0;font:600 12pt/1.1 Cormorant,serif;color:#f4efdf;text-align:center;padding:2mm">Volver a la tierra es volver a vos.</div><img class="ph" style="border-radius:0" src="{W}kit.jpg" alt=""><div class="tile" style="border-radius:0;font:400 19pt Allura,cursive;color:var(--hoja);background:var(--beige)">Vital Grass</div></div>
   <div class="tile b" style="flex-direction:column;align-items:flex-start;justify-content:space-between;padding:7% 7%;border-radius:3mm">
    <span style="font-size:7pt;font-weight:600;letter-spacing:.14em;color:#a9bfa8">UNIVERSO NATURAL</span>
    <span style="font:600 17pt/1.05 Cormorant,serif;color:#f4efdf">Clorofila: qué sabemos y qué no</span>
    <span style="display:flex;justify-content:space-between;width:100%;align-items:center"><img src="{S}isotipo_brote.svg" style="height:8mm;max-width:none" alt=""><span style="font-size:7pt;font-weight:600;background:var(--brote);color:var(--bosque);padding:1.2mm 2.5mm;border-radius:5mm">Leé más</span></span></div></div>'''),
 M('3.6', 'Web',
  '''<p class="lead">El centro institucional, de conocimiento y comunidad. Misma paleta y tipografías, mucho aire.</p>
  <table><tr><td><b>Fondo</b></td><td>#F4EFDF · oscuro #0D2419</td></tr><tr><td><b>Texto</b></td><td>#123F2B · oscuro #EEF0E2</td></tr>
  <tr><td><b>Botones</b></td><td>Píldora · tarjetas radio 4 px</td></tr><tr><td><b>Ancho</b></td><td>1240 px máximo</td></tr></table>''',
  '''<div class="gr" style="grid-template-columns:3.2fr 1fr;align-items:center"><img src="img/web-desktop.jpg" style="width:100%;max-height:100%;object-fit:contain;border-radius:2mm;box-shadow:0 .6mm 2mm rgba(0,0,0,.15)" alt=""><img src="img/web-mobile.jpg" style="width:100%;max-height:100%;object-fit:contain;border-radius:3mm;box-shadow:0 .6mm 2mm rgba(0,0,0,.15)" alt=""></div>''')])

pag('03 · Aplicaciones · Cierre', [
 M('3.7', 'Identidad verbal',
  '''<p class="lead">El Natural habla de vos, con frases cortas y verbos concretos. Nunca promete curas.</p>
  <p><b>Serena.</b> Calma editorial. <b>Transparente.</b> Dice lo que se sabe y lo que no. <b>Cercana.</b> Como quien cultiva lo que vende.</p>''',
  '''<div class="gr" style="grid-template-columns:1fr 1fr;grid-template-rows:auto minmax(0,1fr)">
   <div class="panel"><p class="cap" style="color:var(--hoja);font-weight:600;margin-bottom:1mm">DECIMOS</p><p class="si">"Tu ritual verde de cada mañana."</p><p class="si">"Cultivado por nosotros, cosechado para vos."</p><p class="si">"Esto sabemos, y esto todavía no."</p><p class="si">"No reemplaza a tu médico."</p></div>
   <div class="panel"><p class="cap" style="color:var(--mal);font-weight:600;margin-bottom:1mm">NO DECIMOS</p><p class="no">"Cura", "desintoxica", "adelgaza"</p><p class="no">Datos de salud sin fuente</p><p class="no">"Superalimento milagroso"</p><p class="no">Testimonios con promesas médicas</p></div>
   <div class="panel" style="grid-column:span 2;background:var(--bosque);display:flex;flex-direction:column;justify-content:center;gap:2.5mm"><p class="cap" style="color:var(--brote);font-weight:600">ASÍ SUENA · INSTAGRAM</p><p style="font:500 15pt/1.25 Cormorant,serif;color:#f4efdf">Cosechamos el pasto de trigo a los diez días, cuando el verde está en su punto. Lo prensamos en frío y lo llevamos a tu mesa.</p><p style="font-size:8pt;color:#c9d8c2">Frase corta · un dato concreto · sin promesas de salud.</p></div></div>''', 'st'),
 M('4', 'Uso del manual',
  '''<p class="lead">Este manual es la referencia para cualquier pieza de El Natural y Vital Grass: impresa, digital o en el espacio físico. Ante una duda, la regla es volver a lo esencial.</p>''',
  '''<div class="gr arch" style="grid-template-columns:1.25fr 1fr;grid-auto-rows:auto;align-content:start;gap:7mm">
   <div><p class="cap" style="color:var(--hoja);font-weight:600;margin-bottom:1mm">FORMATOS</p><ul class="lista"><li><span>Imprenta y gran formato</span><span>PDF vectorial</span></li><li><span>Web y edición</span><span>SVG</span></li><li><span>Redes y presentaciones</span><span>PNG transparente</span></li><li><span>Color impreso / pantalla</span><span>CMYK / HEX · RGB</span></li><li><span>Tipografías</span><span>Google Fonts</span></li></ul></div>
   <div class="pend"><p class="cap" style="color:#a8874a;font-weight:600;margin-bottom:1mm">CÓMO USARLO</p><ul class="lista"><li><span>Usar archivos oficiales, nunca capturas</span></li><li><span>SVG o PDF para imprenta; PNG para digital</span></li><li><span>Respetar área libre y tamaño mínimo</span></li><li><span>Validar cada pieza antes de publicar</span></li><li><span>Ante una duda, consultar a Nexo</span></li></ul></div>
   <div style="grid-column:span 2;display:flex;justify-content:space-between;align-items:center;gap:6mm;border-top:.3mm solid var(--linea);padding-top:4mm"><img src="img/svg/el-natural-horizontal_color.svg" style="height:11mm" alt=""><p style="font-size:8.5pt;line-height:1.5;color:var(--mut);text-align:right"><b style="color:var(--tx)">Fabricio Benjamín Ortega · Nexo Social Media</b> · Dirección creativa y producción integral<br>Micaela Liporacci · Dirección de Social Media &nbsp;·&nbsp; Federico Aguirre · Dirección general</p></div></div>''', 'st')], 'crudo', r='0.95fr 1.05fr')

# ---------------- RENDER ----------------
def build(o):
    W_, H_ = ('210mm', '297mm') if o == 'v' else ('297mm', '210mm')
    out = [f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>El Natural · Manual de marca</title><style>@page{{size:{W_} {H_};margin:0}}:root{{--W:{W_};--H:{H_}}}{CSS}</style></head><body class="{o}">']
    idx = []
    for n, p in enumerate(P, 2):
        for m in p['mods']:
            num = m.split('class="num">')[1].split('<')[0]; t = m.split('<h2>')[1].split('<')[0]
            idx.append(f'<div><span>{num}&nbsp;&nbsp;{t}</span><b>{n}</b></div>')
    out.append(f'''<section class="pag portada"><div class="marca"><img class="le" src="{S}el-natural_color.svg" alt="El Natural"><img class="vg" src="{S}vital-grass_color.svg" alt="Vital Grass"></div>
<div class="pie"><div><div class="t">Manual de marca</div><div class="s">El Natural × Vital Grass · versión 2.0 · diciembre 2026</div></div>
<div class="idx">{''.join(idx)}</div>
<div class="cred"><span>Dirección creativa y producción integral<br><strong>Nexo Social Media</strong></span><img src="{S}isotipo_brote.svg" style="height:13mm" alt=""></div></div></section>''')
    for n, p in enumerate(P, 2):
        out.append(f'''<section class="pag {p["tema"]}{' solo' if p['solo'] else ''}" style="--r:{p['r']};--c:{p['c']}"><div class="run"><span><b>El Natural</b> · Manual de marca</span><span>{p["sec"]}</span></div>
<div class="mods{' solo' if p['solo'] else ''}">{''.join(p["mods"])}</div>
<div class="folio"><span>El Natural × Vital Grass</span><b>{n}</b></div></section>''')
    out.append('</body></html>')
    open(os.path.join(D, 'manual-vertical.html' if o == 'v' else 'manual-horizontal.html'), 'w').write('\n'.join(out))

build('v'); build('h')
print('ok', len(P) + 1, 'páginas')
