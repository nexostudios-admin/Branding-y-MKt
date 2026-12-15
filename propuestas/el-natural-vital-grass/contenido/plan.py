# Plan de contenido enero–junio 2027 · El Natural / Vital Grass × Nexo Social Media
# Genera plan.html (PDF vertical 1080×1920) y build/Calendario_de_contenido_ene-mar_2027.xlsx
# Base: Etapa 2 (5 reels + 2 diseños por semana, 1 rodaje por mes) y Etapa 3 (gestión + Meta).
import datetime as dt, html, os

AQUI = os.path.dirname(os.path.abspath(__file__))
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
MESES = ["", "enero", "febrero", "marzo", "abril", "mayo", "junio"]
# Orden fijo de cada semana (semana tipo aprobada en la Etapa 2)
SLOTS = [(0, "Reel", "Ritual"), (1, "Reel", "Origen"), (1, "Diseño", "Saber"), (2, "Reel", "Saber"),
         (3, "Reel", "Comunidad"), (4, "Reel", "Oferta"), (4, "Diseño", "Oferta")]
PILAR_COLOR = {"Ritual": "#397D3A", "Origen": "#6C4A28", "Saber": "#1E4D4F", "Comunidad": "#B8862E", "Oferta": "#123F2B"}

# (título, gancho, llamado a la acción, material / toma)
MES = {
1: dict(tema="Un ritual para empezar el año", objetivo="Instalar el ritual de la mañana y explicar qué es el shot. Arranca la serie “Cultivalo en casa”.",
        fechas="Viernes 1 · Año Nuevo", pauta="Sin pauta: arranca en febrero (Etapa 3).",
        rodaje="Primera semana de enero (fecha a confirmar). Deja armado el time-lapse del cultivo.",
        semanas=[(dt.date(2027,1,4), [
  ("Mi primera mañana del año", "Un hábito para 2027 que dura diez segundos.", "Guardalo", "Ritual en la cocina con luz de mañana, shot de un trago"),
  ("Esto es lo que tomás", "Antes de ser un shot, fue esto.", "Seguinos", "Bandejas de brote en Nordelta, detalle de hojas"),
  ("5 cosas antes de tu primer shot", "Si nunca lo probaste, empezá por acá.", "Guardalo", "Carrusel con datos de la web"),
  ("Cultivalo en casa · 1: el remojo", "Cuatro miércoles para tener tu propio pasto de trigo.", "Seguí la serie", "Manos con semillas en frasco con agua"),
  ("¿Cómo lo tomás vos?", "Le preguntamos a quien viene al local.", "Contanos en comentarios", "Clientes reales en el local, con permiso"),
  ("Tu primer shot en 3 pasos", "Pedirlo es más fácil de lo que pensás.", "Pedí por WhatsApp", "Pantalla de WhatsApp y producto en mano"),
  ("Los cuatro de Vital Grass", "Shot en botella, sachet, caja y caja regalo.", "Pedí por WhatsApp", "Fotos de producto del rodaje")]),
 (dt.date(2027,1,11), [
  ("Tres formas de tomarlo", "Solo, de un trago o en tu licuado.", "Guardalo", "Las tres formas en la mesada"),
  ("Por qué se cosecha a los 8 a 10 días", "El momento justo está en la hoja.", "Seguinos", "Corte del brote en cámara lenta"),
  ("Qué dice la ciencia (y qué no)", "Lo que se sabe y lo que falta estudiar.", "Guardalo", "Carrusel con las fuentes de la web"),
  ("Cultivalo en casa · 2: la siembra", "Bandeja, tierra y semillas: así se arma.", "Seguí la serie", "Siembra en bandeja, plano cenital"),
  ("Lo que más nos preguntan", "Tres preguntas del local, tres respuestas cortas.", "Dejá tu pregunta", "Equipo de El Natural a cámara"),
  ("Sachet: el formato que se lleva", "Fácil de guardar, fácil de llevar.", "Pedí por WhatsApp", "Sachet en la heladerita de verano"),
  ("Botella o sachet", "La misma receta de un solo ingrediente, dos formatos.", "Pedí por WhatsApp", "Fotos de los dos formatos")]),
 (dt.date(2027,1,18), [
  ("Mañana de verano", "Shot en el licuado: receta de dos minutos.", "Guardalo", "Licuado con fruta de estación"),
  ("Prensado en frío en 30 segundos", "Del brote al jugo, sin calor.", "Seguinos", "Prensado, detalle del jugo"),
  ("La clorofila, explicada simple", "Por qué el jugo es tan verde.", "Guardalo", "Carrusel con la nota de la web"),
  ("Cultivalo en casa · 3: riego y luz", "El error más común es regar de más.", "Seguí la serie", "Riego con rociador, bandeja junto a la ventana"),
  ("Primer shot: la reacción", "Lo probaron por primera vez frente a cámara.", "Etiquetá a quien se lo harías probar", "Sampling en el local, con permiso"),
  ("Una caja, la semana resuelta", "Para no pensar cada mañana.", "Pedí por WhatsApp", "Caja abierta en la heladera"),
  ("Tu semana con Vital Grass", "Lunes a domingo, un ritual por día.", "Guardalo", "Placa calendario semanal")]),
 (dt.date(2027,1,25), [
  ("Se viene el Reto 21 mañanas", "En febrero lo hacemos juntos.", "Activá las notificaciones", "Despertador, shot, mañana"),
  ("10 días de brote en 10 segundos", "Así crece lo que después tomás.", "Compartilo", "Time-lapse del cultivo"),
  ("Cultivá en casa: la guía", "Los cuatro pasos en una placa para guardar.", "Guardalo", "Resumen de la serie"),
  ("Cultivalo en casa · 4: cosecha y jugo", "Cortá, prensá y tomá.", "Seguí la cuenta", "Corte casero, licuadora y colador"),
  ("Sus mañanas, en sus historias", "Lo que compartieron en enero.", "Mencionanos en tus historias", "Reposts de clientes, con permiso"),
  ("Reto 21 mañanas: cómo sumarte", "Arranca el lunes 1 de febrero.", "Comentá QUIERO", "Equipo a cámara explicando el reto"),
  ("Las reglas del reto", "21 mañanas, un ritual, una historia.", "Guardalo", "Placa con reglas y #21MañanasVerdes")])]),
2: dict(tema="Del cultivo a tu vaso", objetivo="Reto 21 mañanas (1 al 21) y origen visible. Arranca la pauta en Meta para traer los primeros contactos a WhatsApp.",
        fechas="Lunes 8 y martes 9 · Carnaval · Domingo 14 · San Valentín", pauta="Conocer 60 % · Escribir 40 %",
        rodaje="Semana 3: graba marzo (fundadores, recetas, caja regalo).",
        semanas=[(dt.date(2027,2,1), [
  ("Día 1 del Reto 21 mañanas", "Hoy empezamos. ¿Te sumás?", "Subí tu historia con #21MañanasVerdes", "Ritual en primera persona"),
  ("Quién cultiva tu shot", "Las manos detrás de cada bandeja.", "Seguinos", "Fundadores a cámara en el cultivo"),
  ("Cómo conservarlo", "Heladera, tiempos y formatos.", "Guardalo", "Datos de conservación a confirmar con El Natural"),
  ("La historia del pasto de trigo", "De un laboratorio a tu mañana, en un minuto.", "Guardalo", "Archivo y animación con la paleta"),
  ("Reto: los primeros días", "Así arrancaron sus mañanas.", "Seguí subiendo tu historia", "Reposts del reto"),
  ("Pedí tu primer shot", "Escribinos y coordinamos la entrega.", "Pedí por WhatsApp", "También se usa como anuncio"),
  ("Entregas en zona norte", "Cómo, cuándo y dónde.", "Pedí por WhatsApp", "Días de entrega a confirmar")]),
 (dt.date(2027,2,8), [
  ("Carnaval: el ritual no se toma feriado", "Fin de semana largo, la misma mañana.", "Guardalo", "Ritual al aire libre"),
  ("Una mañana en el cultivo", "De 7 a 9, sin cortes.", "Seguinos", "Cámara en mano en el cultivo"),
  ("Un solo ingrediente", "Cómo leer la etiqueta de un jugo verde.", "Guardalo", "Placa con la etiqueta de la botella"),
  ("Licuado verde de verano", "Receta con frutas de estación.", "Guardalo", "Receta paso a paso, cenital"),
  ("Mitad del reto", "Diez mañanas seguidas. ¿Cómo vienen?", "Contanos en comentarios", "Reposts y encuesta en historias"),
  ("San Valentín: regalá un ritual", "Algo vivo, para compartir.", "Pedí por WhatsApp", "Caja regalo con luz cálida"),
  ("Caja regalo · San Valentín", "Pedila con anticipación.", "Pedí por WhatsApp", "Fotos de la caja regalo")]),
 (dt.date(2027,2,15), [
  ("Ritual de oficina", "El sachet en la mochila, el shot antes de la primera reunión.", "Guardalo", "Escritorio y sachet"),
  ("Por qué cultivamos acá", "Origen visible: sabés de dónde viene.", "Seguinos", "Fundadores y cultivo"),
  ("Preguntas frecuentes", "Cinco respuestas cortas.", "Guardalo", "Carrusel con las preguntas de la web"),
  ("Cultivo en casa: si aparece moho", "Por qué pasa y cómo evitarlo.", "Guardalo", "Bandeja casera y ventilación"),
  ("Primer shot · vol. 2", "Nuevas caras, primera vez.", "Etiquetá a alguien", "Sampling en el local o en una activación"),
  ("Recta final del reto", "Faltan tres mañanas.", "Subí tu día 21", "Equipo a cámara"),
  ("Dónde conseguirlo", "Local, envíos y puntos de venta.", "Pedí por WhatsApp", "Solo canales confirmados")]),
 (dt.date(2027,2,22), [
  ("Terminó el reto", "21 mañanas: lo que nos contaron.", "Contanos tu experiencia", "Mensajes reales, con permiso y sin afirmaciones de salud"),
  ("El prensado, de cerca", "Sonido y color, sin música.", "Compartilo", "Detalle macro con sonido ambiente"),
  ("Glosario verde", "Brote, clorofila, prensado en frío, wheatgrass.", "Guardalo", "Carrusel Saber"),
  ("Shot con limón y jengibre", "Una receta sugerida para variar.", "Guardalo", "Receta en la mesada"),
  ("Lo que nos preguntaron en febrero", "Respondemos sus mensajes.", "Dejá tu pregunta", "Equipo a cámara"),
  ("Marzo con el ritual resuelto", "Un pedido fijo cada semana.", "Escribinos por WhatsApp", "Condiciones a confirmar con El Natural"),
  ("Pedido fijo semanal", "Cómo funciona, paso a paso.", "Pedí por WhatsApp", "Placa con condiciones confirmadas")])]),
3: dict(tema="Vuelta a la rutina", objetivo="Convertir a quien probó en cliente de todas las semanas, con el pedido fijo. Cierra el primer trimestre con reporte.",
        fechas="Lunes 8 · Día de la Mujer · Miércoles 24 · feriado · Jueves 25 y viernes 26 · Semana Santa · Domingo 28 · Pascua",
        pauta="Conocer 50 % · Escribir 35 % · Quedarse 15 %",
        rodaje="Semana 3: graba abril (cultivo en casa 2.0, kit, Día de la Tierra).",
        semanas=[(dt.date(2027,3,1), [
  ("Vuelve la rutina, vuelve el ritual", "Marzo empieza por la mañana.", "Guardalo", "Ritual de día de semana"),
  ("Una semana de cosecha", "Cuántas bandejas, cuántas manos.", "Seguinos", "Números reales de El Natural"),
  ("Cinco mañanas, cinco formas", "Una idea distinta para cada día.", "Guardalo", "Placa semanal"),
  ("Mitos que nos mandaron", "Los chequeamos con fuentes.", "Mandanos el tuyo", "Fuentes de la web"),
  ("Hace tiempo que lo toma", "Un cliente de siempre cuenta su ritual.", "Contanos el tuyo", "Testimonio real con permiso"),
  ("Pedido fijo: probalo en marzo", "Cada semana, sin volver a pedir.", "Escribinos por WhatsApp", "Producto y WhatsApp"),
  ("Cómo funciona el pedido fijo", "Tres pasos.", "Pedí por WhatsApp", "Placa")]),
 (dt.date(2027,3,8), [
  ("8M: las mañanas de nuestra comunidad", "Mujeres que eligen empezar el día así.", "Compartilo", "Clientas y equipo reales, con permiso"),
  ("La semilla", "Todo empieza acá.", "Seguinos", "Semillas en mano; origen a confirmar"),
  ("Para leer en la web", "Tres notas del Centro de conocimiento.", "Link en la bio", "Placa con tres notas"),
  ("El kit para cultivar en casa", "Todo lo de la serie, en una caja.", "Escribinos", "Solo si el kit ya está a la venta"),
  ("Detrás del rodaje", "Así hacemos el contenido.", "Seguinos", "Backstage del rodaje"),
  ("Shot en botella", "Abrís, tomás, seguís.", "Pedí por WhatsApp", "Botella, un trago"),
  ("¿Qué formato preferís?", "Botella, sachet o caja: votá.", "Votá en historias", "Placa de encuesta")]),
 (dt.date(2027,3,15), [
  ("Domingo a la noche", "Dejá todo listo para la semana.", "Guardalo", "Heladera ordenada"),
  ("Cosecha en vivo", "Un corte, sin edición.", "Seguinos", "Plano secuencia"),
  ("Cultivo en casa en otoño", "Qué cambia con el frío.", "Guardalo", "Carrusel validado con El Natural"),
  ("Receta de otoño", "El shot en el desayuno.", "Guardalo", "Mesa de desayuno"),
  ("Te esperamos", "La próxima activación de El Natural.", "Agendalo", "Solo con activación confirmada"),
  ("Caja regalo para cualquier día", "Cumpleaños, gracias, bienvenida.", "Pedí por WhatsApp", "Caja regalo"),
  ("Regalá algo vivo", "Caja regalo, todo el año.", "Pedí por WhatsApp", "Placa de producto")]),
 (dt.date(2027,3,22), [
  ("Semana corta, mismo ritual", "Feriado y Semana Santa: el ritual viaja.", "Guardalo", "Sachet de viaje"),
  ("El cultivo no para", "Feriados incluidos.", "Seguinos", "Cultivo"),
  ("Lo más guardado del trimestre", "Las cinco piezas que más guardaron.", "Guardalo", "Datos del reporte"),
  ("Cultivá en casa en 60 segundos", "Los cuatro capítulos en un reel.", "Guardalo", "Edición de la serie de enero"),
  ("Gracias por estos tres meses", "La comunidad, en números reales.", "Seguinos", "Datos del reporte"),
  ("Pascua con ritual verde", "Pedí antes del fin de semana.", "Pedí por WhatsApp", "Entregas a confirmar"),
  ("Entregas de Semana Santa", "Días y horarios.", "Pedí por WhatsApp", "Placa con días confirmados")])]),
}

