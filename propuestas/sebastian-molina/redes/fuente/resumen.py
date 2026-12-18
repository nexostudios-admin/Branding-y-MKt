# -*- coding: utf-8 -*-
# Resumen de 5 hojas A4 verticales de "Vuelo SM 2027" (mismo estilo que build.py)
# Uso: python3 resumen.py  -> ../resumen.html
import os, json, html as H
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
# Reutiliza estilos y ayudas del documento completo (todo lo anterior a la lista de páginas)
exec(open('build.py').read().split('\npages = []')[0])
OUT = os.path.join(HERE, '..') + '/'

flap = lambda s: '<span class="flap">' + ''.join(f'<span>{c}</span>' for c in s.replace(' ', '\u00a0')) + '</span>'
CSS2 = CSS + """
.pg{padding:84px 52px 56px}
.ft{left:52px;right:52px}
.hd{padding:0 52px}
.t2{font-size:13.5px;line-height:1.5}
.mini{border-radius:10px;overflow:hidden;background:#fff;border:1px solid #D8D6CF;display:grid;grid-template-columns:minmax(0,1fr) 78px}
.mini .m{padding:10px 14px;border-right:2px dashed #cfc9bd}
.mini .s{background:#f4f2ed;padding:10px 8px;text-align:center;display:flex;flex-direction:column;justify-content:center;gap:2px}
.mini h3{font-family:'Playfair Display',serif;font-weight:500;font-size:17px;line-height:1.2;margin:2px 0 5px}
.mini .hook{font-family:'Playfair Display',serif;font-style:italic;font-size:13.5px;line-height:1.38;color:#333}
.mini .meta{font-size:11.5px;font-weight:600;color:#7A6038}
.dep{width:100%;border-collapse:collapse;font-size:13px}
.dep td{padding:5px 8px;border-bottom:1px solid #222;vertical-align:top}
.dep td:first-child{font:400 17px/1.1 'Bebas Neue',sans-serif;color:#C8A97E;width:52px}
.dep th{font-size:11.5px;color:#8E8D89;text-align:left;font-weight:500;padding:0 8px 6px}
"""

def hdr(name):
    return f'<div class="hd"><span><b>SM 2027</b>&nbsp;&nbsp; BUE → MEX · Lanzamiento de carrera</span><span>{name}</span></div>'

def ft(name, n):
    return f'<div class="ft"><span>Sebastián Molina · Presente y Futuro · resumen</span><span>{name}</span><span>{n:02d} / 05</span></div>'

P = []

