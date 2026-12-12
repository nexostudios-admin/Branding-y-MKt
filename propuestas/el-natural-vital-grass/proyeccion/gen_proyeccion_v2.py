# Proyección a 12 meses · El Natural × Vital Grass · A4 vertical, valores en pesos y dólares.
# Sin inversión en Nexo: solo los números proyectados y lo que se puede hacer.
# Uso: python3 gen_proyeccion_v2.py  →  proyeccion-v2.html  (render con pilotos/render.js)
import os
D = os.path.dirname(os.path.abspath(__file__))
F = '../manual/fonts/'
S = '../manual/img/svg/'
N = '../manual/img/n/'
W = '../web/img/'
NX_CLARO = '../img/nexo-logo-sin-fondo-claro.png'
NX_OSCURO = '../img/nexo-logo-sin-fondo-oscuro.png'
TC = 1645          # dólar oficial BNA, venta, 7/12/2026
TC_TXT = 'US$ 1 = $1.645 · dólar oficial Banco Nación, venta, 7 de diciembre de 2026'

# ---------- MODELO (mismo de proyeccion_modelo.py) ----------
SC = {
 'Conservador': dict(pauta=400000, cpl=3000, org0=40, orgstep=25, shots=200, capt=.25, conv=.08, subs=.20, churn=.15),
 'Base':        dict(pauta=600000, cpl=2200, org0=60, orgstep=40, shots=300, capt=.30, conv=.12, subs=.25, churn=.12),
 'Optimista':   dict(pauta=900000, cpl=1600, org0=80, orgstep=60, shots=450, capt=.35, conv=.16, subs=.30, churn=.10),
}
TICKET, SUB = 30000, 48000
R = {}
for k, p in SC.items():
    subs = 0; rows = []; T = dict(leads=0, lp=0, lo=0, ls=0, shots=0, cli=0, fact=0, f1=0, fs=0)
    for m in range(1, 13):
        pauta = p['pauta'] if m >= 3 else 0
        lp = pauta / p['cpl']; lo = 0 if m == 1 else p['org0'] + p['orgstep'] * (m - 2)
        shots = p['shots'] if m >= 3 else 0; le = shots * p['capt']
        leads = lp + lo + le; cli = leads * p['conv']
        subs = subs * (1 - p['churn']) + cli * p['subs']
        f1 = cli * TICKET; fs = subs * SUB; fact = f1 + fs
        rows.append(dict(m=m, leads=leads, cli=cli, subs=subs, fact=fact))
        for a, b in (('leads', leads), ('lp', lp), ('lo', lo), ('ls', le), ('shots', shots), ('cli', cli), ('fact', fact), ('f1', f1), ('fs', fs)):
            T[a] += b
    T['subs12'] = subs; T['fact12'] = rows[-1]['fact']
    R[k] = dict(rows=rows, T=T)
B = R['Base']; T = B['T']

def n(x): return f'{round(x):,}'.replace(',', '.')
def ars(x):
    if abs(x) >= 1e6: return '$' + f'{x/1e6:.1f}'.replace('.', ',') + ' M'
    return '$' + n(x)
def usd(x):
    u = x / TC
    if u >= 1e6: return 'US$ ' + f'{u/1e6:.1f}'.replace('.', ',') + ' M'
    if u >= 10000: return 'US$ ' + f'{u/1000:.1f}'.replace('.', ',') + ' mil'
    return 'US$ ' + n(u)

