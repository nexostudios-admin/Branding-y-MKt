"""Genera el guion técnico del domingo 13/12 en dos formatos, fondo blanco:
- guion-13-12-horizontal.html  (A4 horizontal, para control y piso)
- guion-13-12-celular.html     (9:16, para leer en el celular)
Un solo contenido (abajo) alimenta los dos, así nunca se desfasan.
Render: node pilotos/render.js <html> <pdf>
"""
from pathlib import Path

AQUI = Path(__file__).parent

EQUIPO = "Producción integral · Fabricio Ortega y equipo de Tercer Tiempo"

ESTRUCTURA = [
    # hora, dur, momento, responsable, sector, qué pasa, sponsor, es_corte
    ("21:00", "25'", "Apertura", "Guido, Fede y los seis", "Live set y mesa", "Stand-up, qué es Tercer Tiempo y la semana de cada uno.", "Logo en la placa de apertura y mosca durante las dos horas.", False),
    ("21:25", "2'", "Pase comercial 1", "Conducción", "Mesa", "Mención o pieza.", "La Ronda y La Mesa Visitante.", True),
    ("21:27", "25'", "Columna deportiva", "Diego y Juan", "Mesa", "Lo que dejó la fecha o el torneo, con datos confirmados.", "Sponsor de sección.", False),
    ("21:52", "26'", "Tema principal", "Los seis; modera Fede", "Mesa", "El amor: cómo lo vive el hombre, el enamoramiento y las relaciones. Lo trae Ezequiel; participan todos.", "«El tema lo trae…»: la marca propone la pregunta.", False),
    ("22:18", "2'", "Pase comercial 2", "Conducción", "Mesa", "Mención o pieza.", "La Ronda y La Mesa Visitante.", True),
    ("22:20", "10'", "Video promocional Avengers", "Producción", "Pantalla", "Se corta la mesa y pasa el video por pantalla.", "—", True),
    ("22:30", "30'", "Juego del día: Avengers", "Nico «Cuervo» y Diego", "Mesa", "Trivia de 30 preguntas con placas, cada uno con la máscara de su personaje. Cierra con podio y despedida.", "El premio o la prenda los pone la marca.", False),
]

BARRA = [("Apertura", "21:00 · 25'", 25, ""), ("S", "", 2, "s"), ("Columna deportiva", "21:27 · 25'", 25, ""),
         ("Tema principal", "21:52 · 26'", 26, ""), ("S", "", 2, "s"), ("Video", "22:20 · 10'", 10, "c"),
         ("Juego Avengers", "22:30 · 30'", 30, "")]