TRIM = [
 ("Abril", "Cultivar en casa", ["Serie “Cultivá en casa 2.0”: problemas y soluciones, un miércoles por semana", "Kit y mentorías, si ya están a la venta", "Jueves 22 · Día de la Tierra: cultivo propio y origen visible", "Colaboración con @laisladelnatural, si la cuenta ya está abierta"], "Viernes 2 · Malvinas: sin contenido comercial", "Conocer con reels de cultivo · remarketing a quien vio la serie"),
 ("Mayo", "Comunidad", ["Reto influencer con microinfluencers del bienestar y código propio", "Contenido de clientes (UGC) todas las semanas", "Hot Sale, solo si hay una oferta para comunicar", "Primeras activaciones en co-producción, si se confirman"], "Martes 25 · feriado · Hot Sale: fecha a confirmar", "Escribir con los códigos de cada creador"),
 ("Junio", "Ritual de invierno", ["Recetas y rituales para las mañanas frías", "Sábado 5 · Día Mundial del Medio Ambiente", "Domingo 20 · Día del Padre: caja regalo", "Reporte del semestre y plan del segundo"], "Sábado 5 · Medio Ambiente · Domingo 20 · Día del Padre", "Quedarse: pedido fijo para quien ya compró"),
]

def piezas():
    out = []
    for m, d in MES.items():
        for w, (lunes, items) in enumerate(d["semanas"], 1):
            for (off, fmt, pilar), (t, g, cta, toma) in zip(SLOTS, items):
                f = lunes + dt.timedelta(days=off)
                out.append(dict(mes=m, semana=w, fecha=f, fmt=fmt, pilar=pilar, titulo=t, gancho=g, cta=cta, toma=toma,
                                hora="8:30" if fmt == "Reel" else "19:30"))
    return out

