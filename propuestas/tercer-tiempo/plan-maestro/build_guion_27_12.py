"""Genera el guion técnico del domingo 27/12 (Especial de Fin de Año) en dos formatos, fondo blanco:
- guion-27-12-horizontal.html  (A4 horizontal, para control y piso)
- guion-27-12-celular.html     (9:16, para leer en el celular)
Un solo contenido (abajo) alimenta los dos, así nunca se desfasan.
Render: node pilotos/render.js <html> <pdf>
"""
from pathlib import Path

AQUI = Path(__file__).parent

EQUIPO = "Producción integral · Fabricio Ortega y equipo de Tercer Tiempo"

ESTRUCTURA = [
    # hora, dur, momento, responsable, sector, qué pasa, sponsor, es_corte
    ("21:00", "15'", "Apertura", "Fede y todos", "Mesa", "Presentación del programa, qué es Tercer Tiempo y la semana de cada uno.", "Mosca de fin de año las dos horas.", False),
    ("21:15", "15'", "Analizando el reel: los mejores del año", "Nico «Cuervo» Lahargou {{confirmar}} · todos", "Mesa", "Repaso de los mejores reels del año.", "—", False),
    ("21:30", "20'", "Invitados: Birras León", "Fede y todos", "Mesa", "Los dueños de la tienda en la mesa: reaccionamos al reel viral de Wally y anticipamos el sorteo de las camisetas.", "Birras León, invitados y sponsor del sorteo.", False),
    ("21:50", "10'", "Receso", "Producción", "—", "Receso de 5 a 10 minutos.", "{{Sponsors: definir con Fabri}}", True),
    ("22:00", "10'", "Sorteo de las camisetas", "Fede y Birras León", "Mesa", "Sorteo en vivo de las camisetas de Boca y River y las bebidas.", "Birras León.", False),
    ("22:10", "25'", "Monami en vivo", "Monami y todos", "Live set y mesa", "Música y entrevista; la banda se suma al tema principal.", "—", False),
    ("22:35", "25'", "Cierre de año, brindis y cierra Monami", "Todos · Monami", "Mesa y live set", "Sueños cumplidos, proyectos para 2027 y el resumen del año de cada uno. El Negro Mati prepara los tragos clásicos de fin de año, brindis y cierre musical de Monami.", "Tragos El Negro.", False),
]

BARRA = [("Apertura", "21:00 · 15'", 15, ""), ("Reel del año", "21:15 · 15'", 15, ""), ("Birras León", "21:30 · 20'", 20, ""),
         ("Receso", "21:50", 10, "s"), ("Sorteo", "22:00", 10, "c"), ("Monami en vivo", "22:10 · 25'", 25, ""), ("Cierre y brindis", "22:35 · 25'", 25, "")]