# Bloques del guion. Cada fila: hora, dur, título, quién, descripción, video, audio, producción, tipo
# Marcas en el texto: [[X]] = código vMix, {{texto}} = pendiente de confirmar
P = "pend"
GUION = [
    ("Bloque 1 · Apertura", "21:00 a 21:25 · 25 minutos", "apertura", [
        ("21:00", "2'", "Cortina de apertura", "", "", "[[V01]] cabecera TT · placa con mosca del sponsor", "Audio de cortina · [[Z01]] Tercer Tiempo", "Confirmar salida al aire. Aviso de 30 segundos a Guido.", ""),
        ("21:02", "7'", "Stand-up", "Guido", "Monólogo de arranque de Guido. {{Invitado a confirmar}}: si viene, Guido lo presenta y comparten los últimos 3'.", "Sector live set · plano medio de Guido", "Micrófono de mano (Larry) · [[Z02]] Stand-up · Guido Arrellano", "Si no hay invitado, Guido hace los 7' solo. Aviso a 1'. Pie: «Y ahora sí, a la mesa».", ""),
        ("21:09", "4'", "Qué es Tercer Tiempo", "Fede", "La charla de después: del partido, del laburo, de la reunión. Arranque de temporada.", "Cámara general de mesa → plano de Fede", "Micrófonos de mesa · [[Z03]] Fede Aguirre · Conduce", "Ideas guía, no texto leído. Pie: «A ver cómo llegó cada uno».", ""),
        ("21:13", "12'", "La semana de cada uno", "Todos", "Unos 2' por integrante: cómo llega y qué le pasó en la semana.", "Néstor alterna plano del orador y general de mesa", "Larry abre el micrófono de quien habla · [[Z04]] nombre y @ de cada uno", "Los zócalos siguen el orden de la ronda ({{a confirmar}}). Aviso a los 10'. Pie de Fede: «Y la semana tuvo final».", ""),
        ("21:25", "2'", "Pase comercial 1", "", "", "[[S01]] pieza o mención en cámara", "Audio de la pieza o de la mesa · [[Z09]] @ del sponsor", "Texto aprobado por la marca. Sin sponsor confirmado: promo del foro de historias ([[V02]]).", "sep"),
    ]),
    ("Bloque 2 · Columna deportiva · Diego y Juan", "21:27 a 21:52 · 25 minutos", "deportiva", [
        ("21:27", "2'", "Entrada de la columna", "", "", "[[V03]] separador · [[G01]] Columna deportiva", "Audio del separador · [[Z05]] Columna deportiva · Diego Ojeda y Juan Carnez", "Diego y Juan en plano de dos.", ""),
        ("21:29", "8'", "La final del Clausura", "", "River y Rosario Central jugaron el sábado 12/12 a las 19 h en el Estadio Único de La Plata. Resultado, figura, polémica y reacción de la mesa.", "[[G02]] placa con el resultado · fotos fijas", "Micrófonos de mesa · [[Z05]]", "Resultado cargado el sábado al terminar el partido. No pasar imágenes de la transmisión oficial sin derechos: se describe y se muestra la placa.", ""),
        ("21:37", "6'", "Clasificación a las copas", "", "Quiénes quedaron para la Libertadores y la Sudamericana 2027 y quién quedó afuera.", "[[G03]] tabla de clasificados", "Micrófonos de mesa", "Diego y Juan entregan la lista el sábado después de la final, con fuente oficial. {{Datos a cargar}}.", ""),
        ("21:43", "4'", "Lo que queda por jugar", "", "Copas pendientes. El campeón del Clausura juega el Trofeo de Campeones con Belgrano.", "[[G04]] placa «Lo que queda»", "Micrófonos de mesa", "Fecha y sede del Trofeo de Campeones: {{confirmar con la Liga}}. El calendario de agosto decía sábado 19/12, en Córdoba.", ""),
        ("21:47", "4'", "Ascensos y descensos", "", "B Nacional: Godoy Cruz ya subió; el segundo ascenso es Colón vs Deportivo Madryn. Quiénes bajan de la Liga.", "[[G09]] placa «Suben y bajan»", "Micrófonos de mesa", "AFA: ida el dom 13/12 20 h, {{confirmar}}. Descensos: {{datos a cargar}} por Diego y Juan.", ""),
        ("21:51", "1'", "Cierre de la columna", "", "", "General de mesa", "[[Z05]] fuera", "Aviso de 2' y de 30\". Pie de Fede al tema principal.", ""),
    ]),
    ("Bloque 3 · Tema principal · Los seis", "21:52 a 22:30 · tema 26', pase 2 y video", "tema", [
        ("21:52", "2'", "Entrada del tema", "Ezequiel", "El amor en general: cómo lo toma el hombre, el enamoramiento, las relaciones. Ezequiel trae el tema.", "[[V02]] separador · [[G05]] título y pregunta", "[[Z06]] Tema principal · El amor · lo trae Ezequiel", "Tema confirmado.", ""),
        ("21:54", "3'", "Disparador", "Fede", "La pregunta de la noche y la primera respuesta.", "Plano de Fede → general", "Micrófonos de mesa", "Ezequiel abre con la pregunta; Fede modera. Contesta primero el que menos habló en el bloque 1.", ""),
        ("21:57", "13'", "Debate de la mesa", "", "Opiniones, anécdotas y cargadas.", "Néstor alterna orador, reacciones y general", "Micrófonos abiertos", "Si prende, se sostiene: se recorta la ventana flexible.", ""),
        ("22:10", "6'", "Ventana flexible · chat e historias", "", "Comentarios del chat y una historia del foro de Tercer Tiempo leída en la mesa.", "[[G08]] historia del foro en pantalla", "Micrófonos de mesa", "Producción elige del chat y del foro y se lo pasa a Fede.", ""),
        ("22:16", "2'", "Cierre del tema", "", "", "General de mesa", "[[Z06]] fuera", "Aviso de 2'. Pie: «Después del corte, los Avengers».", ""),
        ("22:18", "2'", "Pase comercial 2", "", "", "[[S02]] pieza o mención", "[[Z09]] @ del sponsor", "Texto aprobado por la marca. Sin sponsor: promo del foro ([[V02]]).", "sep"),
        ("22:20", "10'", "Video promocional Avengers", "", "Se corta la mesa y el video pasa por pantalla antes del juego.", "[[V09]] video promocional a pantalla completa", "Audio del video; micrófonos de mesa cerrados", "Mientras corre el video se reparten las máscaras, se acomoda la mesa y se carga [[G06]]. {{Confirmar archivo y duración}}: si dura menos de 10', placa [[G06]] hasta las 22:30. Si es el tráiler oficial, YouTube puede silenciar o bloquear el vivo: mejor una pieza propia o con permiso.", "sep"),
    ]),
    ("Bloque 4 · Juego del día: Avengers · Nico «Cuervo» y Diego", "22:30 a 23:00 · 30 minutos", "juego", [
        ("22:30", "2'", "Presentación de los personajes y reglas", "", "Avengers: Doomsday se estrena en cines de Argentina el miércoles 16/12. Cada uno entra con su máscara: Taipon es Thor, Cuervo es Hulk, Papá es Deadpool, Juan es Capitán América, Guido es Spider-Man y Fede es Pantera Negra. Reglas: 30 preguntas de cuatro opciones, en tres tandas de diez.", "Vuelta del video a la mesa · plano de cada personaje · [[G06]] reglas", "[[Z07]] Trivia Avengers · Nico «Cuervo» y Diego · [[Z04]] nombre y personaje", "Al aire: «se estrena este miércoles 16». Las máscaras tapan la boca: Larry sube los niveles de la mesa. Producción abre la partida en la web de trivia.", ""),
        ("22:32", "8'", "Preguntas 1 a 10", "", "Cuervo lee cada pregunta con su placa en pantalla; 20 segundos para responder y se revela la correcta. Unos 45 segundos por pregunta.", "[[G10]] placa de la pregunta (Pregunta_01 a 10) · plano de participantes", "Micrófonos de mesa", "Diego lanza y revela cada pregunta desde la conducción de la web. Néstor sigue el número de placa.", ""),
        ("22:40", "1'", "Tabla parcial", "", "", "[[G07]] tabla de puntaje", "Micrófonos de mesa", "Comentario rápido del que va primero.", ""),
        ("22:41", "8'", "Preguntas 11 a 20", "", "", "[[G10]] Pregunta_11 a 20 · plano de participantes", "Micrófonos de mesa", "Si vienen atrasados, bajar a 15 segundos por pregunta.", ""),
        ("22:49", "1'", "Tabla parcial", "", "", "[[G07]] tabla de puntaje", "Micrófonos de mesa", "", ""),
        ("22:50", "8'", "Preguntas 21 a 30", "", "Tanda final. Al terminar la 30, la web muestra el podio.", "[[G10]] Pregunta_21 a 30 · plano de participantes", "Micrófonos de mesa", "Cerrar las preguntas a las 22:58.", ""),
        ("22:58", "1'", "Podio y brindis", "Fede y Guido", "El ganador es el Vengador de la noche; el último paga la prenda {{a definir por Cuervo y Diego}}. Brindis corto.", "Plano del ganador → general con todos los personajes", "[[S03]] brindis con el producto · [[Z09]]", "Si no hay sponsor confirmado, brindis sin marca. Foto de los seis personajes para redes.", ""),
        ("22:59", "1'", "Despedida y aviso del próximo programa", "Fede y Guido", "Domingo 20/12 a las 21 h: edición especial de Navidad. Invitación a mandar historias al foro.", "General → [[V07]] cortina · placa final", "[[Z10]] redes y foro · Larry baja los micrófonos al entrar la cortina", "Finalizar la transmisión en YouTube y verificar la grabación a las 23:00.", ""),
    ]),
]

