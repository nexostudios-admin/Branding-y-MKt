"""Genera el guion técnico del domingo 03/01 (arranca la Temporada Summer 2027) en dos formatos, fondo blanco:
- guion-03-01-horizontal.html  (A4 horizontal, para control y piso)
- guion-03-01-celular.html     (9:16, para leer en el celular)
Un solo contenido (abajo) alimenta los dos, así nunca se desfasan.
Render: node pilotos/render.js <html> <pdf>
"""
from pathlib import Path

AQUI = Path(__file__).parent

EQUIPO = "Producción integral · Fabricio Ortega y equipo de Tercer Tiempo"

ESTRUCTURA = [
    # hora, dur, momento, responsable, sector, qué pasa, sponsor, es_corte
    ("21:00", "5'", "Apertura: Tito Pollera", "Guido y Diego", "Mesa", "Sketch de apertura de la Temporada Summer.", "Mosca summer las dos horas.", False),
    ("21:05", "5'", "Bienvenida y presentación del staff", "Fede", "Mesa", "Arranca la Temporada Summer 2027: Fede presenta a cada integrante del equipo.", "—", False),
    ("21:10", "15'", "La semana de cada uno", "Todos", "Mesa", "Unos 2' por integrante: el resumen de su semana.", "Rica Viandas.", False),
    ("21:25", "15'", "Analizando el reel: edición verano", "Nico «Cuervo» Lahargou {{confirmar}} · todos", "Mesa", "Los reels virales de la semana.", "Birras León.", False),
    ("21:40", "20'", "Tema principal 1: Fin de fiesta", "Todos", "Mesa", "Cómo la pasaron, qué regalos recibieron y el resumen de las fiestas.", "Masherr Ferretería.", False),
    ("22:00", "5'", "Receso: la magia del Mago y Guido", "Néstor y Guido", "Mesa", "Número de magia en vivo.", "Auspicia Masherr Ferretería.", True),
    ("22:05", "20'", "Invitado {{a confirmar}}", "Fede y todos", "Mesa", "Posible: Barbería Tupac {{no confirmado}}. Si no hay invitado: sketch de Flavio o impro.", "Rica Viandas.", False),
    ("22:25", "20'", "Tema principal 2: Vacaciones", "Todos", "Mesa", "Destinos turísticos, anécdotas con amigos y vacaciones en familia.", "Birras León.", False),
    ("22:45", "10'", "Juego Tuti Summer", "{{Quién conduce}} · todos", "Mesa", "Hits de verano y cosas que llevar en la mochila.", "Auspicia Tostado.", False),
    ("22:55", "5'", "Cierre", "Fede", "Mesa", "Saludo, adelanto del próximo domingo y redes.", "Todos los sponsors.", False),
]

BARRA = [("Tito Pollera", "21:00", 5, ""), ("Staff", "21:05", 5, ""), ("La semana", "21:10 · 15'", 15, ""), ("Reel verano", "21:25 · 15'", 15, ""),
         ("Fin de fiesta", "21:40 · 20'", 20, "c"), ("Magia", "22:00", 5, "s"), ("Invitado o reserva", "22:05 · 20'", 20, ""), ("Vacaciones", "22:25 · 20'", 20, "c"),
         ("Tuti Summer", "22:45", 10, ""), ("Cierre", "22:55", 5, "")]

# Marcas: [[Z·X]] = tecla de la consola de zócalos, [[B·X]] = Shift + tecla en la consola del vivo, {{texto}} = pendiente
GUION = [
    ("Bloque 1 · Apertura y la semana", "21:00 a 21:25 · 25 minutos", "apertura", [
        ("20:50", "10'", "Todos en posición", "", "Equipo en el estudio, micrófonos puestos y repaso rápido de la escaleta.", "Consola: estilo y mosca summer {{confirmar}} · [[B·2]] intro en loop", "—", "Larry: niveles de sonido más bajos que los domingos anteriores (pedido de Eli).", ""),
        ("20:59", "1'", "Se prende la transmisión", "", "", "[[B·2]] intro en loop", "[[B·1]] canción oficial", "Start en YouTube y Kick {{¿TikTok?}} a las 20:59. Aviso de 30 segundos a Guido y Diego.", ""),
        ("21:00", "5'", "Apertura: Tito Pollera", "Guido y Diego", "Sketch de apertura en punto a las 21:00.", "Plano de Guido y Diego", "Zócalo Tito Pollera {{a cargar en la consola}} · bajar la canción", "{{Guion del sketch: Guido y Diego}}. Pie: Fede.", ""),
        ("21:05", "5'", "Bienvenida y presentación del staff", "Fede", "Arranca la Temporada Summer 2027. Presenta a cada integrante.", "Plano de Fede → general de mesa", "Zócalo bienvenida summer {{a cargar}} · [[Z·1]] a [[Z·6]] integrantes", "Pie: «¿Cómo fue la semana de cada uno?».", ""),
        ("21:10", "15'", "La semana de cada uno", "Todos", "Unos 2' por integrante.", "Plano del que habla y general de mesa", "Zócalo con nombre e Instagram de cada uno", "Aviso a los 12'. Cerrar con mención de Rica Viandas y pie al reel.", ""),
    ]),
    ("Bloque 2 · Analizando el reel y Fin de fiesta", "21:25 a 22:00 · 35 minutos", "deportiva", [
        ("21:25", "15'", "Analizando el reel: edición verano", "Nico «Cuervo» Lahargou {{confirmar}}", "Los reels virales de la semana. Participan todos.", "Reels {{cuántos y cuáles}} con plantilla summer", "Zócalo Analizando el reel verano con Birras León {{a cargar}} · Larry: efectos", "Reacción de la mesa y del chat después de cada reel. Bloque auspiciado por Birras León: mención al abrir y al cerrar.", ""),
        ("21:40", "20'", "Tema principal 1: Fin de fiesta", "Todos · Fede modera", "Cómo la pasaron, qué regalos recibieron y el resumen de las fiestas.", "Orador, reacciones y general", "Zócalo Fin de fiesta {{a cargar}} · cartel «Desde el chat»", "Llegar al debate: no cortar el tema por perfección, que fluya. Cerrar con mención de Masherr Ferretería. Pie al receso de magia.", ""),
    ]),
    ("Bloque 3 · Receso de magia e invitado", "22:00 a 22:25 · 25 minutos", "tema", [
        ("22:00", "5'", "Receso: la magia del Mago y Guido", "Néstor y Guido", "Número de magia en vivo.", "Plano del número · {{o video de receso si el Mago está en el truco}}", "Zócalo «La magia del Mago» auspiciada por Masherr {{a cargar}} · Larry: redoble y aplausos", "Mientras Néstor hace magia, {{quién opera la consola: Ciro con el Stream Deck}}.", "sep"),
        ("22:05", "20'", "Invitado {{a confirmar}}", "Fede y todos", "Posible: Barbería Tupac {{no confirmado}}.", "General de mesa → plano del invitado", "Zócalo del invitado con su Instagram {{solo si se confirma}}", "Micrófono para el invitado: {{con Larry}}. Si no hay invitado, entra el sketch de Flavio o impro, o se estira Vacaciones. Cerrar con mención de Rica Viandas.", ""),
    ]),
    ("Bloque 4 · Vacaciones, Tuti Summer y cierre", "22:25 a 23:00 · 35 minutos", "juego", [
        ("22:25", "20'", "Tema principal 2: Vacaciones", "Todos · Fede modera", "Destinos turísticos, anécdotas con amigos y vacaciones en familia.", "Orador, reacciones y general", "Zócalo Vacaciones {{a cargar}} · cartel «Desde el chat»", "El chat cuenta adónde se va de vacaciones. Cerrar con mención de Birras León.", ""),
        ("22:45", "10'", "Juego Tuti Summer", "{{Quién conduce}} · todos", "Hits de verano y cosas que llevar en la mochila.", "General de mesa · placa del juego {{a armar}}", "Zócalo Tuti Summer auspiciado por Tostado {{a cargar}} · Larry: reloj y bocina", "{{Mecánica y premio}}. Juego auspiciado por Tostado: mención al abrir y al cerrar. Si hay atraso, se hace una sola ronda.", ""),
        ("22:55", "5'", "Cierre", "Fede", "Saludo y adelanto del próximo domingo.", "General → créditos a pantalla completa", "Zócalo próximo programa {{fecha y adelanto}} · créditos summer", "Mención de todos los sponsors. Finalizar la transmisión y verificar la grabación a las 23:00.", ""),
    ]),
]

