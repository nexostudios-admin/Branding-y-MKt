# -*- coding: utf-8 -*-
from common import *

P1 = []

# 1 PORTADA
P1.append(('dk', f'''
<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:40px">
{logo(52, BL, CH, 2, 'center')}
<div style="width:56px;height:1px;background:{CH}"></div>
<p style="font-size:13px;letter-spacing:.3em;text-transform:uppercase;color:{NI}">Manual de identidad · Universo visual</p>
</div>
<div style="position:absolute;left:64px;right:64px;bottom:48px;display:flex;justify-content:space-between;align-items:center;font-size:13px;color:#8E8D89;white-space:nowrap">
<span>Versión 1.0 · Diciembre 2026</span><span>Propuesta de Fabricio Ortega · Dirección creativa<span style="display:inline-block;border:1px solid #C8A97E;color:#C8A97E;padding:3px 9px;font-size:10px;letter-spacing:.22em;font-weight:600;margin-left:12px">NEXO PRODUCE</span></span></div>
''', 'Portada'))

# 2 ÍNDICE
idx = [('Presentación', 3), ('Rutas conceptuales', 4), ('Dirección elegida', 7), ('Concepto de marca', 8), ('Posicionamiento', 9),
       ('Manifiesto', 10), ('Logotipo principal', 11), ('Construcción y proporciones', 12), ('Área de seguridad y tamaños mínimos', 13),
       ('Sistema de versiones', 14), ('Usos correctos e incorrectos', 15), ('Versiones cromáticas', 16), ('Paleta de colores', 17),
       ('Sistema tipográfico', 18), ('Dirección fotográfica', 19), ('Recursos gráficos', 21), ('Voz de marca', 22),
       ('Aplicaciones digitales', 24), ('Redes sociales', 25), ('Live Session', 27), ('El Diván', 29), ('Web institucional', 31),
       ('Aplicaciones comerciales', 32), ('VIVO ARJONA, propiedad diferenciada', 34)]
rows = ''.join(f'<div style="display:flex;justify-content:space-between;padding:9px 0;border-bottom:1px solid #C9C7C0"><span style="color:{NE}">{n}</span><span style="color:{CHD};font-weight:600">{p:02d}</span></div>' for n, p in idx)
P1.append(('lt', f'''
{hd('Índice', 'Contenido')}
<h1>Un sistema para los próximos diez años</h1>
<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:48px;margin-top:20px">{rows}</div>
''', 'Índice'))

# 3 PRESENTACIÓN
P1.append(('lt', f'''
{hd('01', 'Presentación')}
<h1>Un artista que cambia de etapa, no de historia</h1>
<div class="g2" style="margin-top:8px">
<div>
<p class="lead">Durante años, Sebastián Molina fue reconocido por interpretar a Ricardo Arjona. Este manual construye la marca de lo que sigue: un cantante con nombre, voz y obra propios.</p>
<p style="margin-top:18px">No es un logotipo aislado. Es un universo visual completo, pensado para acompañar al artista durante los próximos diez años: cómo se escribe su nombre, cómo se ve, cómo suena cuando habla y cómo se presenta ante el público, la prensa y los productores de otros países.</p>
<p>VIVO ARJONA no desaparece. Se conserva como una propiedad artística diferenciada, con su propia identidad, dentro de la trayectoria de Sebastián (página 34).</p>
</div>
<div class="col">
<div class="box"><h3>Cómo leer las imágenes</h3>
<p>Cada imagen lleva una etiqueta que dice de dónde viene. Ninguna imagen conceptual se presenta como registro real.</p>
<div class="row" style="margin-top:12px;gap:10px"><span class="tg r" style="position:static">Fotografía real · Instagram</span></div>
<p class="cap">Fotos existentes del artista, tomadas de su perfil público.</p>
<div class="row" style="margin-top:10px;gap:10px"><span class="tg c" style="position:static">Imagen conceptual · tablero</span></div>
<p class="cap">Referencias de estilo de los tableros de diseño. Se reemplazan por la sesión de fotos real.</p></div>
<div class="box"><h3>Qué no hace esta marca</h3>
<ul><li>No imita la imagen ni los recursos visuales de Arjona.</li><li>No usa micrófonos, notas, guitarras ni pentagramas como símbolos.</li><li>No altera el rostro, la edad ni las facciones de Sebastián.</li></ul></div>
</div></div>
<div class="row" style="position:absolute;left:64px;right:64px;bottom:96px;gap:16px">
{fig('r_musical.jpg', 210, 230, 'r')}{fig('r_ruta.jpg', 210, 230, 'r')}{fig('r_radio.jpg', 210, 230, 'r')}
</div>
''', 'Presentación'))


