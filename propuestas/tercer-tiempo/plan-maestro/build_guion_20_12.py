"""Genera el guion técnico del domingo 20/12 (Especial de Navidad) en dos formatos, fondo blanco:
- guion-20-12-horizontal.html  (A4 horizontal, para control y piso)
- guion-20-12-celular.html     (9:16, para leer en el celular)
Un solo contenido (abajo) alimenta los dos, así nunca se desfasan.
Render: node pilotos/render.js <html> <pdf>
"""
from pathlib import Path

AQUI = Path(__file__).parent

EQUIPO = "Producción integral · Fabricio Ortega y equipo de Tercer Tiempo"

ESTRUCTURA = [
    # hora, dur, momento, responsable, sector, qué pasa, sponsor, es_corte
    ("21:00", "20'", "Apertura", "Juan, Diego, Fede y todos", "Live set y mesa", "Sketch de la cartita a Papá Noel, qué es Tercer Tiempo y la semana de cada uno.", "Mosca navideña las dos horas.", False),
    ("21:20", "25'", "Columna deportiva y reel", "Diego, Juan y Nico (Cuervo)", "Mesa", "Despedida de Carlos Tevez, final de la Copa Argentina y Analizando el reel navideño.", "—", False),
    ("21:45", "25'", "Tema principal: la Navidad", "Todos; modera Fede", "Mesa", "Recuerdos de chicos, Papá Noel y cómo la vivimos de grandes, con hijos.", "—", False),
    ("22:10", "5'", "Intervalo: llega la comida", "Producción", "Mesa", "Entran la pizza y las empanadas.", "Zócalos sponsor Tostado Café Club y Masherr.", True),
    ("22:15", "30'", "Juegos del día", "Guido · el Mago y todos", "Mesa", "Juego de Harry Potter y amigo invisible.", "—", False),
    ("22:45", "7'", "Stand up: sketch Harry", "Guido y Nico (Cuervo)", "Live set", "Sketch de Guido y Nico «Cuervo» Lahargou.", "—", False),
    ("22:52", "8'", "Brindis, anuncio y cierre", "Todos · Fede y Guido", "Mesa", "Brindis con sidra, anuncio de Monami para el 27/12 y créditos navideños.", "—", False),
]

BARRA = [("Apertura", "21:00 · 20'", 20, ""), ("Columna y reel", "21:20 · 25'", 25, ""), ("Tema: la Navidad", "21:45 · 25'", 25, ""),
         ("Comida", "22:10", 5, "s"), ("Juegos", "22:15 · 30'", 30, ""), ("Stand up", "22:45", 7, "c"), ("Brindis y cierre", "22:52", 8, "")]