CSS = f'''
@font-face{{font-family:Cormorant;src:url({F}cormorant-garamond-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Cormorant;src:url({F}cormorant-garamond-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Cormorant;src:url({F}cormorant-garamond-latin-500-italic.woff2);font-weight:500;font-style:italic}}
@font-face{{font-family:Montserrat;src:url({F}montserrat-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Montserrat;src:url({F}montserrat-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Montserrat;src:url({F}montserrat-latin-600-normal.woff2);font-weight:600}}
@page{{size:210mm 297mm;margin:0}}
''' + r'''
:root{--bosque:#123F2B;--hoja:#397D3A;--brote:#88C34A;--beige:#F4EFDF;--tierra:#C6A66B;--crudo:#FBF8EE;--tx:#173628;--mut:#4f6457;--linea:#d8cdb0;--oro:#a8874a;--usd:#3c5470}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html,body{background:#777}
body{font:400 10.5pt/1.5 Montserrat,sans-serif;color:var(--tx);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pag{width:210mm;height:297mm;position:relative;overflow:hidden;background:var(--beige);padding:20mm 15mm 18mm;display:flex;flex-direction:column;gap:6mm;page-break-after:always}
.pag.crudo{background:var(--crudo)}
.run{position:absolute;top:8mm;left:15mm;right:15mm;display:flex;justify-content:space-between;font-size:8pt;color:var(--mut)}
.run b{font-weight:600;color:var(--hoja)}
.folio{position:absolute;bottom:6mm;left:15mm;right:15mm;display:flex;justify-content:space-between;align-items:center;font-size:8pt;color:var(--mut)}
.folio .nx{display:flex;align-items:center;gap:2.5mm}.folio .nx img{height:7mm}
.folio b.p{font:600 14pt Cormorant,serif;color:var(--hoja)}
.cab{display:grid;grid-template-columns:1fr 1fr;gap:9mm;align-items:end}
.num{font:600 11pt Cormorant,serif;color:var(--hoja);letter-spacing:.05em;margin-bottom:1mm}
h1{font:600 31pt/1.03 Cormorant,serif;color:var(--bosque)}
h3{font:600 15pt/1.15 Cormorant,serif;color:var(--bosque);margin-bottom:1.5mm}
.lead{font-size:11.5pt;line-height:1.5;color:var(--mut)}
b{font-weight:600}
.cap{font-size:8.5pt;line-height:1.4;color:var(--mut)}
.fuente{font-size:8pt;line-height:1.45;color:var(--mut);border-top:.25mm solid var(--linea);padding-top:2.5mm;margin-top:auto}
.fuente::before{content:"Fuente · ";font-weight:600;color:var(--oro)}
table{width:100%;border-collapse:collapse;font-size:9.5pt;line-height:1.35}
th{text-align:left;font-size:7.5pt;font-weight:600;color:var(--mut);padding:0 2mm 1.6mm 0;border-bottom:.35mm solid var(--tx);text-transform:uppercase;letter-spacing:.06em}
td{padding:2mm 2mm 2mm 0;border-bottom:.25mm solid var(--linea);vertical-align:top}
td.r,th.r{text-align:right}
td.u{text-align:right;color:var(--usd)}
tr.hl td{background:rgba(136,195,74,.15);font-weight:600}
.kpis{display:grid;gap:3.5mm}
.kpi{background:var(--crudo);border-radius:2.5mm;padding:5mm;display:flex;flex-direction:column;gap:1mm}
.crudo .kpi{background:var(--beige)}
.kpi .v{font:600 30pt/1 Cormorant,serif;color:var(--bosque)}
.kpi .u{font:600 12pt Montserrat;color:var(--usd)}
.kpi .l{font-size:9pt;font-weight:600}
.kpi .s{font-size:8.5pt;color:var(--mut)}
.kpi.b{background:var(--bosque);color:#eef0e2}.kpi.b .v{color:var(--brote)}.kpi.b .u{color:#c9d8c2}.kpi.b .s{color:#a9bfa8}
.panel{background:var(--crudo);border-radius:2.5mm;padding:5mm}
.crudo .panel{background:var(--beige)}
.panel.b{background:var(--bosque);color:#eef0e2}.panel.b h3{color:#f4efdf}.panel.b .cap{color:#c9d8c2}
.tag{display:inline-block;font-size:7pt;font-weight:600;letter-spacing:.05em;padding:.6mm 2mm;border-radius:3mm;white-space:nowrap;vertical-align:middle}
.t-c{background:#dfe9d3;color:var(--hoja)}.t-e{background:#f1e3c4;color:#7a5f2a}.t-m{background:#dde4ec;color:var(--usd)}.t-d{background:#eadcdc;color:#8a3a33}
.si,.no{padding-left:5mm;position:relative;margin-top:1.4mm}
.si::before,.no::before{position:absolute;left:0;font-weight:700}
.si::before{content:"✓";color:var(--hoja)}.no::before{content:"•";color:var(--oro)}
.lista{list-style:none}
.lista li{display:flex;justify-content:space-between;gap:4mm;padding:2.6mm 0;border-bottom:.25mm solid var(--linea)}
.tc{display:inline-flex;align-items:center;gap:2mm;font-size:8pt;color:var(--usd);background:#e7ecf1;border-radius:3mm;padding:1mm 3mm;font-weight:500}
/* portada */
.portada{padding:0;gap:0;background:var(--bosque)}
.portada .foto{height:165mm;background:url(../web/img/botella.jpg) center 30%/cover;position:relative}
.portada .foto::after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(18,63,43,.1) 0%,rgba(18,63,43,0) 30%,rgba(18,63,43,.85) 72%,rgba(18,63,43,1) 100%)}
.portada .tit{padding:0 15mm;margin-top:-30mm;position:relative;z-index:2;color:#f4efdf}
.portada .tit .k{font-size:9pt;font-weight:600;letter-spacing:.16em;color:var(--brote)}
.portada .tit h1{font-size:54pt;color:#f4efdf;margin:3mm 0 4mm}
.portada .tit p{font-size:12.5pt;color:#c9d8c2;max-width:160mm;line-height:1.5}
.portada .pie{margin-top:auto;background:var(--beige);padding:10mm 15mm;display:flex;justify-content:space-between;align-items:center;gap:8mm}
.portada .pie .by{display:flex;align-items:center;gap:5mm}
.portada .pie .by img{height:22mm}
.portada .pie .by span{font-size:8.5pt;color:var(--mut);line-height:1.5}
'''