FUENTES_DEP = []
FUENTES_AV = []

TEMAS = [
    ("Tema principal 1 · 21:40", "Fin de fiesta", "Cómo la pasaron, qué regalos recibieron y el resumen de las fiestas.", "¿El mejor y el peor regalo que recibiste?"),
    ("Tema principal 2 · 22:25", "Vacaciones", "Destinos turísticos, anécdotas de vacaciones con amigos y vacaciones familiares.", "¿La peor anécdota de unas vacaciones con amigos?"),
    ("Chat", "El público cuenta", "Se le pide al chat su regalo más raro y adónde se va de vacaciones. Los mejores salen al aire con el cartel «Desde el chat».", ""),
]
RONDAS = [
    ("Apertura · 21:00", "Tito Pollera", "Sketch de Guido y Diego para arrancar la Temporada Summer."),
    ("Receso · 22:00 · auspicia Masherr", "La magia del Mago y Guido", "Número de magia en vivo de 5 minutos."),
    ("Invitado · 22:05", "Invitado a confirmar", "Posible: Barbería Tupac {{no confirmado}}. Si no hay invitado: sketch de Flavio o impro."),
    ("Juego · 22:45 · auspicia Tostado", "Tuti Summer", "Hits de verano y cosas que llevar en la mochila. {{Mecánica y premio}}."),
]
AVISOS = [
    ("Críticas de Eli", "No buscar la perfección · llegar al debate · reels virales de la semana · cerrar cada tema con un sponsor · sumar todo a la escaleta.", True),
    ("Sonido", "Niveles más bajos que los domingos anteriores: música, efectos y canción de fondo.", True),
    ("Reserva", "Sketch de Flavio y juegos de impro: entran si falta el invitado o sobra tiempo. {{¿Van este domingo?}}", False),
    ("Derechos", "Reels y música de terceros con crédito y sin audio con derechos: YouTube puede silenciar el vivo.", False),
]

CODIGOS = [
    ("Consola · zócalos que ya están", [("Z·1–6", "Integrantes"), ("Z·S–H", "Sponsors"), ("Chat", "Cartel «Desde el chat»")]),
    ("Consola · zócalos a cargar", [("Nuevo", "Tito Pollera"), ("Nuevo", "Bienvenida Temporada Summer"), ("Nuevo", "Analizando el reel verano"), ("Nuevo", "Fin de fiesta · Vacaciones"), ("Nuevo", "La magia del Mago"), ("Nuevo", "Invitado {{solo si se confirma}}"), ("Nuevo", "Tuti Summer · Próximo programa")]),
    ("Shift + tecla · música y video", [("B·1", "Canción oficial"), ("B·2", "Intro en loop"), ("Reels", "{{Teclas cuando estén cargados}}"), ("⇧Esc", "Corta sonido y video")]),
    ("Efectos de sonido · Larry", [("Larry", "Redoble, aplausos, reloj, bocina y efectos desde su botonera, a menor volumen")]),
]

ROLES = [
    ("Producción integral", "Fabricio Ortega y equipo de Tercer Tiempo", "Escaleta, tiempos, sponsors, avisos a la conducción, piso e invitados.", ""),
    ("Operación técnica", "Néstor «el Mago»", "vMix, cámaras, consola del vivo (zócalos, música, videos y reels) y grabación. A las 22:00 hace el número de magia.", ""),
    ("Stream Deck", "Ciro", "Disparos de video y cubre la consola durante el número de magia {{confirmar}}.", "pend"),
    ("Sonido", "Larry", "Micrófonos de mesa e invitados, retorno, niveles (más bajos) y efectos.", ""),
    ("Apertura", "Guido y Diego", "Sketch Tito Pollera. Guido también en el número de magia.", ""),
    ("Invitado", "{{A confirmar}}", "Posible: Barbería Tupac, no confirmado. Reserva: sketch de Flavio o impro.", "pend"),
]

SEMANA = [
    ("Mié 30/12", "Escaleta, guion técnico y resumen de mesa del 03/01", "Producción integral"),
    ("Jue 31/12", "Confirmar si viene Barbería Tupac u otro invitado", "Fabri"),
    ("Vie 1/1", "Sponsors por bloque definidos: avisar a cada sponsor", "Fabri"),
    ("Sáb 2/1", "Reels virales de la semana cargados en la consola", "Nico y Néstor"),
    ("Sáb 2/1", "Zócalos nuevos en la consola y mecánica del Tuti Summer", "Producción y Néstor"),
    ("Dom 3/1 · 19:30", "Prueba de consola, sonido a menor nivel y número de magia", "Néstor, Larry y Guido"),
]
RELOJ = [("19:00", "Llegan Néstor y Larry {{confirmar}}"), ("19:30", "vMix con la consola del vivo y prueba de sonido"), ("20:15", "Consola en estilo summer, con la mosca"),
         ("20:30", "Llega el invitado {{confirmar}}"), ("20:40", "Repaso de escaleta y pies"), ("20:50", "Todos en posición"), ("20:59", "Se prende la transmisión"), ("21:00", "Aire en punto")]
