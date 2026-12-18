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
.dep{width:100%;border-collapse:collapse;font-size:12.5px}
.dep td{padding:4px 6px;border-bottom:1px solid #222;vertical-align:top}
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
<p class="lead mut" style="font-size:18px;max-width:560px">Estrategia de redes, web, guiones y management para el despegue de Sebastián Molina, con México como primer destino.</p>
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
{''.join(f'<div class="box" style="padding:12px;text-align:center"><span class="bb" style="font-size:26px;color:#C8A97E">{d}</span><p style="font-size:12.5px;color:#B8B8B7;margin-top:2px">{t}</p></div>' for d,t in [('28 dic','Empiezan las pistas'),('18 ene','La voz tiene rostro'),('Febrero','Arjona a la carta'),('Marzo','VIVO ARJONA en CDMX')])}
</div>
<div style="position:absolute;left:52px;right:52px;bottom:46px;display:flex;justify-content:space-between;align-items:flex-end;font-size:13px;color:#B8B8B7">
<div>Propuesta de Fabricio Benjamin Ortega · @fabbenok · Director creativo · Nexo Produce<br>Integra la estrategia de management de Gerardo Muñoz (Jerry)<br>18 de diciembre de 2026 · versión 2</div><span class="tagx">NEXO PRODUCE</span></div>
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
<div class="g2" style="margin-top:20px;gap:22px">
<div><p class="lab">La web · prototipo</p><h2 style="font-size:20px">Dos puertas: Presente y Futuro</h2>
<p class="t2">Inicio, Presente (los shows con contratación), Futuro (primer single con aviso por correo), México 2027 (elección de ciudad), Agenda y Contratación. La bio de Instagram lleva ahí.</p></div>
<div><p class="lab">En tierra · estrategia de Gerardo Muñoz (Jerry)</p><h2 style="font-size:20px">Posicionar, proyectar, desarrollar</h2>
<ul class="t2"><li><b>Carpeta 1, medios:</b> reel personal emotivo, reel en acción, press kit simple y pro, sesión de fotos con el look y composite para marcas.</li><li><b>Carpeta 2, ventas:</b> ficha técnica de los dos shows.</li><li>Showcase ante medios y VIP, tour de medios y entrenamiento dos veces por semana.</li></ul></div>
</div>
''', 'Estrategia'))

# 3 · Dos carriles + calendario conjunto ----------------------------------------
cal = [('28 DIC', '1 · La pregunta', 'MX01 · MX03 · FU02', 'Sesión de fotos'),
       ('04 ENE', '2 · Contradicciones', 'MX02 · MX10 · FU03', 'Reels y press kit'),
       ('11 ENE', '3 · Las señales', 'MX04 · MX06 · MX05', 'Carpeta 2 · invitaciones'),
       ('18 ENE', '4 · La revelación', 'MX07 · MX08 · PR07 · PR01', 'Boletín · tour de medios'),
       ('25 ENE', '5 · La invitación', 'PR03 · PR02 · PR04 cover · MX12', 'Showcase medios y VIP'),
       ('01 FEB', '6 · Contrataciones', 'FU01 inédita · PR05 · PR09 · MX09', 'Empresarios'),
       ('08 FEB', '7 · Conoce el show', 'PR06 · PR10 · FU04 · RE03', 'Escalas MID · GDL'),
       ('MAR', 'El vuelo', 'FU07 estreno · FU06 · FU08', 'VIVO ARJONA CDMX')]
P.append(('dk', f'''{hdr('Campaña')}
<p class="lab">Dos carriles, un vuelo · con la campaña de Gerardo Muñoz (Jerry)</p>
<h1 style="font-size:30px;margin-bottom:8px">El misterio busca público nuevo; Seba cuida al que ya tiene</h1>
<div class="g3" style="gap:12px;margin-top:10px">
<div class="box" style="padding:12px 14px"><p class="lab" style="color:#e0646d">Carril 1 · #UnaVozMilHistorias</p><p style="font-size:13px;color:#D8D6CF;line-height:1.45">Idea de Jerry: silueta sin nombre, 4 semanas de misterio y 3 de invitación, en una cuenta de campaña nueva con pauta en México.</p></div>
<div class="box" style="padding:12px 14px"><p class="lab">Carril 2 · cuenta de Seba</p><p style="font-size:13px;color:#D8D6CF;line-height:1.45">«Próximo destino: México»: insinúa el viaje y pregunta a qué ciudad ir, sin nombrar los shows hasta el 18 de enero.</p></div>
<div class="box" style="padding:12px 14px"><p class="lab">En tierra · management</p><p style="font-size:13px;color:#D8D6CF;line-height:1.45">Carpetas, showcase, tour de medios y reuniones con empresarios.</p></div>
</div>
<div style="margin-top:12px;border:1px solid #8E1F2B;border-radius:10px;padding:10px 14px;font-size:13px;color:#D8D6CF"><b style="color:#F1EFEA">18 de enero, se unen:</b> 15 segundos de voz a oscuras, se prende la luz y es Seba. En su cuenta, la tarjeta de embarque con los dos shows: Arjona a la carta y VIVO ARJONA.</div>
<div class="board" style="margin-top:14px;padding:10px 12px"><table style="border-spacing:0 4px">
<thead><tr><th>Semana</th><th>#UnaVozMilHistorias</th><th>Cuenta de Seba</th><th>En tierra</th></tr></thead>
<tbody>{''.join(f'<tr><td style="width:138px;padding:6px 8px">{flap(w)}</td><td class="st" style="width:150px;padding:6px 8px;color:#e0646d">{m}</td><td style="font-size:13px;padding:6px 8px">{r}</td><td style="font-size:12px;color:#B8B8B7;width:130px;padding:6px 8px">{h}</td></tr>' for w,m,r,h in cal)}</tbody></table></div>
<p style="font-size:12.5px;color:#B8B8B7;margin-top:8px">Cuenta de Seba: 3 reels por semana hasta la revelación y 4 desde el 18; historias todos los días (RE01). Revelar exige ciudades y salas confirmadas con Jerry.</p>
''', 'Campaña'))

# 4 · Fase 1: 10 guiones ---------------------------------------------------------------
G = json.load(open('guiones.json'))
import re
MES = {'dic': 0, 'ene': 1, 'feb': 2}
def fecha(g):
    m = re.search(r'(\d+) (dic|ene|feb)', g['cu'])
    return (MES[m.group(2)], int(m.group(1))) if m else (9, 0)
f1 = sorted([g for g in G if g.get('f1')], key=fecha)
def mini(g):
    fm = g['fm'].split(' · ')
    return (f'<div class="mini"><div class="m"><p class="meta">{GN[g["g"]]} · {H.escape(g["cu"])}</p><h3>{H.escape(g["t"])}</h3>'
            f'<p class="hook">{H.escape(g["gh"])}</p></div>'
            f'<div class="s"><span class="bb" style="font-size:26px;color:#7A6038">{g["c"]}</span><span style="font-size:11.5px;font-weight:600">{H.escape(fm[-1])}</span></div></div>')
P.append(('', f'''{hdr('Fase 1')}
<p class="lab">Tarjetas de embarque · Fase 1</p>
<h1 style="font-size:32px;margin-bottom:6px">Los 10 guiones para grabar antes del 10 de enero</h1>
<p class="t2 mut" style="margin-bottom:14px">Son disparadores, no textos para leer: cada tarjeta trae el gancho de los primeros segundos y Seba lo cuenta con sus palabras. Cada guion completo (qué dice, cierre, texto en pantalla y cómo grabarlo) está en los documentos de las etapas 2 y 3.</p>
<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px">{''.join(mini(g) for g in f1)}</div>
''', 'Fase 1'))

# 5 · Resto de guiones + reglas + pendientes ---------------------------------------
rest = [g for g in G if not g.get('f1')]
half = (len(rest) + 1) // 2
def deptab(gs):
    return ('<table class="dep"><thead><tr><th></th><th>Guion</th><th>Momento</th></tr></thead><tbody>' +
            ''.join(f'<tr><td>{g["c"]}</td><td style="color:#F1EFEA">{H.escape(g["t"])}</td><td style="color:#B8B8B7;font-size:12.5px;white-space:nowrap">{H.escape(g["cu"].split(" · ")[0].split(",")[0])}</td></tr>' for g in gs) + '</tbody></table>')
P.append(('dk', f'''{hdr('Guiones y reglas')}
<p class="lab">Próximas salidas · los otros 24 guiones</p>
<div class="g2" style="gap:18px;margin-top:4px">{deptab(rest[:half])}{deptab(rest[half:])}</div>
<div class="g2" style="gap:16px;margin-top:12px">
<div class="box" style="padding:14px 16px"><p class="lab">Sí</p><ul class="t2" style="color:#D8D6CF;font-size:13px"><li>Firmar «un espectáculo de Sebastián Molina» y nombrar a Arjona con gratitud.</li><li>Captions en «tú» para México; subtítulos siempre.</li><li>Honestidad: es un homenaje y Seba es el intérprete.</li></ul></div>
<div class="box" style="padding:14px 16px"><p class="lab" style="color:#e0646d">No</p><ul class="t2" style="color:#D8D6CF;font-size:13px"><li>«Soy Arjona», «el doble de Arjona» o material original de Arjona.</li><li>Antes del 18 ene: nombrar los shows o sumarse a #UnaVozMilHistorias desde su cuenta.</li><li>Estereotipos de México; prometer fechas o inventar historias.</li></ul></div>
</div>
<div class="box" style="margin-top:12px;padding:14px 16px"><p class="lab">Pendientes antes del despegue</p>
<p class="t2" style="color:#D8D6CF;font-size:13px">Ciudades y salas (antes del 18 ene) · cuenta y pauta del misterio (antes del 28 dic) · foto oficial y audio de 15 s · historia real de Seba · canciones propias listas · canción del cover · cifras de VIVO ARJONA · consulta legal por el nombre «Arjona».</p></div>
<div style="margin-top:14px;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:14px">
<div class="pass" style="grid-template-columns:minmax(0,1fr);box-shadow:none;border-radius:10px">
<div class="top" style="padding:7px 16px;font-size:12px"><span>Contacto · México</span><span class="bb" style="font-size:18px">MEX</span></div>
<div style="padding:9px 16px;font-size:13px;line-height:1.5"><b style="font-size:14.5px">Gerardo Muñoz (Jerry)</b> · management en México<br>+52 55 4345 7279 · jerrymv@me.com<br>Instagram @jerry70_10</div></div>
<div class="pass" style="grid-template-columns:minmax(0,1fr);box-shadow:none;border-radius:10px">
<div class="top" style="padding:7px 16px;font-size:12px"><span>Contacto · Argentina</span><span class="bb" style="font-size:18px">BUE</span></div>
<div style="padding:9px 16px;font-size:13px;line-height:1.5"><b style="font-size:14.5px">Fabricio Benjamin Ortega</b><br>Director creativo · Nexo Produce<br>Instagram @fabbenok</div></div>
</div>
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
