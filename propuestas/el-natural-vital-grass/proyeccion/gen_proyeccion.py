# Proyección a 12 meses · El Natural × Vital Grass (A4 horizontal), con fuentes de cada dato.
# Uso: python3 gen_proyeccion.py  →  proyeccion.html  (render con pilotos/render.js)
import os
D = os.path.dirname(os.path.abspath(__file__))
F = '../manual/fonts/'
S = '../manual/img/svg/'
W = '../web/img/'

# ---------- MODELO (mismo que proyeccion_modelo.py) ----------
SC = {
 'Conservador': dict(pauta=400000, cpl=3000, org0=40, orgstep=25, shots=200, capt=.25, conv=.08, subs=.20, churn=.15),
 'Base':        dict(pauta=600000, cpl=2200, org0=60, orgstep=40, shots=300, capt=.30, conv=.12, subs=.25, churn=.12),
 'Optimista':   dict(pauta=900000, cpl=1600, org0=80, orgstep=60, shots=450, capt=.35, conv=.16, subs=.30, churn=.10),
}
TICKET, SUB, SHOTCOST = 30000, 48000, 1200
FEES = [550000, 900000] + [1400000] * 10
R = {}
for k, p in SC.items():
    subs = 0; rows = []; T = dict(leads=0, lp=0, lo=0, ls=0, shots=0, cli=0, fact=0, inv=0, pauta=0, fees=0, samp=0)
    for m in range(1, 13):
        pauta = p['pauta'] if m >= 3 else 0
        lp = pauta / p['cpl']; lo = 0 if m == 1 else p['org0'] + p['orgstep'] * (m - 2)
        shots = p['shots'] if m >= 3 else 0; le = shots * p['capt']
        leads = lp + lo + le; cli = leads * p['conv']
        subs = subs * (1 - p['churn']) + cli * p['subs']
        fact = cli * TICKET + subs * SUB
        inv = FEES[m - 1] + pauta + shots * SHOTCOST
        rows.append(dict(m=m, leads=leads, cli=cli, subs=subs, fact=fact, inv=inv))
        for a, b in (('leads', leads), ('lp', lp), ('lo', lo), ('ls', le), ('shots', shots), ('cli', cli), ('fact', fact), ('inv', inv), ('pauta', pauta), ('fees', FEES[m-1]), ('samp', shots * SHOTCOST)):
            T[a] += b
    T['subs12'] = subs
    ci = cf = 0; T['cruce'] = None
    for r in rows:
        ci += r['inv']; cf += r['fact']
        if T['cruce'] is None and cf >= ci: T['cruce'] = r['m']
    R[k] = dict(rows=rows, T=T)
B = R['Base']

def n(x): return f'{round(x):,}'.replace(',', '.')
def M(x): return ('$' + f'{x/1e6:.1f}'.replace('.', ',') + ' M')
def P(x): return '$' + n(x)