P = piezas()
assert len(P) == 84 and sum(p["fmt"] == "Reel" for p in P) == 60
e = html.escape

def fila_dia(ps):
    f = ps[0]["fecha"]
    cel = "".join(
        f'<div class="pz"><span class="tag" style="--c:{PILAR_COLOR[p["pilar"]]}">{p["fmt"]} · {p["pilar"]}</span>'
        f'<b>{e(p["titulo"])}</b><i>{e(p["gancho"])}</i></div>' for p in ps)
    return f'<div class="dia"><div class="fe"><b>{f.day}</b><span>{DIAS[f.weekday()][:3]}</span></div><div class="pzs">{cel}</div></div>'

def semana_html(m, w):
    ps = [p for p in P if p["mes"] == m and p["semana"] == w]
    lun = ps[0]["fecha"]; vie = ps[-1]["fecha"]
    dias = {}
    for p in ps: dias.setdefault(p["fecha"], []).append(p)
    return (f'<div class="sem"><div class="semh">Semana {w} · {lun.day} al {vie.day} de {MESES[m]}</div>'
            + "".join(fila_dia(v) for v in dias.values()) + "</div>")

PIE = lambda n: f'<div class="pie"><span>Plan de contenido 2027 · Nexo Social Media</span><span>{n:02d}</span></div>'
pag = []
n = 0
def hoja(cls, cuerpo):
    global n; n += 1
    pag.append(f'<section class="h {cls}">{cuerpo}{PIE(n)}</section>')