# Marcas: [[Z·X]] = tecla de la consola de zócalos, [[B·X]] = Shift + tecla en la consola del vivo, {{texto}} = pendiente
GUION = [
    ("Bloque 1 · Apertura y reel del año", "21:00 a 21:30 · 30 minutos", "apertura", [
        ("20:58", "2'", "Previa", "", "Estudio listo para el especial de fin de año; Monami armado en el live set.", "Consola: estilo y mosca de fin de año · [[B·2]] intro en loop", "[[B·1]] canción oficial", "Transmisión iniciada en YouTube, Kick y Twitch. Aviso de 30 segundos a Fede.", ""),
        ("21:00", "3'", "Presentación y qué es Tercer Tiempo", "Fede", "Bienvenida al último programa del año y el significado de Tercer Tiempo.", "Plano de Fede", "[[Z·Q]] bienvenida · bajar la canción de a poco", "{{Speech: definir con Fabri}}. Pie: «A ver cómo llegó cada uno».", ""),
        ("21:03", "12'", "El equipo y la semana de cada uno", "Todos", "Unos 2' por integrante: cómo llega y qué le pasó en la semana.", "Plano del que habla y general de mesa", "[[Z·1]] a [[Z·6]] nombre e Instagram de cada uno", "Aviso a los 10'. Pie al reel del año.", ""),
        ("21:15", "15'", "Analizando el reel: los mejores del año", "Nico «Cuervo» Lahargou {{confirmar}}", "Participan todos.", "Reels 1 a 6 en orden: [[B·A]] [[B·S]] [[B·D]] [[B·F]] [[B·G]] [[B·H]] (con sonido)", "[[Z·W]] analizando el reel · Larry: grillos o ba-dum-tss", "Reacciones de la mesa y del chat después de cada reel. El reel 6 (pirotecnia) es fuerte: Néstor listo para cortarlo con ⇧Esc.", ""),
    ]),
    ("Bloque 2 · Invitados: Birras León", "21:30 a 21:50 · 20 minutos", "deportiva", [
        ("21:30", "3'", "Entran los invitados", "Fede", "Los dueños de Birras León se suman a la mesa.", "General de mesa → plano de los invitados", "[[Z·E]] invitados Birras León", "Nombres de los dueños: {{a confirmar}}. Micrófonos para los invitados: {{cuántos, con Larry}}.", ""),
        ("21:33", "12'", "Reaccionamos al reel viral de Wally", "Todos con Birras León", "", "[[B·J]] reel viral de Wally (15 s, con sonido)", "[[Z·R]] el reel viral de Wally", "Reacción de la mesa y los invitados. Es una pelea en un recital: Néstor listo para cortarlo con ⇧Esc.", ""),
        ("21:45", "5'", "Anticipamos el sorteo de las camisetas", "Fede y Birras León", "Camisetas de Boca y River y bebidas: BarbaRoja Luxury Pack, Fernet Branca 75 cl + vaso y Branca FeBra con 2 vasos.", "[[B·9]] placa animada del sorteo", "[[Z·T]] sorteo Birras León", "Cómo participar: seguir a @nexo.studios.ar, @birrasleon y @tercertiempo.nx, comentar y compartir la publicación. Pie: «Después del receso, sorteamos».", ""),
    ]),
    ("Bloque 3 · Receso, sorteo y Monami", "21:50 a 22:35 · 45 minutos", "tema", [
        ("21:50", "10'", "Receso (5 a 10 minutos)", "Producción", "", "[[B·2]] intro en loop o general de la mesa", "[[B·1]] canción oficial · [[Z·Y]] ya volvemos · zócalos sponsor {{cuáles: definir con Fabri}}", "Duración exacta y sponsors del receso: {{definir con Fabri}}. Se vuelve a las 22:00.", "sep"),
        ("22:00", "10'", "Sorteo de las camisetas", "Fede y Birras León", "Sorteo en vivo de las camisetas de Boca y River y las bebidas.", "Plano de los invitados · pantalla con el sorteo {{cómo se elige: app o comentarios}}", "[[Z·U]] sorteo en vivo · Larry: redoble antes de cada ganador · aplausos", "Cuántos ganadores y cómo se reparten los premios: {{a confirmar}}. Anunciar ganadores en redes después del vivo.", ""),
        ("22:10", "25'", "Monami en vivo", "Monami y todos", "Música y entrevista; la banda se suma al tema principal.", "Live set → mesa", "[[Z·I]] Monami en vivo", "Temas que tocan y orden: {{confirmar con Monami}}. Larry: mezcla de la banda en vivo.", ""),
    ]),
    ("Bloque 4 · Cierre de año y brindis", "22:35 a 23:00 · 25 minutos", "juego", [
        ("22:35", "10'", "Cierre de año", "Todos", "Sueños cumplidos, proyectos para 2027 y el resumen del año de cada uno.", "Orador, reacciones y general", "[[Z·O]] cierre del año", "Fede modera y reparte la palabra.", ""),
        ("22:45", "5'", "El Negro Mati y los tragos de fin de año", "Negro Mati · Fede", "Despide el año con Tercer Tiempo preparando los tragos clásicos de fin de año para el brindis.", "Plano de la barra → general", "[[Z·V]] El Negro Mati · [[Z·B]] Tragos El Negro: redes y pedidos", "Horario y lugar de la barra: {{confirmar con Fabri}}. Qué tragos prepara: {{confirmar con Mati}}.", ""),
        ("22:50", "3'", "Brindis", "Todos", "", "General de mesa", "Larry: cuenta 3-2-1 · [[Z·P]] ¡Feliz 2027!", "Se brinda con los tragos del Negro Mati. Copas listas a las 22:40.", ""),
        ("22:53", "7'", "Cierra Monami y despedida", "Monami · Fede", "Último tema de Monami y despedida del año.", "Live set → créditos fin de año a pantalla completa", "[[Z·N]] Monami cierra el año · [[Z·A]] próximo programa 3/1 · [[B·7]] créditos fin de año", "Finalizar la transmisión y verificar la grabación a las 23:00.", ""),
    ]),
]