TAG = {'c': '<span class="tag t-c">CONFIRMADO</span>', 'e': '<span class="tag t-e">ESTIMACIÓN NEXO</span>',
       'm': '<span class="tag t-m">MERCADO</span>', 'd': '<span class="tag t-d">A DEFINIR</span>',
       'mod': '<span class="tag t-c">EN LA PROYECCIÓN</span>', 'pot': '<span class="tag t-e">POTENCIAL EXTRA</span>'}

def pag(num, run, titulo, lead, body, tema='', folio=0):
    return f'''<section class="pag {tema}"><div class="run"><span><b>El Natural × Vital Grass</b> · Proyección a 12 meses</span><span>{run}</span></div>
<div class="cab"><div><div class="num">{num}</div><h1>{titulo}</h1></div><p class="lead">{lead}</p></div>
{body}
<div class="folio"><span class="nx"><img src="{NX_CLARO}" alt="Nexo Social Media">Elaborado por <b style="color:var(--tx)">Nexo Social Media</b> · diciembre 2026</span><b class="p">{folio}</b></div></section>'''

P = []
# 1 · PORTADA
P.append(f'''<section class="pag portada"><div class="foto"></div>
<div class="tit"><div class="k">EL NATURAL × VITAL GRASS</div><h1>Proyección a 12 meses</h1>
<p>Qué puede generar la marca en su primer año de crecimiento: contactos, clientes, suscriptores y ventas, en pesos y en dólares, en tres escenarios y con la fuente de cada dato.</p></div>
<div class="pie"><img src="{N}el-natural-apilado.png" style="height:30mm" alt="El Natural"><div class="by"><span style="text-align:right">Elaborado por<br><b style="color:var(--tx);font-size:10pt">Nexo Social Media</b><br>diciembre 2026</span><img src="{NX_CLARO}" alt="Nexo Social Media"></div></div></section>''')

# 2 · EN NÚMEROS
sc_rows = ''.join(f'<tr class="{"hl" if k=="Base" else ""}"><td><b>{k}</b></td><td class="r">{n(R[k]["T"]["cli"])}</td><td class="r">{n(R[k]["T"]["subs12"])}</td><td class="r">{ars(R[k]["T"]["fact"])}</td><td class="u">{usd(R[k]["T"]["fact"])}</td></tr>' for k in R)
P.append(pag('01', 'Resumen', 'El primer año, en números',
 'Escenario base a 12 meses. Son ventas atribuibles a los canales medibles: Instagram, WhatsApp, web, eventos y códigos de la comunidad.',
 f'''<div class="kpis" style="grid-template-columns:1fr 1fr;flex:1">
  <div class="kpi b" style="grid-column:span 2;flex-direction:row;justify-content:space-between;align-items:end"><div><span class="l">Facturación proyectada · 12 meses</span><div class="v" style="font-size:44pt;margin-top:2mm">{ars(T["fact"])}</div></div><div style="text-align:right"><div class="u" style="font-size:18pt">{usd(T["fact"])}</div><span class="s">primeras compras {ars(T["f1"])} · suscripciones {ars(T["fs"])}</span></div></div>
  <div class="kpi"><span class="l">Contactos nuevos</span><span class="v">{n(T["leads"])}</span><span class="s">personas que escriben, prueban o se suman</span></div>
  <div class="kpi"><span class="l">Clientes nuevos</span><span class="v">{n(T["cli"])}</span><span class="s">primera compra con código atribuible</span></div>
  <div class="kpi"><span class="l">Suscriptores activos en el mes 12</span><span class="v">{n(T["subs12"])}</span><span class="s">ingreso recurrente cada mes</span></div>
  <div class="kpi"><span class="l">Facturación del mes 12</span><span class="v">{ars(T["fact12"])}</span><span class="u">{usd(T["fact12"])}</span><span class="s">ritmo mensual al cierre del año</span></div></div>
 <div><h3>Los tres escenarios</h3><table><tr><th>12 meses</th><th class="r">Clientes</th><th class="r">Suscr. mes 12</th><th class="r">Facturación ARS</th><th class="r">Facturación USD</th></tr>{sc_rows}</table></div>
 <div style="display:flex;justify-content:space-between;align-items:center;gap:4mm;margin-top:auto"><span class="tc">{TC_TXT}</span><span class="cap">Facturación no es ganancia: falta restar producto, logística e impuestos.</span></div>''', 'crudo', 2))

# 3 · PUNTO DE PARTIDA Y MERCADO
mk = [('Productos de wheatgrass', 'Jugo, polvo, cápsulas', 170e6, 250e6, '4–7%'),
      ('Clorofila líquida', 'Gotas y concentrados', 300e6, 500e6, '7–10%'),
      ('Shots funcionales', 'Bebidas de un trago', 0.6e9, 5.7e9, '10–16%')]
def big(u):
    return f'US$ {u/1e9:.1f} B'.replace('.', ',') if u >= 1e9 else f'US$ {u/1e6:.0f} M'
def bigars(u):
    x = u * TC
    return f'${x/1e12:.1f} billones'.replace('.', ',') if x >= 1e12 else f'${x/1e9:,.0f} mil M'.replace(',', '.')