# 1 · Portada
hoja("osc", """
<img src="../resumen/img/logo-crema.png" style="width:330px;display:block;margin-bottom:60px">
<div class="cap">Nexo Social Media × El Natural · Enero a junio 2027</div>
<h1>Plan de contenido: <em>seis meses para entrar en la rutina.</em></h1>
<p class="lead" style="margin-top:34px">Qué publicamos, cuándo y para qué, con lo que acordamos en las Etapas 2 y 3: contenido todas las semanas, una jornada de rodaje por mes, la cuenta atendida a diario y la pauta en Meta desde febrero.</p>
<div class="g" style="grid-template-columns:1fr 1fr 1fr;height:420px;margin:40px 0">
 <img src="../resumen/img/botella.jpg"><img src="../resumen/img/car-04-ritual.jpg"><img src="../resumen/img/sachet.jpg"></div>
<div class="num">
 <div><b>20</b><span>reels por mes</span></div><div><b>8</b><span>diseños por mes</span></div>
 <div><b>1</b><span>jornada de rodaje por mes, en Nordelta</span></div><div><b>168</b><span>piezas en seis meses</span></div>
</div>""")

# 2 · Qué incluye
hoja("", """
<div class="cap">La base del plan</div>
<h2>Lo que entra <em>cada mes</em></h2>
<p class="lead">El plan usa exactamente lo acordado. Nada de lo que sigue suma costos aparte, salvo la pauta, que El Natural paga directo a Meta.</p>
<table class="t">
<tr><th>Qué</th><th>Cuánto</th><th>Quién</th></tr>
<tr><td>Estrategia y calendario del mes, para aprobar</td><td>1 por mes</td><td>Benjamín Ortega</td></tr>
<tr><td>Reels con subtítulos, música y la paleta de marca</td><td>5 por semana · 20 por mes</td><td>Benjamín Ortega</td></tr>
<tr><td>Diseños para el feed (placas y carruseles)</td><td>2 por semana · 8 por mes</td><td>Benjamín Ortega</td></tr>
<tr><td>Jornada de rodaje en Nordelta</td><td>1 por mes</td><td>Producción Integral Nexo</td></tr>
<tr><td>Historias, comentarios y mensajes, derivados a WhatsApp</td><td>Todos los días · desde febrero</td><td>Micaela Liporacci</td></tr>
<tr><td>Campañas en Meta: armado y optimización</td><td>Desde febrero</td><td>Micaela Liporacci</td></tr>
<tr><td>Pauta sugerida, la paga El Natural a Meta</td><td>$600.000 por mes</td><td>El Natural</td></tr>
<tr><td>Reporte: qué funcionó y qué cambiamos</td><td>1 por mes</td><td>Nexo</td></tr>
</table>
<h3>Cinco pilares, el mismo peso todos los meses</h3>
<div class="mix">
 <div style="--c:#397D3A;--w:4"><b>Ritual</b><span>4 reels</span></div>
 <div style="--c:#6C4A28;--w:4"><b>Origen</b><span>4 reels</span></div>
 <div style="--c:#1E4D4F;--w:8"><b>Saber</b><span>4 reels + 4 diseños</span></div>
 <div style="--c:#B8862E;--w:4"><b>Comunidad</b><span>4 reels</span></div>
 <div style="--c:#123F2B;--w:8"><b>Oferta</b><span>4 reels + 4 diseños</span></div>
</div>
<p class="nota">Saber, siempre con fuente y sin promesas de salud: Vital Grass es un alimento.</p>""")