CSS = f'''
@font-face{{font-family:Cormorant;src:url({F}cormorant-garamond-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Cormorant;src:url({F}cormorant-garamond-latin-600-normal.woff2);font-weight:600}}
@font-face{{font-family:Montserrat;src:url({F}montserrat-latin-400-normal.woff2);font-weight:400}}
@font-face{{font-family:Montserrat;src:url({F}montserrat-latin-500-normal.woff2);font-weight:500}}
@font-face{{font-family:Montserrat;src:url({F}montserrat-latin-600-normal.woff2);font-weight:600}}

''' + r'''
:root{--bosque:#123F2B;--hoja:#397D3A;--brote:#88C34A;--beige:#F4EFDF;--tierra:#C6A66B;--crudo:#FBF8EE;--tx:#173628;--mut:#4f6457;--linea:#d8cdb0;--mal:#b3261e;--oro:#a8874a}
*{box-sizing:border-box;margin:0;padding:0;min-width:0}
html,body{background:#777}
body{font:400 10.5pt/1.5 Montserrat,sans-serif;color:var(--tx);-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pag{width:var(--W);height:var(--H);position:relative;overflow:hidden;background:var(--beige);padding:17mm 14mm 15mm;display:flex;flex-direction:column;page-break-after:always}
.pag.crudo{background:var(--crudo)}
.run{position:absolute;top:7mm;left:14mm;right:14mm;display:flex;justify-content:space-between;font-size:8pt;color:var(--mut)}
.run b{font-weight:600;color:var(--hoja)}
.folio{position:absolute;bottom:6mm;left:14mm;right:14mm;display:flex;justify-content:space-between;align-items:baseline;font-size:8pt;color:var(--mut)}
.folio b{font:600 13pt Cormorant,serif;color:var(--hoja)}
.cols{flex:1;min-height:0;display:grid;grid-template-columns:88mm minmax(0,1fr);gap:0}
.cols>.tx{padding-right:8mm;border-right:.3mm solid var(--linea);display:flex;flex-direction:column}
.cols>.vs{padding-left:8mm;min-height:0;display:flex;flex-direction:column;gap:4mm}
.num{font:600 11pt Cormorant,serif;color:var(--hoja);letter-spacing:.04em;margin-bottom:1mm}
h1{font:600 30pt/1.04 Cormorant,serif;color:var(--bosque);margin-bottom:4mm}
h3{font:600 15pt/1.15 Cormorant,serif;color:var(--bosque);margin-bottom:1.5mm}
.lead{font-size:11.5pt;line-height:1.48;color:var(--mut);margin-bottom:3mm}
.tx p+p{margin-top:2mm}
b{font-weight:600}
.cap{font-size:8.5pt;line-height:1.4;color:var(--mut)}
.fuente{margin-top:auto;padding-top:3mm;border-top:.25mm solid var(--linea);font-size:8pt;line-height:1.45;color:var(--mut)}
.fuente::before{content:"Fuente · ";font-weight:600;color:var(--oro)}
table{width:100%;border-collapse:collapse;font-size:9.5pt;line-height:1.35}
th{text-align:left;font-size:7.5pt;font-weight:600;color:var(--mut);padding:0 2mm 1.5mm 0;border-bottom:.35mm solid var(--tx);text-transform:uppercase;letter-spacing:.06em}
td{padding:1.9mm 2mm 1.9mm 0;border-bottom:.25mm solid var(--linea);vertical-align:top}
td.r,th.r{text-align:right}
tr.hl td{background:rgba(136,195,74,.14);font-weight:600}
.kpis{display:grid;gap:3mm}
.kpi{background:var(--crudo);border-radius:2mm;padding:4mm 4.5mm;display:flex;flex-direction:column;gap:1mm}
.crudo .kpi{background:var(--beige)}
.kpi .v{font:600 26pt/1 Cormorant,serif;color:var(--bosque)}
.kpi .l{font-size:8.5pt;font-weight:600}
.kpi .s{font-size:8pt;color:var(--mut)}
.kpi.b{background:var(--bosque);color:#eef0e2}.kpi.b .v{color:var(--brote)}.kpi.b .s{color:#a9bfa8}
.tag{display:inline-block;font-size:7pt;font-weight:600;letter-spacing:.05em;padding:.6mm 2mm;border-radius:3mm;white-space:nowrap;vertical-align:middle}
.t-c{background:#dfe9d3;color:var(--hoja)}.t-e{background:#f1e3c4;color:#7a5f2a}.t-m{background:#dde4ec;color:#3c5470}.t-d{background:#eadcdc;color:#8a3a33}
.panel{background:var(--crudo);border-radius:2mm;padding:4.5mm}
.crudo .panel{background:var(--beige)}
.si,.no{padding-left:5mm;position:relative;margin-top:1.3mm;font-size:10pt}
.si::before,.no::before{position:absolute;left:0;font-weight:700}
.si::before{content:"✓";color:var(--hoja)}.no::before{content:"•";color:var(--oro)}
.lista{list-style:none;font-size:9.5pt}
.lista li{display:flex;justify-content:space-between;gap:4mm;padding:1.6mm 0;border-bottom:.25mm solid var(--linea)}
svg text{font-family:Montserrat}
/* portada */
.portada{padding:0;display:grid;grid-template-columns:1.05fr 1fr}
.portada .izq{background:var(--bosque);color:#eef0e2;padding:16mm 14mm 13mm;display:flex;flex-direction:column}
.portada .izq h1{font-size:44pt;color:#f4efdf;margin:auto 0 4mm}
.portada .izq .s{font-size:12pt;color:#c9d8c2;line-height:1.5;max-width:118mm}
.portada .izq .cred{margin-top:10mm;font-size:8.5pt;color:#a9bfa8;display:flex;justify-content:space-between;align-items:end}
.portada .izq .cred strong{color:#fff;font-size:10pt;font-weight:600}
.portada .der{padding:16mm 14mm 13mm;display:flex;flex-direction:column;gap:5mm}
.txb{display:flex;flex-direction:column;flex:1}
.folio .nx{display:flex;align-items:center;gap:2.5mm}.folio .nx img{height:8mm}
.nexo{display:flex;align-items:center;gap:4mm}.nexo img{height:24mm}
/* vertical */
.v .cols{grid-template-columns:none;grid-template-rows:auto minmax(0,1fr)}
.v .cols>.tx{padding:0 0 5mm;border-right:0;border-bottom:.3mm solid var(--linea);margin-bottom:6mm}
.v .cols>.vs{padding-left:0}
.v .txb{display:block;columns:2;column-gap:9mm}.v .txb>*{break-inside:avoid}
.v .fuente{margin-top:3mm}
.v .lista{font-size:10.5pt}.v .lista li{padding:3.2mm 0}.v .lista .cap{font-size:9pt}
.portada .nexo img{height:30mm}.portada .izq .cred strong{font-size:13pt}
.v .portada{grid-template-columns:none;grid-template-rows:1fr 1.15fr}
.v .portada .izq h1{font-size:50pt}
'''

def pag(num, run, titulo, tx, vs, tema='', folio=None):
    return f'''<section class="pag {tema}"><div class="run"><span><b>El Natural × Vital Grass</b> · Proyección a 12 meses</span><span>{run}</span></div>
<div class="cols"><div class="tx"><div class="num">{num}</div><h1>{titulo}</h1><div class="txb">{tx}</div></div><div class="vs">{vs}</div></div>
<div class="folio"><span class="nx"><img src="../img/nexo-sm-verde.png" alt="">Elaborado por <b style="font:600 8pt Montserrat;color:var(--tx)">Nexo Social Media</b> · diciembre 2026</span><b>{folio}</b></div></section>'''