mrows = ''.join(f'<tr><td><b>{a}</b><br><span class="cap">{b}</span></td><td class="u">{big(lo)}–{big(hi).replace("US$ ","")}</td><td class="r">{bigars(lo)} a {bigars(hi)}</td><td class="r">{g}</td></tr>' for a, b, lo, hi, g in mk)
P.append(pag('02', 'Punto de partida', 'De dónde partimos',
 'Un producto con un diferencial real, una comunidad chica y cercana y un mercado que crece en el mundo pero todavía necesita educación.',
 f'''<div class="kpis" style="grid-template-columns:repeat(3,1fr)">
  <div class="kpi"><span class="v">1.495</span><span class="l">seguidores</span><span class="s">comunidad chica y cercana {TAG["c"]}</span></div>
  <div class="kpi"><span class="v">50</span><span class="l">publicaciones</span><span class="s">contenido real, sin estilo común {TAG["c"]}</span></div>
  <div class="kpi"><span class="v">0</span><span class="l">caminos de compra</span><span class="s">sin link ni suscripción visible {TAG["c"]}</span></div></div>
 <div class="panel"><h3>El diferencial</h3><p>La clorofila se consigue en gotas importadas. Lo que nadie más ofrece es <b>pasto de trigo fresco, orgánico, de cultivo propio</b>, que además se puede cultivar en casa. Ese es el corazón de la proyección.</p></div>
 <div><h3>El mercado en el mundo</h3><table><tr><th>Mercado · 2025</th><th class="r">Dólares</th><th class="r">Pesos</th><th class="r">Crece por año</th></tr>{mrows}</table>
 <p class="cap" style="margin-top:2mm">En Argentina, el 69% de los hogares elige alimentos por sus ingredientes y beneficios (Kantar 2025). Lo orgánico local es un nicho en expansión (SENASA 2025).</p></div>
 <div style="display:grid;grid-template-columns:1.3fr 1fr 1fr;grid-template-rows:minmax(0,1fr);gap:3mm;flex:1;min-height:0;overflow:hidden"><img src="{W}local.jpg" style="width:100%;height:100%;object-fit:cover;border-radius:2.5mm" alt=""><img src="{W}kit.jpg" style="width:100%;height:100%;object-fit:cover;border-radius:2.5mm" alt=""><img src="{W}sachet.jpg" style="width:100%;height:100%;object-fit:cover;border-radius:2.5mm" alt=""></div>
 <p class="fuente">Perfil @elnaturalvitalgrass relevado en noviembre 2026; brief del cliente. Mercado: Technavio, Research and Markets, Global Industry Analysts, 360iResearch, Persistence Market Research, Marketintelo, WiseGuy Reports, Grand View Research, IMARC, TechSci; rangos orientativos. Pesos al {TC_TXT.split(" · ")[0]}.</p>''', '', 3))

# 4 · CÓMO CRECE
steps = [('Probar', n(T['shots']), 'shots de degustación en el año', f'{n(T["ls"])} personas dejan su contacto', 'Coffee raves, eventos holísticos, ferias, locales de Tostado'),
         ('Conectar', n(T['leads']), 'contactos nuevos', f'{n(T["lp"])} por anuncios · {n(T["lo"])} orgánicos · {n(T["ls"])} por degustación', 'QR al WhatsApp, Instagram, anuncios en Meta, influencers'),
         ('Comprar', n(T['cli']), 'clientes nuevos', f'{ars(T["f1"])} · {usd(T["f1"])} en primeras compras', 'Código de la comunidad: cada venta queda atribuida'),
         ('Quedarse', n(T['subs12']), 'suscriptores en el mes 12', f'{ars(T["fs"])} · {usd(T["fs"])} en suscripciones', 'Suscripción mensual, kits y recompra'),
         ('Recomendar', '+', 'efecto extra', 'No se suma a la proyección', 'Contenido de clientes, reto influencer, referidos')]
fun = ''
for i, (t, v, l, s, h) in enumerate(steps):
    w = 100 - i * 11
    fun += f'''<div style="display:grid;grid-template-columns:112mm 1fr;gap:5mm;align-items:center;flex:1;min-height:0">
 <div style="width:{w}%;height:100%;max-height:26mm;background:{['#123F2B','#1d5236','#397D3A','#5f9d3f','#88C34A'][i]};border-radius:2.5mm;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 6mm"><b style="font:600 17pt Cormorant,serif">{i+1:02d} · {t}</b><span style="text-align:right"><b style="font:600 26pt/1 Cormorant,serif">{v}</b><br><span style="font-size:8pt">{l}</span></span></div>
 <div><p style="font-size:9.5pt;font-weight:600">{s}</p><p class="cap">{h}</p></div></div>'''
P.append(pag('03', 'Modelo', 'El shot es la puerta de entrada',
 'Hacer probar el shot en muchos lugares. Cada prueba deja un contacto que la comunidad, el contenido y los anuncios convierten en cliente y después en suscriptor.',
 f'<div style="flex:1;display:flex;flex-direction:column;gap:4mm;min-height:0">{fun}</div><p class="fuente">Modelo de negocio del Acuerdo y proyección VG-2612-P. Cálculo de Nexo, escenario base, 12 meses.</p>', 'crudo', 4))