# Marcas: [[Z·X]] = tecla de la consola de zócalos, [[B·X]] = Shift + tecla en la consola del vivo, {{texto}} = pendiente
GUION = [
    ("Bloque 1 · Apertura", "21:00 a 21:20 · 20 minutos", "apertura", [
        ("20:58", "2'", "Previa", "", "Deco navideña en el estudio y gorritos para todos.", "Consola: estilo Navidad y mosca Navidad puestos · [[B·2]] intro en loop", "[[B·1]] canción oficial", "Transmisión iniciada en YouTube, Kick y Twitch. Aviso de 30 segundos al sketch.", ""),
        ("21:00", "5'", "Sketch: la cartita a Papá Noel", "Juan y Diego", "Juan es Papá Noel y Diego es Jorgito.", "General del sketch → plano de cada personaje", "[[Z·Q]] sketch · micrófonos {{de mano o de mesa, definir con Larry}}", "Al cierre: Larry: ba-dum-tss y aplausos. Pie: Fede da la bienvenida.", ""),
        ("21:05", "3'", "Presentación y qué es Tercer Tiempo", "Fede", "Bienvenida al especial de Navidad y el significado de Tercer Tiempo.", "Plano de Fede", "[[Z·W]] bienvenida · bajar la canción de a poco", "Ideas guía, no texto leído. Pie: «A ver cómo llegó cada uno».", ""),
        ("21:08", "12'", "El equipo y la semana de cada uno", "Todos", "Unos 2' por integrante: cómo llega y qué le pasó en la semana.", "Plano del que habla y general de mesa", "[[Z·1]] a [[Z·6]] nombre e Instagram de cada uno", "Aviso a los 10'. Pie de Fede a la columna deportiva.", ""),
    ]),
    ("Bloque 2 · Columna deportiva y reel · Diego, Juan y Nico «Cuervo» Lahargou", "21:20 a 21:45 · 25 minutos", "deportiva", [
        ("21:20", "1'", "Entrada de la columna", "Diego y Juan", "", "Plano de dos", "Larry: corneta · [[Z·E]] columna deportiva", "", ""),
        ("21:21", "7'", "Partido despedida de Carlos Tevez", "", "Lo que dejó la despedida de Tevez.", "Fotos fijas {{solo con permiso}}", "[[Z·R]] despedida de Tevez", "Fecha, resultado e invitados del partido: {{a cargar por Diego y Juan}}. Sin imágenes de la transmisión oficial.", ""),
        ("21:28", "7'", "Final de la Copa Argentina: River vs Belgrano", "", "Resumen de la final del sábado 19.30 y la posible triple final con Boca.", "Placa con el resultado {{a cargar el sábado}}", "[[Z·T]] final de la Copa Argentina", "Resultado y figura: {{cargar el sábado al terminar}}. Qué sería la triple final con Boca: {{confirmar con Diego y Juan}}.", ""),
        ("21:35", "10'", "Analizando el reel: especial navideño", "Nico «Cuervo» Lahargou", "Participan todos.", "Reel 1 [[B·A]] · Reel 2 [[B·S]] · Reel 3 [[B·D]] · Reel 4 [[B·F]] · Reel 5 [[B·G]] · Reel 6 [[B·H]] · Reel 7 [[B·J]] · Reel 8 [[B·K]] · Reel 9 [[B·L]] · Reel 10 [[B·Z]] · Reel 11 [[B·X]]", "[[Z·Y]] analizando el reel · Larry: grillos o ba-dum-tss", "Reacciones de la mesa y del chat después de cada reel. Cada reel queda congelado al terminar hasta el siguiente.", ""),
    ]),
    ("Bloque 3 · Tema principal e intervalo · Todos", "21:45 a 22:15 · tema 25' e intervalo 5'", "tema", [
        ("21:45", "2'", "Entrada del tema", "Fede", "La Navidad.", "General de mesa", "[[Z·U]] tema principal", "", ""),
        ("21:47", "21'", "La Navidad", "Todos", "Cómo te preparabas para las fiestas de chico, cómo te enteraste de que Papá Noel no existía, recuerdos y reflexiones, cómo la vemos ahora de grandes, con hijos.", "Orador, reacciones y general", "Micrófonos de mesa · comentarios del chat con el cartel de la consola", "Fede modera y reparte la palabra. Si prende, se estira hasta las 22:08.", ""),
        ("22:08", "2'", "Cierre del tema", "", "", "General de mesa", "[[Z·U]] fuera", "Pie: «Llega la comida, ya volvemos».", ""),
        ("22:10", "5'", "Intervalo: llega la comida", "Producción", "Entran la pizza y las empanadas.", "[[B·2]] intro en loop o general de la mesa", "[[B·1]] canción oficial · [[Z·I]] zócalo sponsor Tostado · [[Z·O]] zócalo sponsor Masherr · [[Z·P]] zócalo del sorteo · [[B·9]] placa animada del sorteo", "Zócalo sponsor de Tostado Café Club (Av. Cabildo 2700 · esq. Pedro Rivera), el mismo de siempre. Nuevo: sorteo navideño de Masherr, un kit de herramientas. Se participa en Instagram: seguir a @tercertiempo.nx, @masherrferreteria y @nexo.studios.ar, comentar y compartir la publicación. El ganador se anuncia en el vivo ({{qué domingo}}). Se vuelve a las 22:15.", "sep"),
    ]),
    ("Bloque 4 · Juegos, stand up y cierre", "22:15 a 23:00 · 45 minutos", "juego", [
        ("22:15", "15'", "Juego del día: Harry Potter", "Guido", "El Trofeo de los Tres Vagos: 3 equipos (Fede y Mica · Nico y Diego · Juan y Papagol), 12 preguntas, 20 segundos por participante.", "Plano de los participantes · pregunta en pantalla desde el panel del juego", "[[Z·A]] juego · panel del juego: marcador, preguntas, respuesta y reloj con corneta", "Al terminar el reloj suena la corneta desde la consola. Puntaje manual si hace falta.", ""),
        ("22:30", "15'", "Amigo invisible", "El Mago y todos", "Cada uno abre su regalo y dice quién se lo hizo.", "Plano del que abre y del que regala", "[[Z·S]] amigo invisible · Larry: redoble antes de cada regalo · aplausos", "El Mago participa: {{quién cubre la operación}} mientras abre su regalo.", ""),
        ("22:45", "7'", "Stand up: sketch Harry", "Guido y Nico (Cuervo)", "", "Live set · plano de dos", "[[Z·D]] stand up · Larry: ba-dum-tss · aplausos", "Micrófono de mano.", ""),
        ("22:52", "3'", "Brindis con sidra", "Todos", "", "General de mesa", "Larry: cuenta 3-2-1 · [[Z·F]] brindis · [[Z·G]] ¡Feliz Navidad!", "Sidra y copas listas a las 22:45.", ""),
        ("22:55", "3'", "Anuncio: Monami en el cierre del año", "Fede", "Monami, banda de cumbia, toca en vivo en el estudio en el programa de cierre del año: domingo 27/12 a las 21 h.", "Plano de Fede → video anuncio de Monami (0:50)", "Larry: redoble · [[B·8]] video de Monami · [[Z·H]] Monami · [[Z·J]] próximo programa 27/12", "Fede presenta y tira el video. Confirmado: Monami toca en vivo en el estudio el 27/12.", ""),
        ("22:58", "2'", "Despedida y créditos navideños", "Fede y Guido", "", "Créditos navideños a pantalla completa", "Consola: créditos Navidad, o [[B·6]] video de créditos · [[B·1]] canción oficial", "Finalizar la transmisión y verificar la grabación a las 23:00.", ""),
    ]),
]