# 4-6 RUTAS
def ruta(letra, nombre, cls, concepto, just, pers, pal, tipo, logo_html, iso_html, app_html, foto, ventajas, lim):
    sw = ''.join(f'<div><div class="sw" style="background:{h};height:44px;border:1px solid #6665"></div><p class="code" style="margin-top:4px;white-space:nowrap">{n}<br>{h}</p></div>' for n, h in pal)
    return (cls, f'''
{hd('Rutas conceptuales', 'Ruta ' + letra)}
<h1>{nombre}</h1>
<div class="g2">
<div class="col" style="gap:14px">
<div><h3>Concepto</h3><p>{concepto}</p></div>
<div><h3>Justificación</h3><p>{just}</p></div>
<div><h3>Personalidad</h3><p>{pers}</p></div>
<div><h3>Paleta</h3><div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:12px">{sw}</div></div>
<div><h3>Tipografías</h3><p>{tipo}</p></div>
<div><h3>Dirección fotográfica</h3><p>{foto}</p></div>
</div>
<div class="col" style="gap:14px">
<div class="box" style="height:170px;display:flex;align-items:center;justify-content:center">{logo_html}</div>
<div class="row" style="gap:14px"><div class="box" style="width:120px;height:120px;display:flex;align-items:center;justify-content:center">{iso_html}</div><p class="cap" style="flex:1">Logotipo e isotipo de la ruta, dibujados para comparar. No son piezas finales.</p></div>
{app_html}
<div class="g2" style="gap:16px"><div><h3>Ventajas</h3><ul>{''.join('<li>'+v+'</li>' for v in ventajas)}</ul></div><div><h3>Limitaciones</h3><ul>{''.join('<li>'+v+'</li>' for v in lim)}</ul></div></div>
</div></div>
''', 'Ruta ' + letra)


P1.append(ruta('A', 'Editorial cinematográfica', 'dk',
    'Sebastián como protagonista de un cine de autor: retratos en clave baja, negro profundo, grano analógico y tipografía de libro.',
    'Da profundidad y peso a una trayectoria larga. Es la más alejada de la estética de show en vivo de VIVO ARJONA y la que mejor viaja a otros mercados.',
    'Reflexivo, elegante, sobrio, con una calidez contenida. Habla poco y con precisión.',
    [('Negro', NE), ('Grafito', GR), ('Piedra', PI), ('Blanco', BL), ('Champaña', CH)],
    'Montserrat Light espaciada para el nombre; Playfair Display para textos editoriales; Bebas Neue para placas.',
    logo(26, BL, CH, 2, 'center'), mono(48, BL, CH),
    f'<div class="row" style="gap:10px">{fig("c_foto1.jpg", 120, 150, "c", "Conceptual")}{fig("r_musical.jpg", 120, 150, "r", "Real")}<div class="box" style="flex:1;min-width:0;height:150px;display:flex;align-items:center;justify-content:center;background:#000;padding:8px"><p class="pf2 it" style="font-size:15px;color:{CH};text-align:center">Canciones. Historias. Verdad.</p></div></div>',
    'Luz lateral única, sombras profundas, 50–85 mm, grano fino, piel real sin retoque de facciones.',
    ['Distingue al artista de inmediato del show', 'Atemporal: soporta diez años', 'Lectura internacional'],
    ['Puede sentirse distante si se abusa del negro', 'Exige buena fotografía en cada pieza']))