# 3 · Semana tipo + series
hoja("alt", """
<div class="cap">Cómo se ve una semana</div>
<h2>Una semana tipo, <em>siempre igual</em></h2>
<p class="lead">La repetición es la estrategia: la gente aprende qué esperar cada día. Los reels salen a las 8:30, con el ritual de la mañana; los diseños, a las 19:30.</p>
<table class="t">
<tr><th>Día</th><th>Reel · 8:30</th><th>Diseño · 19:30</th></tr>
<tr><td><b>Lunes</b></td><td>Ritual · la mañana con el shot</td><td>—</td></tr>
<tr><td><b>Martes</b></td><td>Origen · el cultivo y la gente</td><td>Saber · para guardar</td></tr>
<tr><td><b>Miércoles</b></td><td>Saber · cultivo en casa y recetas</td><td>—</td></tr>
<tr><td><b>Jueves</b></td><td>Comunidad · clientes y local</td><td>—</td></tr>
<tr><td><b>Viernes</b></td><td>Oferta · cómo pedir</td><td>Oferta · producto y entregas</td></tr>
<tr><td><b>Todos los días</b></td><td colspan="2">Historias con detrás de escena, encuestas y reposts</td></tr>
</table>
<h3>Series que vuelven</h3>
<ul class="l">
 <li><b>Cultivalo en casa.</b> Cuatro miércoles de enero, del remojo a la cosecha. Prepara el terreno para el kit y las mentorías.</li>
 <li><b>Reto 21 mañanas.</b> Del 1 al 21 de febrero, con #21MañanasVerdes. Trae historias de clientes y contenido para repostear.</li>
 <li><b>Primer shot.</b> Gente que lo prueba por primera vez, en el local o en una activación. Siempre con permiso.</li>
 <li><b>Lo que nos preguntan.</b> El equipo responde a cámara las consultas reales del mes.</li>
</ul>""")