FUENTES_DEP = [("ESPN · Final del Clausura 2026: fecha y sede", "https://www.espn.com.ar/futbol/argentina/nota/_/id/17082321/la-final-del-torneo-clausura-2026-tiene-fecha-sede-confirmadas-futbol"),
               ("Bolavip · Día y horario de River vs. Rosario Central", "https://bolavip.com/ar/futbolargentino/dia-y-horario-confirmados-para-la-gran-final-del-torneo-clausura-2026-entre-river-y-rosario-central")]
FUENTES_AV = [("Aire de Santa Fe · Marvel confirmó que adelanta el estreno", "https://www.airedesantafe.com.ar/desde-el-sofa/marvel-confirmo-que-adelanta-el-estreno-avengers-doomsday-argentina-cuando-llega-los-cines-n678069"),
              ("Culturageek · Avengers: Doomsday se adelanta en la Argentina", "https://culturageek.com.ar/avengers-doomsday-nueva-sinopsis/"),
              ("Minuto Uno · adelanta su estreno", "https://www.minutouno.com/c6330439")]

TEMAS = [
    ("Tema confirmado · lo trae Ezequiel", "El amor", "El amor en general y cómo lo toma el hombre: el enamoramiento, las relaciones, cómo conociste a tu jermu y algo que te haya marcado. Participan todos.", "¿Cómo conociste a tu jermu?"),
    ("Para estirar el debate", "Preguntas de repuesto", "¿Qué te enamoró primero? ¿El hombre lo dice o se lo guarda? ¿Qué relación te marcó y por qué? ¿Qué consejo le darías al que recién arranca?", ""),
    ("Chat y foro", "Las historias del público", "Se pide al chat y al foro que manden cómo conocieron a su pareja. Producción elige una o dos historias para leer en la ventana flexible.", ""),
]
RONDAS = [
    ("Formato · 30 preguntas", "Trivia Avengers", "Treinta preguntas de cuatro opciones sobre la saga, cada una con su placa vertical Pregunta_01 a Pregunta_30. Tres tandas de diez con la tabla entre medio."),
    ("Cómo se responde", "Desde el celular", "Cada uno responde en la web de trivia con su personaje: 20 segundos por pregunta. La pantalla vertical de la web puede reemplazar a las placas."),
    ("Puntaje", "Acierto y rapidez", "100 puntos por respuesta correcta y hasta 50 más por rapidez. El que más suma es el Vengador de la noche."),
]
AVISOS = [
    ("Derechos", "El video de las 22:20 tiene que ser una pieza propia o con permiso: con el tráiler oficial, YouTube puede silenciar o bloquear el vivo. En el juego, frases leídas, fotos de la mesa y las máscaras.", True),
    ("Marcas", "En las placas va «Juego del día: Avengers» como texto, sin el logo de Marvel. Para un sponsor, «Noche de superhéroes».", True),
    ("Personajes", "Taipon: Thor · Cuervo: Hulk · Papá: Deadpool · Juan: Capitán América · Guido: Spider-Man · Fede: Pantera Negra. Cada uno consigue su máscara o algo que represente a su personaje.", False),
    ("Clip", "Las rondas 2 y final son el clip más probable del domingo: dejar grabada aparte la cámara general.", False),
]