FUENTES_DEP = []
FUENTES_AV = []

TEMAS = [
    ("Tema principal · participan todos", "La Navidad", "Cómo te preparabas para las fiestas de chico, cómo te enteraste de que Papá Noel no existía, recuerdos y reflexiones, cómo la vemos ahora de grandes y con hijos.", "¿Cómo te enteraste de que Papá Noel no existía?"),
    ("Para estirar el debate", "Preguntas de repuesto", "¿El mejor y el peor regalo que recibiste? ¿Quién se disfrazaba de Papá Noel en tu familia? ¿Qué tradición seguís hoy? ¿Qué les contás a tus hijos?", ""),
    ("Chat", "Las historias del público", "Se le pide al chat que cuente cómo se enteró de lo de Papá Noel. Las mejores salen al aire con el cartel «Desde el chat» de la consola.", ""),
]
RONDAS = [
    ("Apertura · 21:00", "Sketch: la cartita", "Juan es Papá Noel y Diego es Jorgito. Vestuario: disfraz de Papá Noel."),
    ("Juegos · 22:15", "Harry Potter y amigo invisible", "Guido conduce El Trofeo de los Tres Vagos (temática Harry Potter): 3 equipos, 12 preguntas y 20 segundos por participante. Después, amigo invisible con el Mago y todos."),
    ("Stand up · 22:45", "Sketch Harry", "Guido y Nico «Cuervo» Lahargou en el live set, con micrófono de mano."),
]
AVISOS = [
    ("Marcas", "En pantalla va «Harry Potter» como texto, sin logos oficiales de la saga.", True),
    ("Derechos", "Reel, videos y música de terceros se muestran con crédito y sin audio con derechos: YouTube puede silenciar el vivo.", True),
    ("Comida", "Intervalo de 5' a las 22:10: pizza y empanadas, con el zócalo sponsor de Tostado Café Club (Av. Cabildo 2700).", False),
    ("Clip", "El sketch de apertura y el amigo invisible son los clips más probables: grabar aparte la cámara general.", False),
]