# 4 · Hoja de ruta
fil = "".join(f'<tr><td><b>{m}</b></td><td><em>{t}</em></td><td>{o}</td></tr>' for m, t, o in [
 ("Enero", "Un ritual para empezar el año", "Instalar el ritual y la serie de cultivo"),
 ("Febrero", "Del cultivo a tu vaso", "Reto 21 mañanas · arranca la pauta"),
 ("Marzo", "Vuelta a la rutina", "Pedido fijo semanal · reporte del trimestre"),
 ("Abril", "Cultivar en casa", "Kit, mentorías y Día de la Tierra"),
 ("Mayo", "Comunidad", "Reto influencer y contenido de clientes"),
 ("Junio", "Ritual de invierno", "Día del Padre · reporte del semestre")])
hoja("", f"""
<div class="cap">Hoja de ruta</div>
<h2>Seis meses, <em>un tema por mes</em></h2>
<p class="lead">Cada mes tiene un tema que ordena las 28 piezas y un objetivo que se mide. Enero, febrero y marzo ya están armados pieza por pieza; abril, mayo y junio se detallan con los datos del primer trimestre.</p>
<table class="t ruta"><tr><th>Mes</th><th>Tema</th><th>Objetivo</th></tr>{fil}</table>
<div class="g" style="grid-template-columns:1fr 1fr;height:470px;margin-top:40px">
 <img src="../resumen/img/kit.jpg"><img src="../resumen/img/local.jpg"></div>""")

SIG = {1: "febrero", 2: "marzo", 3: "abril"}
def cierre_mes(m, d):
    return (f'<div class="info cierre-mes"><div><small>Todos los días</small>Historias con detrás de escena, encuestas y reposts de la comunidad.</div>'
            f'<div><small>Rodaje</small>{e(d["rodaje"])}</div>'
            f'<div><small>Fin de {MESES[m]}</small>Reporte del mes: qué funcionó y qué cambiamos.</div>'
            f'<div><small>Calendario de {SIG[m]}</small>Se envía la última semana para aprobar en 48 horas.</div></div>')