# 1 · Portada + idea --------------------------------------------------------
P.append(('dk', f'''
<svg width="794" height="1123" viewBox="0 0 794 1123" style="position:absolute;inset:0" aria-hidden="true">
<path d="M-40 520 C 200 330, 420 440, 560 240 S 760 80, 860 60" fill="none" stroke="#C8A97E" stroke-opacity=".3" stroke-width="1.5" stroke-dasharray="6 8"/></svg>
<div style="position:absolute;left:666px;top:92px">{plane(38,'#C8A97E',35)}</div>
<div style="position:relative;margin-top:-26px">
<p class="lab">Lanzamiento de carrera 2027 · resumen</p>
<h1 style="font-size:52px;line-height:1.02;margin:4px 0 12px">Presente y <i style="color:#C8A97E">Futuro</i></h1>
<p class="lead mut" style="font-size:18px;max-width:560px">Estrategia de redes, web y guiones para el despegue de Sebastián Molina, con México como primer destino.</p>
</div>
<div class="pass" style="position:relative;margin-top:26px;grid-template-columns:minmax(0,1fr) 130px">
<div class="top" style="padding:9px 22px"><span>Tarjeta de embarque</span><span>Vuelo SM 2027</span></div>
<div class="m" style="padding:16px 22px">
<div class="fld"><small>Pasajero</small></div><div style="margin:4px 0 14px">{logo(24,'#0A0A0A')}</div>
<div style="display:flex;align-items:center;gap:18px;margin-bottom:14px">
<div class="fld"><small>Origen</small><span class="code" style="font-size:52px">BUE</span></div>
<div style="flex:1;border-top:2px dashed #b9b2a3;position:relative;height:0"><span style="position:absolute;left:50%;top:-15px;transform:translateX(-50%)">{plane(28,'#7A6038',90)}</span></div>
<div class="fld" style="text-align:right"><small>Destino</small><span class="code" style="font-size:52px">MEX</span><small>CDMX · Guadalajara · Mérida</small></div></div>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;font-size:14px">
<div class="fld"><small>Embarque</small><b>28 dic</b></div><div class="fld"><small>Revelación</small><b>18 ene</b></div><div class="fld"><small>Escalas</small><b>Febrero</b></div><div class="fld"><small>Vuelo</small><b>Marzo</b></div></div>
</div>
<div class="s" style="padding:16px 12px"><div class="fld"><small>Clase</small><b>Presente y Futuro</b></div><div class="fld"><small>Asiento</small><b>Primera fila</b></div><div class="bars" style="margin-top:auto;height:46px"></div></div>
</div>
<div class="g2" style="margin-top:26px;gap:18px">
<div class="box"><p class="lab">Presente · Experiencia Arjona</p><p class="t2" style="color:#D8D6CF">VIVO ARJONA (2.000 a 5.000 personas, contado como un vuelo), Arjona Íntimo y Arjona a la carta (hasta 500). Siempre «un espectáculo de Sebastián Molina», como homenaje.</p></div>
<div class="box"><p class="lab">Futuro · canciones propias</p><p class="t2" style="color:#D8D6CF">Se insinúan con fragmentos, se cuentan sus historias, se estrena una en vivo en México (a confirmar) y se lanza el primer single.</p></div>
</div>
<div class="box" style="margin-top:16px;border-left:4px solid #C8A97E">
<p class="lab">Qué tiene que hacer Seba ahora</p>
<ol class="t2" style="color:#F1EFEA"><li>Grabar antes del 10 de enero los <b>10 guiones de la Fase 1</b> (hoja 4).</li><li>Aprobar la bio, la foto de perfil y los destacados nuevos (hoja 2).</li><li>Contarnos su historia real para los guiones marcados «antes de grabar».</li></ol>
</div>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px;margin-top:16px">
{''.join(f'<div class="box" style="padding:12px;text-align:center"><span class="bb" style="font-size:26px;color:#C8A97E">{d}</span><p style="font-size:12.5px;color:#B8B8B7;margin-top:2px">{t}</p></div>' for d,t in [('28 dic','Empiezan las pistas'),('18 ene','Se revela el vuelo'),('Febrero','Arjona a la carta'),('Marzo','VIVO ARJONA en CDMX')])}
</div>
<div style="position:absolute;left:52px;right:52px;bottom:46px;display:flex;justify-content:space-between;align-items:flex-end;font-size:13px;color:#B8B8B7">
<div>Propuesta de Fabricio Ortega · Dirección creativa · @Fabbenok<br>18 de diciembre de 2026</div><span class="tagx">NEXO PRODUCE</span></div>
''', None))