CODIGOS = [
    ("Zócalos", [("Z01", "Tercer Tiempo · Domingos 21 h · YouTube"), ("Z02", "Stand-up · Guido Arrellano"), ("Z03", "Fede Aguirre · Conduce"), ("Z04", "Nombre y @ de cada integrante"), ("Z05", "Columna deportiva · Diego y Juan"), ("Z06", "Tema principal · El amor · lo trae Ezequiel"), ("Z07", "Juego del día · Avengers"), ("Z08", "Reserva"), ("Z09", "@ del sponsor"), ("Z10", "Redes y foro")]),
    ("Videos", [("V01", "Cabecera de apertura"), ("V02", "Separador TT y promo del foro"), ("V03", "Separador Columna deportiva"), ("V05", "Separador Juego del día"), ("V06", "Reserva"), ("V07", "Cortina de cierre y placa final"), ("V08", "Reserva"), ("V09", "Video promocional Avengers · 22:20")]),
    ("Gráficas", [("G01", "Título Columna deportiva"), ("G02", "Resultado de la final"), ("G03", "Clasificados a copas 2027"), ("G04", "Lo que queda por jugar"), ("G05", "El amor: título y pregunta"), ("G09", "Suben y bajan: ascensos y descensos"), ("G06", "Reglas del juego"), ("G07", "Tabla de puntaje"), ("G10", "Placas Pregunta_01 a 30"), ("G08", "Historia del foro")]),
    ("Sponsor", [("S01", "Pase 1 · 21:25 · 2'"), ("S02", "Pase 2 · 22:18 · 2'"), ("S03", "Brindis · 22:58"), ("Mosca", "Logo fijo las dos horas")]),
]