FUENTES_DEP = []
FUENTES_AV = []

TEMAS = [
    ("Tema principal · con Monami", "Cierre de año", "Sueños cumplidos, proyectos para 2027 y el resumen del año de cada uno.", "¿Qué sueño cumpliste este año?"),
    ("Para estirar", "Preguntas de repuesto", "¿El mejor momento del programa en el año? ¿Qué te llevás de 2026? ¿Qué le pedís a 2027?", ""),
    ("Chat", "El año del público", "Se le pide al chat su mejor momento del año con Tercer Tiempo. Los mejores salen al aire con el cartel «Desde el chat» de la consola.", ""),
]
RONDAS = [
    ("Invitados · 21:30", "Birras León", "Los dueños de la tienda en la mesa: reacción al reel viral de Wally y anticipo del sorteo."),
    ("Sorteo · 22:00", "Camisetas y bebidas", "Camisetas de Boca y River, BarbaRoja Luxury Pack, Fernet Branca 75 cl + vaso y Branca FeBra con 2 vasos de colección."),
    ("Música · 22:10 y 22:53", "Monami en vivo", "Música y entrevista; se suman al tema principal y cierran el año en vivo."),
    ("Brindis · 22:45", "Tragos El Negro", "El Negro Mati prepara los tragos clásicos de fin de año · @tragoselnegro · pedidos 11 3554-0347."),
]
AVISOS = [
    ("Definir con Fabri", "Sponsors, tiempos y speech del programa.", True),
    ("Derechos", "Reels, videos y música de terceros se muestran con crédito y sin audio con derechos: YouTube puede silenciar el vivo. La música de Monami es en vivo.", True),
    ("Sorteo", "Cuántos ganadores, cómo se elige y cómo se reparten los premios.", False),
    ("Clip", "Monami en vivo y el sorteo son los clips más probables: grabar aparte la cámara general.", False),
]

CODIGOS = [
    ("Consola · zócalos", [("Z·Q", "Bienvenida de fin de año"), ("Z·1–6", "Integrantes"), ("Z·W", "Analizando el reel: los mejores del año"), ("Z·E", "Invitados Birras León"), ("Z·R", "El reel viral de Wally"), ("Z·T", "Sorteo Birras León"), ("Z·Y", "Receso: ya volvemos")]),
    ("Consola · agregados", [("Z·V", "El Negro Mati: tragos de fin de año"), ("Z·B", "Tragos El Negro: redes y pedidos"), ("Z·N", "Monami cierra el año")]),
    ("Consola · cierre", [("Z·U", "Sorteo en vivo"), ("Z·I", "Monami en vivo"), ("Z·O", "Cierre del año"), ("Z·P", "¡Feliz 2027!"), ("Z·A", "Próximo programa 3/1"), ("Z·S–H", "Sponsors"), ("Z·X", "Sorteo Masherr (ganador)"), ("Estilo", "Fin de año · mosca de fin de año")]),
    ("Shift + tecla · música y video", [("B·1", "Canción oficial"), ("B·2", "Intro en loop"), ("B·7", "Créditos fin de año"), ("B·A–H", "Reels 1 a 6 de Analizando el reel (A S D F G H)"), ("B·J", "Reel viral de Wally"), ("B·9", "Placa animada del sorteo Birras León"), ("B·0", "Placa del sorteo Masherr"), ("⇧Esc", "Corta sonido y video")]),
    ("Efectos de sonido · Larry", [("Larry", "Redoble, ba-dum-tss, aplausos, grillos y cuenta 3-2-1 desde su botonera")]),
]