# 5 · MES A MES
rows = B['rows']; mx = max(r['fact'] for r in rows) * 1.12
Wc, Hc, pl, pb = 180, 96, 13, 8
bw = (Wc - pl) / 12
svg = f'<svg viewBox="0 0 {Wc} {Hc+pb}" style="width:100%;height:auto">'
for v in range(0, int(mx) + 1, 2000000):
    y = Hc - v / mx * Hc
    svg += f'<line x1="{pl}" x2="{Wc}" y1="{y:.2f}" y2="{y:.2f}" stroke="#d8cdb0" stroke-width=".15"/><text x="{pl-1.5}" y="{y+1:.2f}" font-size="2.7" text-anchor="end" fill="#4f6457">${v//1000000} M</text>'
for i, r in enumerate(rows):
    x = pl + i * bw + bw * .2; w = bw * .6
    sh = r['subs'] * SUB / mx * Hc; ch = r['cli'] * TICKET / mx * Hc
    svg += f'<rect x="{x:.2f}" y="{Hc-ch-sh:.2f}" width="{w:.2f}" height="{ch:.2f}" fill="#88C34A"/><rect x="{x:.2f}" y="{Hc-sh:.2f}" width="{w:.2f}" height="{sh:.2f}" fill="#397D3A"/>'
    svg += f'<text x="{x+w/2:.2f}" y="{Hc+4.6}" font-size="2.8" text-anchor="middle" fill="#4f6457" font-weight="600">M{r["m"]}</text>'
    if r['m'] in (3, 6, 9, 12):
        svg += f'<text x="{x+w/2:.2f}" y="{Hc-ch-sh-4.2:.2f}" font-size="2.7" text-anchor="middle" fill="#123F2B" font-weight="600">{ars(r["fact"])}</text><text x="{x+w/2:.2f}" y="{Hc-ch-sh-1.3:.2f}" font-size="2.4" text-anchor="middle" fill="#3c5470">{usd(r["fact"])}</text>'
svg += '</svg>'
tab = '<table style="font-size:8.3pt"><tr><th>Mes</th>' + ''.join(f'<th class="r">{r["m"]}</th>' for r in rows) + '</tr>'
for lab, key in (('Contactos', 'leads'), ('Clientes', 'cli'), ('Suscriptores', 'subs')):
    tab += f'<tr><td><b>{lab}</b></td>' + ''.join(f'<td class="r">{n(r[key])}</td>' for r in rows) + '</tr>'
tab += '<tr><td><b>Ventas $ M</b></td>' + ''.join(f'<td class="r">{r["fact"]/1e6:.1f}</td>'.replace('.', ',') for r in rows) + '</tr>'
tab += '<tr><td><b>Ventas US$ mil</b></td>' + ''.join(f'<td class="u">{r["fact"]/TC/1000:.1f}</td>'.replace('.', ',') for r in rows) + '</tr></table>'
P.append(pag('04', 'Escenario base', 'Mes a mes',
 'Los primeros dos meses ordenan la marca y la cuenta. Desde el mes 3, con anuncios y degustaciones, las ventas crecen todos los meses y la suscripción pasa a ser la mitad del ingreso.',
 f'''<div style="display:flex;gap:6mm;font-size:8.5pt;font-weight:600"><span><i style="display:inline-block;width:4mm;height:4mm;border-radius:1mm;background:#397D3A;vertical-align:-.6mm"></i> Suscripciones</span><span><i style="display:inline-block;width:4mm;height:4mm;border-radius:1mm;background:#88C34A;vertical-align:-.6mm"></i> Primeras compras</span><span style="margin-left:auto;color:var(--mut);font-weight:400">ventas por mes, pesos y dólares</span></div>
 {svg}{tab}<p class="fuente">Cálculo de Nexo con el modelo del Acuerdo y proyección VG-2612-P. Primera compra $30.000 (US$ 18) y suscripción $48.000 (US$ 29) por mes: valores provisorios. {TC_TXT}.</p>''', '', 5))

# 6 · ESCENARIOS
mxs = max(R[k]['T']['fact'] for k in R)
cards = ''
desc = {'Conservador': 'Menos anuncios, menos degustaciones y conversión baja. Si los primeros 90 días se parecen a esto, se ajusta el mensaje o los puntos de venta.',
        'Base': 'El escenario de referencia: anuncios constantes, 300 shots de degustación por mes y 1 de cada 8 contactos compra.',
        'Optimista': 'Más alcance y mejor conversión. Requiere confirmar que el cultivo da para 450 shots de degustación por mes más la venta.'}