# 2 · Estrategia: mezcla, redes y web ---------------------------------------------
mix = [('Presente', 40, '#D8D6CF', '#0A0A0A'), ('México', 30, '#C8A97E', '#0A0A0A'), ('Futuro', 20, '#7A6038', '#F1EFEA'), ('Vida', 10, '#333', '#F1EFEA')]
P.append(('', f'''{hdr('Estrategia')}
<p class="lab">Carga a bordo</p>
<h1 style="font-size:32px;margin-bottom:12px">Qué publica Seba de enero a marzo</h1>
<div style="display:flex;height:70px;border-radius:10px;overflow:hidden">
{''.join(f'<div style="width:{p}%;background:{c};color:{t};padding:10px 12px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:13.5px">{n}</b><span class="bb" style="font-size:28px">{p}%</span></div>' for n,p,c,t in mix)}
</div>
<p class="t2 mut" style="margin-top:8px">Presente: shows, ensayos y público. México: la campaña. Futuro: fragmentos y el cuaderno de canciones. Vida: bitácora de ruta. Lo propio crece por etapas, según responda el público.</p>
<div class="g2" style="margin-top:22px;gap:22px">
<div>
<p class="lab">Estado de la aeronave · sus redes hoy</p>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;margin-bottom:12px">
<div class="box" style="padding:12px"><span class="bb" style="font-size:32px;color:#7A6038">160 mil</span><p class="mut" style="font-size:12.5px">seguidores en Instagram</p></div>
<div class="box" style="padding:12px"><span class="bb" style="font-size:32px;color:#7A6038">2.556</span><p class="mut" style="font-size:12.5px">publicaciones</p></div></div>
<p class="t2">Funciona el tono de diario de ruta, la prueba social de TV y teatros, y el formato restobar. Falta un plan: hoy la bio dice «Interpreto a Ricardo Arjona» y la foto de perfil es el logo de VIVO ARJONA.</p>
</div>
<div>
<p class="lab">Ajustes antes del despegue</p>
<div style="background:#fff;border:1px solid #D8D6CF;border-radius:14px;padding:14px">
<div style="display:flex;gap:12px;align-items:center"><div style="width:50px;height:50px;border-radius:50%;background:#0A0A0A;display:grid;place-items:center;flex:none;box-shadow:0 0 0 3px #C8A97E">{mono(20)}</div>
<div><b style="font-size:14px">sebastianmolinaokey</b><p class="mut" style="font-size:12px">Sebastián Molina</p></div></div>
<p class="t2" style="margin-top:10px">Cantante<br>Experiencia Arjona en vivo<br>Canciones propias en 2027<br>Próximo destino: México<br><span style="color:#7A6038">sebastianmolina.com</span></p>
</div>
<ul class="t2" style="margin-top:10px"><li>Foto de perfil: Seba solo.</li><li>Destacados: México 2027, Shows, Canciones, Prensa, Con Ricardo.</li><li>Sin #YoSoyRicardoArjona; enlace a la web.</li></ul>
</div></div>
<div style="margin-top:20px;display:grid;grid-template-columns:150px minmax(0,1fr);gap:22px;align-items:start">
<div class="phone" style="width:150px;border-width:5px;border-radius:22px"><img src="img/m-mexico.jpg" alt="La web en el celular: sección México 2027"></div>
<div><p class="lab">La web · prototipo</p><h2 style="font-size:21px">Dos puertas, Presente y Futuro; la bio lleva ahí</h2>
<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:0 18px;margin-top:6px">
{''.join(f'<div style="border-top:1px solid #D8D6CF;padding:7px 0"><b style="font-size:13.5px">{n}</b><p class="mut" style="font-size:12.5px;line-height:1.4">{d}</p></div>' for n,d in [('Inicio','Nombre, frase y botón a México.'),('Presente','Los formatos con contratación y aviso de homenaje.'),('Futuro','Primer single 2027 con aviso por correo.'),('México 2027','Tarjeta de embarque y elección de ciudad.'),('Agenda','Próximas fechas y las últimas realizadas.'),('Contratación','Formulario por tipo de show y ciudad.')])}
</div></div></div>
''', 'Estrategia'))

# 3 · Ruta de vuelo + calendario ---------------------------------------------------
wps = [('BUE', 'Insinuar', '28 dic a 10 ene', 'Pistas sin decir el destino: la valija, la hora de allá, la canción que le piden.'),
       ('?', 'Preguntar', '11 a 17 ene', '«¿A qué ciudad voy?» en comentarios e historias.'),
       ('✓', 'Revelar', '18 a 24 ene', 'Tarjeta de embarque con ciudades, anuncio oficial y venta. Se prende la pauta.'),
       ('$', 'Vender', 'desde 25 ene', 'Cuenta regresiva, dedicatorias y pedidos del público.'),
       ('MID GDL', 'Escalas', 'febrero', 'Arjona a la carta en Mérida y Guadalajara.'),
       ('MEX', 'El vuelo', 'marzo', 'VIVO ARJONA en la Ciudad de México y estreno de una canción propia (a confirmar).')]