# 5–10 · meses detallados
for m, d in MES.items():
    cab = f"""<div class="cap">{MESES[m].capitalize()} 2027 · semanas 1 y 2</div>
<h2>{e(d['tema'])}</h2>
<div class="info"><div><small>Objetivo</small>{e(d['objetivo'])}</div><div><small>Fechas</small>{e(d['fechas'])}</div>
<div><small>Pauta en Meta</small>{e(d['pauta'])}</div><div><small>Rodaje</small>{e(d['rodaje'])}</div></div>"""
    hoja("mes", cab + semana_html(m, 1) + semana_html(m, 2))
    hoja("mes", f'<div class="cap">{MESES[m].capitalize()} 2027 · semanas 3 y 4</div><h2 style="margin-bottom:34px">{e(d["tema"])}</h2>' + semana_html(m, 3) + semana_html(m, 4) + cierre_mes(m, d))

# 11 · Abril a junio
bloques = "".join(f"""<div class="tri"><div class="trih"><b>{m}</b><em>{t}</em></div>
<ul>{''.join(f'<li>{e(x)}</li>' for x in ideas)}</ul>
<p><small>Fechas</small>{e(f)}</p><p><small>Pauta</small>{e(pa)}</p></div>""" for m, t, ideas, f, pa in TRIM)
hoja("alt", f"""
<div class="cap">Segundo trimestre</div>
<h2>Abril a junio, <em>en grande</em></h2>
<p class="lead">Mismo ritmo de 28 piezas por mes. El detalle de cada pieza se arma a fin del mes anterior, con lo que mejor funcionó.</p>
{bloques}""")

# 12 · Rodaje y pauta
hoja("", """
<div class="cap">Producción y pauta</div>
<h2>Un rodaje por mes, <em>la pauta con objetivo</em></h2>
<h3>Lo que se graba en cada jornada</h3>
<ul class="l">
 <li><b>Ritual:</b> cuatro mañanas distintas, con botella y con sachet.</li>
 <li><b>Origen:</b> cultivo, corte y prensado. Fundadores a cámara.</li>
 <li><b>Saber:</b> los pasos de la serie del mes y una receta.</li>
 <li><b>Producto:</b> fotos de los cuatro productos para diseños y anuncios.</li>
 <li><b>Banco de recursos:</b> planos cortos y detalles que se reusan todo el mes.</li>
</ul>
<h3>Pauta en Meta · $600.000 sugeridos por mes</h3>
<table class="t">
<tr><th>Campaña</th><th>Qué muestra</th><th>Febrero</th><th>Marzo a junio</th></tr>
<tr><td><b>Conocer</b></td><td>Reels del ritual y del cultivo</td><td>$360.000</td><td>$300.000</td></tr>
<tr><td><b>Escribir</b></td><td>Botón a WhatsApp: “Pedí tu primer shot”</td><td>$240.000</td><td>$210.000</td></tr>
<tr><td><b>Quedarse</b></td><td>Pedido fijo para quien ya escribió o compró</td><td>—</td><td>$90.000</td></tr>
</table>
<p class="nota">En febrero todavía no hay a quién hacer remarketing, por eso Quedarse arranca en marzo. Público: CABA, zona norte y la costa, interesados en bienestar.</p>
<div class="g" style="grid-template-columns:1fr 1fr 1fr;height:300px;margin-top:34px">
 <img src="../resumen/img/car-08-cultiva.jpg"><img src="../resumen/img/local.jpg"><img src="../resumen/img/car-01-que-es.jpg"></div>""")