for k in R:
    t = R[k]['T']; dark = k == 'Base'
    cards += f'''<div class="panel {'b' if dark else ''}" style="flex:1;display:grid;grid-template-columns:1fr 62mm;gap:5mm;align-items:center">
 <div><h3>{k}</h3><p class="cap">{desc[k]}</p>
 <div style="height:5mm;width:{t['fact']/mxs*100:.1f}%;min-width:6mm;background:{'#88C34A' if dark else '#397D3A'};border-radius:1mm;margin-top:3mm"></div></div>
 <div style="text-align:right"><div style="font:600 26pt/1 Cormorant,serif;color:{'#88C34A' if dark else 'var(--bosque)'}">{ars(t['fact'])}</div><div style="font-weight:600;color:{'#c9d8c2' if dark else 'var(--usd)'}">{usd(t['fact'])}</div>
 <p class="cap" style="margin-top:1.5mm">{n(t['leads'])} contactos · {n(t['cli'])} clientes · {n(t['subs12'])} suscriptores</p></div></div>'''
P.append(pag('05', 'Escenarios', 'Tres escenarios posibles',
 'Los tres usan el mismo plan. Cambian el alcance de los anuncios, la cantidad de degustaciones y cuántos contactos terminan comprando.',
 f'''<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:5mm">{cards}</div>
 <p class="fuente">Cálculo de Nexo. Supuestos de cada escenario en la página 9. {TC_TXT}.</p>''', 'crudo', 6))

# 7 · LO QUE PODRÍAMOS HACER
ACC = [('Degustaciones de shots', 'Coffee raves, ferias, comunidades de bienestar y locales de Tostado, con QR al WhatsApp.', 'mod', 'Contactos'),
       ('Suscripción mensual', 'El shot de cada mañana, en casa todos los meses. Es el ingreso que se acumula.', 'mod', 'Suscriptores'),
       ('Anuncios en Meta', 'Reels del ritual y del cultivo con botón "Pedí tu primer shot".', 'mod', 'Contactos'),
       ('Kits para cultivar en casa', 'Lo que ninguna gota importada puede ofrecer: el pasto de trigo en tu balcón.', 'pot', 'Ticket'),
       ('Eventos holísticos', 'Encuentros de bienestar en el Delta de Tigre o donde sea posible, con venta de shots.', 'pot', 'Contactos'),
       ('Reto influencer', 'Creadores afines, cada uno con su código para medir las ventas que trae.', 'pot', 'Clientes'),
       ('Web y Universo Natural', 'Centro de información con SEO en español e inglés: atrae búsquedas sobre wheatgrass y clorofila.', 'pot', 'Contactos'),
       ('Comunidad y foro', 'Espacio para consumidores: preguntas, recetas y experiencias. Retiene y recomienda.', 'pot', 'Retención'),
       ('Tienda Nordelta', 'La marca en un espacio físico: cultivo a la vista, degustación y venta directa.', 'pot', 'Ventas'),
       ('Liberty y venta online', 'Marketplace para vender sin intermediarios, sujeto a validar la integración.', 'pot', 'Ventas'),
       ('Distribuidores y locales', 'Dietéticas, cafés y gimnasios de zona norte como puntos de venta.', 'pot', 'Ventas'),
       ('Crowdfunding y membresías', 'Preventa para ampliar el cultivo. Tokens solo con asesoría legal y CNV.', 'pot', 'Capital')]
cards = ''.join(f'''<div class="panel" style="display:flex;flex-direction:column;gap:1.5mm"><div style="display:flex;justify-content:space-between;align-items:center;gap:2mm">{TAG[k]}<span class="cap" style="font-weight:600">{mt}</span></div><h3 style="margin:1mm 0 0">{t}</h3><p class="cap">{d}</p></div>''' for t, d, k, mt in ACC)
P.append(pag('06', 'Lo que podríamos hacer', 'Lo que podríamos hacer',
 'Tres acciones ya están dentro de los números. Las demás pueden sumar ventas, contactos o capital por encima de la proyección.',
 f'''<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3.5mm;flex:1;grid-auto-rows:1fr">{cards}</div>
 <p class="fuente">Acciones del brief del cliente (web, comunidad, Liberty, Nordelta, SEO) y del Acuerdo y proyección VG-2612-P (degustaciones, eventos, reto influencer, crowdfunding, tokenización). Las marcadas como potencial extra no están sumadas en la proyección.</p>''', '', 7))

# 8 · CUÁNDO
G = [('Marca y cuenta lista para vender', 1, 1, 'c'), ('Contenido semanal y rodaje mensual en Nordelta', 2, 12, 'c'),
     ('Anuncios en Meta y gestión de la comunidad', 3, 12, 'c'), ('Degustaciones de shots', 3, 12, 'e'),
     ('Web institucional y Universo Natural', 2, 5, 'e'), ('Suscripción y kits para cultivar en casa', 3, 12, 'e'),
     ('Comunidad, foro y Liberty', 5, 8, 'd'), ('Eventos holísticos y coffee raves', 4, 12, 'd'),
     ('Tienda Nordelta', 6, 7, 'd'), ('Revisión con datos reales', 3, 3, 'c'), ('Plan del año 2', 12, 12, 'e')]