CONTINGENCIAS = ["Se cae la consola en vMix: recargar el input o usar los zócalos del Drive.",
                 "Se atrasa el programa: se acorta el Tuti Summer a una ronda; los temas principales no se recortan.",
                 "No viene el invitado: se estira Vacaciones o entra el sketch de Flavio.",
                 "Falla el número de magia: pasa el video de receso."]
PENDIENTES = ["Hora de cierre (escaleta armada para las 23:00).",
              "Invitado: ¿viene Barbería Tupac? Si no, sketch de Flavio o impro.",
              "Reels virales de la semana: cuántos y cuáles.",
              "Tuti Summer: quién conduce, mecánica y premio.",
              "Quién opera la consola durante la magia.",
              "Sketch de Flavio e impro: ¿van este domingo?"
              ]
DESPUES = ["Domingo 23:05: anotar pico y promedio de conectados.",
           "Lunes: clips de Tito Pollera, la magia y los temas principales.",
           "Lunes: repasar con Eli qué funcionó."]

def fmt(t):
    """[[X]] → código, {{x}} → pendiente."""
    import re
    t = (t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;"))
    t = re.sub(r"\[\[(.+?)\]\]", r'<span class="cod">\1</span>', t)
    t = re.sub(r"\{\{(.+?)\}\}", r'<span class="pend">\1</span>', t)
    return t


def fuentes(lst):
    return " · ".join(f'<a href="{u}">{fmt(n)}</a>' for n, u in lst) + ". Consultadas el 08/12/2026."


# ---------------------------------------------------------------- estilos comunes (fondo blanco)
BASE_CSS = """
:root { --bg:#ffffff; --papel:#f4f5f0; --tinta:#0b0c0b; --gris:#5f625b; --suave:#3a3d37; --linea:#dcded6;
        --neon:#3ff02a; --verde:#138a09; --negro:#0a0b0a; --amar:#a86d00; --amarbg:#fff4d6;
        --anton:"Anton",Impact,sans-serif; --mono:"Plex Mono",ui-monospace,monospace; --inter:"Inter",system-ui,sans-serif; }
* { box-sizing:border-box; margin:0; padding:0; }
html, body { background:var(--bg); }
body { color:var(--tinta); font-family:var(--inter); -webkit-print-color-adjust:exact; print-color-adjust:exact; }
a { color:inherit; }
b { font-weight:600; }
.pend { color:var(--amar); font-weight:600; background:var(--amarbg); padding:0 .25em; }
.cod { font:600 .92em/1 var(--mono); color:#fff; background:var(--negro); padding:.12em .35em; white-space:nowrap; }
.kick { font:600 var(--kick-size,7pt)/1 var(--mono); letter-spacing:.2em; text-transform:uppercase; color:var(--verde); display:flex; gap:8px; align-items:center; }
.kick::before { content:""; width:10mm; height:2.5px; background:var(--neon); }
h2 { font-family:var(--anton); font-weight:400; text-transform:uppercase; line-height:.9; }
h2 .h { color:transparent; -webkit-text-stroke:1.1px var(--tinta); }
h2 .m { background:var(--neon); padding:0 .08em; }
h3 { font-family:var(--anton); font-weight:400; text-transform:uppercase; line-height:1; }
h3 em { font-style:normal; background:var(--neon); padding:0 .1em; }
.fuente { font:400 .72em/1.5 var(--mono); color:var(--gris); }
"""

PORTADA_CSS = """
.portada { position:relative; overflow:hidden; background:var(--negro); color:#f3f3ee; break-after:page; }
.portada::after { content:""; position:absolute; inset:0; background:url(../img/grano.png); opacity:.45; mix-blend-mode:overlay; }
.portada .serie { font:600 7pt/1.6 var(--mono); letter-spacing:.18em; text-transform:uppercase; color:var(--neon); }
.portada h1 { font:400 1em/.86 var(--anton); text-transform:uppercase; }
.portada h1 span { display:block; } .portada h1 .h { color:transparent; -webkit-text-stroke:1.3px #f3f3ee; } .portada h1 .v { color:var(--neon); }
.portada .big { position:absolute; font:400 1em/.8 var(--anton); color:transparent; -webkit-text-stroke:1.5px rgba(63,240,42,.45); letter-spacing:-.02em; }
.portada .ficha div { font:400 6.6pt/1.6 var(--mono); letter-spacing:.08em; text-transform:uppercase; color:#9a9d93; }
.portada .ficha b { display:block; font:600 8pt/1.4 var(--mono); color:#f3f3ee; }
"""


def pagina_margenes(nombre, size, margin, logo_h, nexo_h, fs):
    return f"""
@page {{ size: {size}; margin: {margin}; background: #ffffff;
  @top-left {{ content: ""; background: #0a0b0a url(../img/tt-logo.png) no-repeat center / auto {logo_h}; width: 24mm; }}
  @top-right {{ content: "{nombre}"; font: 600 {fs} "Plex Mono", monospace; letter-spacing: .12em; text-transform: uppercase; color: #5f625b; vertical-align: middle; }}
  @bottom-left {{ content: "{EQUIPO}"; font: 400 {fs} "Plex Mono", monospace; letter-spacing: .08em; text-transform: uppercase; color: #5f625b; vertical-align: middle; }}
  @bottom-right {{ content: counter(page, decimal-leading-zero); font: 400 10pt "Anton", sans-serif; color: #0b0c0b; vertical-align: middle; width: 12mm; text-align: right; }}
}}
@page :first {{ margin: 0; background: #0a0b0a; @top-left {{ content: none; }} @top-right {{ content: none; }} @bottom-left {{ content: none; }} @bottom-right {{ content: none; }} }}
"""



# ---------------------------------------------------------------- branding Temporada Summer
SUMMER_CSS = """
:root { --tinta:#0b2233; --gris:#5b6f78; --suave:#2e4651; --linea:#e6dccb; --papel:#fff5e3;
        --neon:#ffb03b; --verde:#0b7390; --negro:#05263e; --amar:#b04a00; --amarbg:#ffe9d1; }
.cod { background:#05263e; }
h2 .h { -webkit-text-stroke-color:#0b7390; }
h2 .m, h3 em { background:linear-gradient(90deg,#ffc44d,#ff9a2f); }
.kick::before { background:linear-gradient(90deg,#2fd4e0,#ffb03b); }
tr.sep td { background:#e3f8fa; }
tr.blq td { border-bottom:2px solid transparent; border-image:linear-gradient(90deg,#2fd4e0,#ffb03b,#ff3d7f) 1; }
td.t i { background:linear-gradient(90deg,#ff9a2f,#ff3d7f); color:#fff; }
.barra div { background:#05263e; } .barra div small { color:#ffc44d; }
.barra .c { background:#0b7390; }
.barra .s { background:repeating-linear-gradient(135deg,#ffb03b 0 3px,#ffe7bf 3px 6px); color:#05263e; }
.card { border-top-color:#0b7390; } .card.n { border-top-color:#ff9a2f; }
.lista li::before { background:#ffb03b; outline-color:#05263e; border-radius:50%; }
.tl .it::before { background:#ffb03b; }
thead th { border-bottom-color:#05263e; }
.portada { background:linear-gradient(175deg,#041c2e 0%,#05263e 38%,#07506a 66%,#0b7390 82%,#f4b860 100%); color:#fff8ec; }
.portada .serie { color:#ffc44d; }
.portada h1 .h { -webkit-text-stroke-color:#7fe9f2; }
.portada h1 .v { color:#ffc44d; text-shadow:.04em .04em 0 #ff3d7f; }
.portada .big { -webkit-text-stroke-color:rgba(255,196,77,.5); }
.portada .ficha { border-top-color:rgba(127,233,242,.35); }
.portada .ficha div { color:#a9dbe3; } .portada .ficha b { color:#fff8ec; }
.portada .playa { position:absolute; left:0; right:0; bottom:0; width:100%; height:auto; }
.portada .sol { position:absolute; border-radius:50%; background:radial-gradient(circle,#ffd66b 0 55%,#ff9a2f 56% 70%,rgba(255,154,47,0) 71%); }
.portada .chip { position:absolute; font:600 6.4pt/1 var(--mono); letter-spacing:.16em; text-transform:uppercase; color:#fff; background:linear-gradient(90deg,#ff9a2f,#ff3d7f); padding:1.6mm 3mm; }
"""
PLAYA_SVG = ('<svg class="playa" viewBox="0 0 1000 170" preserveAspectRatio="none"><path d="M0 70 Q60 40 120 70 T240 70 T360 70 T480 70 T600 70 T720 70 T840 70 T960 70 T1080 70 V170 H0Z" fill="#2fd4e0" opacity=".55"/>'
  '<path d="M0 100 Q80 75 160 100 T320 100 T480 100 T640 100 T800 100 T960 100 T1120 100 V170 H0Z" fill="#ffffff" opacity=".35"/>'
  '<path d="M0 125 Q250 105 500 122 T1000 118 V170 H0Z" fill="#f4b860"/><path d="M0 140 Q300 128 600 140 T1000 136 V170 H0Z" fill="#ffd98a"/></svg>')
def summer(html, sol_css):
    html = html.replace("#0a0b0a url(../img/tt-logo.png)", "#05263e url(../img/tt-summer-logo.png)").replace("background: #0a0b0a;", "background: #05263e;")
    html = html.replace('src="../img/tt-logo.png"', 'src="../img/tt-summer-logo.png"')
    html = html.replace("</style>", SUMMER_CSS + sol_css + "</style>", 1)
    html = html.replace('<div class="portada">', '<div class="portada"><div class="sol"></div>' + PLAYA_SVG + '<div class="chip">Temporada Summer 2027</div>', 1)
    return html

# ================================================================ HORIZONTAL
def horizontal():
    css = BASE_CSS + PORTADA_CSS + pagina_margenes("Guion técnico · Domingo 03.01.2027 · Temporada Summer · 21 a 23 h", "A4 landscape", "17mm 13mm 14mm", "6mm", "4mm", "6.2pt") + """
body { font-size:8.4pt; line-height:1.42; }
.portada { width:297mm; height:210mm; }
.portada .tt { position:absolute; left:16mm; top:14mm; width:52mm; }
.portada .nexo { position:absolute; right:16mm; top:18mm; height:9mm; }
.portada .serie { position:absolute; left:16mm; top:58mm; }
.portada h1 { position:absolute; left:15mm; top:70mm; font-size:64pt; }
.portada .big { right:-4mm; bottom:-6mm; font-size:230pt; }
.portada .ficha { position:absolute; left:16mm; bottom:14mm; display:flex; gap:12mm; border-top:1px solid #2c2f2a; padding-top:4mm; width:200mm; }
section { break-before:page; }
.top { display:flex; justify-content:space-between; align-items:flex-end; gap:10mm; margin-bottom:4mm; }
.top .kick { margin-bottom:2.2mm; }
h2 { font-size:26pt; }
.top p { max-width:125mm; color:var(--suave); font-size:8.6pt; }
h3 { font-size:12.5pt; margin:4mm 0 2.5mm; }
.barra { display:flex; height:15mm; margin:2mm 0 1.5mm; }
.barra div { border-right:2px solid #fff; background:var(--negro); color:#f3f3ee; padding:1.8mm 2mm; font:600 6.1pt/1.2 var(--mono); letter-spacing:.06em; text-transform:uppercase; overflow:hidden; }
.barra div small { display:block; color:var(--neon); font-weight:400; margin-top:.8mm; }
.barra .s { background:repeating-linear-gradient(135deg,var(--neon) 0 3px,#d6fbd0 3px 6px); color:var(--negro); padding:1.8mm .4mm; text-align:center; }
.barra .c { background:#3a3d37; }
.escala { display:flex; justify-content:space-between; font:400 6pt var(--mono); color:var(--gris); margin-bottom:4mm; }
table { width:100%; border-collapse:collapse; }
thead th { font:600 6pt/1.2 var(--mono); letter-spacing:.12em; text-transform:uppercase; color:var(--gris); text-align:left; padding:0 2.5mm 1.8mm 0; border-bottom:2px solid var(--tinta); vertical-align:bottom; }
tbody td { padding:1.9mm 2.5mm 1.9mm 0; border-bottom:1px solid var(--linea); vertical-align:top; color:var(--suave); font-size:7.9pt; line-height:1.38; }
tbody tr { break-inside:avoid; }
td.h { font:600 7.6pt/1.3 var(--mono); color:var(--tinta); white-space:nowrap; }
td.h small { display:block; color:var(--gris); font-weight:400; }
td.t b { display:block; font:400 9.6pt/1.1 var(--anton); text-transform:uppercase; color:var(--tinta); margin-bottom:.6mm; }
td.t i { font-style:normal; font:600 6pt/1 var(--mono); letter-spacing:.1em; text-transform:uppercase; background:var(--neon); color:var(--negro); padding:.6mm 1.2mm; margin-left:1mm; vertical-align:middle; }
tr.sep td { background:#eefde9; }
tr.blq td { padding:3mm 0 1.4mm; border-bottom:2px solid var(--neon); }
tr.blq td span { font:400 13pt/1 var(--anton); text-transform:uppercase; }
tr.blq td small { font:600 6.2pt/1 var(--mono); letter-spacing:.14em; text-transform:uppercase; color:var(--gris); margin-left:4mm; }
section.g .top { margin-bottom:2.5mm; } section.g h2 { font-size:20pt; } section.g .top p { font-size:8pt; }
section.g tbody td { padding:1.15mm 2.2mm 1.15mm 0; font-size:7.3pt; line-height:1.3; }
section.g td.t b { font-size:8.8pt; } section.g tr.blq td { padding:2mm 0 1mm; } section.g tr.blq td span { font-size:11pt; }
.grid3 { display:grid; grid-template-columns:repeat(3,1fr); gap:3mm; }
.grid4 { display:grid; grid-template-columns:repeat(4,1fr); gap:3mm; }
.card { background:var(--papel); border-top:3px solid var(--negro); padding:3.2mm 3.5mm; break-inside:avoid; }
.card .k { font:600 6pt/1 var(--mono); letter-spacing:.14em; text-transform:uppercase; color:var(--verde); margin-bottom:2mm; }
.card .t { font:400 11pt/1.05 var(--anton); text-transform:uppercase; margin-bottom:1.4mm; }
.card p { color:var(--suave); font-size:7.8pt; margin-bottom:1.2mm; }
.card.n { border-top-color:var(--neon); } .card.a { border-top-color:#e0a100; background:var(--amarbg); } .card.a .k { color:var(--amar); }
.lista { list-style:none; }
.lista li { position:relative; padding:0 0 1.5mm 4mm; color:var(--suave); font-size:7.9pt; }
.lista li::before { content:""; position:absolute; left:0; top:1.3mm; width:2mm; height:2mm; background:var(--neon); outline:1px solid var(--negro); }
.lista.a li::before { background:#e0a100; outline:0; }
.cods { display:grid; grid-template-columns:repeat(4,1fr); gap:3mm; }
.cods .card div { display:grid; grid-template-columns:12mm 1fr; gap:1.5mm; font-size:7.5pt; color:var(--suave); padding:1mm 0; border-bottom:1px solid var(--linea); align-items:center; }
.cods .card div:last-child { border-bottom:0; }
.reloj { display:grid; grid-template-columns:repeat(9,1fr); gap:1.6mm; }
.reloj div { border-top:3px solid var(--negro); padding-top:2mm; font-size:7.2pt; line-height:1.32; color:var(--suave); }
.reloj div b { display:block; font:400 14pt/1 var(--anton); color:var(--tinta); margin-bottom:1mm; }
.reloj div.aire { border-top-color:var(--neon); } .reloj div.aire b { background:var(--neon); display:inline-block; padding:0 1mm; }
.nota { border-left:4px solid var(--neon); background:var(--negro); color:#f3f3ee; padding:2.8mm 4mm; font:600 8pt/1.4 var(--inter); margin-top:3mm; break-inside:avoid; }
td.opc, td .opc { color:var(--gris); }
"""
    h = []
    h.append(f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Tercer Tiempo · Guion técnico 03/01 · Horizontal</title>
<link href="../fonts/local.css" rel="stylesheet"><style>{css}</style></head><body>""")
    h.append(f"""<div class="portada">
  <img class="tt" src="../img/tt-logo.png" alt="Tercer Tiempo"><img class="nexo" src="../img/nexo-studios.png" alt="Nexo Studios">
  <div class="serie">Guion técnico y escaleta<br>Arranca la Temporada Summer</div>
  <h1><span>Domingo</span><span class="h">3 de</span><span class="v">enero.</span></h1>
  <div class="big">21:00</div>
  <div class="ficha"><div>Aire<b>21 a 23 h · YouTube y Kick</b></div><div>Duración<b>120 minutos</b></div><div>Producción integral<b>Fabricio Ortega y equipo TT</b></div><div>Operación<b>Néstor · Larry</b></div></div>
</div>""")
    # Estructura
    barra = "".join(f'<div class="{c}" style="flex:{f}">{n}{f"<small>{s}</small>" if s else ""}</div>' for n, s, f, c in BARRA)
    filas = "".join(
        f'<tr class="{"sep" if corte else ""}"><td class="h">{hh}<small>{d}</small></td><td class="t"><b>{fmt(m)}</b></td><td>{fmt(r)}</td><td>{fmt(sec)}</td><td>{fmt(q)}</td><td>{fmt(sp)}</td></tr>'
        for hh, d, m, r, sec, q, sp, corte in ESTRUCTURA)
    h.append(f"""<section><div class="top"><div><div class="kick">01 · Estructura del programa</div><h2>Temporada<br><span class="h">Summer 2027.</span></h2></div>
<p>El primer programa de 2027. Diez momentos en dos horas: arrancan todos en posición a las 20:50 y el vivo se prende a las 21:00 en punto. Dos temas principales (Fin de fiesta y Vacaciones), magia en el receso e invitado. Cada tema cierra con un sponsor.</p></div>
<div class="barra">{barra}</div><div class="escala"><span>21:00</span><span>21:30</span><span>22:00</span><span>22:30</span><span>23:00</span></div>
<table><thead><tr><th style="width:9%">Hora</th><th style="width:18%">Momento</th><th style="width:15%">Responsable</th><th style="width:10%">Sector</th><th style="width:30%">Qué pasa</th><th>Lugar para sponsor</th></tr></thead><tbody>{filas}</tbody></table>
<div class="nota">Regla de dirección: no buscar la perfección y llegar al debate. Los dos temas principales no se recortan; si hay atraso, se acorta el Tuti Summer. Cada tema cierra con su sponsor.</div></section>""")

    def tabla(bloques):
        out = ['<table><thead><tr><th style="width:8%">Hora</th><th style="width:27%">Contenido · conducción</th><th style="width:21%">Pantalla · vMix</th><th style="width:20%">Consola del vivo</th><th>Producción · pie</th></tr></thead><tbody>']
        for titulo, rango, _, filas in bloques:
            a, _, b2 = titulo.partition(" · ")
            out.append(f'<tr class="blq"><td colspan="5"><span>{fmt(titulo)}</span><small>{rango}</small></td></tr>')
            for hh, d, t, quien, desc, vid, aud, prod, tipo in filas:
                q = f"<i>{quien}</i>" if quien else ""
                out.append(f'<tr class="{tipo}"><td class="h">{hh}<small>{d}</small></td><td class="t"><b>{fmt(t)} {q}</b>{fmt(desc)}</td><td>{fmt(vid)}</td><td>{fmt(aud)}</td><td>{fmt(prod)}</td></tr>')
        out.append("</tbody></table>")
        return "".join(out)

    h.append(f"""<section class="g"><div class="top"><div><div class="kick">02 · Guion técnico · 21:00 a 22:00</div><h2>Apertura, semana<br><span class="h">y fin de fiesta.</span></h2></div>
<p>Abre el sketch de Tito Pollera, Fede presenta al staff y cada uno cuenta su semana. Después, los reels virales de la semana y el primer tema principal: Fin de fiesta.</p></div>
{tabla(GUION[0:2])}</section>""")
    h.append(f"""<section class="g"><div class="top"><div><div class="kick">03 · Guion técnico · 22:00 a 22:25</div><h2>Magia<br><span class="h">e invitado.</span></h2></div>
<p>El receso es un número de magia del Mago y Guido. Después, el invitado en la mesa.</p></div>
{tabla(GUION[2:3])}</section>""")
    h.append(f"""<section class="g"><div class="top"><div><div class="kick">04 · Guion técnico · 22:25 a 23:00</div><h2>Vacaciones<br><span class="h">y cierre.</span></h2></div>
<p>El segundo tema principal, el juego Tuti Summer y el cierre con todos los sponsors.</p></div>
{tabla(GUION[3:])}</section>""")
    temas = "".join(f'<div class="card{" n" if i == 0 else ""}"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p>{f"<p><b>Pregunta:</b> {q}</p>" if q else ""}</div>' for i, (k, t, d, q) in enumerate(TEMAS))
    rondas = "".join(f'<div class="card"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in RONDAS)
    avisos = "".join(f'<div class="card{" a" if a else ""}"><div class="k">{k}</div><p>{d}</p></div>' for k, d, a in AVISOS)
    h.append(f"""<section><div class="top"><div><div class="kick">05 · Contenidos del domingo</div><h2>Temas<br><span class="h">principales.</span></h2></div>
<p>Dos temas para debatir entre todos: Fin de fiesta y Vacaciones. Más la apertura, la magia, el invitado y el juego.</p></div>
<h3>Temas principales: <em>fin de fiesta y vacaciones</em></h3><div class="grid3">{temas}</div>
<h3>Apertura, magia, invitado y <em>juego</em></h3><div class="grid3">{rondas}</div>
<div class="grid4" style="margin-top:3mm">{avisos}</div></section>""")
    cods = "".join(f'<div class="card"><div class="k">{k}</div>' + "".join(f'<div><span class="cod">{c}</span>{fmt(d)}</div>' for c, d in lst) + "</div>" for k, lst in CODIGOS)
    roles = "".join(f'<tr><td><b>{r}</b></td><td class="{cl}"><b>{fmt(q)}</b></td><td>{fmt(d)}</td></tr>' for r, q, d, cl in ROLES)
    h.append(f"""<section><div class="top"><div><div class="kick">06 · Carga técnica y equipo</div><h2>Consola<br><span class="h">del vivo.</span></h2></div>
<p>Todo se opera desde una sola página: la consola del vivo. Z· es la tecla sola (zócalos) y B· es Shift + la tecla (música, videos y reels). Los efectos de sonido los tira Larry. Zócalos, mosca y créditos salen por la ventana de aire (input Web Browser en vMix); el sonido y los videos, por la misma consola.</p></div>
<div class="cods">{cods}</div>
<h3>El <em>equipo</em> del domingo</h3>
<table><thead><tr><th style="width:21%">Rol</th><th style="width:24%">Quién</th><th>Qué hace</th></tr></thead><tbody>{roles}</tbody></table></section>""")
    sem = "".join(f'<tr><td class="h">{c}</td><td>{fmt(e)}</td><td>{fmt(r)}</td></tr>' for c, e, r in SEMANA)
    rel = "".join(f'<div class="{"aire" if t == "21:00" else ""}"><b>{t}</b>{d}</div>' for t, d in RELOJ)
    li = lambda xs: "".join(f"<li>{fmt(x)}</li>" for x in xs)
    h.append(f"""<section><div class="top"><div><div class="kick">07 · La semana y el domingo</div><h2>De hoy<br><span class="h">al aire.</span></h2></div>
<p>Cada entrega tiene día, hora y responsable. Lo que no llega a tiempo se reemplaza por material de reserva: no se sale a buscar el domingo.</p></div>
<h3>La semana <em>previa</em></h3>
<table><thead><tr><th style="width:16%">Cuándo</th><th style="width:50%">Entrega</th><th>Responsable</th></tr></thead><tbody>{sem}</tbody></table>
<h3>El reloj del <em>domingo</em></h3><div class="reloj">{rel}</div>
<div class="grid3" style="margin-top:5mm">
<div class="card"><div class="k">Contingencias</div><ul class="lista">{li(CONTINGENCIAS)}</ul></div>
<div class="card a"><div class="k">Pendiente de confirmar</div><ul class="lista a">{li(PENDIENTES)}</ul></div>
<div class="card n"><div class="k">Después del aire</div><ul class="lista">{li(DESPUES)}</ul></div></div></section>""")
    h.append("</body></html>")
    return "\n".join(h)


# ================================================================ CELULAR (9:16)
def celular():
    css = BASE_CSS + PORTADA_CSS + pagina_margenes("Domingo 03.01 · Temporada Summer", "108mm 192mm", "15mm 7mm 12mm", "5mm", "3mm", "5pt") + """
body { font-size:8.4pt; line-height:1.42; --kick-size:6pt; }
.portada { width:108mm; height:192mm; }
.portada .tt { position:absolute; left:8mm; top:10mm; width:40mm; }
.portada .nexo { position:absolute; right:8mm; top:14mm; height:6mm; }
.portada .serie { position:absolute; left:8mm; top:44mm; font-size:5.6pt; }
.portada h1 { position:absolute; left:7.5mm; top:58mm; font-size:40pt; }
.portada .big { left:-2mm; bottom:22mm; font-size:118pt; }
.portada .ficha { position:absolute; left:8mm; right:8mm; bottom:9mm; display:grid; grid-template-columns:1fr 1fr; gap:3mm 4mm; border-top:1px solid #2c2f2a; padding-top:3mm; }
.portada .ficha div { font-size:5.4pt; } .portada .ficha b { font-size:6.6pt; }
section { break-before:page; }
section.flow { break-before:auto; margin-top:5mm; }
.kick { margin-bottom:2mm; }
h2 { font-size:24pt; margin-bottom:2.5mm; }
.lead { color:var(--suave); font-size:8.4pt; margin-bottom:4mm; }
h3 { font-size:12pt; margin:4.5mm 0 2.5mm; }
/* Línea de tiempo vertical */
.tl { border-left:3px solid var(--negro); margin-left:11mm; }
.tl .it { position:relative; padding:0 0 1.5mm 4mm; break-inside:avoid; }
.tl .it::before { content:""; position:absolute; left:-2.1mm; top:1mm; width:3.2mm; height:3.2mm; background:var(--neon); border:1.2px solid var(--negro); border-radius:50%; }
.tl .it .hh { position:absolute; left:-12.5mm; top:.6mm; width:9mm; text-align:right; font:600 6.4pt/1.1 var(--mono); }
.tl .it .hh small { display:block; color:var(--gris); font-weight:400; }
.tl .it b { display:block; font:400 11pt/1.05 var(--anton); text-transform:uppercase; }
.tl .it .q { font:600 5.6pt/1 var(--mono); letter-spacing:.1em; text-transform:uppercase; color:var(--verde); margin:.8mm 0 1mm; }
.tl .it p { font-size:7.2pt; line-height:1.3; color:var(--suave); }
.tl .it.s::before { background:repeating-linear-gradient(135deg,var(--neon) 0 2px,#fff 2px 4px); border-radius:0; }
.tl .it.s b { font-size:9pt; color:var(--gris); }
.tl .it .sp { font-size:6.4pt; line-height:1.2; color:var(--gris); margin-top:.4mm; }
.tl .it .q { margin:.5mm 0 .6mm !important; }
.nota { border-left:4px solid var(--neon); background:var(--negro); color:#f3f3ee; padding:2.6mm 3mm; font:600 7.4pt/1.42 var(--inter); margin-top:2mm; break-inside:avoid; }
/* Tarjeta de bloque del guion */
.bloque { margin-bottom:2mm; }
.bloque .cab { background:var(--negro); color:#f3f3ee; padding:2.6mm 3mm 2.2mm; margin-bottom:2mm; break-after:avoid; }
.bloque .cab b { display:block; font:400 13pt/1 var(--anton); text-transform:uppercase; }
.bloque .cab span { font:600 5.6pt/1 var(--mono); letter-spacing:.12em; text-transform:uppercase; color:var(--neon); }
.fila { border:1px solid var(--linea); border-left:4px solid var(--negro); padding:2.4mm 2.8mm; margin-bottom:2mm; break-inside:avoid; }
.fila.sep { border-left-color:var(--neon); background:#f1fdee; }
.fila .t { display:flex; justify-content:space-between; gap:2mm; align-items:baseline; margin-bottom:1mm; }
.fila .t b { font:400 10.5pt/1.05 var(--anton); text-transform:uppercase; }
.fila .t .hh { font:600 7pt/1 var(--mono); white-space:nowrap; }
.fila .t .hh small { color:var(--gris); font-weight:400; margin-left:1mm; }
.fila .q { display:inline-block; font:600 5.6pt/1 var(--mono); letter-spacing:.1em; text-transform:uppercase; background:var(--neon); padding:.7mm 1.2mm; margin-bottom:1.2mm; }
.fila .d { font-size:7.7pt; color:var(--tinta); margin-bottom:1.4mm; }
.fila dl { display:grid; grid-template-columns:12mm 1fr; gap:.9mm 2mm; font-size:7pt; color:var(--suave); }
.fila dt { font:600 5.4pt/1.6 var(--mono); letter-spacing:.1em; text-transform:uppercase; color:var(--gris); }
.card { background:var(--papel); border-top:3px solid var(--negro); padding:3mm; margin-bottom:2.5mm; break-inside:avoid; }
.card.n { border-top-color:var(--neon); } .card.a { border-top-color:#e0a100; background:var(--amarbg); } .card.a .k { color:var(--amar); }
.card .k { font:600 5.6pt/1 var(--mono); letter-spacing:.14em; text-transform:uppercase; color:var(--verde); margin-bottom:1.6mm; }
.card .t { font:400 11pt/1.05 var(--anton); text-transform:uppercase; margin-bottom:1.2mm; }
.card p { font-size:7.6pt; color:var(--suave); margin-bottom:1mm; }
.cod-l div { display:grid; grid-template-columns:11mm 1fr; gap:1.5mm; font-size:7.2pt; color:var(--suave); padding:.9mm 0; border-bottom:1px solid var(--linea); align-items:center; }
.cod-l div:last-child { border-bottom:0; }
.rol { border-bottom:1px solid var(--linea); padding:2.2mm 0; break-inside:avoid; }
.rol .r { font:600 5.6pt/1 var(--mono); letter-spacing:.12em; text-transform:uppercase; color:var(--gris); }
.rol b { display:block; font:400 12pt/1.1 var(--anton); text-transform:uppercase; margin:.8mm 0 .6mm; }
.rol p { font-size:7.4pt; color:var(--suave); }
.rol.opc b { color:var(--gris); }
.lista { list-style:none; }
.lista li { position:relative; padding:0 0 1.4mm 4mm; color:var(--suave); font-size:7.5pt; }
.lista li::before { content:""; position:absolute; left:0; top:1.2mm; width:2mm; height:2mm; background:var(--neon); outline:1px solid var(--negro); }
.lista.a li::before { background:#e0a100; outline:0; }
.ent { border-bottom:1px solid var(--linea); padding:2mm 0; break-inside:avoid; }
.ent .c { font:600 6.6pt/1 var(--mono); }
.ent p { font-size:7.6pt; color:var(--tinta); margin:.8mm 0 .4mm; }
.ent small { font-size:6.8pt; color:var(--gris); }
.reloj { break-inside:avoid; display:grid; grid-template-columns:1fr 1fr 1fr; gap:2mm; }
.reloj div { border-top:3px solid var(--negro); padding-top:1.5mm; font-size:6.8pt; line-height:1.3; color:var(--suave); }
.reloj div b { display:block; font:400 13pt/1 var(--anton); color:var(--tinta); margin-bottom:.6mm; }
.reloj div.aire { border-top-color:var(--neon); } .reloj div.aire b { background:var(--neon); display:inline-block; padding:0 1mm; }
"""
    li = lambda xs: "".join(f"<li>{fmt(x)}</li>" for x in xs)
    h = [f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Tercer Tiempo · Guion técnico 03/01 · Celular</title>
<link href="../fonts/local.css" rel="stylesheet"><style>{css}</style></head><body>"""]
    h.append("""<div class="portada"><img class="tt" src="../img/tt-logo.png" alt="Tercer Tiempo"><img class="nexo" src="../img/nexo-studios.png" alt="Nexo Studios">
<div class="serie">Guion técnico y escaleta<br>Arranca la Temporada Summer</div>
<h1><span>Domingo</span><span class="h">3 de</span><span class="v">enero.</span></h1>
<div class="big">21:00</div>
<div class="ficha"><div>Aire<b>21 a 23 h · YouTube y Kick</b></div><div>Duración<b>120 minutos</b></div><div>Producción integral<b>Fabricio Ortega y equipo TT</b></div><div>Operación<b>Néstor · Larry</b></div></div></div>""")
    items = "".join(
        f'<div class="it{" s" if corte else ""}"><div class="hh">{hh}<small>{d}</small></div><b>{fmt(m)}</b>'
        + ("" if corte else f'<div class="q">{fmt(r)} · {fmt(sec)}</div><p>{fmt(q)}</p><div class="sp">Sponsor: {fmt(sp)}</div>') + "</div>"
        for hh, d, m, r, sec, q, sp, corte in ESTRUCTURA)
    h.append(f"""<section><div class="kick">01 · Estructura</div><h2>Temporada<br><span class="h">Summer 2027.</span></h2>
<p class="lead">Primer programa de 2027. Todos en posición 20:50, aire 21:00 en punto.</p>
<div class="nota" style="margin:0 0 4mm">No buscar la perfección y llegar al debate. Los temas principales no se recortan; si hay atraso, se acorta el Tuti Summer.</div>
<div class="tl">{items}</div></section>""")
    for i, (titulo, rango, _, filas) in enumerate(GUION):
        partes = [f'<section><div class="kick">0{2 + i} · Guion técnico</div>' if i in (0, 2, 3) else '<section class="flow">']
        partes.append(f'<div class="bloque"><div class="cab"><b>{fmt(titulo)}</b><span>{rango}</span></div>')
        for hh, d, t, quien, desc, vid, aud, prod, tipo in filas:
            partes.append(f'<div class="fila {tipo}"><div class="t"><b>{fmt(t)}</b><span class="hh">{hh}<small>{d}</small></span></div>'
                          + (f'<div class="q">{quien}</div>' if quien else "")
                          + (f'<div class="d">{fmt(desc)}</div>' if desc else "")
                          + f'<dl><dt>Pantalla</dt><dd>{fmt(vid)}</dd><dt>Consola</dt><dd>{fmt(aud)}</dd><dt>Prod.</dt><dd>{fmt(prod)}</dd></dl></div>')
        partes.append("</div>")
        if i == 1:
            pass
        if i == 3:
            pass
        partes.append("</section>")
        h.append("".join(partes))
    temas = "".join(f'<div class="card{" n" if j == 0 else ""}"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p>{f"<p><b>Pregunta:</b> {q}</p>" if q else ""}</div>' for j, (k, t, d, q) in enumerate(TEMAS))
    h.append(f"""<section><div class="kick">08 · El tema</div><h2>Tema<br><span class="h">principal.</span></h2>
<p class="lead">Fin de fiesta y Vacaciones: disparadores y el chat.</p>{temas}</section>""")
    rondas = "".join(f'<div class="card"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in RONDAS)
    avisos = "".join(f'<div class="card{" a" if a else ""}"><div class="k">{k}</div><p>{d}</p></div>' for k, d, a in AVISOS)
    h.append(f"""<section><div class="kick">09 · A definir</div><h2>Apertura, magia<br><span class="h">e invitado.</span></h2>
<p class="lead">Tito Pollera, la magia, el invitado y el Tuti Summer.</p>{rondas}{avisos}</section>""")
    roles = "".join(f'<div class="rol {cl}"><div class="r">{r}</div><b>{fmt(q)}</b><p>{fmt(d)}</p></div>' for r, q, d, cl in ROLES)
    h.append(f"""<section class="flow"><div class="kick">10 · Equipo</div><h2>Quién hace<br><span class="h">qué.</span></h2>{roles}</section>""")
    cods = "".join(f'<div class="card"><div class="k">{k}</div><div class="cod-l">' + "".join(f'<div><span class="cod">{c}</span>{fmt(d)}</div>' for c, d in lst) + "</div></div>" for k, lst in CODIGOS)
    h.append(f"""<section><div class="kick">11 · Carga técnica</div><h2>Consola<br><span class="h">del vivo.</span></h2>
<p class="lead">Una sola página: Z· tecla sola (zócalos) · B· Shift + tecla (música, videos y reels) · efectos: Larry.</p>{cods}</section>""")
    sem = "".join(f'<div class="ent"><div class="c">{c}</div><p>{fmt(e)}</p><small>{fmt(r)}</small></div>' for c, e, r in SEMANA)
    rel = "".join(f'<div class="{"aire" if t == "21:00" else ""}"><b>{t}</b>{d}</div>' for t, d in RELOJ)
    h.append(f"""<section><div class="kick">12 · La semana</div><h2>De hoy<br><span class="h">al aire.</span></h2>{sem}
<div style="break-inside:avoid"><h3>El reloj del <em>domingo</em></h3><div class="reloj">{rel}</div></div></section>""")
    h.append(f"""<section class="flow"><div class="kick">13 · Por las dudas</div><h2>Plan B y<br><span class="h">pendientes.</span></h2>
<div class="card"><div class="k">Contingencias</div><ul class="lista">{li(CONTINGENCIAS)}</ul></div>
<div class="card a"><div class="k">Pendiente de confirmar</div><ul class="lista a">{li(PENDIENTES)}</ul></div>
<div class="card n"><div class="k">Después del aire</div><ul class="lista">{li(DESPUES)}</ul></div></section>""")
    h.append("</body></html>")
    return "\n".join(h)


if __name__ == "__main__":
    (AQUI / "guion-03-01-horizontal.html").write_text(summer(horizontal(), ".portada .sol{right:40mm;top:36mm;width:70mm;height:70mm}.portada .chip{right:16mm;top:32mm}.portada .tt{width:62mm;top:10mm}.portada .big{z-index:1}"), encoding="utf-8")
    (AQUI / "guion-03-01-celular.html").write_text(summer(celular(), ".portada .sol{right:6mm;top:96mm;width:44mm;height:44mm}.portada .chip{right:8mm;top:24mm;font-size:5pt}.portada .tt{width:46mm;top:6mm}.portada .serie{top:46mm}"), encoding="utf-8")
    print("ok")