route = ''
for i, (c, n, d, t) in enumerate(wps):
    big = i in (0, 5); last = i == 5
    route += (f'<div style="display:grid;grid-template-columns:62px 24px minmax(0,1fr);gap:10px;padding-bottom:{0 if last else 7}px">'
              f'<div style="text-align:right"><span class="bb" style="font-size:{22 if big else 17}px;color:{"#C8A97E" if big else "#8E8D89"}">{c}</span></div>'
              f'<div style="position:relative">{"" if last else "<span style=\'position:absolute;left:11px;top:20px;bottom:-14px;border-left:2px dashed #C8A97E\'></span>"}'
              f'<span style="position:absolute;left:3px;top:3px;width:16px;height:16px;border-radius:50%;border:2px solid #C8A97E;background:{"#C8A97E" if big else "#0A0A0A"}"></span></div>'
              f'<div class="box" style="padding:8px 14px"><div style="display:flex;justify-content:space-between;gap:8px"><b style="font-size:15px">{n}</b><span class="st" style="font-size:12px">{d}</span></div>'
              f'<p style="font-size:13px;color:#D8D6CF;line-height:1.4">{t}</p></div></div>')
cal = [('28 DIC', 'Insinuar', 'MX01 · PR07 · MX03 · FU01'), ('04 ENE', 'Insinuar', 'MX02 · PR03 · FU02 · PR05'), ('11 ENE', 'Preguntar', 'MX04 · PR01 · MX06 · FU03'),
       ('18 ENE', 'Revelar', 'MX07 · MX08 · PR02 · PR04'), ('25 ENE', 'Vender', 'MX12 · PR09 · FU04 · PR06'), ('01 FEB', 'Vender', 'MX09 · PR10 · FU05 · RE03'),
       ('08 FEB', 'Escalas', 'Piezas de cada ciudad · PR08 · RE04'), ('MAR', 'El vuelo', 'FU07 · FU06 · FU08')]
P.append(('dk', f'''{hdr('Campaña')}
<p class="lab">Ruta de vuelo · campaña en redes</p>
<h1 style="font-size:32px;margin-bottom:8px">Próximo destino: México</h1>
<p class="t2 mut" style="margin-bottom:14px">Seba no anuncia de golpe: deja pistas, pregunta a qué ciudad ir y recién entonces revela el vuelo. Revelar exige salas confirmadas con Gerardo Sherry.</p>
{route}
<div class="board" style="margin-top:16px;padding:12px 14px"><table style="border-spacing:0 4px">
<thead><tr><th>Semana</th><th>Movimiento</th><th>Reels y TikTok (4 por semana)</th></tr></thead>
<tbody>{''.join(f'<tr><td style="width:150px;padding:6px 8px">{flap(w)}</td><td class="st" style="width:96px;padding:6px 8px">{m}</td><td style="font-size:13.5px;padding:6px 8px">{r}</td></tr>' for w,m,r in cal)}</tbody></table></div>
<p style="font-size:12.5px;color:#B8B8B7;margin-top:8px">Además: historias todos los días (RE01), encuesta semanal (RE02) y un vivo cada dos semanas.</p>
''', 'Campaña'))

# 4 · Fase 1: 10 guiones ---------------------------------------------------------------
G = json.load(open('guiones.json'))
f1 = [g for g in G if g.get('f1')]
def mini(g):
    fm = g['fm'].split(' · ')
    return (f'<div class="mini"><div class="m"><p class="meta">{GN[g["g"]]} · {H.escape(g["cu"])}</p><h3>{H.escape(g["t"])}</h3>'
            f'<p class="hook">{H.escape(g["gh"])}</p></div>'
            f'<div class="s"><span class="bb" style="font-size:26px;color:#7A6038">{g["c"]}</span><span style="font-size:11.5px;font-weight:600">{H.escape(fm[-1])}</span></div></div>')