ROLES = [
    ("Producción integral", "Fabricio Ortega y equipo de Tercer Tiempo", "Escaleta, tiempos, avisos a la conducción, decisión de estirar o recortar, materiales y piso.", ""),
    ("Operación de vMix y cámara", "Néstor «el Mago»", "Carga de materiales, switcheo de cámaras, zócalos, gráficas, reproducción y grabación.", ""),
    ("Sonido", "Larry", "Los seis canales de mesa, el micrófono de mano del stand-up, retorno y niveles de videos.", ""),
    ("Gráficas y zócalos (diseño)", "{{A confirmar}}", "Placas G y zócalos Z terminados el domingo a las 16:00.", "pend"),
]

SEMANA = [
    ("Mié 9/12 · 21:00", "Ezequiel arma las preguntas del tema; se pide al foro y a redes que manden cómo conocieron a su pareja", "Ezequiel y producción integral"),
    ("Jue 10/12 · 21:00", "Mecánica del juego, frases y preguntas; orden de la ronda «La semana de cada uno»", "Nico «Cuervo» y Diego; producción integral"),
    ("Vie 11/12 · 18:00", "Texto y pases del sponsor", "Producción integral"),
    ("Sáb 12/12 · 23:00", "Resultado de la final, clasificados a copas y lo que queda, con fuente, para G02, G03 y G04", "Diego y Juan"),
    ("Dom 13/12 · 14:00", "Video promocional Avengers entregado en archivo local (V09), con duración confirmada", "Producción integral"),
    ("Dom 13/12 · 16:00", "Gráficas y zócalos terminados en la carpeta compartida", "Diseño de gráficas"),
]
RELOJ = [("18:30", "Llegan Néstor y Larry"), ("19:00", "Materiales completos en la carpeta"), ("19:30", "Néstor carga vMix, inputs y overlays"),
         ("20:00", "Larry prueba 6 canales y el micrófono de mano"), ("20:15", "Cámaras y grabación aislada"), ("20:30", "Los seis en posición; prueba con ellos"),
         ("20:45", "Repaso de escaleta y pies"), ("20:55", "Transmisión de YouTube iniciada con placa de espera"), ("21:00", "Aire")]
CONTINGENCIAS = ["Falla un video: volver a la mesa, silenciar el input y reintentar en vista previa.",
                 "Se atrasa el programa: se recorta la ventana flexible para que el video salga a las 22:20.",
                 "Falla el video de las 22:20: placa de espera [[G06]] y el juego arranca antes.",
                 "No hay sponsor confirmado: los pases se usan para la promo del foro y de las redes."]
PENDIENTES = ["Las 30 preguntas con su respuesta correcta, para la web de trivia; compartirla con Diego como Editor y los jugadores como Colaborador.","Que cada uno consiga su máscara o accesorio: Thor, Hulk, Deadpool, Capitán América, Spider-Man y Pantera Negra.", "Diego conduce el juego con Cuervo pero no tiene personaje: confirmar si juega.", "Video promocional Avengers: archivo, duración y si es pieza propia o tráiler oficial.",
              "Sponsor del domingo y pases comprometidos.",
              "Quién diseña gráficas y zócalos."]