gant = '<div style="display:grid;grid-template-columns:64mm 1fr;align-items:center;row-gap:3.2mm;font-size:9.5pt">'
gant += '<span></span><div style="display:grid;grid-template-columns:repeat(12,1fr);font-size:7.5pt;font-weight:600;color:var(--mut);text-align:center">' + ''.join(f'<span>M{i}</span>' for i in range(1, 13)) + '</div>'
for t, a, b, k in G:
    col = {'c': 'var(--bosque)', 'e': 'var(--hoja)'}.get(k)
    sty = f'background:{col}' if col else 'background:repeating-linear-gradient(45deg,var(--tierra) 0 2mm,#d9c08f 2mm 4mm)'
    gant += f'<b>{t}</b><div style="display:grid;grid-template-columns:repeat(12,1fr);height:8mm;background:repeating-linear-gradient(90deg,transparent 0 calc(100%/12 - .25mm),var(--linea) calc(100%/12 - .25mm) calc(100%/12))"><div style="grid-column:{a}/{b+1};{sty};border-radius:4mm;margin:1mm 0"></div></div>'
gant += '</div>'
P.append(pag('07', 'Hoja de ruta', 'Cuándo pasa cada cosa',
 'Primero la marca y la cuenta, después el contenido, y desde el mes 3 anuncios, degustaciones y suscripción. Lo físico y la comunidad llegan sobre esa base.',
 f'''<div class="panel" style="flex:1">{gant}
 <div style="display:flex;gap:6mm;font-size:8.5pt;color:var(--mut);margin-top:6mm;align-items:center"><span><i style="display:inline-block;width:9mm;height:3.5mm;border-radius:2mm;background:var(--bosque);vertical-align:middle"></i> Acordado</span><span><i style="display:inline-block;width:9mm;height:3.5mm;border-radius:2mm;background:var(--hoja);vertical-align:middle"></i> Propuesto por Nexo</span><span><i style="display:inline-block;width:9mm;height:3.5mm;border-radius:2mm;background:repeating-linear-gradient(45deg,var(--tierra) 0 2mm,#d9c08f 2mm 4mm);vertical-align:middle"></i> Fecha a definir con El Natural</span></div></div>
 <p class="fuente">Etapas 1, 2 y 3 de trabajo; etapas 2 a 5 del brief del cliente. Los meses de web, comunidad, eventos y Nordelta son una propuesta y se confirman con El Natural.</p>''', 'crudo', 8))

# 9 · SUPUESTOS
SUP = [('Anuncios en Meta por mes, desde el mes 3', 400000, 600000, 900000, 'e', 'Etapa 3, sugerido'),
       ('Costo por contacto de anuncios', 3000, 2200, 1600, 'e', 'Estimación Nexo'),
       ('Primera compra · ticket', 30000, 30000, 30000, 'd', 'Provisorio, falta lista real'),
       ('Suscripción mensual', 48000, 48000, 48000, 'd', 'Provisorio, falta lista real')]
PCT = [('Shots de degustación por mes', '200', '300', '450', 'e', 'Acuerdo VG-2612-P'),
       ('Dejan su contacto después de probar', '25%', '30%', '35%', 'e', 'Estimación Nexo'),
       ('Contactos orgánicos mes 2 · suba mensual', '40 · +25', '60 · +40', '80 · +60', 'e', 'Sobre 1.495 seguidores'),
       ('Contacto que hace una primera compra', '8%', '12%', '16%', 'e', 'Etapa 3: 1 de cada 8'),
       ('Compradores que se suscriben', '20%', '25%', '30%', 'e', 'Estimación Nexo'),
       ('Bajas mensuales de suscriptores', '15%', '12%', '10%', 'e', 'Estimación Nexo')]
t1 = '<table style="font-size:9pt"><tr><th>Valores en dinero</th><th class="r">Cons.</th><th class="r">Base</th><th class="r">Opt.</th><th>Tipo</th></tr>'
for a, c, b, o, k, src in SUP:
    t1 += f'<tr><td><b>{a}</b><br><span class="cap">{src}</span></td>' + ''.join(f'<td class="r">{ars(v)}<br><span style="color:var(--usd);font-size:8pt">{usd(v)}</span></td>' for v in (c, b, o)) + f'<td>{TAG[k]}</td></tr>'
t1 += '</table>'
t2 = '<table style="font-size:9pt"><tr><th>Comportamiento</th><th class="r">Cons.</th><th class="r">Base</th><th class="r">Opt.</th><th>Origen</th></tr>'
for a, c, b, o, k, src in PCT:
    t2 += f'<tr><td><b>{a}</b></td><td class="r">{c}</td><td class="r">{b}</td><td class="r">{o}</td><td class="cap">{src}</td></tr>'
