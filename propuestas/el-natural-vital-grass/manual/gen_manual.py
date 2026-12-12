# Genera el manual de marca El Natural × Vital Grass en A4 vertical y A4 horizontal desde un único contenido.
# Versión 4: logo definitivo (emblema de pasto y semilla, EL NÁTURAL con tilde), paleta 2026, dos temas por hoja.  Uso: python3 gen_manual.py
import os
D = os.path.dirname(os.path.abspath(__file__))
W = 'img/mock/'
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
:root{--bosque:#123F2B;--noche:#123F2B;--hoja:#397D3A;--brote:#88C34A;--beige:#F4EFDF;--arena:#EBD091;--tierra:#6C4A28;--crudo:#FBF8F0;--tx:#16382a;--mut:#4f6457;--linea:#dcd2b4;--mal:#b3261e}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html,body{background:#777}
body{font:400 10.5pt/1.5 Montserrat,sans-serif;color:var(--tx);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pag{width:var(--W);height:var(--H);position:relative;overflow:hidden;background:var(--beige);padding:17mm 14mm 15mm;display:flex;flex-direction:column;page-break-after:always}
.pag.crudo{background:var(--crudo)}
.pag.verde{background:var(--noche);color:#eef0e2}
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
.num{font:600 11pt Cormorant,serif;color:var(--hoja);letter-spacing:.04em;margin-bottom:1mm;display:flex;align-items:center;gap:2mm}.num::before{content:"";width:1.8mm;height:1.8mm;border-radius:50% 0;background:var(--brote);transform:rotate(45deg)}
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
.tile.b{background:var(--noche)}.tile.g{background:var(--bosque)}.tile.h{background:var(--hoja)}.tile.t{background:var(--arena)}.tile.k{background:#111}.tile.w{background:#fff;box-shadow:inset 0 0 0 .25mm var(--linea)}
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
.mal img{width:90%;height:70%;object-fit:contain}
.sw{display:flex;flex-direction:column;border-radius:2mm;overflow:hidden;min-height:0}
.sw .m{flex:1;min-height:0}
.sw .d{background:var(--crudo);padding:2.5mm;font-size:8pt;line-height:1.45}
.crudo .sw .d{background:#fff}
.sw .d b{display:block;font:600 12.5pt/1.05 Cormorant,serif;margin-bottom:1mm}
.ico{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2mm;text-align:center;font-size:8.5pt;font-weight:600;background:var(--crudo);border-radius:2mm;padding:3mm}
.crudo .ico{background:var(--beige)}
.ico img{width:72%;max-width:30mm;height:auto}
.ico.neg{background:var(--noche);color:#f4efdf}
.h .mk6{grid-template-columns:repeat(6,1fr);grid-template-rows:minmax(0,1.35fr) minmax(0,1fr)}
.h .mk6>:nth-child(4){grid-column:span 3}.h .mk6>:nth-child(5),.h .mk6>:nth-child(8){grid-column:span 2}
.v .mk6{grid-template-columns:repeat(6,1fr);grid-template-rows:minmax(0,1.3fr) minmax(0,1fr) minmax(0,.8fr)}
.v .mk6>:nth-child(-n+3){grid-column:span 2}.v .mk6>:nth-child(4){grid-column:span 4}.v .mk6>:nth-child(5){grid-column:span 2}
.v .mk6>:nth-child(6){grid-column:span 2}.v .mk6>:nth-child(8){grid-column:span 3}
/* portada */
.portada{padding:0;display:grid}
.v .portada{grid-template-rows:1fr auto}
.h .portada{grid-template-columns:1.15fr 1fr}
.portada .marca{display:flex;flex-direction:column}
.portada .marca{position:relative;align-items:flex-start;justify-content:center;padding:0 0 0 14mm;overflow:hidden}
.portada .marca::before{content:"";position:absolute;right:0;top:0;bottom:0;width:var(--pw);background:url(img/mock/pasto.jpg) center/cover}
.portada .marca::after{content:"";position:absolute;right:0;top:0;bottom:0;width:var(--pw);background:linear-gradient(90deg,var(--beige) 0%,rgba(244,239,223,.75) 25%,rgba(244,239,223,0) 60%)}
.v .portada{--pw:50%}.h .portada{--pw:40%}
.portada .marca>*{position:relative;z-index:1}
.portada .lab{position:absolute;top:12mm;left:14mm;font:600 7.5pt Montserrat;letter-spacing:.12em;text-transform:uppercase;padding-bottom:2mm;border-bottom:.35mm solid var(--hoja);line-height:1.5}
.portada .fir{display:flex;flex-direction:column;align-items:center;gap:5mm}.v .portada .fir{padding-top:16mm;gap:3.5mm}
.portada .ig{display:flex;align-items:center;gap:2mm;font:600 9pt Montserrat;color:var(--bosque)}.portada .ig svg{width:5mm;height:5mm}
.v .portada .le{width:74mm}.h .portada .le{width:84mm}
.v .portada .vg{width:52mm}.h .portada .vg{width:56mm}
.portada .pie{background:var(--noche);color:#eef0e2;padding:12mm 14mm;display:flex;flex-direction:column;gap:7mm}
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


N = 'img/n/'
LOGO = N + 'el-natural.png'
VG = N + 'vital-grass-bajada.png'
def im(f, st=''):
    return f'<img src="{N}{f}.png" style="{st}" alt="">'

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

P = []
def pag(sec, mods, tema='', r='1fr 1fr', c='1fr 1fr'):
    solo = len(mods) == 1
    P.append(dict(sec=sec, mods=mods, tema=tema, r='1fr' if solo else r, c='1fr' if solo else c, solo=solo))


FOTO_NOTA = 'Mockups con los archivos oficiales del logo sobre escenas de referencia. Se reemplazan por las fotos del rodaje en Nordelta.'
AP = 'el-natural-apilado'
CONS = f'''<svg viewBox="-160 -60 1597 1720" style="width:auto;height:92%;display:block">
<image href="{N}isotipo.png" x="0" y="0" width="1277" height="1600" opacity=".9"/>
<g fill="none" stroke="#397D3A" stroke-width="5" stroke-dasharray="18 12">
<circle cx="638" cy="960" r="638"/><line x1="638" y1="-40" x2="638" y2="1640"/><line x1="-120" y1="960" x2="1397" y2="960"/>
<line x1="-120" y1="322" x2="1397" y2="322"/><line x1="-120" y1="0" x2="1397" y2="0"/><line x1="-120" y1="1598" x2="1397" y2="1598"/></g>
<g font-family="Montserrat" font-weight="600" font-size="46" fill="#397D3A">
<text x="1410" y="20" text-anchor="end" dy="-14">hojas</text><text x="1410" y="342" text-anchor="end" dy="-14">círculo</text>
<text x="-150" y="652" transform="rotate(-90 -110 652)">1/4 Ø</text></g>
<path d="M-90 0 V322" stroke="#123F2B" stroke-width="5"/><path d="M-110 0 H-70 M-110 322 H-70" stroke="#123F2B" stroke-width="5"/></svg>'''

# ================= 01 · IDENTIDAD =================
pag('Resumen', [
 M('0', 'La marca en una hoja',
  '''<p class="lead">El sistema completo de un vistazo: logo, versiones, paleta, tipografías, íconos, usos y aplicaciones.</p>
  <p>Sirve para mandar a proveedores, imprentas y equipos. El detalle de cada regla está en las páginas siguientes.</p>
  <p class="nota">También está como archivo aparte: Lámina de identidad El Natural (PDF y PNG).</p>''',
  '<div class="gr" style="justify-items:center"><img src="img/lamina.jpg" style="height:100%;max-width:100%;object-fit:contain;box-shadow:0 1mm 4mm rgba(0,0,0,.18);border-radius:1mm" alt=""></div>')], 'crudo')

pag('01 · Identidad', [
 M('1.1', 'Volver a la tierra es volver a vos.',
  '''<p class="lead">El Natural cultiva su propio pasto de trigo y lo transforma en productos para el día a día. La promesa: volver a lo esencial, al origen, a la tierra.</p>
  <table><tr><td><b>Concepto</b></td><td>Volver a la tierra es volver a vos.</td></tr>
  <tr><td><b>Frase comercial</b></td><td>Salud viva, todos los días.</td></tr>
  <tr><td><b>Se dice</b></td><td>El NÁtural, como en inglés.</td></tr>
  <tr><td><b>Valores</b></td><td>Natural, auténtica, consciente, premium, cercana.</td></tr>
  <tr><td><b>Instagram</b></td><td>@elnaturalvitalgrass</td></tr></table>''',
  f'''<div class="gr"><img class="ph" src="{W}local.jpg" alt=""></div><p class="cap"><b>Tienda Nordelta.</b> El concepto hecho espacio. Mockup con el logo oficial.</p>'''),
 M('1.2', 'Una marca madre, un producto insignia',
  '''<p class="lead">El Natural es la empresa. Vital Grass, su producto insignia: clorofila de brotes jóvenes de trigo.</p>
  <p class="si">Toda pieza lleva la firma El Natural.</p><p class="si">El Natural va arriba o a la izquierda.</p>
  <p class="si">El emblema de pasto y semilla es el símbolo de la familia.</p><p class="si">Las nuevas líneas siguen el esquema de Vital Grass.</p>''',
  f'''<div class="gr duo" style="grid-template-columns:1fr 1fr">
   {fig(im(AP,'height:84%;width:auto'),'<b>Marca madre.</b> Origen, confianza, transparencia.')}
   {fig(im('vital-grass-bajada'),'<b>Producto insignia.</b> Vitalidad, frescura, pureza.')}</div>''')])

# ================= 02 · LOGOTIPO =================
pag('02 · Logotipo', [
 M('2.1', 'Logotipo principal',
  '''<p class="lead">Un emblema de pasto de trigo que nace de una semilla, sobre el nombre en mayúsculas romanas y la bajada.</p>
  <p><b>Emblema.</b> Brotes de trigo con gotas de rocío que salen de una semilla, dentro de un círculo abierto. Debajo, la tierra en dos trazos.</p>
  <p><b>Nombre.</b> EL NÁTURAL en serif romana de alto contraste, verde bosque. "EL" va más chico y la tilde sobre la A marca el acento.</p>
  <p><b>Bajada.</b> "Volver a la tierra es volver a vos." en mayúsculas espaciadas, entre dos filetes verdes.</p>''',
  f'<div class="gr"><div class="tile">{im(AP,"height:84%;width:auto")}</div></div>'),
 M('2.2', 'Construcción del isotipo',
  '''<p class="lead">El emblema se arma sobre un círculo. La semilla apoya en la base y el eje vertical ordena las hojas.</p>
  <p class="si">Las hojas sobresalen del círculo un cuarto de su diámetro: el brote crece hacia afuera.</p>
  <p class="si">La semilla y la tierra cierran el círculo por abajo.</p>
  <p class="si">El círculo es abierto: dos arcos que dejan respirar a las hojas.</p>
  <p class="nota">Las guías describen el dibujo oficial. El emblema no se redibuja: se usa siempre el archivo.</p>''',
  f'<div class="gr"><div class="tile" style="background-color:var(--crudo);background-image:linear-gradient(var(--linea) .2mm,transparent .2mm),linear-gradient(90deg,var(--linea) .2mm,transparent .2mm);background-size:5mm 5mm">{CONS}</div></div>')], 'crudo')

pag('02 · Logotipo', [
 M('2.3', 'La tilde marca el acento',
  '''<p class="lead">Se dice <b>El NÁtural</b>, como si se leyera en inglés. La tilde del logo marca dónde cae la voz.</p>
  <p class="si">La tilde vive en el logo y en las piezas de marca que lo citan.</p>
  <p class="si">En textos corridos se escribe "El Natural", con artículo.</p>
  <p class="no">Escribir "Natural" solo, sin artículo.</p>
  <p class="nota">Para contarlo: "Se dice El NÁtural, como en inglés: la tilde del logo marca dónde cae la voz."</p>''',
  f'''<div class="gr" style="grid-template-columns:1.25fr 1fr">
   {fig(im('acento-a','width:90%;height:auto'),'<b>Detalle.</b> La tilde sobre la A.')}
   <div class="panel" style="display:flex;flex-direction:column;justify-content:center;gap:3mm;background:var(--noche)">
    <p class="cap" style="color:var(--brote);font-weight:600;letter-spacing:.12em">SE PRONUNCIA</p>
    <p style="font:600 30pt/1 Cormorant,serif;color:#f4efdf">el <span style="color:var(--brote)">NÁ</span>·tu·ral</p>
    <p style="font-size:9pt;line-height:1.45;color:#c9d8c2">La fuerza en la primera sílaba, como <i>natural</i> en inglés.</p></div></div>'''),
 M('2.4', 'Área de seguridad',
  '''<p class="lead">La unidad x es la altura de la "N" de NÁTURAL. Alrededor del logo queda libre siempre 1x.</p>
  <p class="si">Ningún texto, borde o imagen entra en esa zona.</p><p class="si">En el isotipo solo, el área libre es la mitad del círculo.</p>''',
  f'''<div class="gr"><div class="tile" style="background-color:var(--crudo);background-image:linear-gradient(var(--linea) .2mm,transparent .2mm),linear-gradient(90deg,var(--linea) .2mm,transparent .2mm);background-size:5mm 5mm">
   <div style="position:relative;padding:5%;outline:.35mm dashed var(--hoja);height:84%;display:flex;justify-content:center;align-items:center">{im(AP,'height:100%;width:auto')}
   <span style="position:absolute;top:-5mm;left:0;font-size:8pt;font-weight:600;color:var(--hoja)">1x</span><span style="position:absolute;bottom:-5mm;right:0;font-size:8pt;font-weight:600;color:var(--hoja)">x = altura de la "N"</span></div></div></div>''')])

ESC = ''.join(f'<div style="display:flex;flex-direction:column;align-items:center;justify-content:flex-end;gap:2mm">{im(AP,f"width:{w}mm;height:auto")}<span class="cap">{t}</span></div>' for w,t in [(40,'40 mm'),(30,'30 mm'),(25,'<b>25 mm</b> · mínimo')])
pag('02 · Logotipo', [
 M('2.5', 'Tamaños mínimos',
  '''<p class="lead">Por debajo de estos tamaños el logo pierde detalle. El mínimo del logotipo principal es 25 mm impreso y 120 px en pantalla.</p>
  <table><tr><th>Versión</th><th>Impreso</th><th>Digital</th></tr>
  <tr><td><b>Logotipo principal</b></td><td>25 mm</td><td>120 px</td></tr><tr><td><b>Horizontal</b></td><td>35 mm</td><td>160 px</td></tr>
  <tr><td><b>Isotipo</b></td><td>10 mm</td><td>40 px</td></tr><tr><td><b>Vital Grass</b></td><td>30 mm</td><td>160 px</td></tr></table>
  <p class="cap">Debajo de 40 mm, el apilado puede ir sin bajada.</p>''',
  f'<div class="gr"><div class="tile" style="gap:8%;align-items:flex-end;padding-bottom:6%">{ESC}</div></div>'),
 M('2.6', 'Versiones',
  '''<p class="lead">El apilado a color sobre marfil es la versión principal.</p>
  <p><b>Horizontal.</b> Emblema a la izquierda y nombre: cabeceras, web y fachadas.</p>
  <p><b>Nombre con bajada.</b> Piezas donde el emblema ya está presente.</p>
  <p><b>Isotipo.</b> El emblema solo: avatar, favicon, gorras, sellos.</p>
  <p><b>Firma completa.</b> El Natural, Vital Grass e Instagram juntos.</p>
  <p class="nota">El logo definitivo está en PNG de alta resolución. Falta la versión vectorial (SVG o PDF) para imprenta y gran formato.</p>''',
  f'''<div class="gr" style="grid-template-columns:1fr 1fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr)">
   {fig(im('el-natural-horizontal','width:84%;height:auto'),'<b>Horizontal</b>')}
   {fig(im('el-natural','width:86%;height:auto'),'<b>Nombre con bajada</b>')}
   {fig(im('isotipo','height:80%;width:auto'),'<b>Isotipo</b> · el emblema')}
   {fig(im('firma-completa','width:92%;height:92%'),'<b>Firma completa</b>','tile w')}</div>''')], 'crudo', r='0.95fr 1.05fr')

pag('02 · Logotipo', [
 M('2.7', 'Versiones cromáticas',
  '''<p class="lead">Cuatro versiones cubren todos los fondos y técnicas.</p>
  <p><b>Principal.</b> A color sobre marfil o crudo.</p><p><b>Verde.</b> Una tinta verde bosque: sellos, grabado, bordado.</p>
  <p><b>Negra.</b> Documentos y fotocopias.</p><p><b>Negativa.</b> Sobre verde bosque: el emblema a color y el nombre en crema, o todo en una tinta arena o blanca.</p>
  <p class="no">Nunca dos tintas planas mezcladas en el logo.</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(4,1fr);grid-template-rows:minmax(0,1.4fr) minmax(0,1fr)">
   {fig(im(AP,'width:88%;height:auto'),'<b>Principal</b>')}
   {fig(im(AP+'_bosque','width:88%;height:auto'),'<b>Verde</b> · una tinta','tile w')}
   {fig(im(AP+'_negro','width:88%;height:auto'),'<b>Negra</b>','tile w')}
   {fig(im(AP+'-crema','width:88%;height:auto'),'<b>Negativa</b> · color','tile b')}
   {fig(im(AP+'_arena','width:84%;height:auto'),'<b>Negativa</b> · arena','tile b')}
   {fig(im(AP+'_blanco','width:84%;height:auto'),'<b>Negativa</b> · blanca','tile h')}
   {fig(im(AP+'_bosque','width:84%;height:auto'),'<b>Verde</b> sobre arena','tile t')}
   {fig(im(AP+'_blanco','width:84%;height:auto'),'<b>Blanca</b> sobre negro','tile k')}</div>''', 'st')])

L = f'<img src="{N}{AP}.png" alt=""'
pag('02 · Logotipo', [
 M('2.8', 'Usos incorrectos',
  '''<p class="lead">El logo no se redibuja, no se deforma y no se recolorea. Siempre se usan los archivos oficiales.</p>
  <p class="no">Alterar los colores</p><p class="no">Estirar o deformar</p><p class="no">Rotar</p><p class="no">Agregar sombras o efectos</p>
  <p class="no">Convertirlo en contorno</p><p class="no">Cambiar la tipografía</p><p class="no">Usar fondos sin contraste</p>
  <p class="no">Poner Vital Grass sobre El Natural</p><p class="no">Aplicar transparencias</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">
   {mal(L+' style="filter:hue-rotate(150deg) saturate(1.6)">','Colores alterados')}
   {mal(L+' style="transform:scaleX(1.4);width:60%">','Deformado')}
   {mal(L+' style="transform:rotate(-14deg)">','Rotado')}
   {mal(L+' style="filter:drop-shadow(1.2mm 1.2mm .8mm rgba(0,0,0,.55))">','Sombra')}
   {mal(f'<img src="{N}el-natural_contorno.png" alt="">','En contorno')}
   {mal('<span style="font:700 15pt Montserrat;color:var(--bosque);white-space:nowrap">EL NÁTURAL</span>','Otra tipografía')}
   {mal(L+'>','Fondo sin contraste',f'background:url(img/mock/pasto.jpg) center/cover')}
   {mal(f'<div style="display:flex;flex-direction:column;align-items:center;gap:2mm;width:80%;height:80%">{im("vital-grass","width:60%;height:auto")}{im("el-natural","width:80%;height:auto")}</div>','Orden invertido')}
   {mal(L+' style="opacity:.3">','Transparencia')}</div>''')], 'crudo')

# ================= 03 · SISTEMA VISUAL =================
SW = [('Verde bosque','#123F2B','18 63 43','C91 M50 Y81 K56','Logo, títulos, textos y fondos oscuros'),
      ('Verde hoja','#397D3A','57 125 58','C80 M24 Y92 K28','Vital Grass, botones, destacados'),
      ('Verde brote','#88C34A','136 195 74','C53 M0 Y87 K0','Brotes, acentos sobre oscuro'),
      ('Arena clara','#EBD091','235 208 145','C6 M16 Y50 K0','Sellos, papel, detalles cálidos'),
      ('Tierra','#6C4A28','108 74 40','C20 M61 Y86 K45','Madera, kraft, textos cálidos')]
sw = ''.join(f'<div class="sw"><div class="m" style="background:{h}"></div><div class="d"><b>{n}</b>{h}<br>RGB {r}<br>{c}</div></div>' for n,h,r,c,u in SW)
sw += '<div class="sw"><div class="m" style="background:#F4EFDF;box-shadow:inset 0 0 0 .25mm var(--linea)"></div><div class="d"><b>Fondo marfil</b>#F4EFDF<br>RGB 244 239 223<br>Crudo #FBF8F0</div></div>'
pag('03 · Sistema visual', [
 M('3.1', 'Paleta de color',
  '''<p class="lead">Cinco colores tomados del cultivo: el bosque, la hoja, el brote, la arena y la tierra. El fondo es marfil.</p>
  <table>''' + ''.join(f'<tr><td><b>{n}</b></td><td>{u}</td></tr>' for n,h,r,c,u in SW) + '''</table>
  <p class="nota">Pantone a definir con prueba de color. En la web, el fondo oscuro es verde bosque.</p>''',
  f'<div class="gr" style="grid-template-columns:repeat(3,1fr);grid-template-rows:minmax(0,1fr) minmax(0,1fr)">{sw}</div>'),
 M('3.2', 'Proporción y contraste',
  '''<p class="lead">Marfil y verde bosque ocupan la mayor superficie. El brote y la arena son acentos: poco y en el lugar justo.</p>
  <p class="si">Bosque sobre marfil y crema sobre bosque: contraste AA.</p><p class="si">Blanco sobre hoja para botones y titulares.</p>
  <p class="no">Brote sobre marfil para textos: no se lee.</p><p class="no">Arena para textos sobre marfil.</p>''',
  '''<div class="gr" style="grid-template-rows:minmax(0,1.1fr) minmax(0,1fr)">
   <div style="display:flex;border-radius:2mm;overflow:hidden;font-size:9pt;font-weight:600">
    <div style="flex:42;background:#F4EFDF;box-shadow:inset 0 0 0 .25mm var(--linea);padding:3mm;display:flex;align-items:flex-end">Marfil 42%</div>
    <div style="flex:30;background:#123F2B;color:#F4EFDF;padding:3mm;display:flex;align-items:flex-end">Bosque 30%</div>
    <div style="flex:12;background:#397D3A;color:#fff;padding:3mm 2mm;display:flex;align-items:flex-end">12%</div>
    <div style="flex:7;background:#88C34A"></div><div style="flex:6;background:#EBD091"></div><div style="flex:3;background:#6C4A28"></div></div>
   <div class="gr" style="grid-template-columns:repeat(4,1fr)">
    <div class="tile" style="background:#F4EFDF;box-shadow:inset 0 0 0 .25mm var(--linea);font:600 22pt Cormorant,serif;color:#123F2B">Aa</div>
    <div class="tile b" style="font:600 22pt Cormorant,serif;color:#F4EFDF">Aa</div>
    <div class="tile h" style="font:600 22pt Cormorant,serif;color:#fff">Aa</div>
    <div class="tile t" style="font:600 22pt Cormorant,serif;color:#6C4A28">Aa</div></div></div>''')], 'crudo', r='1.1fr 0.9fr')

pag('03 · Sistema visual', [
 M('3.3', 'Tipografías',
  '''<p class="lead">Tres familias con roles claros, todas de Google Fonts, para impreso y web.</p>
  <p><b>Cormorant Garamond · principal.</b> Títulos, bajadas en mayúsculas espaciadas y textos institucionales. Es la voz del logo.</p>
  <p><b>Allura · manuscrita.</b> El nombre Vital Grass y frases de hasta cinco palabras.</p>
  <p><b>Montserrat · apoyo.</b> Textos, interfaz y datos.</p>
  <p class="nota">El logo no se escribe con ninguna tipografía: siempre se usa el archivo oficial.</p>''',
  '''<div class="gr" style="grid-template-rows:repeat(3,minmax(0,1fr))">
   <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Principal · Medium a Bold</p><p style="font:600 25pt/1.05 Cormorant,serif;color:var(--bosque)">Cormorant Garamond</p><p style="font:600 10pt Cormorant,serif;color:var(--mut);letter-spacing:.22em">VOLVER A LA TIERRA ES VOLVER A VOS.</p></div>
   <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Manuscrita · frases cortas</p><p style="font:400 34pt/1 Allura,cursive;color:var(--hoja)">Vital Grass</p><p style="font:400 15pt Allura,cursive;color:var(--mut)">Tu ritual verde</p></div>
   <div class="panel" style="display:flex;flex-direction:column;justify-content:center"><p class="cap">Apoyo · Light a SemiBold</p><p style="font:600 21pt/1.1 Montserrat;color:var(--bosque)">Montserrat</p><p style="font:400 10pt Montserrat;color:var(--mut)">AaBbCcDdEeFfGg 0123456789</p></div></div>'''),
 M('3.4', 'Jerarquías',
  '''<p class="lead">Cuatro niveles alcanzan para cualquier pieza.</p>
  <table><tr><th>Nivel</th><th>Impreso</th><th>Web</th></tr>
  <tr><td><b>Título</b></td><td>28–40 pt</td><td>56–88 px</td></tr><tr><td><b>Subtítulo</b></td><td>18–24 pt</td><td>34–54 px</td></tr>
  <tr><td><b>Cuerpo</b></td><td>9–11 pt</td><td>16–17 px</td></tr><tr><td><b>Etiqueta</b></td><td>8–9 pt</td><td>12–14 px</td></tr></table>
  <p class="cap">Cuerpo con interlínea 1,5 y hasta 70 caracteres por línea.</p>''',
  '''<div class="panel" style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:2mm">
   <div><p class="cap">Etiqueta · Cormorant 600 en mayúsculas, tracking +22%</p><p style="font:600 10pt Cormorant,serif;letter-spacing:.22em;color:var(--hoja)">NUESTRO CULTIVO</p></div>
   <div><p class="cap">Título · Cormorant 600</p><p style="font:600 30pt/1 Cormorant,serif;color:var(--bosque)">Volver a la tierra</p></div>
   <div><p class="cap">Subtítulo · Cormorant 600</p><p style="font:600 19pt/1.1 Cormorant,serif;color:var(--bosque)">Del brote a la botella</p></div>
   <div><p class="cap">Cuerpo · Montserrat 400</p><p style="font:400 10.5pt/1.5 Montserrat">Cultivamos nuestro propio pasto de trigo y lo cosechamos joven, en su verde más intenso.</p></div></div>''')], r='1.05fr 0.95fr')

pag('03 · Sistema visual', [
 M('3.5', 'Iconografía',
  '''<p class="lead">Cinco íconos de trazo orgánico dentro de un círculo. Funcionan como sello de calidad.</p>
  <p>Verde sobre marfil, o blanco y brote sobre verde bosque. Tamaño mínimo: 10 mm o 40 px.</p>
  <p class="nota">"Orgánico", "Prensado en frío" y "Sin aditivos" se usan solo validados por El Natural; orgánico, con certificación vigente.</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(5,1fr);grid-template-rows:minmax(0,1fr) minmax(0,1fr)">
   {icon("natural")}{icon("aditivos")}{icon("organico")}{icon("frio")}{icon("vida")}
   {icon("natural","blanco","neg")}{icon("aditivos","brote","neg")}{icon("organico","blanco","neg")}{icon("frio","brote","neg")}{icon("vida","blanco","neg")}</div>''', 'st'),
 M('3.6', 'Fotografía',
  f'''<p class="lead">Botánica y real: luz natural, texturas de verdad y el verde del pasto como protagonista.</p>
  <p class="si">Luz natural lateral; planos cerrados de brotes, gotas y manos.</p><p class="si">Marfil, madera clara, lino, piedra.</p>
  <p class="no">Stock genérico, filtros saturados o fríos.</p><p class="no">Antes y después, imágenes médicas.</p>
  <p class="nota">{FOTO_NOTA}</p>''',
  f'''<div class="gr" style="grid-template-columns:1.1fr 1fr 1fr"><img class="ph" src="{W}botella.jpg" alt=""><img class="ph" src="{W}pasto.jpg" alt=""><img class="ph" src="{W}tag.jpg" alt=""></div>''')], 'crudo')

SELLO = f'''<svg viewBox="0 0 120 120" style="position:absolute;right:7%;bottom:7%;width:34%;height:auto"><defs><path id="cs" d="M60,60 m-45,0 a45,45 0 1,1 90,0 a45,45 0 1,1 -90,0"/></defs>
<circle cx="60" cy="60" r="58" fill="#EBD091"/><text font-family="Cormorant" font-weight="700" font-size="10" fill="#123F2B" letter-spacing="1"><textPath href="#cs" textLength="280">CULTIVO PROPIO · PRENSADO EN FRÍO · NORDELTA ·</textPath></text>
<image href="{N}isotipo.png" x="41" y="36" width="38" height="48"/></svg>'''
pag('03 · Sistema visual', [
 M('3.7', 'Señas propias',
  '''<p class="lead">Tres recursos que se reconocen aunque no se vea el logo.</p>
  <p><b>El arco.</b> El producto se muestra dentro de un arco, como una ventana a la tierra.</p>
  <p><b>El sello que gira.</b> "Cultivo propio · Prensado en frío · Nordelta" en un círculo arena con el emblema al centro.</p>
  <p><b>El emblema.</b> Pasto y semilla: avatar, favicon, sellos y cierres.</p>''',
  f'''<div class="gr" style="grid-template-columns:1.3fr 1fr">
   <div class="fig"><div class="tile b" style="position:relative"><div style="width:50%;height:82%;border-radius:200mm 200mm 2mm 2mm;overflow:hidden;box-shadow:0 0 0 .5mm var(--arena)"><img src="{W}botella.jpg" style="width:100%;height:100%;object-fit:cover" alt=""></div>{SELLO}</div><p class="cap"><b>Arco y sello</b> · como en la portada de la web</p></div>
   {fig(im('isotipo','height:76%;width:auto'),'<b>El emblema</b> sobre arena','tile t')}</div>'''),
 M('3.8', 'Cómo nos diferenciamos',
  '''<p class="lead">Hay otras marcas naturales con serif y verde. Estas reglas hacen que El Natural no se confunda con ninguna.</p>''',
  '''<div class="gr" style="grid-template-columns:1fr 1fr">
   <div class="panel"><p class="cap" style="color:var(--hoja);font-weight:600;margin-bottom:1mm">NOS DISTINGUE</p><p class="si">El emblema de pasto y semilla.</p><p class="si">El acento propio: El NÁtural.</p><p class="si">Siempre "El Natural", con artículo.</p><p class="si">Marfil, bosque, arena y tierra.</p><p class="si">Fotos reales del cultivo y de Nordelta.</p><p class="si">El arco y el sello que gira.</p></div>
   <div class="panel"><p class="cap" style="color:var(--mal);font-weight:600;margin-bottom:1mm">EVITAMOS</p><p class="no">Sans gruesa en títulos.</p><p class="no">"Natural" solo, sin artículo.</p><p class="no">Blanco puro y naranja como fondo.</p><p class="no">Paisajes ilustrados y stock genérico.</p><p class="no">Hojas sueltas de clip art.</p><p class="no">Hablar de dietas o promesas de salud.</p></div></div>''')])

# ================= 04 · VITAL GRASS =================
pag('04 · Vital Grass', [
 M('4.1', 'Identidad de producto Vital Grass',
  '''<p class="lead">Vital Grass se escribe en cursiva caligráfica verde, con la frase comercial debajo entre filetes.</p>
  <p><b>Nombre.</b> Manuscrita fluida en verde hoja: movimiento, frescura, vida.</p>
  <p><b>Frase.</b> "Salud viva, todos los días." en mayúsculas espaciadas. Se omite en tamaños chicos.</p>
  <p class="nota">Vital Grass no tiene emblema propio: usa el de El Natural.</p>''',
  f'''<div class="gr" style="grid-template-columns:1fr 1fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr)">
   {fig(im('vital-grass-bajada'),'<b>Principal</b> · color sobre marfil')}
   {fig(im('vital-grass-bajada-crema'),'<b>Negativo</b> · sobre verde bosque','tile b')}
   {fig(im('vital-grass-bajada_bosque'),'<b>Una tinta</b> verde','tile w')}
   {fig(im('vital-grass-bajada_arena'),'<b>Una tinta</b> arena','tile b')}</div>'''),
 M('4.2', 'Cómo conviven las dos marcas',
  '''<p class="lead">Tres combinaciones cubren todos los casos. Entre las dos marcas queda siempre una distancia mínima de 2x.</p>
  <p><b>Firma completa.</b> Packaging, portadas y carteles.</p><p><b>Lado a lado.</b> Separadas por un filete; piezas anchas.</p>
  <p><b>Producto protagonista.</b> Campañas de Vital Grass con El Natural como firma.</p>''',
  f'''<div class="gr" style="grid-template-columns:1fr 1.3fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr)">
   <div class="fig" style="grid-row:span 2"><div class="tile w">{im('firma-completa','width:88%;height:88%')}</div><p class="cap"><b>Firma completa</b></p></div>
   <div class="fig"><div class="tile" style="gap:5%">{im('el-natural-horizontal','width:46%;height:auto')}<span style="width:.3mm;align-self:stretch;margin:14% 0;background:var(--linea)"></span>{im('vital-grass','width:34%;height:auto')}</div><p class="cap"><b>Lado a lado</b></p></div>
   <div class="fig"><div class="tile" style="flex-direction:column;gap:4%">{im('vital-grass','width:58%;height:auto')}<span style="font:600 7pt Cormorant,serif;letter-spacing:.22em;color:var(--mut)">UN PRODUCTO DE</span>{im('el-natural-palabra','width:34%;height:auto')}</div><p class="cap"><b>Producto protagonista</b></p></div></div>''')], 'crudo', r='1fr 1fr')

# ================= 05 · APLICACIONES =================
pag('05 · Aplicaciones', [
 M('5.1', 'Packaging',
  f'''<p class="lead">El Natural firma arriba, Vital Grass es protagonista y los íconos funcionan como sello.</p>
  <table><tr><td><b>Frente</b></td><td>Emblema, El Natural, Vital Grass, descriptor, íconos, contenido neto</td></tr>
  <tr><td><b>Dorso</b></td><td>Nutrición, ingredientes, uso, lote, RNE/RNPA, QR</td></tr>
  <tr><td><b>Materiales</b></td><td>Papel natural, tintas mate; pouch verde bosque</td></tr></table>
  <p class="nota">Rotulado según el Código Alimentario Argentino. {FOTO_NOTA}</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">{foto(W+'botella.jpg','<b>Botella</b>')}{foto(W+'pouch.jpg','<b>Pouch</b>')}{foto(W+'caja.jpg','<b>Caja</b>')}</div>'''),
 M('5.2', 'Indumentaria',
  '''<p class="lead">Telas naturales en verde bosque y crudo, bordado o serigrafía en una tinta.</p>
  <p><b>Uniforme de tienda.</b> Remera verde bosque con el emblema bordado, delantal de lino crudo y credencial marfil.</p>
  <p class="nota">Propuesta orientativa de Nexo Social Media. Tela, proveedor y talles a definir.</p>''',
  f'''<div class="gr" style="grid-template-columns:repeat(3,1fr)">{foto(W+'tote.jpg','<b>Tote</b> · lona')}{foto(W+'gorra.jpg','<b>Gorra</b> · bordado')}{foto(W+'kit.jpg','<b>Caja regalo</b>')}</div>''')])

pag('05 · Aplicaciones', [
 M('5.3', 'Tienda física',
  '''<p class="lead">La filosofía hecha espacio en Nordelta: cultivo a la vista, madera, ladrillo y verde.</p>
  <p><b>Fachada.</b> Marquesina verde bosque con el emblema a color y el nombre en letras corpóreas crema.</p><p><b>Interior.</b> Pared de marca con el emblema, estanterías de cultivo, barra de degustación.</p>
  <p><b>Cartel colgante.</b> Circular, marfil, logo apilado con Vital Grass.</p>''',
  f'''<div class="gr" style="grid-template-columns:1.6fr 1fr"><img class="ph" src="{W}local.jpg" alt=""><img class="ph" src="{W}cartel.jpg" alt=""></div>'''),
 M('5.4', 'Papelería',
  '''<p class="lead">Papel con textura natural, una o dos tintas.</p>
  <p><b>Tarjeta</b> 85 × 55 mm, frente verde bosque con el emblema.</p><p><b>Hoja A4</b> con el logo horizontal arriba y pie arena.</p><p><b>Sticker</b> circular arena con el emblema.</p>
  <p class="nota">Teléfono y mail a definir.</p>''',
  f'''<div class="gr" style="grid-template-columns:1fr 1fr 0.8fr;grid-template-rows:minmax(0,1fr) minmax(0,1fr)">
   <div class="tile b" style="box-shadow:0 .6mm 2mm rgba(0,0,0,.2)">{im('isotipo-crema','height:74%;width:auto')}</div>
   <div class="tile w" style="flex-direction:column;align-items:flex-start;justify-content:space-between;padding:6%;box-shadow:0 .6mm 2mm rgba(0,0,0,.12)"><div style="display:flex;justify-content:space-between;width:100%"><div><b style="font:600 13pt Cormorant,serif;color:var(--bosque)">Nombre Apellido</b><div style="font-size:7.5pt;color:var(--mut)">Rol · El Natural</div></div>{im('isotipo','height:12mm;width:auto')}</div><div style="font-size:7.5pt;line-height:1.45">@elnaturalvitalgrass<br>Nordelta, Buenos Aires</div></div>
   <div class="tile" style="background:transparent;grid-row:span 2;flex-direction:column;gap:5mm"><div style="width:86%;aspect-ratio:1;border-radius:50%;background:var(--arena);display:flex;align-items:center;justify-content:center">{im('isotipo_bosque','height:70%;width:auto')}</div><span class="cap"><b>Sticker</b> arena</span></div>
   <div class="tile w" style="grid-column:span 2;flex-direction:row;align-items:center;justify-content:flex-start;padding:5% 6%;gap:6%;box-shadow:0 .6mm 2mm rgba(0,0,0,.12)">{im('el-natural-horizontal','width:38%;height:auto')}<div style="flex:1;display:grid;gap:2mm"><i style="height:1mm;background:#e8e1cc;width:70%"></i><i style="height:1mm;background:#e8e1cc"></i><i style="height:1mm;background:#e8e1cc"></i><i style="height:1mm;background:#e8e1cc;width:80%"></i><i style="height:1mm;background:var(--arena);margin-top:2mm"></i></div></div></div>''')], 'crudo')

pag('05 · Aplicaciones', [
 M('5.5', 'Redes sociales',
  '''<p class="lead">Instagram es el canal diario: una grilla que alterna foto real, pieza editorial y producto.</p>
  <table><tr><td><b>Post y carrusel</b></td><td>1080 × 1350</td></tr><tr><td><b>Historia y reel</b></td><td>1080 × 1920</td></tr><tr><td><b>Foto de perfil</b></td><td>Emblema sobre marfil o bosque</td></tr><tr><td><b>Destacadas</b></td><td>Ícono verde sobre marfil</td></tr></table>
  <p class="nota">Zona segura en historias: 250 px libres arriba y abajo.</p>''',
  f'''<div class="gr" style="grid-template-columns:1.6fr 1fr">
   <div class="gr" style="grid-template-columns:repeat(3,1fr);gap:1mm">
    <img class="ph" style="border-radius:0" src="{W}botella.jpg" alt=""><div class="tile" style="border-radius:0;font:600 12pt/1.1 Cormorant,serif;color:var(--bosque);text-align:center;padding:2mm;background:var(--beige)">Qué es el pasto de trigo</div><img class="ph" style="border-radius:0" src="{W}local.jpg" alt="">
    <div class="tile b" style="border-radius:0;font:600 12pt/1.1 Cormorant,serif;color:#f4efdf;text-align:center;padding:2mm">Volver a la tierra es volver a vos.</div><img class="ph" style="border-radius:0" src="{W}pasto.jpg" alt=""><div class="tile" style="border-radius:0;background:var(--beige)">{im('vital-grass','width:84%;height:auto')}</div></div>
   <div class="tile b" style="flex-direction:column;align-items:flex-start;justify-content:space-between;padding:7% 7%;border-radius:3mm">
    <span style="font:600 7.5pt Cormorant,serif;letter-spacing:.2em;color:#a9bfa8">UNIVERSO NATURAL</span>
    <span style="font:600 17pt/1.05 Cormorant,serif;color:#f4efdf">Clorofila: qué sabemos y qué no</span>
    <span style="display:flex;justify-content:space-between;width:100%;align-items:center">{im('isotipo-crema','height:11mm;width:auto')}<span style="font-size:7pt;font-weight:600;background:var(--brote);color:var(--noche);padding:1.2mm 2.5mm;border-radius:5mm">Leé más</span></span></div></div>'''),
 M('5.6', 'Web',
  '''<p class="lead">El centro institucional, de conocimiento y comunidad. Portada en verde bosque con el arco, el sello que gira y mucho aire.</p>
  <table><tr><td><b>Fondo</b></td><td>#F4EFDF · oscuro #123F2B</td></tr><tr><td><b>Texto</b></td><td>#123F2B · claro #F4EFDF</td></tr>
  <tr><td><b>Botones</b></td><td>Píldora verde brote</td></tr><tr><td><b>Ancho</b></td><td>1240 px máximo</td></tr></table>''',
  '''<div class="gr" style="grid-template-columns:3.2fr 1fr;align-items:center"><img src="img/web-desktop.jpg" style="width:100%;max-height:100%;object-fit:contain;border-radius:2mm;box-shadow:0 .6mm 2mm rgba(0,0,0,.15)" alt=""><img src="img/web-mobile.jpg" style="width:100%;max-height:100%;object-fit:contain;border-radius:3mm;box-shadow:0 .6mm 2mm rgba(0,0,0,.15)" alt=""></div>''')])

R_ = 'img/mock/'
def mk(f, cap, st=''):
    return f'<div class="fig" style="{st}"><img class="ph" src="{R_}{f}.jpg" alt=""><p class="cap">{cap}</p></div>'
pag('05 · Aplicaciones', [
 M('5.7', 'La marca aplicada',
  '''<p class="lead">Producto, tienda y merchandising con los archivos oficiales: el emblema en gorra y tarjetas, la firma completa en packaging y fachada.</p>
  <p class="nota">Escenas de referencia con el logo oficial aplicado: sin redibujos ni textos inventados.</p>''',
  f'''<div class="gr mk6" style="gap:3mm">
   {mk('botella','<b>Botella</b>')}{mk('pouch','<b>Pouch</b>')}{mk('caja','<b>Caja</b>')}{mk('local','<b>Fachada</b> Nordelta')}
   {mk('tote','<b>Tote</b> de lona')}{mk('gorra','<b>Gorra</b> · emblema')}{mk('tag','<b>Etiqueta</b>')}{mk('tarjetas','<b>Tarjetas</b>')}</div>''', 'st')])

pag('05 · Aplicaciones · Cierre', [
 M('5.8', 'Identidad verbal',
  '''<p class="lead">El Natural habla de vos, con frases cortas y verbos concretos. Nunca promete curas.</p>
  <p><b>Serena.</b> Calma editorial. <b>Transparente.</b> Dice lo que se sabe y lo que no. <b>Cercana.</b> Como quien cultiva lo que vende.</p>''',
  '''<div class="gr" style="grid-template-columns:1fr 1fr;grid-template-rows:auto minmax(0,1fr)">
   <div class="panel"><p class="cap" style="color:var(--hoja);font-weight:600;margin-bottom:1mm">DECIMOS</p><p class="si">"Tu ritual verde de cada mañana."</p><p class="si">"Cultivado por nosotros, cosechado para vos."</p><p class="si">"Esto sabemos, y esto todavía no."</p><p class="si">"No reemplaza a tu médico."</p></div>
   <div class="panel"><p class="cap" style="color:var(--mal);font-weight:600;margin-bottom:1mm">NO DECIMOS</p><p class="no">"Cura", "desintoxica", "adelgaza"</p><p class="no">Datos de salud sin fuente</p><p class="no">"Superalimento milagroso"</p><p class="no">Testimonios con promesas médicas</p></div>
   <div class="panel" style="grid-column:span 2;background:var(--noche);display:flex;flex-direction:column;justify-content:center;gap:2.5mm"><p class="cap" style="color:var(--brote);font-weight:600">ASÍ SUENA · INSTAGRAM</p><p style="font:500 15pt/1.25 Cormorant,serif;color:#f4efdf">Cosechamos el pasto de trigo joven, cuando el verde está en su punto. Lo prensamos en frío y lo llevamos a tu mesa.</p><p style="font-size:8pt;color:#c9d8c2">Frase corta · un dato concreto · sin promesas de salud.</p></div></div>''', 'st'),
 M('6', 'Uso del manual',
  '''<p class="lead">Este manual es la referencia para cualquier pieza de El Natural y Vital Grass: impresa, digital o en el espacio físico. Ante una duda, la regla es volver a lo esencial.</p>''',
  f'''<div class="gr arch" style="grid-template-columns:1.25fr 1fr;grid-auto-rows:auto;align-content:start;gap:7mm">
   <div><p class="cap" style="color:var(--hoja);font-weight:600;margin-bottom:1mm">FORMATOS</p><ul class="lista"><li><span>Web, redes y presentaciones</span><span>PNG transparente</span></li><li><span>Fondos oscuros</span><span>Versión crema</span></li><li><span>Imprenta y gran formato</span><span>Vector · pendiente</span></li><li><span>Color impreso / pantalla</span><span>CMYK / HEX · RGB</span></li><li><span>Tipografías</span><span>Google Fonts</span></li></ul></div>
   <div class="pend"><p class="cap" style="color:#a8874a;font-weight:600;margin-bottom:1mm">CÓMO USARLO</p><ul class="lista"><li><span>Usar archivos oficiales, nunca capturas</span></li><li><span>El emblema y la tilde no se tocan</span></li><li><span>Respetar área libre y tamaño mínimo</span></li><li><span>Validar cada pieza antes de publicar</span></li><li><span>Ante una duda, consultar a Nexo</span></li></ul></div>
   <div style="grid-column:span 2;display:flex;justify-content:space-between;align-items:center;gap:6mm;border-top:.3mm solid var(--linea);padding-top:4mm">{im('el-natural-horizontal','height:12mm;width:auto')}<p style="font-size:8.5pt;line-height:1.5;color:var(--mut);text-align:right"><b style="color:var(--tx)">Fabricio Benjamín Ortega · Nexo Social Media</b> · Dirección creativa y producción integral<br>Micaela Liporacci · Dirección de Social Media &nbsp;·&nbsp; Federico Aguirre · Dirección general</p></div></div>''', 'st')], 'crudo', r='0.95fr 1.05fr')

# ---------------- RENDER ----------------
def build(o):
    W_, H_ = ('210mm', '297mm') if o == 'v' else ('297mm', '210mm')
    out = [f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>El Natural · Manual de marca</title><style>@page{{size:{W_} {H_};margin:0}}:root{{--W:{W_};--H:{H_}}}{CSS}</style></head><body class="{o}">']
    idx = []
    for n, p in enumerate(P, 2):
        for m in p['mods']:
            num = m.split('class="num">')[1].split('<')[0]; t = m.split('<h2>')[1].split('<')[0]
            idx.append(f'<div><span>{num}&nbsp;&nbsp;{t}</span><b>{n}</b></div>')
    out.append(f'''<section class="pag portada"><div class="marca"><span class="lab">Manual de marca<br>Versión 4.0 · definitiva</span><div class="fir"><img class="le" src="{N}el-natural-apilado.png" alt="El Natural"><img class="vg" src="{N}vital-grass-bajada.png" alt="Vital Grass"><span class="ig"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>@elnaturalvitalgrass</span></div></div>
<div class="pie"><div><div class="t">Manual de marca</div><div class="s">El Natural × Vital Grass · versión 4.0 · logo definitivo · diciembre 2026</div></div>
<div class="idx">{''.join(idx)}</div>
<div class="cred"><span>Dirección creativa y producción integral<br><strong>Nexo Social Media</strong></span><img src="{N}isotipo-crema.png" style="height:17mm" alt=""></div></div></section>''')
    for n, p in enumerate(P, 2):
        out.append(f'''<section class="pag {p["tema"]}{' solo' if p['solo'] else ''}" style="--r:{p['r']};--c:{p['c']}"><div class="run"><span><b>El Natural</b> · Manual de marca</span><span>{p["sec"]}</span></div>
<div class="mods{' solo' if p['solo'] else ''}">{''.join(p["mods"])}</div>
<div class="folio"><span>El Natural × Vital Grass</span><b>{n}</b></div></section>''')
    out.append('</body></html>')
    open(os.path.join(D, 'manual-vertical.html' if o == 'v' else 'manual-horizontal.html'), 'w').write('\n'.join(out))

build('v'); build('h')
print('ok', len(P) + 1, 'páginas')