ROLES = [
    ("Producción integral", "Fabricio Ortega y equipo de Tercer Tiempo", "Escaleta, tiempos, sponsors, avisos a la conducción, piso e invitados.", ""),
    ("Operación técnica", "Néstor «el Mago»", "vMix, cámaras, consola del vivo (zócalos, música, videos y reels) y grabación.", ""),
    ("Sonido", "Larry", "Micrófonos de mesa, de invitados y de la banda, retorno, niveles y efectos de sonido.", ""),
    ("Invitados", "Dueños de Birras León {{nombres a confirmar}}", "Reacción al reel de Wally y sorteo de las camisetas.", "pend"),
    ("Banda en vivo", "Monami", "Música, entrevista y cierre del año en vivo.", ""),
    ("Invitado", "El Negro Mati · Tragos El Negro", "Tragos clásicos de fin de año para el brindis.", ""),
]

SEMANA = [
    ("Mié 23/12", "Guion técnico y consola del vivo con el orden del 27/12", "Producción integral"),
    ("Jue 24/12", "Definir con Fabri: sponsors, tiempos y speech", "Fabri y Fede"),
    ("Vie 25/12", "Reels del año y reel viral de Wally cargados en la consola", "Listo"),
    ("Sáb 26/12", "Sorteo: mecánica, cantidad de ganadores y reparto de premios", "Producción y Birras León"),
    ("Sáb 26/12", "Monami: temas, horario de llegada y necesidades técnicas", "Producción y Larry"),
    ("Dom 27/12 · 18:00", "Premios del sorteo, bebida y copas para el brindis en el estudio", "Producción integral"),
]
RELOJ = [("18:00", "Llega Monami: armado del live set {{confirmar}}"), ("18:30", "Llegan Néstor y Larry"), ("19:30", "vMix con la consola del vivo"),
         ("20:00", "Prueba de sonido de Monami y micrófonos"), ("20:15", "Consola en estilo fin de año, con la mosca"), ("20:30", "Llegan los invitados de Birras León y el Negro Mati {{confirmar}}"),
         ("20:45", "Repaso de escaleta y pies"), ("20:55", "Transmisión iniciada con la intro en loop"), ("21:00", "Aire")]
CONTINGENCIAS = ["Se cae la consola en vMix: recargar el input o usar el link 🔗 vMix del zócalo.",
                 "Se atrasa el programa: se acorta el reel del año; el sorteo y Monami no se mueven.",
                 "Se demoran los invitados: se adelanta el reel del año y el reel de Wally pasa después del receso.",
                 "Falla el video de créditos: créditos desde la consola."]
PENDIENTES = ["Sponsors, tiempos y speech (definir con Fabri).",
                            "El Negro Mati: horario de llegada, barra y qué tragos prepara.",
              "Nombres de los dueños de Birras León.",
              "Sorteo: cuántos ganadores, cómo se elige y cómo se reparten los premios.",
              "Temas de Monami y necesidades técnicas.",
              "Sorteo Masherr: ¿se anuncia el ganador el 27/12?"]