P1.append(ruta('B', 'Artista contemporáneo', 'lt',
    'Un artista de catálogo digital: sistema gráfico limpio, minúsculas, grilla visible y fondos planos. Pensada para pantallas y plataformas.',
    'Facilita la producción rápida de piezas digitales y se adapta bien a portadas de singles y campañas pagas.',
    'Directo, actual, ordenado, con un humor seco.',
    [('Negro', '#111111'), ('Blanco', '#F7F7F5'), ('Gris', '#8C8C8C'), ('Hielo', '#A9C4D6'), ('Tinta', '#1F2A36')],
    'Syne para el nombre; Inter para textos e interfaces.',
    '<div style="font-family:Syne,sans-serif;font-weight:700;font-size:34px;letter-spacing:-.03em;color:#111;line-height:1">sebastián<br>molina.</div>',
    '<div style="width:70px;height:70px;border-radius:16px;background:#111;display:flex;align-items:center;justify-content:center;font-family:Syne,sans-serif;font-weight:700;color:#A9C4D6;font-size:28px">sm</div>',
    '<div class="row" style="gap:10px"><div style="width:110px;height:150px;background:#A9C4D6;padding:14px;display:flex;flex-direction:column;justify-content:space-between"><p style="font-family:Syne;font-weight:700;color:#111;font-size:18px">nuevo single</p><p style="font-family:Inter;color:#111">[Título]</p></div><div style="width:110px;height:150px;background:#111;padding:14px"><p style="font-family:Syne;font-weight:700;color:#F7F7F5;font-size:18px;line-height:1.1">sebastián molina.</p></div><div style="flex:1;height:150px;background:#E7E7E4"></div></div>',
    'Fondo liso de estudio, flash suave, color neutro, encuadres centrados y frontales.',
    ['Rápida de producir', 'Muy eficaz en plataformas digitales'],
    ['Se parece a muchas marcas actuales', 'Puede envejecer rápido', 'Poca emoción para su historia']))

P1.append(ruta('C', 'Identidad íntima', 'st',
    'El hombre antes que el artista: luz de ventana, texturas naturales, madera y lino. La marca se siente como una carta escrita a mano.',
    'Conecta con la comunidad actual, que lo sigue por cercanía, y con el costado sensible de su repertorio.',
    'Cálido, sensible, cercano, sin pose.',
    [('Café', '#2A211C'), ('Nogal', '#8B6A4F'), ('Arena', '#B9A48C'), ('Lino', '#F3ECE2'), ('Terracota', '#A4543A')],
    'Cormorant Garamond en cursiva para el nombre; Nunito Sans para textos.',
    '<div style="font-family:\'Cormorant Garamond\',serif;font-style:italic;font-size:44px;color:#2A211C;line-height:1">Sebastián Molina</div>',
    '<div style="width:74px;height:74px;border-radius:50%;border:1.5px solid #8B6A4F;display:flex;align-items:center;justify-content:center;font-family:\'Cormorant Garamond\',serif;font-style:italic;font-size:40px;color:#2A211C">S</div>',
    f'<div class="row" style="gap:10px">{fig("c_foto4.jpg", 150, 150, "c", "Conceptual")}<div style="width:150px;height:150px;background:#F3ECE2;padding:14px;display:flex;align-items:flex-end"><p style="font-family:\'Cormorant Garamond\',serif;font-style:italic;color:#2A211C;font-size:22px;line-height:1.1">Lo que viví, en canciones.</p></div><div style="flex:1;height:150px;background:#B9A48C"></div></div>',
    'Luz natural de ventana, hogar, manos, objetos personales, cámara en mano, colores tierra.',
    ['Máxima cercanía y verdad', 'Encaja con El Diván'],
    ['Escala peor a escenarios grandes', 'Menor peso internacional', 'Puede leerse como de autoayuda']))

# 7 SELECCIÓN
crit = [('Distancia visual con VIVO ARJONA', 'Alta', 'Media', 'Media'), ('Duración a diez años', 'Alta', 'Baja', 'Media'),
        ('Proyección internacional', 'Alta', 'Alta', 'Baja'), ('Cercanía con la comunidad', 'Media', 'Baja', 'Alta'),
        ('Facilidad de producción digital', 'Media', 'Alta', 'Media'), ('Encaje con Live Session y El Diván', 'Alta', 'Media', 'Alta')]