P.append(('', f'''{hdr('Fase 1')}
<p class="lab">Tarjetas de embarque · Fase 1</p>
<h1 style="font-size:32px;margin-bottom:6px">Los 10 guiones para grabar antes del 10 de enero</h1>
<p class="t2 mut" style="margin-bottom:14px">Son disparadores, no textos para leer: el gancho de los primeros segundos y Seba lo cuenta con sus palabras. Cada guion completo (qué dice, cierre, texto en pantalla y cómo grabarlo) está en el documento extendido.</p>
<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px">{''.join(mini(g) for g in f1)}</div>
''', 'Fase 1'))

# 5 · Resto de guiones + reglas + pendientes ---------------------------------------
rest = [g for g in G if not g.get('f1')]
half = (len(rest) + 1) // 2
def deptab(gs):
    return ('<table class="dep"><thead><tr><th></th><th>Guion</th><th>Momento</th></tr></thead><tbody>' +
            ''.join(f'<tr><td>{g["c"]}</td><td style="color:#F1EFEA">{H.escape(g["t"])}</td><td style="color:#B8B8B7;font-size:12.5px;white-space:nowrap">{H.escape(g["cu"].split(" · ")[0])}</td></tr>' for g in gs) + '</tbody></table>')
P.append(('dk', f'''{hdr('Guiones y reglas')}
<p class="lab">Próximas salidas · los otros 24 guiones</p>
<div class="g2" style="gap:18px;margin-top:4px">{deptab(rest[:half])}{deptab(rest[half:])}</div>
<div class="g2" style="gap:16px;margin-top:18px">
<div class="box" style="padding:14px 16px"><p class="lab">Sí</p><ul class="t2" style="color:#D8D6CF;font-size:13px"><li>Firmar «un espectáculo de Sebastián Molina».</li><li>Nombrar a Arjona con gratitud, como autor.</li><li>Captions en «tú» para México; subtítulos siempre.</li><li>Cara y frase en los primeros dos segundos.</li></ul></div>
<div class="box" style="padding:14px 16px"><p class="lab" style="color:#e0646d">No</p><ul class="t2" style="color:#D8D6CF;font-size:13px"><li>«Soy Arjona», «el doble de Arjona».</li><li>Audios, fotos o videos originales de Arjona.</li><li>Estereotipos de México.</li><li>Prometer fechas o inventar historias.</li></ul></div>
</div>
<div class="box" style="margin-top:12px;padding:14px 16px"><p class="lab">Pendientes antes del despegue</p>
<p class="t2" style="color:#D8D6CF;font-size:13px">Ciudades, salas y fechas con Gerardo Sherry (antes del 18 ene) · historia real de Seba · cuántas canciones propias hay y cuál se muestra · cifras de VIVO ARJONA a verificar · seguidores de México · consulta legal sobre el uso del nombre «Arjona».</p></div>
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:16px">
<p style="font-size:12.5px;color:#B8B8B7">Propuesta de Fabricio Ortega · Dirección creativa · @Fabbenok</p><span class="tagx">NEXO PRODUCE</span></div>
''', 'Guiones y reglas'))

secs = []
for i, (cls, body, name) in enumerate(P, 1):
    secs.append(f'<section class="pg {cls}">{body}{"" if name is None else ft(name, i)}</section>')
html = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Presente y Futuro: resumen en 5 hojas</title>
<meta name="claude:search" content="Resumen de cinco hojas A4 verticales de la estrategia de lanzamiento de carrera de un cantante con estética de vuelo: tarjeta de embarque, ruta de campaña, calendario y guiones para redes.">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,400..700;1,400..700&family=Bebas+Neue&display=swap">
<style>{CSS2}</style></head><body>
{''.join(secs)}
<script>{{const f=()=>{{const z=Math.min(1,(window.innerWidth-24)/794);document.querySelectorAll('.pg').forEach(p=>p.style.zoom=z)}};if(!window.matchMedia('print').matches){{f();addEventListener('resize',f)}}}}</script>
</body></html>'''
open(OUT + 'resumen.html', 'w').write(html)
print('resumen.html', len(P), 'hojas')