t2 += '</table>'
P.append(pag('08', 'Supuestos', 'Supuestos, revisión a 90 días',
 'Cada número sale de estos supuestos. No son resultados garantizados: son el punto de partida para medir. A los 90 días se reemplazan por datos reales.',
 f'''{t1}{t2}
 <div class="panel b" style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:4mm"><h3>Cómo se calcula cada mes</h3>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:5mm">
   <div><b style="color:var(--brote)">Contactos</b><p class="cap">anuncios ÷ costo por contacto + orgánicos + degustaciones × % que deja su contacto</p></div>
   <div><b style="color:var(--brote)">Clientes y suscriptores</b><p class="cap">contactos × % de primera compra; una parte se suscribe y cada mes se dan de baja algunos</p></div>
   <div><b style="color:var(--brote)">Ventas</b><p class="cap">clientes × primera compra + suscriptores activos × cuota mensual · en pesos y al dólar oficial</p></div></div></div>
 <div style="display:flex;gap:3mm;flex-wrap:wrap;align-items:center;font-size:8.5pt">{TAG["c"]} dato acordado o relevado {TAG["e"]} cálculo de Nexo {TAG["m"]} informe de mercado {TAG["d"]} falta el dato de El Natural</div>
 <p class="fuente">Acuerdo y proyección VG-2612-P; devolución Etapa 3; modelo de cálculo de Nexo. {TC_TXT}.</p>''', '', 9))

# 10 · FUENTES
P.append(pag('09', 'Fuentes', 'De dónde sale cada dato',
 'La proyección combina información del cliente, documentos de trabajo de Nexo, informes de mercado y la cotización oficial del dólar.',
 f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:7mm">
 <div><p class="cap" style="font-weight:600;color:var(--hoja);letter-spacing:.06em">DEL CLIENTE Y DE NEXO</p><ul class="lista">
  <li><span><b>Brief del proyecto</b><br><span class="cap">Proyecto integral El Natural × Vital Grass: marcas, web, comunidad, Liberty, Nordelta</span></span></li>
  <li><span><b>Perfil @elnaturalvitalgrass</b><br><span class="cap">Relevamiento de noviembre 2026: 50 publicaciones y 1.495 seguidores</span></span></li>
  <li><span><b>Etapas 1, 2 y 3</b><br><span class="cap">Plan de trabajo, anuncios sugeridos, costo por contacto inicial</span></span></li>
  <li><span><b>Acuerdo y proyección VG-2612-P</b><br><span class="cap">Modelo de negocio, escenarios y supuestos</span></span></li>
  <li><span><b>Modelo de cálculo de Nexo</b><br><span class="cap">Cálculo mes a mes de los tres escenarios</span></span></li></ul></div>
 <div><p class="cap" style="font-weight:600;color:var(--usd);letter-spacing:.06em">MERCADO, EVIDENCIA Y DÓLAR</p><ul class="lista">
  <li><span><b>Wheatgrass</b><br><span class="cap">Technavio · Research and Markets · Global Industry Analysts · 360iResearch</span></span></li>
  <li><span><b>Clorofila líquida</b><br><span class="cap">Persistence Market Research · Marketintelo · WiseGuy Reports</span></span></li>
  <li><span><b>Shots funcionales</b><br><span class="cap">Grand View Research · IMARC Group · TechSci Research</span></span></li>
  <li><span><b>Argentina</b><br><span class="cap">Kantar 2025 · SENASA 2025 · evidencia: Cleveland Clinic, WebMD, MD Anderson</span></span></li>
  <li><span><b>Tipo de cambio</b><br><span class="cap">Dólar oficial Banco Nación $1.645 venta, 7/12/2026 · La Nación, El Destape, Veredicta</span></span></li></ul></div></div>
 <div class="panel b" style="display:grid;grid-template-columns:repeat(3,1fr);gap:5mm">
  <div><b style="color:var(--brote)">Revisión a 90 días</b><p class="cap">Datos reales de la cuenta, los anuncios y las ventas reemplazan a las estimaciones.</p></div>
  <div><b style="color:var(--brote)">Datos de El Natural</b><p class="cap">Lista de precios, costos y capacidad de cultivo para pasar de ventas a margen.</p></div>
  <div><b style="color:var(--brote)">Dólar</b><p class="cap">Las cifras en dólares se recalculan con la cotización del día de cada revisión.</p></div></div>
 <div style="margin-top:auto;display:flex;justify-content:space-between;align-items:center;gap:6mm;border-top:.3mm solid var(--linea);padding-top:6mm">
  <img src="{N}el-natural-horizontal.png" style="height:13mm" alt="El Natural">
  <div style="display:flex;align-items:center;gap:5mm"><span class="cap" style="text-align:right"><b style="color:var(--tx);font-size:10pt">Nexo Social Media</b><br>Federico Aguirre · Dirección general<br>Micaela Liporacci · Social Media<br>Fabricio Benjamín Ortega · Producción integral</span><img src="{NX_CLARO}" style="height:24mm" alt="Nexo Social Media"></div></div>''', 'crudo', 10))

html = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Proyección · El Natural × Vital Grass</title><style>{CSS}</style></head><body>' + '\n'.join(P) + '</body></html>'
open(os.path.join(D, 'proyeccion-v2.html'), 'w').write(html)
print('ok', len(P), 'páginas', {k: (round(R[k]['T']['fact']), round(R[k]['T']['fact'] / TC)) for k in R})