trs = ''.join(f'<tr><td>{c}</td><td style="color:{NE};font-weight:600">{a}</td><td>{b}</td><td>{x}</td></tr>' for c, a, b, x in crit)
P1.append(('lt', f'''
{hd('Rutas conceptuales', 'Dirección elegida')}
<h1>Ruta A, editorial cinematográfica, con la calidez de la C</h1>
<div class="g2">
<div>
<p class="lead">Elegimos la ruta A porque le da a la nueva etapa el peso de una obra de autor y la separa con claridad del espectáculo.</p>
<p style="margin-top:16px">De la ruta C tomamos la fotografía: luz natural, manos, objetos y momentos sin pose. Así la marca es elegante sin ser fría, y la comunidad que lo sigue por cercanía no se siente lejos.</p>
<p>La ruta B queda como lenguaje auxiliar para piezas pagas y de plataformas, siempre dentro de la paleta y las tipografías de la A.</p>
</div>
<table class="tbl" style="align-self:start"><tr><th>Criterio</th><th>A</th><th>B</th><th>C</th></tr>{trs}</table>
</div>
<div class="row" style="margin-top:36px;gap:16px">
<div style="flex:1;min-width:0;height:300px;background:{NE};display:flex;align-items:center;justify-content:center">{logo(18, BL, CH, 2, 'center')}</div>
{fig('c_hero.jpg', 220, 300, 'c')}{fig('r_musical.jpg', 220, 300, 'r')}
</div>
''', 'Dirección elegida'))

# 8 CONCEPTO
attrs = ['Identidad', 'Madurez artística', 'Sensibilidad', 'Autenticidad', 'Elegancia', 'Cercanía', 'Personalidad', 'Libertad creativa', 'Proyección internacional']
P1.append(('dk', f'''
{hd('02', 'Concepto de marca')}
<h1>Acento propio</h1>
<div class="g2" style="align-items:center">
<div>
<p class="lead">En castellano, la tilde marca dónde cae la voz. En SEBASTIÁN, cae en la última sílaba: la que todavía se está diciendo.</p>
<p style="margin-top:16px">Durante años, Sebastián cantó con el acento de otro. La marca convierte la tilde de su nombre en su signo: un trazo champaña, más largo y decidido que una tilde común, que dice “esta voz es mía”.</p>
<p>Es un recurso tipográfico original, sin íconos musicales, legible en tamaños chicos y fácil de reproducir en cualquier soporte.</p>
</div>
<div style="display:flex;justify-content:center"><div class="lg" style="font-size:260px;color:{BL};letter-spacing:0;line-height:1;padding-top:60px"><span class="acc">A<i style="background:{CH};height:.03em;top:.04em;left:.32em"></i></span></div></div>
</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:#333;margin-top:40px">
{''.join(f'<div style="background:{NE};padding:14px 0 14px 0"><p class="lg" style="font-size:13px;letter-spacing:.22em;color:{BL};white-space:normal">{a}</p></div>' for a in attrs)}
</div>
''', 'Concepto de marca'))