DESPUES = ["Domingo 23:05: anotar pico y promedio de conectados.",
           "Lunes: publicar los ganadores del sorteo en redes.",
           "Lunes: clips de Monami en vivo y del sorteo."]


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
    css = BASE_CSS + PORTADA_CSS + pagina_margenes("Guion técnico · Domingo 27.12.2026 · Especial de Fin de Año · 21 a 23 h", "A4 landscape", "17mm 13mm 14mm", "6mm", "4mm", "6.2pt") + """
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
    h.append(f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Tercer Tiempo · Guion técnico 27/12 · Horizontal</title>
<link href="../fonts/local.css" rel="stylesheet"><style>{css}</style></head><body>""")
    h.append(f"""<div class="portada">
  <img class="tt" src="../img/tt-logo.png" alt="Tercer Tiempo"><img class="nexo" src="../img/nexo-studios.png" alt="Nexo Studios">
  <div class="serie">Guion técnico y escaleta<br>Especial de Fin de Año</div>
  <h1><span>Domingo</span><span class="h">27 de</span><span class="v">diciembre.</span></h1>
  <div class="big">21:00</div>
  <div class="ficha"><div>Aire<b>21 a 23 h · YouTube, Kick y Twitch</b></div><div>Duración<b>120 minutos</b></div><div>Producción integral<b>Fabricio Ortega y equipo TT</b></div><div>Operación<b>Néstor · Larry</b></div></div>
</div>""")
    # Estructura
    barra = "".join(f'<div class="{c}" style="flex:{f}">{n}{f"<small>{s}</small>" if s else ""}</div>' for n, s, f, c in BARRA)
    filas = "".join(
        f'<tr class="{"sep" if corte else ""}"><td class="h">{hh}<small>{d}</small></td><td class="t"><b>{fmt(m)}</b></td><td>{fmt(r)}</td><td>{fmt(sec)}</td><td>{fmt(q)}</td><td>{fmt(sp)}</td></tr>'
        for hh, d, m, r, sec, q, sp, corte in ESTRUCTURA)
    h.append(f"""<section><div class="top"><div><div class="kick">01 · Estructura del programa</div><h2>Especial<br><span class="h">de Fin de Año.</span></h2></div>
<p>El último programa del año. Siete momentos en dos horas, con invitados de Birras León, el sorteo de las camisetas y Monami en vivo. Los horarios son estimados: tiempos, sponsors y speech se definen con Fabri.</p></div>
<div class="barra">{barra}</div><div class="escala"><span>21:00</span><span>21:30</span><span>22:00</span><span>22:30</span><span>23:00</span></div>
<table><thead><tr><th style="width:9%">Hora</th><th style="width:18%">Momento</th><th style="width:15%">Responsable</th><th style="width:10%">Sector</th><th style="width:30%">Qué pasa</th><th>Lugar para sponsor</th></tr></thead><tbody>{filas}</tbody></table>
<div class="nota">Regla de dirección: el sorteo (22:00) y Monami (22:10) no se mueven; si hay atraso, se acorta el reel del año. Cierra Monami y pasan los créditos de fin de año.</div></section>""")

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

    h.append(f"""<section class="g"><div class="top"><div><div class="kick">02 · Guion técnico · 21:00 a 21:50</div><h2>Apertura, reel<br><span class="h">e invitados.</span></h2></div>
<p>Fede abre con qué es Tercer Tiempo y la semana de cada uno. Después, los mejores reels del año y los dueños de Birras León en la mesa, con el reel viral de Wally y el anticipo del sorteo.</p></div>
{tabla(GUION[0:2])}</section>""")
    h.append(f"""<section class="g"><div class="top"><div><div class="kick">03 · Guion técnico · 21:50 a 22:35</div><h2>Receso, sorteo<br><span class="h">y Monami.</span></h2></div>
<p>Receso de 5 a 10 minutos, sorteo en vivo de las camisetas de Boca y River y las bebidas, y Monami en vivo: música, entrevista y se suman al tema.</p></div>
{tabla(GUION[2:3])}</section>""")
    h.append(f"""<section class="g"><div class="top"><div><div class="kick">04 · Guion técnico · 22:35 a 23:00</div><h2>Cierre de año<br><span class="h">y brindis.</span></h2></div>
<p>Sueños cumplidos, proyectos para 2027 y el resumen del año de cada uno. Brindis, cierra Monami y créditos de fin de año.</p></div>
{tabla(GUION[3:])}</section>""")
    temas = "".join(f'<div class="card{" n" if i == 0 else ""}"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p>{f"<p><b>Pregunta:</b> {q}</p>" if q else ""}</div>' for i, (k, t, d, q) in enumerate(TEMAS))
    rondas = "".join(f'<div class="card"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in RONDAS)
    avisos = "".join(f'<div class="card{" a" if a else ""}"><div class="k">{k}</div><p>{d}</p></div>' for k, d, a in AVISOS)
    h.append(f"""<section><div class="top"><div><div class="kick">05 · Contenidos del domingo</div><h2>Tema principal<br><span class="h">e invitados.</span></h2></div>
<p>El tema es el cierre del año y participan todos, con Monami en la mesa. Invitados de Birras León y sorteo de las camisetas.</p></div>
<h3>Tema principal: <em>cierre de año</em></h3><div class="grid3">{temas}</div>
<h3>Invitados, sorteo y <em>música</em></h3><div class="grid3">{rondas}</div>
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
    css = BASE_CSS + PORTADA_CSS + pagina_margenes("Domingo 27.12 · Fin de Año", "108mm 192mm", "15mm 7mm 12mm", "5mm", "3mm", "5pt") + """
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
    h = [f"""<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Tercer Tiempo · Guion técnico 27/12 · Celular</title>
<link href="../fonts/local.css" rel="stylesheet"><style>{css}</style></head><body>"""]
    h.append("""<div class="portada"><img class="tt" src="../img/tt-logo.png" alt="Tercer Tiempo"><img class="nexo" src="../img/nexo-studios.png" alt="Nexo Studios">
<div class="serie">Guion técnico y escaleta<br>Especial de Fin de Año</div>
<h1><span>Domingo</span><span class="h">27 de</span><span class="v">diciembre.</span></h1>
<div class="big">21:00</div>
<div class="ficha"><div>Aire<b>21 a 23 h · YouTube, Kick y Twitch</b></div><div>Duración<b>120 minutos</b></div><div>Producción integral<b>Fabricio Ortega y equipo TT</b></div><div>Operación<b>Néstor · Larry</b></div></div></div>""")
    items = "".join(
        f'<div class="it{" s" if corte else ""}"><div class="hh">{hh}<small>{d}</small></div><b>{fmt(m)}</b>'
        + ("" if corte else f'<div class="q">{fmt(r)} · {fmt(sec)}</div><p>{fmt(q)}</p><div class="sp">Sponsor: {fmt(sp)}</div>') + "</div>"
        for hh, d, m, r, sec, q, sp, corte in ESTRUCTURA)
    h.append(f"""<section><div class="kick">01 · Estructura</div><h2>Especial<br><span class="h">de Fin de Año.</span></h2>
<p class="lead">Último programa del año. Siete momentos en dos horas; horarios estimados, a definir con Fabri.</p>
<div class="nota" style="margin:0 0 4mm">El sorteo (22:00) y Monami (22:10) no se mueven; si hay atraso, se acorta el reel. Cierra Monami y créditos de fin de año.</div>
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
<p class="lead">Cierre de año, participan todos con Monami. Disparador, preguntas de repuesto y el chat.</p>{temas}</section>""")
    rondas = "".join(f'<div class="card"><div class="k">{k}</div><div class="t">{t}</div><p>{d}</p></div>' for k, t, d in RONDAS)
    avisos = "".join(f'<div class="card{" a" if a else ""}"><div class="k">{k}</div><p>{d}</p></div>' for k, d, a in AVISOS)
    h.append(f"""<section><div class="kick">09 · A definir</div><h2>Invitados<br><span class="h">y música.</span></h2>
<p class="lead">Birras León, el sorteo de las camisetas y Monami en vivo.</p>{rondas}{avisos}</section>""")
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
    (AQUI / "guion-27-12-horizontal.html").write_text(horizontal(), encoding="utf-8")
    (AQUI / "guion-27-12-celular.html").write_text(celular(), encoding="utf-8")
    print("ok")