CODIGOS = [
    ("Consola · zócalos", [("Z·Q", "Sketch: la cartita"), ("Z·W", "Bienvenida de Navidad"), ("Z·1–6", "Integrantes"), ("Z·E", "Columna deportiva"), ("Z·R", "Despedida de Tevez"), ("Z·T", "Final Copa Argentina"), ("Z·Y", "Analizando el reel"), ("Z·U", "Tema: la Navidad"), ("Z·I", "Sponsor Tostado (intervalo)"), ("Z·O", "Sponsor Masherr (intervalo)"), ("Z·P", "Sorteo navideño Masherr")]),
    ("Consola · cierre", [("Z·A", "Juego: El Trofeo de los Tres Vagos"), ("Z·S", "Amigo invisible"), ("Z·D", "Stand up: sketch Harry"), ("Z·F", "Brindis con sidra"), ("Z·G", "¡Feliz Navidad!"), ("Z·H", "Monami · 27/12"), ("Z·J", "Próximo programa 27/12"), ("Estilo", "Navidad · mosca Navidad")]),
    ("Shift + tecla · música y video", [("B·1", "Canción oficial"), ("B·2", "Intro en loop"), ("B·6", "Créditos navideños"), ("B·7", "Créditos fin de año (27/12)"), ("B·A–X", "Reel 1 a Reel 11"), ("B·8", "Video anuncio Monami"), ("B·9", "Placa animada del sorteo navideño"), ("⇧Esc", "Corta sonido y video")]),
    ("Efectos de sonido · Larry", [("Larry", "Corneta, redoble, ba-dum-tss, correcto, error, suspenso, aplausos, grillos y cuenta 3-2-1"), ("Botonera", "De Larry, aparte {{a armar}}")]),
]

ROLES = [
    ("Producción integral", "Fabricio Ortega y equipo de Tercer Tiempo", "Escaleta, tiempos, avisos a la conducción, piso, comida y sidra.", ""),
    ("Operación técnica", "Néstor «el Mago»", "vMix, cámaras, consola del vivo (zócalos, música, videos y reels) y grabación. Participa del amigo invisible.", ""),
    ("Sonido", "Larry", "Micrófonos de mesa y de mano, retorno, niveles de videos y efectos de sonido (botonera propia).", ""),
    ("Cobertura de operación en el amigo invisible", "{{A confirmar}}", "Mientras el Mago abre su regalo.", "pend"),
]

SEMANA = [
    ("Jue 17/12", "Guion técnico; zócalos, música, reels y escaleta en la consola del vivo", "Producción integral"),
    ("Vie 18/12 · 21:00", "Mecánica del juego de Harry Potter y lo que necesita en pantalla", "Guido"),
    ("Vie 18/12 · 21:00", "Probar los 11 reels en la consola con audio a vMix", "Mago"),
    ("Sáb 19/12 · 22:00", "Resultado de la final River vs Belgrano y datos de la despedida de Tevez", "Diego y Juan"),
    ("Sáb 19/12", "Disfraz de Papá Noel, gorritos, deco del estudio y regalos del amigo invisible", "Juan y todos"),
    ("Dom 20/12 · 18:00", "Sidra, copas y pedido de comida para las 22:10", "Producción integral"),
]
RELOJ = [("18:30", "Llegan Néstor y Larry"), ("19:00", "Deco navideña en el estudio"), ("19:30", "vMix con la consola del vivo"),
         ("20:00", "Prueba de micrófonos de mesa y de mano"), ("20:15", "Consola en estilo Navidad, con la mosca"), ("20:30", "Todos en posición, con gorritos y vestuario del sketch"),
         ("20:45", "Repaso de escaleta y pies"), ("20:55", "Transmisión iniciada con la intro en loop"), ("21:00", "Aire")]
CONTINGENCIAS = ["Se cae la consola en vMix: recargar el input o usar el link 🔗 vMix del zócalo.",
                 "Se atrasa el programa: se recorta el tema principal; el intervalo de las 22:10 no se mueve porque llega la comida.",
                 "Se demora la comida: el intervalo va igual y se come durante el juego.",
                 "Falla el video de créditos: créditos navideños desde la consola."]
PENDIENTES = [              "Resultado de la final, datos de la despedida de Tevez y qué sería la triple final con Boca (Diego y Juan).",
              "Quién cubre la operación mientras el Mago abre su regalo.",
              "Micrófonos del sketch de apertura.", "Sorteo navideño de Masherr: qué domingo se anuncia el ganador."]