# 9 POSICIONAMIENTO
P1.append(('lt', f'''
{hd('03', 'Posicionamiento')}
<h1>Una voz probada en cientos de escenarios, que ahora canta su propia historia</h1>
<div class="g3" style="margin-top:6px">
<div><h3>Para quién</h3><p>La comunidad que ya lo sigue; oyentes de canción romántica y de autor en español, de 30 a 55 años; programadores, productores y medios de Latinoamérica, Estados Unidos y España.</p></div>
<div><h3>Qué ofrece</h3><p>Canciones que nacen de una vida en la ruta, cantadas por un intérprete con oficio de escenario y una presencia cálida y adulta.</p></div>
<div><h3>Por qué creerle</h3><p>Más de una década de escenarios con VIVO ARJONA y sus formatos (datos del artista, a confirmar), una comunidad grande y una voz entrenada en vivo.</p></div>
</div>
<h2 style="margin-top:36px">Arquitectura de marca</h2>
<svg width="666" height="280" viewBox="0 0 666 280" aria-label="Arquitectura de marca: Sebastián Molina como marca madre, con obra propia, Live Session y El Diván; VIVO ARJONA como propiedad separada">
<rect x="183" y="10" width="300" height="70" fill="{NE}"/>
<text x="333" y="52" text-anchor="middle" font-size="16" letter-spacing="5" fill="{BL}" font-weight="300">SEBASTIÁN MOLINA</text>
<line x1="333" y1="80" x2="333" y2="110" stroke="{CHD}" stroke-width="1.5"/><line x1="90" y1="110" x2="430" y2="110" stroke="{CHD}" stroke-width="1.5"/>
<line x1="90" y1="110" x2="90" y2="135" stroke="{CHD}" stroke-width="1.5"/><line x1="260" y1="110" x2="260" y2="135" stroke="{CHD}" stroke-width="1.5"/><line x1="430" y1="110" x2="430" y2="135" stroke="{CHD}" stroke-width="1.5"/>
<rect x="10" y="135" width="160" height="56" fill="#E4E2DC"/><text x="90" y="168" text-anchor="middle" font-size="14" fill="{NE}" font-weight="600">Obra propia</text>
<rect x="180" y="135" width="160" height="56" fill="#E4E2DC"/><text x="260" y="168" text-anchor="middle" font-size="14" fill="{NE}" font-weight="600">Live Session</text>
<rect x="350" y="135" width="160" height="56" fill="#E4E2DC"/><text x="430" y="168" text-anchor="middle" font-size="14" fill="{NE}" font-weight="600">El Diván</text>
<text x="90" y="212" text-anchor="middle" font-size="13" fill="#55544F">singles, discos, videoclips</text>
<text x="260" y="212" text-anchor="middle" font-size="13" fill="#55544F">sub-marca de formato</text>
<text x="430" y="212" text-anchor="middle" font-size="13" fill="#55544F">sub-marca de formato</text>
<rect x="526" y="135" width="130" height="56" fill="none" stroke="{VI}" stroke-width="1.5" stroke-dasharray="5 4"/>
<text x="591" y="160" text-anchor="middle" font-size="14" fill="{VI}" font-weight="600">VIVO ARJONA</text>
<text x="591" y="178" text-anchor="middle" font-size="13" fill="#55544F">propiedad aparte</text>
<text x="591" y="212" text-anchor="middle" font-size="13" fill="#55544F">Vivo, Íntimo,</text>
<text x="591" y="228" text-anchor="middle" font-size="13" fill="#55544F">Sinfónico, Acústico</text>
<line x1="483" y1="45" x2="591" y2="45" stroke="{VI}" stroke-width="1.2" stroke-dasharray="4 4"/><line x1="591" y1="45" x2="591" y2="135" stroke="{VI}" stroke-width="1.2" stroke-dasharray="4 4"/>
<text x="591" y="250" text-anchor="middle" font-size="13" fill="{VI}">firma: un espectáculo</text><text x="591" y="266" text-anchor="middle" font-size="13" fill="{VI}">de Sebastián Molina</text>
</svg>
<div class="box" style="margin-top:10px"><h3>Regla de arquitectura</h3><p>Las sub-marcas usan la paleta y la tipografía de la marca madre. VIVO ARJONA conserva su identidad roja y nunca comparte pieza, avatar ni color dominante con SEBASTIÁN MOLINA.</p></div>
''', 'Posicionamiento'))

# 10 MANIFIESTO
P1.append(('dk', f'''
{hd('04', 'Manifiesto')}
<div style="display:flex;flex-direction:column;gap:16px;margin-top:30px;width:600px">
<p class="lead" style="font-size:30px;line-height:1.25">Hay caminos que no se eligen. Se encuentran.</p>
<p class="lead">Durante años canté con una voz prestada. Con ella crucé fronteras, subí a escenarios que antes miraba desde la platea y conocí gente que todavía me escribe después de cada función. Esa voz me dio un oficio y un público. No vengo a devolverla con vergüenza. Vengo a agradecerla.</p>
<p class="lead">Pero dentro de cada canción ajena había un silencio mío. Un hombre esperando su turno, juntando frases en habitaciones de hotel, en la ruta, en camarines vacíos después del aplauso.</p>
<p class="lead">Hoy ese silencio tiene algo para decir.</p>
<p class="lead" style="color:{CH}">No es una ruptura. Es el acento cayendo, por fin, en mi propia sílaba.</p>
<p class="lead">Mi nombre es Sebastián Molina. Y esto recién empieza.</p>
</div>
<div style="position:absolute;left:52px;bottom:96px"><img src="img/firma_simple.jpg" alt="Firma Seba Molina" style="width:300px;height:92px;object-fit:contain"></div>
<p class="cap" style="position:absolute;right:64px;bottom:110px;width:220px;text-align:right">Reescrito a partir del texto base. La versión final se valida con Sebastián, en sus palabras.</p>
''', 'Manifiesto'))
