# Genera el manual de marca El Natural × Vital Grass en dos orientaciones (A4 vertical y A4 horizontal)
# desde un único contenido. Uso: python3 gen_manual.py  →  manual-vertical.html, manual-horizontal.html
import os
D = os.path.dirname(os.path.abspath(__file__))
W = '../web/img/'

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
:root{--bosque:#123F2B;--hoja:#397D3A;--brote:#88C34A;--beige:#F4EFDF;--tierra:#C6A66B;--crudo:#FBF8EE;--tx:#173628;--mut:#566b5d;--linea:#d8cdb0;--mal:#b3261e}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html,body{background:#777}
body{font:400 11pt/1.55 Montserrat,sans-serif;color:var(--tx);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pag{width:var(--W);height:var(--H);position:relative;overflow:hidden;background:var(--beige);padding:22mm 18mm 20mm;display:flex;flex-direction:column;page-break-after:always}
.pag.crudo{background:var(--crudo)}
.pag.verde{background:var(--bosque);color:#eef0e2}
.run{position:absolute;top:9mm;left:18mm;right:18mm;display:flex;justify-content:space-between;font-size:8pt;color:var(--mut)}
.run b{font-weight:600;color:var(--tx)}
.folio{position:absolute;bottom:8mm;left:18mm;right:18mm;display:flex;justify-content:space-between;align-items:baseline;font-size:8pt;color:var(--mut)}
.folio b{font:600 13pt Cormorant,serif;color:var(--hoja)}
.verde .run,.verde .folio{color:#9fb79e}.verde .run b{color:#eef0e2}.verde .folio b{color:var(--brote)}
.cuerpo{flex:1;min-height:0;display:flex;flex-direction:column;gap:8mm}
.h .cuerpo{display:grid;grid-template-columns:96mm minmax(0,1fr);gap:14mm}
.texto{display:flex;flex-direction:column}
.h .texto{padding-right:2mm;border-right:.25mm solid var(--linea);padding-right:12mm;margin-right:-2mm}
.vis{flex:1;min-height:0;display:flex;flex-direction:column;gap:5mm}
.sec{font-size:9pt;font-weight:600;color:var(--hoja);margin-bottom:3mm;display:flex;gap:3mm;align-items:baseline}
.sec span{font:600 15pt Cormorant,serif}
.verde .sec{color:var(--brote)}
h1{font:600 34pt/1.02 Cormorant,serif;letter-spacing:-.01em;color:var(--bosque);margin-bottom:5mm}
.verde h1{color:#f4efdf}
.lead{font-size:13pt;line-height:1.5;color:var(--mut);margin-bottom:5mm}
.verde .lead{color:#c9d8c2}
.texto p+p{margin-top:3mm}
.cap{font-size:8.5pt;line-height:1.4;color:var(--mut)}
.cap b{color:var(--tx);font-weight:600}
.verde .cap{color:#a9bfa8}.verde .cap b{color:#eef0e2}
.nota{margin-top:auto;padding-top:4mm;font-size:9pt;line-height:1.45;color:var(--mut);border-top:.25mm solid var(--linea)}
.nota::before{content:"Nota · ";font-weight:600;color:var(--tierra)}
.verde .nota{color:#a9bfa8;border-color:#2c5a40}
table{width:100%;border-collapse:collapse;font-size:9.5pt;line-height:1.4}
th{text-align:left;font-size:8pt;font-weight:600;color:var(--mut);padding:0 2mm 2mm 0;border-bottom:.35mm solid var(--tx)}
td{padding:2.2mm 2mm 2.2mm 0;border-bottom:.25mm solid var(--linea);vertical-align:top}
.verde th{color:#a9bfa8;border-color:#eef0e2}.verde td{border-color:#2c5a40}
.gr{display:grid;gap:4mm;flex:1;min-height:0}
.fig{display:flex;flex-direction:column;gap:2mm;min-height:0}
.fig>.tile,.fig>img{flex:1;min-height:0}
.tile{background:var(--crudo);border-radius:2mm;display:flex;align-items:center;justify-content:center;overflow:hidden;position:relative;min-height:0}
.crudo .tile{background:var(--beige)}
.tile.b{background:var(--bosque)}.tile.h{background:var(--hoja)}.tile.t{background:var(--tierra)}.tile.w{background:#fff;box-shadow:inset 0 0 0 .25mm var(--linea)}
.tile img{max-width:72%;max-height:72%;object-fit:contain;display:block}
img.ph{width:100%;height:100%;object-fit:cover;border-radius:2mm;display:block}
.lista{list-style:none;font-size:10pt}
.lista li{display:flex;justify-content:space-between;gap:4mm;padding:2.2mm 0;border-bottom:.25mm solid var(--linea)}
.lista li b{font:600 12pt Cormorant,serif;color:var(--hoja)}
.verde .lista li{border-color:#2c5a40}
.si,.no{padding-left:6mm;position:relative;font-size:10pt;margin-top:1.8mm}
.si::before,.no::before{position:absolute;left:0;font-weight:700}
.si::before{content:"✓";color:var(--hoja)}.no::before{content:"✕";color:var(--mal)}
.panel{background:var(--crudo);border-radius:2mm;padding:6mm;min-height:0}
.crudo .panel{background:var(--beige)}
.mal{flex:1;min-height:0;position:relative;background:var(--crudo);border-radius:2mm;display:flex;align-items:center;justify-content:center;overflow:hidden}
.mal::after{content:"";position:absolute;inset:0;background:linear-gradient(to top right,transparent calc(50% - .35mm),var(--mal) calc(50% - .35mm),var(--mal) calc(50% + .35mm),transparent calc(50% + .35mm))}
.mal img{max-height:62%;max-width:72%}
.sw{display:flex;flex-direction:column;border-radius:2mm;overflow:hidden;min-height:0}
.sw .m{flex:1;min-height:0}
.sw .d{background:var(--crudo);padding:3mm;font-size:7.5pt;line-height:1.5;height:31mm}
.sw .d b{display:block;font:600 12pt/1.05 Cormorant,serif;margin-bottom:1.5mm;min-height:2.1em}
.ico{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:3mm;text-align:center;font-size:8.5pt;font-weight:600;background:var(--crudo);border-radius:2mm;padding:4mm}
.ico img{width:62%;max-width:28mm;height:auto}
.ico.neg{background:var(--bosque);color:#f4efdf}
/* aperturas */
.apertura{background:var(--bosque);color:#f4efdf;justify-content:flex-end}
.apertura .big{font:500 150pt/0.8 Cormorant,serif;color:var(--brote);margin-bottom:8mm}
.apertura h1{font-size:48pt;color:#f4efdf;margin-bottom:4mm}
.apertura p{font-size:13pt;color:#c9d8c2;max-width:150mm}
.apertura .iso{position:absolute;top:22mm;right:18mm;width:26mm}
/* portada */
.portada{align-items:center;justify-content:center;text-align:center}
.portada .marca{display:flex;flex-direction:column;align-items:center;gap:8mm}
.v .portada .le{width:118mm}.h .portada .le{width:98mm}
.v .portada .vg{width:72mm}.h .portada .vg{width:58mm}
.h .portada .marca{flex-direction:row;gap:16mm;align-items:center}
.portada .barra{position:absolute;left:18mm;right:18mm;bottom:16mm;display:flex;justify-content:space-between;align-items:end;border-top:.25mm solid var(--linea);padding-top:5mm;text-align:left}
.portada .barra b{font:600 24pt/1 Cormorant,serif;color:var(--bosque)}
.portada .barra span{font-size:9pt;color:var(--mut)}
'''

ICONS = {'natural':'100-natural','organico':'organico','frio':'prensado-en-frio','aditivos':'sin-aditivos','vida':'fuente-de-vida'}
def icon(k, label, col='bosque', cls=''):
    return f'<div class="ico {cls}"><img src="img/svg/{ICONS[k]}_{col}.svg" alt="">{label}</div>'
def fig(inner, cap, cls='tile', style=''):
    return f'<div class="fig"><div class="{cls}" style="{style}">{inner}</div><p class="cap">{cap}</p></div>'
def foto(src, cap):
    return f'<div class="fig"><img class="ph" src="{src}" alt=""><p class="cap">{cap}</p></div>'

# Cada página: (sección, título, tema, texto_html, visual_html)
P = []
def pag(sec, num, titulo, texto, vis, tema=''):
    P.append(dict(kind='std', sec=sec, num=num, titulo=titulo, texto=texto, vis=vis, tema=tema))
def apertura(num, titulo, bajada):
    P.append(dict(kind='ap', num=num, titulo=titulo, bajada=bajada))

# ---------------- CONTENIDO ----------------
apertura('01', 'La marca', 'Concepto, arquitectura y logotipos. Las reglas que hacen que El Natural y Vital Grass se reconozcan como una sola marca.')

pag('La marca', '1.1', 'Volver a la tierra es volver a vos.',
 '''<p class="lead">El Natural cultiva su propio pasto de trigo y lo transforma en productos para el día a día. Su promesa es simple: volver a lo esencial, al origen, a la tierra.</p>
 <table><tr><th>Atributo</th><th>Definición</th></tr>
 <tr><td><b>Concepto</b></td><td>Volver a la tierra es volver a vos.</td></tr>
 <tr><td><b>Frase comercial</b></td><td>Salud viva, todos los días.</td></tr>
 <tr><td><b>Personalidad</b></td><td>Premium botánica: elegante y cercana.</td></tr>
 <tr><td><b>Instagram</b></td><td>@elnaturalvitalgrass</td></tr></table>''',
 f'''<div class="gr" style="grid-template-rows:minmax(0,1fr)"><img class="ph" src="{W}local.jpg" alt=""></div><p class="cap"><b>La tienda de Nordelta</b> como expresión física del concepto. Render de referencia.</p>''')

pag('La marca', '1.2', 'Una marca madre, un producto insignia',
 '''<p class="lead">El Natural es la empresa. Vital Grass es su producto insignia: clorofila orgánica de brotes jóvenes de trigo. Conviven siempre y nunca parecen dos empresas.</p>
 <table><tr><th>Regla</th><th>Cómo se aplica</th></tr>
 <tr><td><b>El Natural firma</b></td><td>Toda pieza lleva El Natural.</td></tr>
 <tr><td><b>Orden</b></td><td>El Natural arriba o a la izquierda.</td></tr>
 <tr><td><b>Un isotipo</b></td><td>El brote es de El Natural.</td></tr>
 <tr><td><b>Nuevas líneas</b></td><td>Mismo esquema que Vital Grass.</td></tr></table>''',
 '''<div class="gr" style="grid-template-columns:1fr 1fr">
   <div class="fig"><div class="tile"><img src="img/svg/el-natural_color.svg" alt=""></div><p class="cap"><b>Marca madre.</b> Origen, confianza, investigación, transparencia, proyección internacional.</p></div>
   <div class="fig"><div class="tile"><img src="img/svg/vital-grass_color.svg" alt=""></div><p class="cap"><b>Producto insignia.</b> Vitalidad, frescura, pureza, bienestar cotidiano.</p></div></div>''')

pag('La marca', '1.3', 'Logotipo El Natural',
 '''<p class="lead">Isotipo del brote, nombre en serif institucional y el concepto como bajada. Es la firma principal.</p>
 <p><b>Isotipo.</b> Un brote de trigo que nace de la semilla, abrazado por un arco: la tierra que contiene.</p>
 <p><b>Logotipo.</b> EL NATURAL en Cormorant Garamond, mayúsculas, verde bosque.</p>
 <p><b>Bajada.</b> Montserrat Medium en mayúsculas espaciadas, verde bosque. Se omite en tamaños chicos.</p>''',
 '<div class="gr"><div class="tile"><img src="img/svg/el-natural_color.svg" style="max-width:78%" alt=""></div></div>', 'crudo')

pag('La marca', '1.4', 'Área de seguridad y tamaños mínimos',
 '''<p class="lead">La unidad x es la altura de la "E" de EL NATURAL. Alrededor del logo queda libre siempre 1x.</p>
 <table><tr><th>Versión</th><th>Impreso</th><th>Digital</th></tr>
 <tr><td><b>Con bajada</b></td><td>35 mm</td><td>180 px</td></tr>
 <tr><td><b>Sin bajada</b></td><td>25 mm</td><td>120 px</td></tr>
 <tr><td><b>Isotipo</b></td><td>8 mm</td><td>32 px</td></tr>
 <tr><td><b>Vital Grass</b></td><td>25 mm</td><td>120 px</td></tr></table>
 <p class="nota">Medidas propuestas por Nexo Social Media. Se confirman con pruebas de impresión sobre los vectores originales.</p>''',
 '''<div class="gr"><div class="tile" style="background-color:var(--crudo);background-image:linear-gradient(var(--linea) .2mm,transparent .2mm),linear-gradient(90deg,var(--linea) .2mm,transparent .2mm);background-size:6mm 6mm">
   <div style="position:relative;padding:10%;outline:.35mm dashed var(--hoja);width:72%;display:flex;justify-content:center"><img src="img/svg/el-natural_color.svg" style="max-width:100%;max-height:none" alt="">
   <span style="position:absolute;top:-6mm;left:0;font-size:8pt;font-weight:600;color:var(--hoja)">1x</span><span style="position:absolute;bottom:-6mm;right:0;font-size:8pt;font-weight:600;color:var(--hoja)">x = altura de la "E"</span></div></div></div>''')

pag('La marca', '1.5', 'Versiones',
 '''<p class="lead">La vertical a color sobre beige es la principal. La horizontal se usa en espacios bajos y anchos: cabeceras, fachadas, firmas de mail.</p>
 <p class="nota">La versión horizontal es una propuesta de Nexo Social Media armada con las piezas aprobadas, sin redibujar el logo. Requiere aprobación de El Natural.</p>''',
 '''<div class="gr" style="grid-template-rows:1fr 1fr">
  <div class="fig"><div class="tile"><img src="img/svg/el-natural_color.svg" style="max-height:78%" alt=""></div><p class="cap"><b>Vertical, principal.</b> Color sobre beige.</p></div>
  <div class="fig"><div class="tile"><img src="img/svg/el-natural-horizontal_color.svg" style="max-width:84%" alt=""></div><p class="cap"><b>Horizontal.</b> Isotipo a la izquierda, separado 1x.</p></div></div>''', 'crudo')

pag('La marca', '1.6', 'Monocromía y negativos',
 '''<p class="lead">Cuando el soporte pide una sola tinta, un fondo oscuro o un grabado, el logo se aplica entero en un solo color de la paleta.</p>
 <p class="si">Bosque sobre claro, beige sobre bosque.</p><p class="si">Negro solo en documentos y sellos.</p><p class="si">Tierra para grabados y hot stamping.</p><p class="no">Nunca dos colores mezclados en el isotipo.</p>''',
 f'''<div class="gr" style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr 1fr">
  {fig('<img src="img/svg/el-natural_bosque.svg" alt="">','<b>Una tinta</b> · verde bosque')}
  {fig('<img src="img/svg/el-natural_beige.svg" alt="">','<b>Negativo</b> · beige sobre bosque','tile b')}
  {fig('<img src="img/svg/el-natural_negro.svg" alt="">','<b>Negro</b> · documentos y sellos','tile w')}
  {fig('<img src="img/svg/el-natural_blanco.svg" alt="">','<b>Blanco</b> · sobre verde hoja','tile h')}
  {fig('<img src="img/svg/isotipo_brote.svg" style="max-height:60%" alt="">','<b>Isotipo</b> · brote sobre bosque','tile b')}
  {fig('<img src="img/svg/isotipo_bosque.svg" style="max-height:60%" alt="">','<b>Isotipo</b> · bosque sobre tierra','tile t')}</div>''')

pag('La marca', '1.7', 'Vital Grass',
 '''<p class="lead">Vital Grass conserva su identidad cursiva, orgánica y fluida, con la hoja como remate. Verde hoja sobre claro; verde brote sobre bosque.</p>
 <p>La frase <b>"Salud viva, todos los días."</b> va debajo, en mayúsculas espaciadas, y se puede omitir en tamaños chicos.</p>
 <p class="nota">Vital Grass no tiene isotipo propio: cuando necesita un símbolo, usa el brote de El Natural.</p>''',
 '''<div class="gr" style="grid-template-rows:1fr 1fr">
  <div class="fig"><div class="tile"><img src="img/svg/vital-grass_color.svg" style="max-width:66%" alt=""></div><p class="cap"><b>Principal.</b> Verde hoja sobre beige.</p></div>
  <div class="fig"><div class="tile b"><img src="img/svg/vital-grass_brote.svg" style="max-width:66%" alt=""></div><p class="cap"><b>Sobre fondo oscuro.</b> Verde brote sobre bosque.</p></div></div>''', 'crudo')

pag('La marca', '1.8', 'Cómo conviven las dos marcas',
 '''<p class="lead">Tres combinaciones cubren todos los casos. Entre las dos marcas hay siempre una distancia mínima de 2x.</p>
 <p><b>Apilada.</b> Packaging, portadas y carteles.</p><p><b>Lado a lado.</b> Separadas por un filete; firmas y piezas horizontales.</p><p><b>Producto protagonista.</b> Campañas de Vital Grass, con El Natural como firma.</p>''',
 '''<div class="gr" style="grid-template-columns:1fr 1fr;grid-template-rows:1.3fr 1fr">
  <div class="fig" style="grid-row:span 2"><div class="tile" style="flex-direction:column;gap:6%"><img src="img/svg/el-natural_color.svg" style="max-height:44%" alt=""><img src="img/svg/vital-grass_color.svg" style="max-height:22%" alt=""></div><p class="cap"><b>Apilada</b></p></div>
  <div class="fig"><div class="tile" style="gap:6%"><img src="img/svg/el-natural_color.svg" style="max-width:38%" alt=""><span style="width:.3mm;align-self:stretch;margin:12% 0;background:var(--linea)"></span><img src="img/svg/vital-grass_color.svg" style="max-width:34%" alt=""></div><p class="cap"><b>Lado a lado</b></p></div>
  <div class="fig"><div class="tile" style="flex-direction:column;gap:3%"><img src="img/svg/vital-grass_color.svg" style="max-height:40%" alt=""><span style="font-size:7pt;font-weight:600;letter-spacing:.14em;color:var(--mut)">UN PRODUCTO DE</span><img src="img/svg/wordmark_color.svg" style="max-height:16%" alt=""></div><p class="cap"><b>Producto protagonista</b></p></div></div>''')

pag('La marca', '1.9', 'Usos incorrectos',
 '''<p class="lead">El logo no se redibuja, no se deforma y no se recolorea. Estos son los errores más comunes.</p>
 <p class="no">Alterar colores</p><p class="no">Estirar o deformar</p><p class="no">Rotar</p><p class="no">Sombras y efectos</p><p class="no">Cambiar la tipografía</p><p class="no">Fondos sin contraste</p><p class="no">Vital Grass sobre El Natural</p><p class="no">Marcos o elementos en el área de seguridad</p><p class="no">Transparencias</p>''',
 f'''<div class="gr" style="grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr)">
  <div class="mal"><img src="img/svg/el-natural_color.svg" style="filter:hue-rotate(160deg) saturate(1.6)" alt=""></div>
  <div class="mal"><img src="img/svg/el-natural_color.svg" style="transform:scaleX(1.45)" alt=""></div>
  <div class="mal"><img src="img/svg/el-natural_color.svg" style="transform:rotate(-18deg)" alt=""></div>
  <div class="mal"><img src="img/svg/el-natural_color.svg" style="filter:drop-shadow(1.2mm 1.2mm .8mm rgba(0,0,0,.55))" alt=""></div>
  <div class="mal" style="flex-direction:column"><img src="img/svg/isotipo_color.svg" style="max-height:34%" alt=""><span style="font:800 12pt Arial,sans-serif;color:var(--bosque);margin-top:1.5mm">EL NATURAL</span></div>
  <div class="mal" style="background:url({W}local.jpg) center/cover"><img src="img/svg/el-natural_color.svg" alt=""></div>
  <div class="mal" style="flex-direction:column;gap:2mm"><img src="img/svg/vital-grass_color.svg" style="max-height:30%" alt=""><img src="img/svg/el-natural_color.svg" style="max-height:24%" alt=""></div>
  <div class="mal"><img src="img/svg/el-natural_color.svg" style="max-height:50%;outline:1.5mm solid var(--brote);outline-offset:.5mm" alt=""></div>
  <div class="mal"><img src="img/svg/el-natural_color.svg" style="opacity:.3" alt=""></div></div>''', 'crudo')

apertura('02', 'Sistema visual', 'Color, tipografía, iconografía y fotografía: las piezas con las que se arma cualquier comunicación de la marca.')

SW = [('Verde bosque','#123F2B','18 63 43','C91 M0 Y81 K56','Textos, logo, fondos institucionales'),
      ('Verde hoja','#397D3A','57 125 58','C80 M24 Y97 K9','Vital Grass, botones, destacados'),
      ('Verde brote','#88C34A','136 195 74','C53 M0 Y87 K0','Acentos y textos grandes sobre bosque'),
      ('Beige natural','#F4EFDF','244 239 223','C6 M5 Y15 K0','Fondo principal de la marca'),
      ('Tierra','#C6A66B','198 166 107','C20 M31 Y67 K5','Detalles, filetes, hot stamping')]
sw = ''.join(f'<div class="sw"><div class="m" style="background:{h};{"box-shadow:inset 0 0 0 .25mm var(--linea)" if h=="#F4EFDF" else ""}"></div><div class="d"><b>{n}</b>{h}<br>RGB {r}<br>{c}</div></div>' for n,h,r,c,u in SW)
pag('Sistema visual', '2.1', 'Paleta de color',
 '''<p class="lead">Cinco colores tomados del cultivo: el bosque, la hoja, el brote, la fibra natural y la tierra.</p>
 <table><tr><th>Color</th><th>Uso</th></tr>''' + ''.join(f'<tr><td><b>{n}</b></td><td>{u}</td></tr>' for n,h,r,c,u in SW) + '''</table>
 <p class="nota">Pantone de los tres verdes a definir. El CMYK del verde bosque se revisa en prueba de color: puede imprimir más frío que en pantalla.</p>''',
 f'<div class="gr" style="grid-template-columns:repeat(5,1fr)">{sw}</div>')

pag('Sistema visual', '2.2', 'Proporción y contraste',
 '''<p class="lead">El beige y el verde bosque ocupan la mayor superficie. El brote es el acento: poco y en el lugar justo.</p>
 <p class="si">Bosque sobre beige y beige sobre bosque cumplen contraste AA para cualquier texto.</p>
 <p class="si">Blanco sobre verde hoja, para botones y titulares.</p>
 <p class="no">Verde brote sobre beige para textos: no se lee.</p>
 <p class="no">Tierra para textos largos.</p>''',
 '''<div class="gr" style="grid-template-rows:1.2fr 1fr">
  <div style="display:flex;border-radius:2mm;overflow:hidden;min-height:0">
   <div style="flex:45;background:#F4EFDF;box-shadow:inset 0 0 0 .25mm var(--linea);padding:4mm;font-size:9pt;font-weight:600;display:flex;align-items:flex-end">Beige 45%</div>
   <div style="flex:30;background:#123F2B;color:#f4efdf;padding:4mm;font-size:9pt;font-weight:600;display:flex;align-items:flex-end">Bosque 30%</div>
   <div style="flex:13;background:#397D3A;color:#fff;padding:4mm 2mm;font-size:9pt;font-weight:600;display:flex;align-items:flex-end">13%</div>
   <div style="flex:7;background:#88C34A"></div><div style="flex:5;background:#C6A66B"></div></div>
  <div class="gr" style="grid-template-columns:repeat(4,1fr);gap:3mm">
   <div class="tile" style="background:#F4EFDF;box-shadow:inset 0 0 0 .25mm var(--linea);font:600 20pt Cormorant,serif;color:#123F2B">Aa</div>
   <div class="tile b" style="font:600 20pt Cormorant,serif;color:#F4EFDF">Aa</div>
   <div class="tile h" style="font:600 20pt Cormorant,serif;color:#fff">Aa</div>
   <div class="tile b" style="font:600 20pt Cormorant,serif;color:#88C34A">Aa</div></div></div>''', 'crudo')

pag('Sistema visual', '2.3', 'Tipografías',
 '''<p class="lead">Tres familias con roles claros, todas de Google Fonts, para impreso y web.</p>
 <p><b>Cormorant Garamond.</b> Institucional y títulos. Medium, SemiBold, Bold.</p>
 <p><b>Allura.</b> Solo el nombre Vital Grass y frases de hasta cinco palabras.</p>
 <p><b>Montserrat.</b> Textos, interfaz y comunicación. Light a SemiBold.</p>''',
 '''<div class="gr" style="grid-template-rows:1fr 1fr 1fr">
  <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Institucional · títulos</p><p style="font:600 34pt/1.05 Cormorant,serif;color:var(--bosque)">Cormorant Garamond</p><p style="font:500 15pt Cormorant,serif;color:var(--mut)">AaBbCcDdEeFfGgHhIiJjKk 0123456789</p></div>
  <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Producto · solo Vital Grass</p><p style="font:400 46pt/1 Allura,cursive;color:var(--hoja)">Allura</p><p style="font:400 20pt Allura,cursive;color:var(--mut)">AaBbCcDdEeFfGg 0123</p></div>
  <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Textos y comunicación</p><p style="font:600 26pt/1.1 Montserrat;color:var(--bosque)">Montserrat</p><p style="font:400 12pt Montserrat;color:var(--mut)">AaBbCcDdEeFfGgHhIiJjKk 0123456789</p></div></div>''')

pag('Sistema visual', '2.4', 'Jerarquías',
 '''<p class="lead">Cuatro tamaños alcanzan para cualquier pieza. Los títulos van en Cormorant, todo lo demás en Montserrat.</p>
 <table><tr><th>Nivel</th><th>Impreso</th><th>Web</th></tr>
 <tr><td><b>Título</b></td><td>28–40 pt</td><td>56–88 px</td></tr><tr><td><b>Subtítulo</b></td><td>18–24 pt</td><td>34–54 px</td></tr>
 <tr><td><b>Cuerpo</b></td><td>9–11 pt</td><td>16–17 px</td></tr><tr><td><b>Lema</b></td><td>8–9 pt</td><td>12–13 px</td></tr></table>
 <p class="nota">Cuerpo con interlínea 1,55 y un máximo de 70 caracteres por línea.</p>''',
 '''<div class="panel" style="flex:1;display:flex;flex-direction:column;justify-content:space-around">
  <div><p class="cap">Título · Cormorant 600</p><p style="font:600 34pt/1 Cormorant,serif;color:var(--bosque)">Volver a la tierra</p></div>
  <div><p class="cap">Subtítulo · Cormorant 600</p><p style="font:600 21pt/1.1 Cormorant,serif;color:var(--bosque)">Del brote a la botella</p></div>
  <div><p class="cap">Destacado · Montserrat 600</p><p style="font:600 12pt Montserrat">Cómo se cultiva el pasto de trigo</p></div>
  <div><p class="cap">Cuerpo · Montserrat 400</p><p style="font:400 11pt/1.55 Montserrat">Cultivamos nuestro propio pasto de trigo y lo cosechamos joven, en su verde más intenso.</p></div>
  <div><p class="cap">Lema · Montserrat 500, tracking +22%</p><p style="font:500 9pt Montserrat;letter-spacing:.22em">SALUD VIVA, TODOS LOS DÍAS.</p></div></div>''', 'crudo')

pag('Sistema visual', '2.5', 'Iconografía',
 '''<p class="lead">Los cinco íconos originales de la marca: trazo orgánico dentro de un círculo, en verde bosque. Se leen como un sello de calidad.</p>
 <p>Se usan tal cual vienen de las láminas de identidad, sin redibujar: en verde bosque sobre beige, o en blanco y verde brote sobre bosque. Tamaño mínimo: 10 mm o 40 px.</p>
 <p>Archivos en SVG, PDF y PNG en la carpeta "05 Iconografía".</p>
 <p class="nota">"Orgánico", "Prensado en frío" y "Sin aditivos" se usan solo validados por El Natural y, orgánico, con certificación vigente.</p>''',
 f'''<div class="gr" style="grid-template-columns:repeat(3,1fr);grid-template-rows:1fr 1fr">{icon("natural","100% natural")}{icon("aditivos","Sin aditivos")}{icon("organico","Orgánico")}{icon("frio","Prensado en frío")}{icon("vida","Fuente de vida")}
  {icon("vida","Versión negativa","blanco","neg")}</div>''')

pag('Sistema visual', '2.6', 'Fotografía',
 '''<p class="lead">Fotografía botánica realista: luz natural, texturas reales y el verde del pasto como protagonista.</p>
 <p class="si">Luz natural lateral</p><p class="si">Planos cerrados de brotes, gotas, manos</p><p class="si">Beige, madera clara, lino, piedra</p><p class="si">Producto real con etiqueta legible</p>
 <p class="no">Stock genérico o renders como foto real</p><p class="no">Filtros saturados o fríos</p><p class="no">Antes y después, imágenes médicas</p>
 <p class="nota">Las fotos de esta página son renders de referencia hasta la sesión de fotos real.</p>''',
 f'''<div class="gr" style="grid-template-columns:1.2fr 1fr;grid-template-rows:1fr 1fr">
  <div style="grid-row:span 2;min-height:0"><img class="ph" src="{W}botella.jpg" alt=""></div>
  <div style="min-height:0"><img class="ph" src="{W}kit.jpg" alt=""></div><div style="min-height:0"><img class="ph" src="{W}tag.jpg" alt=""></div></div>''', 'crudo')

apertura('03', 'Aplicaciones', 'Packaging, indumentaria, tienda, papelería, redes y web: la marca en cada punto de contacto.')

pag('Aplicaciones', '3.1', 'Packaging y etiquetas',
 '''<p class="lead">El Natural firma arriba, Vital Grass es protagonista, el pasto de trigo es la imagen y la iconografía funciona como sello.</p>
 <table><tr><th>Elemento</th><th>Regla</th></tr>
 <tr><td><b>Frente</b></td><td>Isotipo, El Natural, Vital Grass, descriptor, íconos, contenido neto</td></tr>
 <tr><td><b>Dorso</b></td><td>Nutrición, ingredientes, uso, conservación, lote, RNE/RNPA, QR</td></tr>
 <tr><td><b>Materiales</b></td><td>Papel natural, tintas mate, tapa tierra</td></tr></table>
 <p class="nota">Formatos, tabla nutricional y registros a validar. Rotulado según el Código Alimentario Argentino.</p>''',
 f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">{foto(W+'botella.jpg','<b>Botella 250 ml</b>')}{foto(W+'sachet.jpg','<b>Sachet 200 g</b>')}{foto(W+'caja.jpg','<b>Caja</b>')}</div>''')

pag('Aplicaciones', '3.2', 'Indumentaria y merchandising',
 '''<p class="lead">Telas naturales en verde bosque y crudo, bordado o serigrafía en una tinta. El isotipo solo en gorras y prendas; el logo completo en piezas grandes.</p>
 <p><b>Uniforme de tienda.</b> Remera bosque con isotipo tierra, delantal de lino crudo, credencial beige con nombre y rol.</p>
 <p class="nota">Uniformes: propuesta orientativa de Nexo Social Media. Tela, proveedor y talles a definir.</p>''',
 f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">{foto(W+'tote.jpg','<b>Bolsa tote</b> · lona bosque')}{foto(W+'gorra.jpg','<b>Gorra</b> · isotipo bordado')}{foto(W+'tag.jpg','<b>Etiqueta colgante</b> · cartulina y yute')}</div>''', 'crudo')

pag('Aplicaciones', '3.3', 'Tienda Nordelta',
 '''<p class="lead">La versión física de la filosofía: el cultivo a la vista, madera, ladrillo y verde. La marca se lee desde la vereda y se vive adentro.</p>
 <p><b>Fachada.</b> Marquesina bosque con letras corpóreas beige; vidriera con bandejas de cultivo.</p>
 <p><b>Interior.</b> Pared de marca con isotipo, estanterías de cultivo, barra de degustación.</p>
 <p><b>Cartel.</b> Circular, beige, logo apilado, soporte de hierro.</p>
 <p class="nota">Renders de referencia. Degustación sujeta a la habilitación sanitaria del local.</p>''',
 f'''<div class="gr" style="grid-template-rows:minmax(0,1.6fr) minmax(0,1fr)"><img class="ph" src="{W}local.jpg" alt=""><img class="ph" src="{W}cartel.jpg" alt=""></div>''', 'verde')

pag('Aplicaciones', '3.4', 'Papelería',
 '''<p class="lead">Papel con textura natural, una o dos tintas. Beige de base y verde bosque para la firma.</p>
 <p><b>Tarjeta</b> 85 × 55 mm, frente bosque con logo en negativo.</p><p><b>Hoja A4</b> membretada con logo arriba y pie tierra.</p><p><b>Sticker</b> circular tierra para cierres.</p>
 <p class="nota">Mail, teléfono y dominio son de ejemplo.</p>''',
 '''<div class="gr" style="grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr">
  <div class="tile b" style="box-shadow:0 .6mm 2mm rgba(0,0,0,.2)"><img src="img/svg/el-natural_beige.svg" style="max-width:52%" alt=""></div>
  <div class="tile w" style="flex-direction:column;align-items:flex-start;justify-content:space-between;padding:7%;box-shadow:0 .6mm 2mm rgba(0,0,0,.15)"><div style="display:flex;justify-content:space-between;width:100%"><div><b style="font:600 15pt Cormorant,serif;color:var(--bosque)">Nombre Apellido</b><div style="font-size:8pt;color:var(--mut)">Rol · El Natural</div></div><img src="img/svg/isotipo_color.svg" style="height:12mm;max-width:none" alt=""></div><div style="font-size:8pt;line-height:1.5">+54 11 0000-0000<br>hola@elnatural.com.ar<br>@elnaturalvitalgrass</div></div>
  <div class="tile w" style="flex-direction:column;align-items:flex-start;justify-content:flex-start;padding:7%;gap:6%;box-shadow:0 .6mm 2mm rgba(0,0,0,.15)"><img src="img/svg/el-natural_color.svg" style="max-width:30%" alt=""><div style="width:100%;display:grid;gap:2mm"><i style="height:1mm;background:#e8e1cc;width:70%"></i><i style="height:1mm;background:#e8e1cc"></i><i style="height:1mm;background:#e8e1cc"></i><i style="height:1mm;background:#e8e1cc;width:80%"></i></div></div>
  <div class="tile" style="background:transparent"><div style="width:62%;aspect-ratio:1;border-radius:50%;background:var(--tierra);display:flex;align-items:center;justify-content:center"><img src="img/svg/isotipo_bosque.svg" style="max-height:56%" alt=""></div></div></div>''')

pag('Aplicaciones', '3.5', 'Redes sociales',
 '''<p class="lead">Instagram es el canal diario. Perfil con el isotipo y una grilla que alterna foto real, pieza editorial y producto.</p>
 <table><tr><th>Formato</th><th>Medida</th></tr><tr><td><b>Post y carrusel</b></td><td>1080 × 1350</td></tr><tr><td><b>Historia y reel</b></td><td>1080 × 1920</td></tr><tr><td><b>Destacadas</b></td><td>Ícono bosque sobre beige</td></tr></table>
 <p class="nota">Zona segura en historias: 250 px libres arriba y abajo.</p>''',
 f'''<div class="gr" style="grid-template-columns:1.5fr 1fr">
  <div class="gr" style="grid-template-columns:repeat(3,1fr);grid-template-rows:repeat(3,1fr);gap:1mm">
   <img class="ph" style="border-radius:0" src="{W}botella.jpg" alt=""><div class="tile" style="border-radius:0;font:600 13pt/1.1 Cormorant,serif;color:var(--bosque);text-align:center;padding:3mm">Qué es el pasto de trigo</div><img class="ph" style="border-radius:0" src="{W}local.jpg" alt="">
   <div class="tile b" style="border-radius:0;font:600 13pt/1.1 Cormorant,serif;color:#f4efdf;text-align:center;padding:3mm">Volver a la tierra es volver a vos.</div><img class="ph" style="border-radius:0" src="{W}kit.jpg" alt=""><div class="tile" style="border-radius:0;font:400 22pt Allura,cursive;color:var(--hoja)">Vital Grass</div>
   <div class="tile h" style="border-radius:0;font:600 13pt/1.1 Cormorant,serif;color:#fff;text-align:center;padding:3mm">3 formas de tomarlo</div><img class="ph" style="border-radius:0" src="{W}sachet.jpg" alt=""><img class="ph" style="border-radius:0" src="{W}tag.jpg" alt=""></div>
  <div class="tile b" style="flex-direction:column;align-items:flex-start;justify-content:space-between;padding:8% 7%;border-radius:4mm">
   <span style="font-size:7.5pt;font-weight:600;letter-spacing:.14em;color:#a9bfa8">UNIVERSO NATURAL</span>
   <span style="font:600 20pt/1.05 Cormorant,serif;color:#f4efdf">Clorofila: qué sabemos y qué no</span>
   <span style="display:flex;justify-content:space-between;width:100%;align-items:center"><img src="img/svg/isotipo_brote.svg" style="height:9mm;max-width:none" alt=""><span style="font-size:7.5pt;font-weight:600;background:var(--brote);color:var(--bosque);padding:1.5mm 3mm;border-radius:5mm">Leé más</span></span></div></div>''', 'crudo')

pag('Aplicaciones', '3.6', 'Web',
 '''<p class="lead">La web es el centro institucional, de conocimiento y comunidad. Misma paleta, mismas tipografías, mucho aire y botones redondeados.</p>
 <table><tr><th>Token</th><th>Valor</th></tr><tr><td><b>Fondo</b></td><td>#F4EFDF · oscuro #0D2419</td></tr><tr><td><b>Texto</b></td><td>#123F2B · oscuro #EEF0E2</td></tr><tr><td><b>Radio</b></td><td>4 px tarjetas · botones píldora</td></tr><tr><td><b>Ancho</b></td><td>1240 px máximo</td></tr></table>
 <p class="nota">Las notas del Universo Natural llevan etiqueta: Ciencia, Divulgación o De la marca.</p>''',
 '''<div class="gr" style="grid-template-columns:3.2fr 1fr;align-items:center;align-content:center">
  <img src="img/web-desktop.jpg" style="width:100%;border-radius:2mm;box-shadow:0 .6mm 2mm rgba(0,0,0,.15)" alt="">
  <img src="img/web-mobile.jpg" style="width:100%;border-radius:3mm;box-shadow:0 .6mm 2mm rgba(0,0,0,.15)" alt=""></div>''')

pag('Aplicaciones', '3.7', 'Identidad verbal',
 '''<p class="lead">El Natural habla de vos, con frases cortas y verbos concretos. Cada afirmación tiene un origen detrás. Nunca promete curas.</p>
 <p><b>Serena.</b> Calma editorial. <b>Transparente.</b> Dice lo que se sabe y lo que no. <b>Cercana.</b> Como quien cultiva lo que vende.</p>
 <p class="nota">Toda afirmación de salud lleva fuente y vive en el Universo Natural, nunca como claim comercial.</p>''',
 '''<div class="gr" style="grid-template-rows:auto auto minmax(0,1fr)">
  <div class="panel"><p class="cap" style="color:var(--hoja);font-weight:600">Decimos</p><p class="si">"Tu ritual verde de cada mañana."</p><p class="si">"Cultivado por nosotros, cosechado para vos."</p><p class="si">"Esto es lo que sabemos, y esto todavía no."</p><p class="si">"No reemplaza a tu médico."</p></div>
  <div class="panel"><p class="cap" style="color:var(--mal);font-weight:600">No decimos</p><p class="no">"Cura", "desintoxica", "adelgaza", "previene"</p><p class="no">Datos de salud sin fuente</p><p class="no">"Superalimento milagroso"</p><p class="no">Testimonios con promesas médicas</p></div>
  <div class="panel" style="background:var(--bosque);color:#f4efdf;display:flex;flex-direction:column;justify-content:space-between"><p class="cap" style="color:var(--brote);font-weight:600">Así suena · post de Instagram</p><p style="font:500 17pt/1.25 Cormorant,serif;color:#f4efdf;margin:0">Cosechamos el pasto de trigo a los diez días, cuando el verde está en su punto. Lo prensamos en frío y lo llevamos a tu mesa.</p><p style="font-size:8.5pt;color:#c9d8c2;margin:0">Frases cortas · un dato concreto · ninguna promesa de salud.</p></div></div>''', 'crudo')

pag('Cierre', '4', 'Archivos y pendientes',
 '''<p class="lead">Todos los archivos están en la carpeta de Drive "El Natural × Vital Grass · Marca", en SVG, PDF y PNG transparente.</p>
 <p>Vectores reconstruidos desde las láminas aprobadas: tintas de la paleta, bajadas en Montserrat y aros geométricos.</p>
 <p class="cap" style="color:var(--brote);font-weight:600;margin-top:5mm">Pendientes</p>
 <ul class="lista" style="font-size:9.5pt"><li style="padding:1.6mm 0"><span>Cotejo con los vectores originales del diseñador</span></li><li style="padding:1.6mm 0"><span>Pantone de los tres verdes</span></li><li style="padding:1.6mm 0"><span>Certificación orgánica, RNE y RNPA</span></li><li style="padding:1.6mm 0"><span>Claims de packaging</span></li><li style="padding:1.6mm 0"><span>Sesión de fotos real</span></li><li style="padding:1.6mm 0"><span>Aprobación de la versión horizontal</span></li></ul>''',
 '''<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:8mm">
  <ul class="lista"><li><span>01 Logo El Natural · vertical y horizontal</span><span>SVG · PDF · PNG</span></li><li><span>02 Isotipo · 03 Wordmark</span><span>SVG · PDF · PNG</span></li><li><span>04 Vital Grass</span><span>SVG · PDF · PNG</span></li><li><span>05 Iconografía</span><span>SVG · PDF · PNG</span></li><li><span>06 Paleta · 07 Tipografías</span><span>PDF · PNG · CSS</span></li><li><span>08 Manual · 09 Aplicaciones</span><span>PDF · PNG · JPG</span></li><li><span>10 Web · 11 Propuestas comerciales</span><span>JPG · PDF</span></li></ul>
  <div style="display:flex;justify-content:space-between;align-items:end;gap:8mm;padding-bottom:4mm"><img src="img/svg/el-natural_beige.svg" style="width:44mm" alt="">
  <p style="text-align:right;font-size:9.5pt;line-height:1.6;color:#c9d8c2">Dirección creativa y producción integral<br><b style="color:#fff">Fabricio Benjamín Ortega · Nexo Social Media</b><br>Dirección de Social Media · Micaela Liporacci<br>Dirección general · Federico Aguirre</p></div></div>''', 'verde')

# ---------------- RENDER ----------------
def build(orient):
    W_, H_ = ('210mm', '297mm') if orient == 'v' else ('297mm', '210mm')
    out = [f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>El Natural · Manual de marca</title><style>@page{{size:{W_} {H_};margin:0}}:root{{--W:{W_};--H:{H_}}}{CSS}</style></head><body class="{orient}">']
    out.append(f'''<section class="pag portada"><div class="marca"><img class="le" src="img/svg/el-natural_color.svg" alt="El Natural"><img class="vg" src="img/svg/vital-grass_color.svg" alt="Vital Grass"></div>
<div class="barra"><div><b>Manual de marca</b><br><span>El Natural × Vital Grass · versión 1.0 · diciembre 2026</span></div><span style="text-align:right">Dirección creativa y producción integral<br><b style="font:600 12pt Montserrat;color:var(--bosque)">Nexo Social Media</b></span></div></section>''')
    # índice
    idx, n = [], 3
    for p in P:
        if p['kind'] == 'ap': idx.append(f'<li style="margin-top:3mm;border-color:var(--tx)"><span style="font-weight:600">{p["num"]} · {p["titulo"]}</span><b>{n}</b></li>')
        else: idx.append(f'<li><span>{p["num"]}&nbsp;&nbsp;{p["titulo"]}</span><b>{n}</b></li>')
        n += 1
    half = (len(idx) + 1) // 2
    out.append(f'''<section class="pag crudo"><div class="run"><span><b>El Natural</b> · Manual de marca</span><span>Índice</span></div>
<div class="cuerpo"><div class="texto"><h1>Índice</h1><p class="lead">Este manual reúne las reglas para que El Natural y Vital Grass se vean y suenen igual en cada pieza. Ante una duda, la regla es volver a lo esencial.</p>
<p class="nota">Logos e íconos vectorizados desde las láminas aprobadas, con tintas de la paleta y bajadas tipografiadas. Ver pendientes en la página 28.</p></div>
<div class="vis"><div class="gr" style="grid-template-columns:1fr 1fr;gap:8mm;align-content:start"><ul class="lista">{''.join(idx[:half])}</ul><ul class="lista">{''.join(idx[half:])}</ul></div></div></div>
<div class="folio"><span>El Natural × Vital Grass</span><b>2</b></div></section>''')
    n = 3
    for p in P:
        if p['kind'] == 'ap':
            out.append(f'''<section class="pag apertura"><img class="iso" src="img/svg/isotipo_brote.svg" alt=""><div class="big">{p["num"]}</div><h1>{p["titulo"]}</h1><p>{p["bajada"]}</p>
<div class="folio"><span>El Natural × Vital Grass</span><b>{n}</b></div></section>''')
        else:
            out.append(f'''<section class="pag {p["tema"]}"><div class="run"><span><b>El Natural</b> · Manual de marca</span><span>{p["sec"]}</span></div>
<div class="cuerpo"><div class="texto"><div class="sec"><span>{p["num"]}</span>{p["sec"]}</div><h1>{p["titulo"]}</h1>{p["texto"]}</div><div class="vis">{p["vis"]}</div></div>
<div class="folio"><span>El Natural × Vital Grass</span><b>{n}</b></div></section>''')
        n += 1
    out.append('</body></html>')
    name = 'manual-vertical.html' if orient == 'v' else 'manual-horizontal.html'
    open(os.path.join(D, name), 'w').write('\n'.join(out))

build('v'); build('h')
print('ok', len(P) + 2, 'páginas')