DESPUES = ["Domingo 23:05: anotar pico y promedio de conectados.",
           "Lunes: clips del sketch de apertura, el amigo invisible y el brindis.",
           "Lunes: anunciar en redes a Monami para el 27/12."]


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


# ================================================================ HORIZONTAL
def horizontal():
    css = BASE_CSS + PORTADA_CSS + pagina_margenes("Guion técnico · Domingo 20.12.2026 · Especial de Navidad · 21 a 23 h", "A4 landscape", "17mm 13mm 14mm", "6mm", "4mm", "6.2pt") + """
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
    h.append(f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Tercer Tiempo · Guion técnico 20/12 · Horizontal</title>
<link href="../fonts/local.css" rel="stylesheet"><style>{css}</style></head><body>""")
    h.append(f"""<div class="portada">
  <img class="tt" src="../img/tt-logo.png" alt="Tercer Tiempo"><img class="nexo" src="../img/nexo-studios.png" alt="Nexo Studios">
  <div class="serie">Guion técnico y escaleta<br>Especial de Navidad</div>
  <h1><span>Domingo</span><span class="h">20 de</span><span class="v">diciembre.</span></h1>
  <div class="big">21:00</div>
  <div class="ficha"><div>Aire<b>21 a 23 h · YouTube, Kick y Twitch</b></div><div>Duración<b>120 minutos</b></div><div>Producción integral<b>Fabricio Ortega y equipo TT</b></div><div>Operación<b>Néstor · Larry</b></div></div>
</div>""")
    # Estructura
    barra = "".join(f'<div class="{c}" style="flex:{f}">{n}{f"<small>{s}</small>" if s else ""}</div>' for n, s, f, c in BARRA)
    filas = "".join(
        f'<tr class="{"sep" if corte else ""}"><td class="h">{hh}<small>{d}</small></td><td class="t"><b>{fmt(m)}</b></td><td>{fmt(r)}</td><td>{fmt(sec)}</td><td>{fmt(q)}</td><td>{fmt(sp)}</td></tr>'
        for hh, d, m, r, sec, q, sp, corte in ESTRUCTURA)
    h.append(f"""<section><div class="top"><div><div class="kick">01 · Estructura del programa</div><h2>Especial<br><span class="h">de Navidad.</span></h2></div>
<p>Deco navideña en el estudio y gorritos para todos. Siete momentos en dos horas, con un intervalo de 5 minutos a las 22:10 para que entre la comida. Los horarios son estimados y se ajustan en el ensayo.</p></div>
<div class="barra">{barra}</div><div class="escala"><span>21:00</span><span>21:30</span><span>22:00</span><span>22:30</span><span>23:00</span></div>
<table><thead><tr><th style="width:9%">Hora</th><th style="width:18%">Momento</th><th style="width:15%">Responsable</th><th style="width:10%">Sector</th><th style="width:30%">Qué pasa</th><th>Lugar para sponsor</th></tr></thead><tbody>{filas}</tbody></table>
<div class="nota">Regla de dirección: si el tema prende, se estira hasta las 22:08; el intervalo de las 22:10 no se corre porque llega la comida. El cierre anuncia a Monami para el programa de cierre del año (27/12) y pasan los créditos navideños.</div></section>""")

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

    h.append(f"""<section class="g"><div class="top"><div><div class="kick">02 · Guion técnico · 21:00 a 21:45</div><h2>Apertura, columna<br><span class="h">y reel.</span></h2></div>
<p>Arranca con el sketch de la cartita a Papá Noel. La columna llega un día después de la final de la Copa Argentina: los datos se cargan el sábado a la noche y no se improvisan.</p></div>
{tabla(GUION[0:2])}</section>""")
    h.append(f"""<section class="g"><div class="top"><div><div class="kick">03 · Guion técnico · 21:45 a 22:15</div><h2>Tema principal<br><span class="h">e intervalo.</span></h2></div>
<p>La Navidad, con todos en la mesa. A las 22:10 se corta 5 minutos para que entre la comida (pizza y empanadas), con el zócalo sponsor de Tostado.</p></div>
{tabla(GUION[2:3])}</section>""")
    h.append(f"""<section class="g"><div class="top"><div><div class="kick">04 · Guion técnico · 22:15 a 23:00</div><h2>Juegos, stand up<br><span class="h">y brindis.</span></h2></div>
<p>Juego de Harry Potter con Guido, amigo invisible con el Mago, el sketch Harry de Guido y Nico «Cuervo» Lahargou, brindis con sidra y el anuncio de Monami para el cierre del año.</p></div>
{tabla(GUION[3:])}</section>""")
    temas = "".join(f'<div class="card{" n" if i == 0 else ""}"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p>{f"<p><b>Pregunta:</b> {q}</p>" if q else ""}</div>' for i, (k, t, d, q) in enumerate(TEMAS))
    rondas = "".join(f'<div class="card"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in RONDAS)
    avisos = "".join(f'<div class="card{" a" if a else ""}"><div class="k">{k}</div><p>{d}</p></div>' for k, d, a in AVISOS)
    h.append(f"""<section><div class="top"><div><div class="kick">05 · Contenidos del domingo</div><h2>Tema principal<br><span class="h">y sketches.</span></h2></div>
<p>El tema es la Navidad y participan todos. Los sketches los hacen Juan y Diego en la apertura, y Guido y Nico «Cuervo» Lahargou en el stand up.</p></div>
<h3>Tema principal: <em>la Navidad</em></h3><div class="grid3">{temas}</div>
<h3>Sketches y <em>juegos</em></h3><div class="grid3">{rondas}</div>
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
    css = BASE_CSS + PORTADA_CSS + pagina_margenes("Domingo 20.12 · Navidad", "108mm 192mm", "15mm 7mm 12mm", "5mm", "3mm", "5pt") + """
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
    h = [f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Tercer Tiempo · Guion técnico 20/12 · Celular</title>
<link href="../fonts/local.css" rel="stylesheet"><style>{css}</style></head><body>"""]
    h.append("""<div class="portada"><img class="tt" src="../img/tt-logo.png" alt="Tercer Tiempo"><img class="nexo" src="../img/nexo-studios.png" alt="Nexo Studios">
<div class="serie">Guion técnico y escaleta<br>Especial de Navidad</div>
<h1><span>Domingo</span><span class="h">20 de</span><span class="v">diciembre.</span></h1>
<div class="big">21:00</div>
<div class="ficha"><div>Aire<b>21 a 23 h · YouTube, Kick y Twitch</b></div><div>Duración<b>120 minutos</b></div><div>Producción integral<b>Fabricio Ortega y equipo TT</b></div><div>Operación<b>Néstor · Larry</b></div></div></div>""")
    items = "".join(
        f'<div class="it{" s" if corte else ""}"><div class="hh">{hh}<small>{d}</small></div><b>{fmt(m)}</b>'
        + ("" if corte else f'<div class="q">{fmt(r)} · {fmt(sec)}</div><p>{fmt(q)}</p><div class="sp">Sponsor: {fmt(sp)}</div>') + "</div>"
        for hh, d, m, r, sec, q, sp, corte in ESTRUCTURA)
    h.append(f"""<section><div class="kick">01 · Estructura</div><h2>Especial<br><span class="h">de Navidad.</span></h2>
<p class="lead">Deco navideña y gorritos. Siete momentos en dos horas; horarios estimados.</p>
<div class="nota" style="margin:0 0 4mm">Si el tema prende, se estira hasta las 22:08. El intervalo de las 22:10 no se corre: llega la comida. Cierre con Monami (27/12) y créditos navideños.</div>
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
<p class="lead">La Navidad, participan todos. Disparador, preguntas de repuesto y el chat.</p>{temas}</section>""")
    rondas = "".join(f'<div class="card"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in RONDAS)
    avisos = "".join(f'<div class="card{" a" if a else ""}"><div class="k">{k}</div><p>{d}</p></div>' for k, d, a in AVISOS)
    h.append(f"""<section><div class="kick">09 · A definir</div><h2>Sketches<br><span class="h">y juegos.</span></h2>
<p class="lead">Sketch de apertura, juego de Harry Potter, amigo invisible y stand up.</p>{rondas}{avisos}</section>""")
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
    (AQUI / "guion-20-12-horizontal.html").write_text(horizontal(), encoding="utf-8")
    (AQUI / "guion-20-12-celular.html").write_text(celular(), encoding="utf-8")
    print("ok")