TAG = {'c': '<span class="tag t-c">CONFIRMADO</span>', 'e': '<span class="tag t-e">ESTIMACIÓN NEXO</span>',
       'm': '<span class="tag t-m">MERCADO</span>', 'd': '<span class="tag t-d">A DEFINIR</span>'}
def make(O):
    pages = []

    # 1 · PORTADA
    T = B['T']
    pages.append(f'''<section class="pag portada"><div class="izq"><img src="{S}isotipo_brote.svg" style="width:22mm" alt="">
    <h1>Proyección a 12 meses</h1><p class="s">Qué puede generar la inversión en marca, contenido, comunidad y pauta de El Natural × Vital Grass, en tres escenarios, con la fuente de cada dato.</p>
    <div class="cred"><span class="nexo"><img src="../img/nexo-sm-verde.png" alt=""><span>Elaborado por<br><strong>Nexo Social Media</strong><br>diciembre 2026</span></span><img src="{S}el-natural_beige.svg" style="width:42mm" alt=""></div></div>
    <div class="der"><p class="cap" style="font-weight:600;color:var(--hoja);letter-spacing:.08em">ESCENARIO BASE · 12 MESES</p>
    <div class="kpis" style="grid-template-columns:1fr 1fr;flex:1">
     <div class="kpi"><span class="l">Inversión total</span><span class="v">{M(T["inv"])}</span><span class="s">fees Nexo, pauta en Meta y sampling</span></div>
     <div class="kpi b"><span class="l">Facturación atribuible</span><span class="v">{M(T["fact"])}</span><span class="s">ventas por canales medibles</span></div>
     <div class="kpi"><span class="l">Contactos (leads)</span><span class="v">{n(T["leads"])}</span><span class="s">pauta, orgánico y sampling</span></div>
     <div class="kpi"><span class="l">Clientes nuevos</span><span class="v">{n(T["cli"])}</span><span class="s">{n(T["subs12"])} suscriptores activos en el mes 12</span></div>
     <div class="kpi"><span class="l">Mes en que la venta mensual supera la inversión</span><span class="v">Mes 3</span><span class="s">con pauta y sampling activos</span></div>
     <div class="kpi"><span class="l">Mes en que el acumulado se recupera</span><span class="v">Mes {T["cruce"]}</span><span class="s">facturación acumulada ≥ inversión acumulada</span></div></div>
    <p class="cap">Facturación no es ganancia: falta restar costo de producto, logística e impuestos. Todas las cifras están en pesos argentinos de diciembre de 2026, sin ajuste por inflación.</p></div></section>''')

    # 2 · PUNTO DE PARTIDA
    pages.append(pag('01', 'Punto de partida', 'De dónde partimos',
     f'''<p class="lead">Un producto con diferencial real, una comunidad chica y cercana, y una cuenta que todavía no está preparada para vender.</p>
     <p><b>El Natural</b> es la marca madre: cultiva su propio pasto de trigo y lo transforma en productos. <b>Vital Grass</b> es el producto insignia: clorofila orgánica de brotes jóvenes de trigo, en shot, suscripción y kits para cultivar en casa.</p>
     <p>El diferencial no es la clorofila, que se consigue en gotas importadas: es lo fresco, orgánico, de cultivo propio y que se puede cultivar en casa.</p>
     <p class="fuente">Brief "Proyecto integral El Natural × Vital Grass" entregado por el cliente; relevamiento del perfil @elnaturalvitalgrass (noviembre 2026); devolución Etapa 1 de Nexo Social Media.</p>''',
     f'''<div class="kpis" style="grid-template-columns:repeat(3,1fr)">
      <div class="kpi"><span class="v">50</span><span class="l">publicaciones</span><span class="s">contenido real, sin estilo común · {TAG["c"]}</span></div>
      <div class="kpi"><span class="v">1.495</span><span class="l">seguidores</span><span class="s">comunidad chica y cercana · {TAG["c"]}</span></div>
      <div class="kpi"><span class="v">Sin</span><span class="l">camino de compra</span><span class="s">bio con errata, suscripción no visible · {TAG["c"]}</span></div></div>
     <div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm;flex:1;min-height:0">
      <div class="panel"><h3>Lo que ya está hecho</h3>
       <p class="si">Identidad visual: logo, isotipo, Vital Grass, paleta e íconos.</p>
       <p class="si">Manual de marca, vertical y horizontal.</p>
       <p class="si">Diseño de la Home de la web institucional.</p>
       <p class="si">Plan de trabajo en tres etapas y acuerdo comercial.</p>
       <p class="si">Estrategia maestra: posicionamiento, voz, Instagram, SEO.</p></div>
      <div class="panel"><h3>Lo que falta validar</h3>
       <p class="no">Lista de precios real: shot, suscripción y kits.</p>
       <p class="no">Costos de producto y logística, para calcular margen.</p>
       <p class="no">Capacidad de producción de shots por mes.</p>
       <p class="no">Certificación orgánica, RNE y RNPA.</p>
       <p class="no">Integración comercial con Liberty.</p>
       <p class="no">Fecha de apertura de la tienda de Nordelta.</p></div></div>''', 'crudo', 2))

    # 3 · MERCADO
    pages.append(pag('02', 'Mercado', 'Un nicho chico que crece y necesita educación',
     '''<p class="lead">Vital Grass compite en tres mercados que crecen. Las cifras varían mucho según la consultora, por eso se toman rangos.</p>
     <p><b>Dónde se consume.</b> Norteamérica es el mayor mercado y Asia-Pacífico el que más rápido crece. Las redes sociales empujaron la clorofila como ritual diario.</p>
     <p><b>Argentina.</b> El 69% de los hogares elige alimentos por sus ingredientes y beneficios. Lo orgánico local es un nicho en expansión: la mayor parte se exporta.</p>
     <p class="fuente">Technavio, Research and Markets, Global Industry Analysts y 360iResearch (wheatgrass); PMR, Marketintelo y WiseGuy Reports (clorofila líquida); Grand View Research, IMARC y TechSci Research (shots funcionales); Kantar 2025 (Argentina); SENASA 2025 (orgánicos); Cleveland Clinic, WebMD y MD Anderson (evidencia). Consultado en diciembre 2026.</p>''',
     f'''<table><tr><th>Mercado mundial</th><th>Qué incluye</th><th class="r">Tamaño 2025</th><th class="r">Crecimiento anual</th><th></th></tr>
      <tr><td><b>Productos de wheatgrass</b></td><td>Jugo, polvo, cápsulas</td><td class="r">US$ 170–250 M</td><td class="r">4–7%</td><td>{TAG["m"]}</td></tr>
      <tr><td><b>Clorofila líquida</b></td><td>Gotas y concentrados</td><td class="r">US$ 300–500 M</td><td class="r">7–10%</td><td>{TAG["m"]}</td></tr>
      <tr><td><b>Shots funcionales</b></td><td>Bebidas de un trago</td><td class="r">US$ 0,6–5,7 B</td><td class="r">10–16%</td><td>{TAG["m"]}</td></tr></table>
     <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:4mm;flex:1;min-height:0">
      <div class="kpi"><span class="v">69%</span><span class="l">de los hogares argentinos</span><span class="s">elige alimentos por ingredientes y beneficios · Kantar 2025</span></div>
      <div class="kpi"><span class="v">10–16%</span><span class="l">crecimiento de los shots</span><span class="s">el formato que más crece · Grand View, IMARC, TechSci</span></div>
      <div class="kpi b"><span class="v">Poco probado</span><span class="l">beneficio clínico</span><span class="s">Cleveland Clinic, WebMD, MD Anderson: prometer curas es un riesgo</span></div></div>
     <div class="panel" style="background:var(--bosque);color:#f4efdf"><b style="color:var(--brote)">Qué significa para la proyección.</b> La venta se gana haciendo probar el producto y generando confianza, no con promesas de salud. Por eso el modelo pone el sampling de shots y la comunidad en el centro, y la pauta como multiplicador.</div>''', '', 3))

    # 4 · HOJA DE RUTA
    G = [('Etapa 1 · Branding y puesta a punto', 1, 1, 'c', 'Etapa 1'),
         ('Etapa 2 · Contenido semanal y rodaje en Nordelta', 2, 12, 'c', 'Etapa 2'),
         ('Etapa 3 · Gestión de redes y pauta en Meta', 3, 12, 'c', 'Etapa 3'),
         ('Sampling de shots con QR a WhatsApp', 3, 12, 'e', 'Acuerdo'),
         ('Web institucional y Universo Natural', 2, 5, 'e', 'Brief'),
         ('Comunidad, foro y evaluación de Liberty', 5, 8, 'd', 'Brief'),
         ('Activaciones en co-producción', 4, 12, 'd', 'Acuerdo'),
         ('Lanzamiento y tienda Nordelta', 6, 7, 'd', 'Brief')]
    cw, x0, rh = 13.2, 0, 11
    gant = '<div style="display:grid;grid-template-columns:62mm 1fr;align-items:center;row-gap:2.2mm;font-size:9pt">'
    gant += '<span></span><div style="display:grid;grid-template-columns:repeat(12,1fr);font-size:7.5pt;font-weight:600;color:var(--mut);text-align:center">' + ''.join(f'<span>M{i}</span>' for i in range(1, 13)) + '</div>'
    for t, a, b, k, src in G:
        col = {'c': 'var(--bosque)', 'e': 'var(--hoja)', 'd': 'var(--tierra)'}[k]
        sty = f'background:{col}' if k != 'd' else 'background:repeating-linear-gradient(45deg,var(--tierra) 0 2mm,#d9c08f 2mm 4mm)'
        gant += f'<span><b>{t}</b><br><span class="cap">{src}</span></span><div style="display:grid;grid-template-columns:repeat(12,1fr);height:7mm;background:repeating-linear-gradient(90deg,transparent 0 calc(100%/12 - .25mm),var(--linea) calc(100%/12 - .25mm) calc(100%/12))"><div style="grid-column:{a}/{b+1};{sty};border-radius:3.5mm;margin:.8mm 0"></div></div>'
    gant += '</div>'
    pages.append(pag('03', 'Hoja de ruta', 'Doce meses, por etapas',
     f'''<p class="lead">Cada etapa se activa cuando la anterior está andando. Primero marca y presencia digital; después contenido; después pauta, sampling y comunidad.</p>
     <table><tr><th>Etapa</th><th class="r">Inversión</th></tr>
     <tr><td><b>1</b> · Branding y puesta a punto</td><td class="r">$550.000 único</td></tr>
     <tr><td><b>2</b> · Contenido: 5 reels y 2 diseños por semana</td><td class="r">$900.000 / mes</td></tr>
     <tr><td><b>3</b> · Gestión de redes y campañas en Meta</td><td class="r">$500.000 / mes</td></tr>
     <tr><td><b>Pauta en Meta</b> · la paga Vital Grass</td><td class="r">$600.000 / mes</td></tr></table>
     <p class="cap" style="margin-top:3mm">A los 90 días se revisan los resultados con datos reales de la cuenta y se ajusta el resto del año.</p>
     <p class="fuente">Devoluciones y acuerdos comerciales Etapas 1, 2 y 3; Acuerdo y proyección VG-2612-P; etapas 2 a 5 del brief del cliente. Los meses de web, comunidad y Nordelta son una propuesta de Nexo.</p>''',
     f'''{gant}<div style="display:flex;gap:5mm;font-size:8pt;color:var(--mut);margin-top:2mm;align-items:center"><span><i style="display:inline-block;width:8mm;height:3mm;border-radius:2mm;background:var(--bosque);vertical-align:middle"></i> Acordado</span><span><i style="display:inline-block;width:8mm;height:3mm;border-radius:2mm;background:var(--hoja);vertical-align:middle"></i> Propuesto por Nexo</span><span><i style="display:inline-block;width:8mm;height:3mm;border-radius:2mm;background:repeating-linear-gradient(45deg,var(--tierra) 0 2mm,#d9c08f 2mm 4mm);vertical-align:middle"></i> Fecha a definir con El Natural</span></div>''', 'crudo', 4))

    # 5 · MODELO / EMBUDO
    steps = [('Probar', n(T['shots']), 'shots de sampling', f'{n(T["ls"])} dejan su contacto (30%)', 'Coffee raves, eventos holísticos, ferias, locales de Tostado'),
             ('Conectar', n(T['leads']), 'contactos en el año', f'{n(T["lp"])} por pauta · {n(T["lo"])} orgánicos · {n(T["ls"])} por sampling', 'QR al WhatsApp, Instagram, pauta en Meta, influencers'),
             ('Comprar', n(T['cli']), 'clientes nuevos', '12% de los contactos hace una primera compra', 'Código de la comunidad para atribuir cada venta'),
             ('Quedarse', n(T['subs12']), 'suscriptores en el mes 12', '25% de los compradores se suscribe · 12% de bajas por mes', 'Suscripción mensual, kits y recompra'),
             ('Recomendar', '∞', 'vuelve a empezar', 'No se suma a la proyección: es ganancia extra', 'UGC, reto influencer, referidos')]
    bars = ''
    for i, (t, v, l, s, h) in enumerate(steps):
        w = 100 - i * 13
        bars += f'''<div style="display:grid;grid-template-columns:1fr 66mm;gap:5mm;align-items:center;flex:1;min-height:0">
     <div style="width:{w}%;margin:0 auto;height:100%;max-height:20mm;background:{['#123F2B','#1d5236','#397D3A','#5f9d3f','#88C34A'][i]};border-radius:2mm;color:#fff;display:flex;align-items:center;justify-content:space-between;padding:0 5mm"><b style="font:600 15pt Cormorant,serif">{i+1:02d} · {t}</b><span style="text-align:right"><b style="font:600 20pt/1 Cormorant,serif">{v}</b><br><span style="font-size:7.5pt">{l}</span></span></div>
     <div><p style="font-size:9pt;font-weight:600">{s}</p><p class="cap">{h}</p></div></div>'''
    pages.append(pag('04', 'Modelo', 'El shot es la puerta de entrada',
     '''<p class="lead">Ofrecemos el shot en cantidad y en muchos lugares para que la gente lo pruebe. Cada prueba deja un contacto que la comunidad, el contenido y la pauta convierten en cliente.</p>
     <p>El embudo muestra el <b>escenario base</b> en 12 meses. La recomendación no se cuenta: todo lo que genere es adicional.</p>
     <p>La venta se atribuye con códigos, links y WhatsApp propios, para que cada compra tenga origen medible.</p>
     <p class="fuente">Modelo de negocio del Acuerdo y proyección VG-2612-P. Cálculo propio de Nexo con los supuestos de la página 8.</p>''',
     f'<div style="flex:1;display:flex;flex-direction:column;gap:3mm;min-height:0">{bars}</div>', '', 5))

    # 6 · PROYECCIÓN MENSUAL BASE
    rows = B['rows']; mx = max(r['fact'] for r in rows) * 1.1
    Wc, Hc, pl, pb = 180, (82 if O == 'h' else 100), 12, 8
    bw = (Wc - pl) / 12
    svg = f'<svg viewBox="0 0 {Wc} {Hc+pb}" style="width:100%;height:auto;flex:1;min-height:0" preserveAspectRatio="none">'
    for v in range(0, int(mx) + 1, 2000000):
        y = Hc - v / mx * Hc
        svg += f'<line x1="{pl}" x2="{Wc}" y1="{y:.2f}" y2="{y:.2f}" stroke="#d8cdb0" stroke-width=".15"/><text x="{pl-1.5}" y="{y+1:.2f}" font-size="2.6" text-anchor="end" fill="#4f6457">{v//1000000} M</text>'
    for i, r in enumerate(rows):
        x = pl + i * bw + bw * .12; w = bw * .36
        hi = r['inv'] / mx * Hc; hf = r['fact'] / mx * Hc
        svg += f'<rect x="{x:.2f}" y="{Hc-hi:.2f}" width="{w:.2f}" height="{hi:.2f}" rx=".6" fill="#C6A66B"/><rect x="{x+w+.4:.2f}" y="{Hc-hf:.2f}" width="{w:.2f}" height="{hf:.2f}" rx=".6" fill="#397D3A"/>'
        svg += f'<text x="{x+w:.2f}" y="{Hc+4.5}" font-size="2.7" text-anchor="middle" fill="#4f6457" font-weight="600">M{r["m"]}</text>'
        if r['m'] in (3, 6, 9, 12):
            svg += f'<text x="{x+w*1.5+.4:.2f}" y="{Hc-hf-1.5:.2f}" font-size="2.6" text-anchor="middle" fill="#123F2B" font-weight="600">{r["fact"]/1e6:.1f} M</text>'.replace('.', ',', 1) if False else f'<text x="{x+w*1.5+.4:.2f}" y="{Hc-hf-1.5:.2f}" font-size="2.6" text-anchor="middle" fill="#123F2B" font-weight="600">{str(round(r["fact"]/1e6,1)).replace(".",",")} M</text>'
    svg += '</svg>'
    tab = '<table style="font-size:8.5pt;margin-top:2mm"><tr><th>Mes</th>' + ''.join(f'<th class="r">{r["m"]}</th>' for r in rows) + '</tr>'
    for lab, key, f in (('Contactos', 'leads', n), ('Clientes', 'cli', n), ('Suscriptores', 'subs', n)):
        tab += f'<tr><td><b>{lab}</b></td>' + ''.join(f'<td class="r">{f(r[key])}</td>' for r in rows) + '</tr>'
    tab += '</table>'
    pages.append(pag('05', 'Proyección · escenario base', 'Mes a mes, en el escenario base',
     f'''<p class="lead">Con la pauta y el sampling activos, desde el mes 3 la facturación de cada mes supera la inversión de ese mes. En el mes {B["T"]["cruce"]} la facturación acumulada alcanza a la inversión acumulada.</p>
     <table><tr><th>12 meses</th><th class="r">Base</th></tr>
     <tr><td>Fees de Nexo</td><td class="r">{M(T["fees"])}</td></tr><tr><td>Pauta en Meta</td><td class="r">{M(T["pauta"])}</td></tr><tr><td>Sampling de shots</td><td class="r">{M(T["samp"])}</td></tr>
     <tr class="hl"><td>Inversión total</td><td class="r">{M(T["inv"])}</td></tr><tr class="hl"><td>Facturación atribuible</td><td class="r">{M(T["fact"])}</td></tr>
     <tr><td>Comisión referencial 10%</td><td class="r">{M(T["fact"]*.1)}</td></tr></table>
     <p class="fuente">Cálculo de Nexo con el modelo del Acuerdo y proyección VG-2612-P. Precios provisorios: primera compra $30.000, suscripción $48.000 por mes, shot de sampling $1.200.</p>''',
     f'''<div style="display:flex;gap:6mm;font-size:8.5pt;font-weight:600"><span><i style="display:inline-block;width:4mm;height:4mm;border-radius:1mm;background:#C6A66B;vertical-align:-.6mm"></i> Inversión del mes</span><span><i style="display:inline-block;width:4mm;height:4mm;border-radius:1mm;background:#397D3A;vertical-align:-.6mm"></i> Facturación del mes</span><span style="margin-left:auto;color:var(--mut);font-weight:400">pesos argentinos</span></div>
     {svg}{tab}''', 'crudo', 6))

    # 7 · ESCENARIOS
    mxs = max(R[k]['T']['fact'] for k in R)
    sb = ''
    for k in R:
        t = R[k]['T']
        sb += f'''<div style="display:grid;grid-template-columns:28mm 1fr;gap:4mm;align-items:center"><b style="font:600 14pt Cormorant,serif;color:var(--bosque)">{k}</b><div style="display:flex;flex-direction:column;gap:1.2mm">
     <div style="display:flex;align-items:center;gap:2mm"><i style="height:6mm;width:{t["inv"]/mxs*100*.82:.1f}%;background:#C6A66B;border-radius:1mm"></i><span style="font-size:9pt">{M(t["inv"])} inversión</span></div>
     <div style="display:flex;align-items:center;gap:2mm"><i style="height:6mm;width:{t["fact"]/mxs*100*.82:.1f}%;background:#397D3A;border-radius:1mm"></i><span style="font-size:9pt;font-weight:600">{M(t["fact"])} facturación</span></div></div></div>'''
    st = '<table><tr><th>12 meses</th><th class="r">Inversión</th><th class="r">Contactos</th><th class="r">Clientes</th><th class="r">Suscr. mes 12</th><th class="r">Facturación</th><th class="r">Recupera en</th></tr>'
    for k in R:
        t = R[k]['T']
        st += f'<tr class="{"hl" if k=="Base" else ""}"><td><b>{k}</b></td><td class="r">{M(t["inv"])}</td><td class="r">{n(t["leads"])}</td><td class="r">{n(t["cli"])}</td><td class="r">{n(t["subs12"])}</td><td class="r">{M(t["fact"])}</td><td class="r">{"mes "+str(t["cruce"]) if t["cruce"] else "más de 12 meses"}</td></tr>'
    st += '</table>'
    pages.append(pag('06', 'Escenarios', 'Tres escenarios posibles',
     '''<p class="lead">Los tres usan la misma inversión en fees. Cambian la pauta, el costo por contacto, el sampling y cuántos contactos terminan comprando.</p>
     <p><b>Conservador.</b> Si los primeros 90 días se parecen a este escenario, se ajusta la pauta, el mensaje o los puntos de sampling antes de seguir invirtiendo.</p>
     <p><b>Base.</b> Es el escenario de referencia del acuerdo.</p>
     <p><b>Optimista.</b> Requiere más producción de shots: hay que confirmar la capacidad de cultivo.</p>
     <p class="fuente">Cálculo de Nexo. Supuestos de cada escenario en la página 8.</p>''',
     f'''{st}<div style="flex:1;display:flex;flex-direction:column;justify-content:space-evenly;gap:3mm" class="panel">{sb}</div>
     <p class="cap">Cada $100.000 invertidos en Meta generan cerca de 33, 45 o 62 contactos según el escenario. La facturación no es ganancia: falta restar producto, logística e impuestos.</p>''', '', 7))

    # 8 · SUPUESTOS
    SUP = [('Pauta en Meta por mes, desde el mes 3', '$400.000', '$600.000', '$900.000', 'e', 'Etapa 3: pauta sugerida $600.000'),
           ('Costo por contacto pago', '$3.000', '$2.200', '$1.600', 'e', 'Estimación Nexo, se ajusta con datos de la cuenta'),
           ('Contactos orgánicos en el mes 2 · suba por mes', '40 · +25', '60 · +40', '80 · +60', 'e', 'Estimación Nexo sobre 1.495 seguidores'),
           ('Shots de sampling por mes', '200', '300', '450', 'e', 'Acuerdo VG-2612-P'),
           ('Dejan su contacto después de probar', '25%', '30%', '35%', 'e', 'Estimación Nexo'),
           ('Contacto que hace una primera compra', '8%', '12%', '16%', 'e', 'Etapa 3: "cierra 1 de cada 8"'),
           ('Compradores que se suscriben', '20%', '25%', '30%', 'e', 'Estimación Nexo'),
           ('Bajas mensuales de suscriptores', '15%', '12%', '10%', 'e', 'Estimación Nexo'),
           ('Primera compra · suscripción · costo del shot', '$30.000 · $48.000 · $1.200', '', '', 'd', 'Provisorio hasta la lista real de Vital Grass'),
           ('Fees de Nexo', '$550.000 · luego $1.400.000 por mes', '', '', 'c', 'Etapas 1, 2 y 3')]
    sup = '<table style="font-size:9pt"><tr><th>Supuesto</th><th class="r">Cons.</th><th class="r">Base</th><th class="r">Opt.</th><th>Tipo</th><th>Origen</th></tr>'
    for a, c, b, o, k, src in SUP:
        if b:
            sup += f'<tr><td><b>{a}</b></td><td class="r">{c}</td><td class="r">{b}</td><td class="r">{o}</td><td>{TAG[k]}</td><td class="cap">{src}</td></tr>'
        else:
            sup += f'<tr><td><b>{a}</b></td><td class="r" colspan="3">{c}</td><td>{TAG[k]}</td><td class="cap">{src}</td></tr>'
    sup += '</table>'
    pages.append(pag('07', 'Supuestos', 'Supuestos claros, revisión a 90 días',
     f'''<p class="lead">Cada número de la proyección sale de estos supuestos. Ninguno es un resultado garantizado: son el punto de partida para medir.</p>
     <p>{TAG["c"]} dato acordado o relevado.</p><p>{TAG["e"]} cálculo o supuesto de Nexo.</p><p>{TAG["m"]} informe de mercado de terceros.</p><p>{TAG["d"]} falta el dato de El Natural.</p>
     <p style="margin-top:4mm">A los 90 días se reemplazan los supuestos por los datos reales de la cuenta, de la pauta y de las ventas, y se recalcula el año.</p>
     <p class="fuente">Acuerdo y proyección VG-2612-P, hoja 7; devolución Etapa 3; modelo de cálculo de Nexo.</p>''',
     sup, 'crudo', 8))

    # 9 · FUENTES
    pages.append(pag('08', 'Fuentes', 'De dónde sale cada dato',
     '''<p class="lead">La proyección combina información del cliente, documentos de trabajo de Nexo e informes de mercado de terceros.</p>
     <p>Las cifras de mercado provienen de consultoras privadas: se presentan como rangos orientativos, no como datos exactos.</p>
     <p>No se usan afirmaciones de salud: la evidencia disponible sobre los beneficios del pasto de trigo es limitada.</p>
     <div style="margin-top:auto;display:flex;align-items:end;justify-content:space-between;gap:4mm;padding-top:4mm;border-top:.3mm solid var(--linea)"><img src="''' + S + '''el-natural-horizontal_color.svg" style="height:10mm" alt=""><span class="nexo" style="gap:3mm"><img src="../img/nexo-sm-verde.png" style="height:16mm" alt=""><span class="cap"><b style="color:var(--tx)">Nexo Social Media</b><br>Federico Aguirre · Dirección general<br>Micaela Liporacci · Social Media<br>Fabricio Benjamín Ortega · Producción integral</span></span></div>''',
     f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:6mm;flex:1;min-height:0">
     <div><p class="cap" style="font-weight:600;color:var(--hoja);letter-spacing:.06em;margin-bottom:1mm">DEL CLIENTE Y DE NEXO</p><ul class="lista">
      <li><span><b>Brief del proyecto</b><br><span class="cap">Proyecto integral El Natural × Vital Grass: marcas, concepto, web, Liberty, Nordelta, etapas</span></span></li>
      <li><span><b>Perfil @elnaturalvitalgrass</b><br><span class="cap">Relevamiento de noviembre 2026: 50 publicaciones, 1.495 seguidores</span></span></li>
      <li><span><b>Devolución y acuerdo comercial, Etapas 1, 2 y 3</b><br><span class="cap">Servicios, fees, pauta sugerida, costo por contacto inicial</span></span></li>
      <li><span><b>Acuerdo y proyección VG-2612-P</b><br><span class="cap">Modelo de negocio, roles, escenarios y supuestos</span></span></li>
      <li><span><b>Modelo de cálculo de Nexo</b><br><span class="cap">Mismo modelo mes a mes para los tres escenarios</span></span></li></ul></div>
     <div><p class="cap" style="font-weight:600;color:#3c5470;letter-spacing:.06em;margin-bottom:1mm">MERCADO Y EVIDENCIA</p><ul class="lista">
      <li><span><b>Wheatgrass</b><br><span class="cap">Technavio · Research and Markets · Global Industry Analysts · 360iResearch</span></span></li>
      <li><span><b>Clorofila líquida</b><br><span class="cap">Persistence Market Research · Marketintelo · WiseGuy Reports</span></span></li>
      <li><span><b>Shots funcionales</b><br><span class="cap">Grand View Research · IMARC Group · TechSci Research</span></span></li>
      <li><span><b>Consumo en Argentina</b><br><span class="cap">Kantar 2025 · SENASA 2025, producción orgánica</span></span></li>
      <li><span><b>Evidencia sobre salud</b><br><span class="cap">Cleveland Clinic · WebMD · MD Anderson Cancer Center</span></span></li></ul>
      <p class="cap" style="margin-top:2mm">Consultado en diciembre 2026.</p></div></div>
     <div class="panel" style="background:var(--bosque);color:#eef0e2;display:grid;grid-template-columns:repeat(3,1fr);gap:5mm">
      <div><b style="color:var(--brote)">Mes 3 · revisión</b><p class="cap" style="color:#c9d8c2">Costo por contacto real, conversión y ventas de la cuenta reemplazan a las estimaciones.</p></div>
      <div><b style="color:var(--brote)">Datos de El Natural</b><p class="cap" style="color:#c9d8c2">Lista de precios, costos y capacidad de cultivo para pasar de facturación a margen.</p></div>
      <div><b style="color:var(--brote)">Reporte mensual</b><p class="cap" style="color:#c9d8c2">Alcance, contactos, ventas y suscripciones atribuidas por código, link y WhatsApp.</p></div></div>''', '', 9))


    return pages

for O, W_, H_, name in (('h', '297mm', '210mm', 'proyeccion-horizontal.html'), ('v', '210mm', '297mm', 'proyeccion-vertical.html')):
    pages = make(O)
    html = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Proyección · El Natural × Vital Grass</title><style>@page{{size:{W_} {H_};margin:0}}:root{{--W:{W_};--H:{H_}}}{CSS}</style></head><body class="{O}">' + '\n'.join(pages) + '</body></html>'
    open(os.path.join(D, name), 'w').write(html)
print('ok', len(pages), 'páginas', {k: (round(R[k]['T']['inv']), round(R[k]['T']['fact']), R[k]['T']['cruce']) for k in R})