# 13 · Medición y cierre
hoja("", """
<div class="cap">Medición</div>
<h2>Qué medimos <em>y cuándo</em></h2>
<table class="t">
<tr><th>Cuándo</th><th>Qué miramos</th></tr>
<tr><td><b>Cada semana</b></td><td>Alcance, guardados, compartidos y mensajes de cada pieza.</td></tr>
<tr><td><b>Cada mes</b></td><td>Contactos a WhatsApp, pedidos, costo por contacto y primeras compras. Con eso se arma el calendario siguiente.</td></tr>
<tr><td><b>A los 90 días</b></td><td>Al cerrar abril, 90 días de pauta: se comparan los datos reales con la proyección y se ajusta el plan.</td></tr>
</table>
<p class="nota">Punto de partida, estimado por Nexo en la Etapa 3: unos 270 contactos y 30 primeras compras por mes con la pauta sugerida. No son resultados garantizados.</p>
<h3>Lo que necesitamos de El Natural</h3>
<div class="pend">
 <div><b>Aprobación</b><span>El calendario de cada mes, dentro de las 48 horas.</span></div>
 <div><b>Rodaje</b><span>Fecha del de enero y producto para grabar cada mes.</span></div>
 <div><b>Datos</b><span>Conservación, días de entrega y condiciones del pedido fijo.</span></div>
 <div><b>Permisos</b><span>Clientes que acepten aparecer en reels y testimonios.</span></div>
 <div><b>Meta</b><span>Acceso a la cuenta publicitaria y medio de pago cargado.</span></div>
 <div><b>Kit</b><span>Fecha de venta del kit y de las mentorías.</span></div>
</div>
<div class="cierre">
 <div class="lema">Volver a la tierra es volver a vos.</div>
 <div class="firma"><span>Nexo Social Media · Federico Aguirre, Micaela Liporacci<br>y Fabricio Benjamín Ortega</span>
 <img src="../img/nexo-logo-sin-fondo-oscuro.png" style="height:60px"></div>
</div>""")

CSS = open(os.path.join(AQUI, "plan.css")).read()
open(os.path.join(AQUI, "plan.html"), "w").write(f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<title>Plan de contenido 2027 · El Natural</title><style>{CSS}</style></head><body>{''.join(pag)}</body></html>""")
print(n, "hojas ·", len(P), "piezas")

# ---------- Calendario editable (xlsx → Google Sheets) ----------
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
wb = Workbook(); ws = wb.active; ws.title = "Enero a marzo 2027"
cab = ["Fecha", "Día", "Mes", "Semana", "Hora", "Formato", "Pilar", "Pieza", "Gancho (primera línea)", "Llamado a la acción", "Material / toma", "Estado"]
ws.append(cab)
for p in P:
    ws.append([p["fecha"], DIAS[p["fecha"].weekday()], MESES[p["mes"]].capitalize(), p["semana"], p["hora"], p["fmt"], p["pilar"],
               p["titulo"], p["gancho"], p["cta"], p["toma"], "Para aprobar"])
hdr = PatternFill("solid", fgColor="123F2B"); thin = Side(style="thin", color="D9D2BF")
for c in ws[1]:
    c.font = Font(bold=True, color="F4EFDF", name="Montserrat"); c.fill = hdr; c.alignment = Alignment(vertical="center")
for row in ws.iter_rows(min_row=2):
    for c in row:
        c.alignment = Alignment(vertical="top", wrap_text=True); c.border = Border(bottom=thin)
    row[0].number_format = "dd/mm/yyyy"
    row[6].font = Font(bold=True, color=PILAR_COLOR[row[6].value].lstrip("#"))
for col, w in zip("ABCDEFGHIJKL", [12, 11, 9, 8, 7, 9, 12, 34, 42, 26, 40, 14]):
    ws.column_dimensions[col].width = w
ws.freeze_panes = "B2"; ws.auto_filter.ref = ws.dimensions
w2 = wb.create_sheet("Abril a junio")
w2.append(["Mes", "Tema", "Ideas", "Fechas", "Pauta"])
for m, t, ideas, f, pa in TRIM: w2.append([m, t, "\n".join(ideas), f, pa])
w3 = wb.create_sheet("Pauta Meta")
w3.append(["Campaña", "Qué muestra", "Febrero", "Marzo a junio"])
for r in [("Conocer", "Reels del ritual y del cultivo", 360000, 300000), ("Escribir", "Botón a WhatsApp", 240000, 210000), ("Quedarse", "Pedido fijo, remarketing", 0, 90000)]:
    w3.append(list(r))
w3.append(["Total", "", "=SUM(C2:C4)", "=SUM(D2:D4)"])
for s in (w2, w3):
    for c in s[1]: c.font = Font(bold=True, color="F4EFDF"); c.fill = hdr
    for row in s.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(vertical="top", wrap_text=True)
    for col in "ABCDE": s.column_dimensions[col].width = 30
for row in w3.iter_rows(min_row=2):
    for c in row[2:]: c.number_format = '"$"#,##0'
os.makedirs(os.path.join(AQUI, "build"), exist_ok=True)
wb.save(os.path.join(AQUI, "build", "Calendario_de_contenido_ene-mar_2027.xlsx"))