DESPUES = ["Domingo 23:05: anotar pico y promedio de conectados en YouTube Studio.",
           "Lunes: corte de 6 clips como mínimo. Candidatos: stand-up, el tema del amor, la última pregunta de la trivia y la prenda.",
           "Lunes: foto de los seis personajes para redes."]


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
    css = BASE_CSS + PORTADA_CSS + pagina_margenes("Guion técnico · Domingo 13.12.2026 · 21:00 a 23:00 ART", "A4 landscape", "17mm 13mm 14mm", "6mm", "4mm", "6.2pt") + """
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
    h.append(f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Tercer Tiempo · Guion técnico 13/12 · Horizontal</title>
<link href="../fonts/local.css" rel="stylesheet"><style>{css}</style></head><body>""")
    h.append(f"""<div class="portada">
  <img class="tt" src="../img/tt-logo.png" alt="Tercer Tiempo"><img class="nexo" src="../img/nexo-studios.png" alt="Nexo Studios">
  <div class="serie">Propuesta de guion técnico y estructura<br>Temporada 26/27 · Episodio 01 de 20</div>
  <h1><span>Domingo</span><span class="h">13 de</span><span class="v">diciembre.</span></h1>
  <div class="big">21:00</div>
  <div class="ficha"><div>Aire<b>21 a 23 h ART · YouTube</b></div><div>Duración<b>120 minutos</b></div><div>Producción integral<b>Fabricio Ortega y equipo TT</b></div><div>Operación<b>Néstor · Larry</b></div></div>
</div>""")
    # Estructura
    barra = "".join(f'<div class="{c}" style="flex:{f}">{n}{f"<small>{s}</small>" if s else ""}</div>' for n, s, f, c in BARRA)
    filas = "".join(
        f'<tr class="{"sep" if corte else ""}"><td class="h">{hh}<small>{d}</small></td><td class="t"><b>{fmt(m)}</b></td><td>{fmt(r)}</td><td>{fmt(sec)}</td><td>{fmt(q)}</td><td>{fmt(sp)}</td></tr>'
        for hh, d, m, r, sec, q, sp, corte in ESTRUCTURA)
    h.append(f"""<section><div class="top"><div><div class="kick">01 · Estructura del programa</div><h2>Cuatro momentos,<br><span class="h">tres cortes, dos horas.</span></h2></div>
<p>Esta es la estructura fija de cada domingo. Cambian los temas y las secciones; el orden, los tiempos y los cortes comerciales se mantienen. Así la escaleta se escribe sola y el sponsor sabe siempre dónde está.</p></div>
<div class="barra">{barra}</div><div class="escala"><span>21:00</span><span>21:30</span><span>22:00</span><span>22:30</span><span>23:00</span></div>
<table><thead><tr><th style="width:9%">Hora</th><th style="width:18%">Momento</th><th style="width:15%">Responsable</th><th style="width:10%">Sector</th><th style="width:30%">Qué pasa</th><th>Lugar para sponsor</th></tr></thead><tbody>{filas}</tbody></table>
<div class="nota">Regla de dirección: si un tema prende, se estira dentro de su bloque, recortando la ventana flexible. El video sale a las 22:20 y el juego va de 22:30 a 23:00 sin cortes. El cierre anuncia la edición especial de Navidad del 20/12.</div></section>""")

    def tabla(bloques):
        out = ['<table><thead><tr><th style="width:8%">Hora</th><th style="width:27%">Contenido · conducción</th><th style="width:21%">Video · vMix</th><th style="width:20%">Audio · zócalo</th><th>Producción · pie</th></tr></thead><tbody>']
        for titulo, rango, _, filas in bloques:
            a, _, b2 = titulo.partition(" · ")
            out.append(f'<tr class="blq"><td colspan="5"><span>{fmt(titulo)}</span><small>{rango}</small></td></tr>')
            for hh, d, t, quien, desc, vid, aud, prod, tipo in filas:
                q = f"<i>{quien}</i>" if quien else ""
                out.append(f'<tr class="{tipo}"><td class="h">{hh}<small>{d}</small></td><td class="t"><b>{fmt(t)} {q}</b>{fmt(desc)}</td><td>{fmt(vid)}</td><td>{fmt(aud)}</td><td>{fmt(prod)}</td></tr>')
        out.append("</tbody></table>")
        return "".join(out)

    h.append(f"""<section class="g"><div class="top"><div><div class="kick">02 · Guion técnico · 21:00 a 21:52</div><h2>Apertura y<br><span class="h">columna deportiva.</span></h2></div>
<p>El domingo llega un día después de la final del Clausura. La columna deportiva es el plato fuerte de la primera hora: los datos se cargan el sábado a la noche y no se improvisan.</p></div>
{tabla(GUION[0:2])}<p class="fuente" style="margin-top:1.5mm">Fuentes: {fuentes(FUENTES_DEP)}</p></section>""")
    h.append(f"""<section class="g"><div class="top"><div><div class="kick">03 · Guion técnico · 21:52 a 22:30</div><h2>Tema<br><span class="h">principal.</span></h2></div>
<p>La segunda hora es la más de mesa: participan los seis. La ventana flexible de 6 minutos, con el chat y una historia del foro, es lo primero que se recorta si hay atraso.</p></div>
{tabla(GUION[2:3])}</section>""")
    h.append(f"""<section class="g"><div class="top"><div><div class="kick">04 · Guion técnico · 22:30 a 23:00</div><h2>Juego<br><span class="h">Avengers.</span></h2></div>
<p>El juego Avengers aprovecha el estreno de la semana y las máscaras Marvel. Es una trivia de 30 preguntas con placas verticales, y cada uno juega con la máscara de su personaje. Arranca a las 22:30, después del video, y llega hasta las 23:00 con resultado, brindis y despedida.</p></div>
{tabla(GUION[3:])}<p class="fuente" style="margin-top:1.5mm">Fuentes del estreno: {fuentes(FUENTES_AV)}</p></section>""")
    temas = "".join(f'<div class="card{" n" if i == 0 else ""}"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p>{f"<p><b>Pregunta:</b> {q}</p>" if q else ""}</div>' for i, (k, t, d, q) in enumerate(TEMAS))
    rondas = "".join(f'<div class="card"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in RONDAS)
    avisos = "".join(f'<div class="card{" a" if a else ""}"><div class="k">{k}</div><p>{d}</p></div>' for k, d, a in AVISOS)
    h.append(f"""<section><div class="top"><div><div class="kick">05 · Contenidos del domingo</div><h2>Tema principal<br><span class="h">y mecánica del juego.</span></h2></div>
<p>El tema principal está confirmado: el amor, y lo trae Ezequiel. El juego es una trivia de 30 preguntas que arman Nico «Cuervo» y Diego. Cada uno consigue la máscara o algo que represente a su personaje.</p></div>
<h3>Tema principal: <em>el amor</em></h3><div class="grid3">{temas}</div>
<h3>Formato del <em>juego Avengers</em></h3><div class="grid3">{rondas}</div>
<div class="grid4" style="margin-top:3mm">{avisos}</div></section>""")
    cods = "".join(f'<div class="card"><div class="k">{k}</div>' + "".join(f'<div><span class="cod">{c}</span>{fmt(d)}</div>' for c, d in lst) + "</div>" for k, lst in CODIGOS)
    roles = "".join(f'<tr><td><b>{r}</b></td><td class="{cl}"><b>{fmt(q)}</b></td><td>{fmt(d)}</td></tr>' for r, q, d, cl in ROLES)
    h.append(f"""<section><div class="top"><div><div class="kick">06 · Carga técnica y equipo</div><h2>Todo lo que entra<br><span class="h">en vMix.</span></h2></div>
<p>Los códigos siguen la convención del guion del 26/11: V para videos, G para gráficas, Z para zócalos y S para sponsor. Entrega: MP4 H.264 + AAC, placas PNG de 1920×1080, archivos nombrados por código.</p></div>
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
    css = BASE_CSS + PORTADA_CSS + pagina_margenes("Domingo 13.12 · 21 a 23 h", "108mm 192mm", "15mm 7mm 12mm", "5mm", "3mm", "5pt") + """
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
    h = [f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Tercer Tiempo · Guion técnico 13/12 · Celular</title>
<link href="../fonts/local.css" rel="stylesheet"><style>{css}</style></head><body>"""]
    h.append("""<div class="portada"><img class="tt" src="../img/tt-logo.png" alt="Tercer Tiempo"><img class="nexo" src="../img/nexo-studios.png" alt="Nexo Studios">
<div class="serie">Guion técnico y estructura<br>Temporada 26/27 · Episodio 01</div>
<h1><span>Domingo</span><span class="h">13 de</span><span class="v">diciembre.</span></h1>
<div class="big">21:00</div>
<div class="ficha"><div>Aire<b>21 a 23 h · YouTube</b></div><div>Duración<b>120 minutos</b></div><div>Producción integral<b>Fabricio Ortega y equipo TT</b></div><div>Operación<b>Néstor · Larry</b></div></div></div>""")
    items = "".join(
        f'<div class="it{" s" if corte else ""}"><div class="hh">{hh}<small>{d}</small></div><b>{fmt(m)}</b>'
        + ("" if corte else f'<div class="q">{fmt(r)} · {fmt(sec)}</div><p>{fmt(q)}</p><div class="sp">Sponsor: {fmt(sp)}</div>') + "</div>"
        for hh, d, m, r, sec, q, sp, corte in ESTRUCTURA)
    h.append(f"""<section><div class="kick">01 · Estructura</div><h2>Cuatro momentos,<br><span class="h">tres cortes.</span></h2>
<p class="lead">La estructura fija de cada domingo. Cambian los temas; el orden, los tiempos y los cortes comerciales se mantienen.</p>
<div class="nota" style="margin:0 0 4mm">Si un tema prende, se estira recortando la ventana flexible. A las 22:20 va el video y de 22:30 a 23:00 el juego, sin cortes. El cierre anuncia la edición especial de Navidad.</div>
<div class="tl">{items}</div></section>""")
    for i, (titulo, rango, _, filas) in enumerate(GUION):
        partes = [f'<section><div class="kick">0{2 + i} · Guion técnico</div>' if i in (0, 2, 3) else '<section class="flow">']
        partes.append(f'<div class="bloque"><div class="cab"><b>{fmt(titulo)}</b><span>{rango}</span></div>')
        for hh, d, t, quien, desc, vid, aud, prod, tipo in filas:
            partes.append(f'<div class="fila {tipo}"><div class="t"><b>{fmt(t)}</b><span class="hh">{hh}<small>{d}</small></span></div>'
                          + (f'<div class="q">{quien}</div>' if quien else "")
                          + (f'<div class="d">{fmt(desc)}</div>' if desc else "")
                          + f'<dl><dt>Video</dt><dd>{fmt(vid)}</dd><dt>Audio</dt><dd>{fmt(aud)}</dd><dt>Prod.</dt><dd>{fmt(prod)}</dd></dl></div>')
        partes.append("</div>")
        if i == 1:
            partes.append(f'<p class="fuente">Fuentes: {fuentes(FUENTES_DEP)}</p>')
        if i == 3:
            partes.append(f'<p class="fuente">Fuentes del estreno: {fuentes(FUENTES_AV)}</p>')
        partes.append("</section>")
        h.append("".join(partes))
    temas = "".join(f'<div class="card{" n" if j == 0 else ""}"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p>{f"<p><b>Pregunta:</b> {q}</p>" if q else ""}</div>' for j, (k, t, d, q) in enumerate(TEMAS))
    h.append(f"""<section><div class="kick">08 · Confirmado</div><h2>Tema<br><span class="h">principal.</span></h2>
<p class="lead">El amor, lo trae Ezequiel. Disparador, preguntas de repuesto y participación del público.</p>{temas}</section>""")
    rondas = "".join(f'<div class="card"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in RONDAS)
    avisos = "".join(f'<div class="card{" a" if a else ""}"><div class="k">{k}</div><p>{d}</p></div>' for k, d, a in AVISOS)
    h.append(f"""<section><div class="kick">09 · A definir</div><h2>Juego<br><span class="h">Avengers.</span></h2>
<p class="lead">Trivia de 30 preguntas con placas. La arman Nico «Cuervo» y Diego.</p>{rondas}{avisos}</section>""")
    roles = "".join(f'<div class="rol {cl}"><div class="r">{r}</div><b>{fmt(q)}</b><p>{fmt(d)}</p></div>' for r, q, d, cl in ROLES)
    h.append(f"""<section class="flow"><div class="kick">10 · Equipo</div><h2>Quién hace<br><span class="h">qué.</span></h2>{roles}</section>""")
    cods = "".join(f'<div class="card"><div class="k">{k}</div><div class="cod-l">' + "".join(f'<div><span class="cod">{c}</span>{fmt(d)}</div>' for c, d in lst) + "</div></div>" for k, lst in CODIGOS)
    h.append(f"""<section><div class="kick">11 · Carga técnica</div><h2>Todo lo que<br><span class="h">entra en vMix.</span></h2>
<p class="lead">V videos · G gráficas · Z zócalos · S sponsor. MP4 H.264 + AAC; placas PNG de 1920×1080.</p>{cods}</section>""")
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
    (AQUI / "guion-13-12-horizontal.html").write_text(horizontal(), encoding="utf-8")
    (AQUI / "guion-13-12-celular.html").write_text(celular(), encoding="utf-8")
    print("ok")
