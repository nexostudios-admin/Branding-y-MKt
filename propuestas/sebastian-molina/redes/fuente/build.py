# -*- coding: utf-8 -*-
# Documento vertical A4 "Vuelo SM 2027 · Presente y Futuro" (estética de vuelo)
# Uso: python3 build.py measure  -> measure.html (mide alturas de las tarjetas)
#      python3 build.py           -> index.html (usa heights.json)
import json, sys, html as H

OUT = __import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)), '..') + '/'
G = json.load(open('guiones.json'))
GN = {'mx': 'México', 'pr': 'Presente', 'fu': 'Futuro', 're': 'Recurrentes'}
GC = {'mx': '#C8A97E', 'pr': '#333333', 'fu': '#7A6038', 're': '#415161'}
e = lambda s: H.escape(str(s), quote=True)

SEARCH = ("Documento vertical en hojas A4 con la estrategia de lanzamiento de carrera de un cantante, diseñado como un vuelo: "
          "portada en forma de tarjeta de embarque, índice como tablero de salidas, campaña como ruta de vuelo y 34 guiones para redes "
          "presentados como tarjetas de embarque. Negro, blanco cálido y champaña.")

CSS = """
/* VOICE clara, cálida, de equipo creativo que prepara un despegue
   IDEA el lanzamiento de carrera como un vuelo: tarjeta, tablero, ruta, embarque
   PICTURE tarjetas de embarque, tablero de salidas y la ruta BUE a MEX dibujada
   COLOUR negro profundo, blanco cálido, champaña como acento; grafito y pizarra por grupo
   TYPE Montserrat 15 px para leer, Playfair Display en títulos, Bebas Neue en códigos de vuelo
   LAYOUT hojas A4 verticales apiladas; en pantallas chicas se reducen enteras */
:root{--ne:#0A0A0A;--ca:#1E1E1E;--gr:#333;--pi:#D8D6CF;--bl:#F1EFEA;--ch:#C8A97E;--chd:#7A6038;--ce:#706F6B;--pz:#415161}
@page{size:A4;margin:0}
*{box-sizing:border-box;min-width:0}
html,body{margin:0;background:#262626;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:15px/1.55 Montserrat,Arial,sans-serif;padding:16px 0;color:var(--ne)}
.pg{width:794px;height:1123px;margin:0 auto 16px;position:relative;overflow:hidden;padding:92px 60px 70px;break-after:page;background:var(--bl)}
.dk{background:var(--ne);color:var(--bl)}
@media print{body{padding:0;background:none}.pg{margin:0;zoom:1!important}}
h1,h2,h3,p{margin:0}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:38px;line-height:1.1;margin-bottom:18px}
h2{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:24px;line-height:1.2;margin-bottom:8px}
.lab{font-size:12.5px;font-weight:600;color:var(--chd);margin-bottom:4px}
.dk .lab{color:var(--ch)}
.lead{font-family:'Playfair Display',Georgia,serif;font-size:20px;line-height:1.45}
p+p{margin-top:10px}
.mut{color:#5d5c58}.dk .mut{color:#B8B8B7}
ul,ol{margin:0;padding-left:20px}li{margin-bottom:6px}
.bb{font-family:'Bebas Neue',Impact,sans-serif;font-weight:400;letter-spacing:.03em;line-height:1}
.g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:26px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
/* cabecera y pie de cada hoja */
.hd{position:absolute;left:0;right:0;top:0;height:52px;display:flex;align-items:center;justify-content:space-between;padding:0 60px;background:var(--ne);color:var(--bl);font-size:13px}
.hd b{font-family:'Bebas Neue',sans-serif;font-weight:400;font-size:20px;letter-spacing:.06em;color:var(--ch)}
.hd::after{content:"";position:absolute;left:0;right:0;bottom:-6px;height:6px;background:radial-gradient(circle at 6px 0,transparent 3px,var(--ne) 3.5px) 0 0/12px 6px repeat-x}
.dk .hd{border-bottom:1px solid #2a2a2a}
.ft{position:absolute;left:60px;right:60px;bottom:26px;display:flex;justify-content:space-between;font-size:12.5px;color:#706F6B}
.dk .ft{color:#8E8D89}
/* logo */
.lg{font-weight:300;text-transform:uppercase;letter-spacing:.3em;line-height:1.25;white-space:nowrap}
.lg>span{display:block}
.acc{position:relative;display:inline-block}
.acc i{position:absolute;display:block;left:.3em;top:.13em;width:.5em;height:.05em;background:var(--ch);transform:rotate(-28deg);transform-origin:0 50%}
.mn{font-family:'Playfair Display',serif;font-weight:600;letter-spacing:-.06em;line-height:1;white-space:nowrap}
.mn .acc i{top:.1em;width:.42em}
/* tarjeta de embarque */
.pass{display:grid;grid-template-columns:minmax(0,1fr) 150px;background:var(--bl);color:var(--ne);border-radius:14px;overflow:hidden;box-shadow:0 30px 60px #0008}
.pass .top{grid-column:1/-1;background:var(--ch);color:var(--ne);display:flex;justify-content:space-between;align-items:center;padding:12px 24px;font-size:13px;font-weight:600}
.pass .m{padding:22px 24px;border-right:2px dashed #b9b2a3}
.pass .s{padding:22px 16px;background:#e9e6df;display:flex;flex-direction:column;gap:12px}
.fld small{display:block;font-size:12.5px;color:#706F6B}
.fld b{font-weight:600}
.code{font-family:'Bebas Neue',sans-serif;font-size:64px;line-height:.9}
.bars{height:58px;background:repeating-linear-gradient(90deg,#1E1E1E 0 2px,transparent 2px 4px,#1E1E1E 4px 5px,transparent 5px 9px,#1E1E1E 9px 12px,transparent 12px 14px)}
/* tablero de salidas */
.board{background:#111;border-radius:10px;padding:18px;border:1px solid #2a2a2a}
.board table{width:100%;border-collapse:separate;border-spacing:0 6px}
.board th{font-size:12.5px;color:#8E8D89;text-align:left;font-weight:500;padding:0 10px}
.board td{background:#1a1a1a;padding:12px 10px;color:var(--bl);font-size:15px;vertical-align:middle}
.board td:first-child{border-radius:6px 0 0 6px}.board td:last-child{border-radius:0 6px 6px 0}
.flap{display:inline-flex;gap:3px}
.flap span{display:inline-block;width:20px;height:30px;background:#262626;border-radius:3px;color:var(--ch);font:400 21px/30px 'Bebas Neue',sans-serif;text-align:center;position:relative}
.flap span::after{content:"";position:absolute;left:0;right:0;top:50%;height:1px;background:#0a0a0a}
.st{font-size:13px;font-weight:600;color:var(--ch)}
/* tarjetas de guion */
.gu{border-radius:12px;overflow:hidden;background:#fff;display:grid;grid-template-columns:minmax(0,1fr) 112px;border:1px solid #D8D6CF;margin-bottom:16px}
.gu .tp{grid-column:1/-1;display:flex;justify-content:space-between;align-items:center;padding:7px 18px;font-size:13px;font-weight:600;color:#fff}
.gu .m{padding:13px 18px 14px;border-right:2px dashed #cfc9bd;display:grid;gap:7px;font-size:13.5px;line-height:1.45}
.gu .s{background:#f4f2ed;padding:13px 11px;display:flex;flex-direction:column;gap:8px;font-size:12.5px}
.gu h3{font-family:'Playfair Display',serif;font-weight:500;font-size:21px;line-height:1.15}
.gu .hook{font-family:'Playfair Display',serif;font-style:italic;font-size:15px;line-height:1.35;background:#f6efe3;padding:7px 12px;border-left:3px solid var(--ch)}
.gu ol{padding-left:18px}.gu li{margin-bottom:3px}
.gu .two{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:7px 16px}
.gu .ojo{font-size:13px;background:#fbf3e4;padding:7px 10px;border-left:3px solid #B3232F}
.gu .s .code{font-size:42px}
.gu .fld small{font-size:11.5px;font-weight:600;letter-spacing:.02em;color:#7A6038}
.stamp{border:2px solid #B3232F;color:#B3232F;font-weight:700;font-size:12.5px;text-align:center;padding:4px;transform:rotate(-6deg);border-radius:4px}
.gp{padding:70px 60px 46px}
.box{background:#fff;border:1px solid #D8D6CF;border-radius:12px;padding:20px}
.dk .box{background:#151515;border-color:#2a2a2a}
.phone{width:206px;border-radius:28px;border:7px solid #1a1a1a;overflow:hidden;box-shadow:0 0 0 1px #444,0 20px 40px #0007;background:#000;flex:none}
.phone img{width:100%;display:block}
.chk{list-style:none;padding:0}
.chk li{padding-left:30px;position:relative;margin-bottom:10px}
.chk li::before{content:"";position:absolute;left:0;top:2px;width:18px;height:18px;border:2px solid var(--chd);border-radius:4px}
.chk.no li::before{border-color:#B3232F;background:linear-gradient(45deg,transparent 45%,#B3232F 45% 55%,transparent 55%),linear-gradient(-45deg,transparent 45%,#B3232F 45% 55%,transparent 55%)}
.chk.si li::before{background:linear-gradient(var(--chd),var(--chd)) 4px 4px/6px 6px no-repeat}
.tagx{display:inline-block;border:1px solid var(--ch);color:var(--ch);padding:3px 9px;font-size:11.5px;letter-spacing:.2em;font-weight:600}
"""


def logo(size, color='#F1EFEA'):
    return f'<div class="lg" style="font-size:{size}px;color:{color}"><span>Sebasti<span class="acc">A<i></i></span>n</span><span>Molina</span></div>'


def mono(size, color='#F1EFEA'):
    return f'<div class="mn" style="font-size:{size}px;color:{color}">S<span class="acc">M<i></i></span></div>'


PLANE = ('<svg width="{w}" height="{w}" viewBox="0 0 64 64" aria-hidden="true" style="transform:rotate({r}deg)">'
         '<path fill="{c}" d="M32 2c2.2 0 3.6 2.4 3.6 5.6V24l22.4 13v5.6L35.6 35v15l7 5.2V60L32 57l-10.6 3v-4.8l7-5.2V35L6 42.6V37l22.4-13V7.6C28.4 4.4 29.8 2 32 2z"/></svg>')


def plane(w=28, c='#C8A97E', r=90):
    return PLANE.format(w=w, c=c, r=r)


def hd(gate, name, dark=False):
    return f'<div class="hd"><span><b>SM 2027</b>&nbsp;&nbsp; BUE → MEX · Lanzamiento de carrera</span><span>Puerta {gate:02d} · {name}</span></div>'


pages = []  # (cls, body, footer_name)

# 1 PORTADA ------------------------------------------------------------
pages.append(('dk', f'''
<svg width="794" height="1123" viewBox="0 0 794 1123" style="position:absolute;inset:0" aria-hidden="true">
<path d="M-40 980 C 200 760, 420 900, 560 520 S 760 160, 860 120" fill="none" stroke="#C8A97E" stroke-opacity=".35" stroke-width="1.5" stroke-dasharray="6 8"/>
<circle cx="560" cy="520" r="5" fill="#C8A97E" fill-opacity=".6"/></svg>
<div style="position:absolute;left:660px;top:150px">{plane(44,'#C8A97E',35)}</div>
<div style="position:relative;padding-top:20px">
<p class="lab">Lanzamiento de carrera 2027</p>
<h1 style="font-size:64px;line-height:1.02;margin:6px 0 18px">Presente<br>y <i style="color:#C8A97E">Futuro</i></h1>
<p class="lead mut" style="max-width:520px">Estrategia de redes, web y guiones para el despegue de Sebastián Molina.</p>
</div>
<div class="pass" style="position:relative;margin-top:60px">
<div class="top"><span>Tarjeta de embarque</span><span>Vuelo SM 2027</span></div>
<div class="m">
<div class="fld"><small>Pasajero</small></div>
<div style="margin:6px 0 20px">{logo(30,'#0A0A0A')}</div>
<div style="display:flex;align-items:center;gap:20px;margin-bottom:22px">
<div class="fld"><small>Origen</small><span class="code">BUE</span><small>Buenos Aires</small></div>
<div style="flex:1;border-top:2px dashed #b9b2a3;position:relative;height:0;margin-top:-10px"><span style="position:absolute;left:50%;top:-16px;transform:translateX(-50%)">{plane(30,'#7A6038',90)}</span></div>
<div class="fld" style="text-align:right"><small>Destino</small><span class="code">MEX</span><small>CDMX · Guadalajara · Mérida</small></div>
</div>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px">
<div class="fld"><small>Embarque</small><b>28 dic 2026</b></div>
<div class="fld"><small>Revelación</small><b>18 ene 2027</b></div>
<div class="fld"><small>Escalas</small><b>Febrero</b></div>
<div class="fld"><small>Vuelo</small><b>Marzo</b></div>
</div>
</div>
<div class="s"><div class="fld"><small>Clase</small><b>Presente y Futuro</b></div><div class="fld"><small>Puerta</small><span class="code" style="font-size:44px">01</span></div><div class="fld"><small>Asiento</small><b>Primera fila</b></div><div class="bars" style="margin-top:auto"></div></div>
</div>
<div style="position:absolute;left:60px;right:60px;bottom:54px;display:flex;justify-content:space-between;align-items:flex-end;font-size:14px;color:#B8B8B7">
<div>Propuesta de Fabricio Ortega · Dirección creativa<br>18 de diciembre de 2026</div><span class="tagx">NEXO PRODUCE</span></div>
''', None))

# 2 TABLERO DE SALIDAS (índice) -----------------------------------------
idx = [(1, 'Briefing del capitán', 3, 'A tiempo'), (2, 'Dos rutas: Presente y Futuro', 4, 'A tiempo'), (3, 'Carga a bordo: la mezcla', 5, 'A tiempo'),
       (4, 'Estado de la aeronave: sus redes hoy', 6, 'Revisión'), (5, 'La web', 7, 'Prototipo'), (6, 'Ruta de vuelo: campaña México', 9, 'Embarcando'),
       (7, 'Tablero de salidas: calendario', 10, 'Embarcando'), (8, 'Tarjetas de embarque: 34 guiones', 11, 'Fase 1 ya'),
       (9, 'Lista de verificación', None, 'A tiempo'), (10, 'Pendientes antes del despegue', None, 'Confirmar')]
pages.append(('dk', None, 'idx'))  # se completa al final con números reales

# 3 BRIEFING -------------------------------------------------------------
pages.append(('', f'''{hd(1,'Briefing del capitán')}
<p class="lab">Briefing del capitán</p>
<h1>Una cuenta, dos historias, un destino</h1>
<p class="lead" style="max-width:640px">El presente, la Experiencia Arjona, llena salas. El futuro, sus canciones propias, construye al artista. México es el primer lugar donde las dos viajan juntas.</p>
<div class="g2" style="margin-top:34px">
<div class="box"><p class="lab">Presente</p><h2>Experiencia Arjona</h2><p>Seba sigue cantando a Arjona, mejor que nunca y con su nombre adelante: VIVO ARJONA, Arjona Íntimo y Arjona a la carta. Siempre firmado como «un espectáculo de Sebastián Molina».</p></div>
<div class="box" style="background:#0A0A0A;color:#F1EFEA;border-color:#0A0A0A"><p class="lab" style="color:#C8A97E">Futuro</p><h2>Canciones propias</h2><p style="color:#D8D6CF">Primero se insinúan con fragmentos, después se cuentan sus historias, se estrena una en vivo en México y se lanza el primer single.</p></div>
</div>
<div class="box" style="margin-top:26px;border-left:5px solid #C8A97E">
<p class="lab">Qué tiene que hacer Seba ahora</p>
<ol style="font-size:16px"><li>Grabar antes del 10 de enero los <b>10 guiones de la Fase 1</b> (puerta 08).</li><li>Aprobar la bio, la foto de perfil y los destacados nuevos (puerta 04).</li><li>Contarnos su historia real para los guiones marcados «antes de grabar».</li></ol>
</div>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:26px">
{''.join(f'<div class="box" style="padding:16px;text-align:center"><span class="bb" style="font-size:30px;color:#7A6038">{d}</span><p class="mut" style="font-size:13.5px;margin-top:4px">{t}</p></div>' for d,t in [('28 dic','Embarque: empiezan las pistas'),('18 ene','Revelación: tarjeta de embarque'),('Febrero','Escalas: Arjona a la carta'),('Marzo','Vuelo: VIVO ARJONA')])}
</div>
''', 'Briefing'))

# 4 DOS RUTAS ------------------------------------------------------------
def vroute(stops, color):
    out = []
    for i, (t, d) in enumerate(stops):
        last = i == len(stops) - 1
        out.append(f'<div style="display:grid;grid-template-columns:26px minmax(0,1fr);gap:12px;position:relative;padding-bottom:{0 if last else 18}px">'
                   f'<div style="position:relative"><span style="position:absolute;left:6px;top:4px;width:14px;height:14px;border-radius:50%;background:{color};box-shadow:0 0 0 4px #F1EFEA"></span>'
                   f'{"" if last else f"<span style=\'position:absolute;left:12px;top:22px;bottom:-22px;border-left:2px dashed {color}\'></span>"}</div>'
                   f'<div><b style="font-size:16px">{t}</b><p class="mut" style="font-size:14px;margin-top:2px">{d}</p></div></div>')
    return ''.join(out)

pages.append(('', f'''{hd(2,'Dos rutas')}
<p class="lab">Dos rutas, un mismo vuelo</p>
<h1>El presente paga el futuro; el futuro le da sentido al presente</h1>
<div class="g2" style="margin-top:26px">
<div class="box"><p class="lab">Ruta Presente · Experiencia Arjona</p><h2 style="margin-bottom:18px">Homenaje en vivo</h2>
{vroute([('VIVO ARJONA','Gran formato, 2.000 a 5.000 personas. La puesta en escena contada como un vuelo.'),('Arjona Íntimo','Teatros y salas. La canción con su historia, de cerca.'),('Arjona a la carta','Restaurantes y bares, hasta 500 personas. El público elige del menú.'),('Formatos especiales','Arjona Sinfónico y Arjona Acústico.')],'#333')}
<p class="mut" style="font-size:13px;margin-top:14px">Un espectáculo de Sebastián Molina en homenaje a la obra de Ricardo Arjona. No es un show oficial.</p></div>
<div class="box"><p class="lab">Ruta Futuro · canciones propias</p><h2 style="margin-bottom:18px">Despegue del artista</h2>
{vroute([('Insinuar','«Esta no es de Arjona»: fragmentos de canciones propias (enero).'),('Contar','La historia detrás de cada canción, en El Diván (enero y febrero).'),('Elegir con el público','Estribillos y títulos votados en redes (febrero).'),('Estrenar en vivo','Primera canción propia en VIVO ARJONA, en la Ciudad de México (marzo, a confirmar).'),('Lanzar','Primer single en plataformas, con cuenta regresiva y pre-guardado.')],'#7A6038')}
</div>
</div>
<div style="margin-top:26px;background:#0A0A0A;color:#F1EFEA;border-radius:14px;padding:26px 30px;display:grid;grid-template-columns:minmax(0,1fr) 210px;gap:26px;align-items:center">
<div><p class="lab" style="color:#C8A97E">Así se firma cada show del presente</p>
<p style="font-size:13px;color:#B8B8B7;letter-spacing:.18em;margin-top:8px">SEBASTIÁN MOLINA PRESENTA</p>
<p class="bb" style="font-size:54px;color:#F1EFEA;margin:4px 0">VIVO ARJONA</p>
<p style="font-family:'Playfair Display',serif;font-style:italic;color:#C8A97E;font-size:17px">Un homenaje a la obra de Ricardo Arjona</p></div>
<div style="font-size:13.5px;color:#D8D6CF;border-left:1px solid #333;padding-left:20px">El nombre de Seba siempre arriba; el del autor, como homenaje. Misma regla para Arjona Íntimo y Arjona a la carta.</div>
</div>
''', 'Dos rutas'))

# 5 CARGA A BORDO -------------------------------------------------------
mix = [('Presente', 40, '#D8D6CF', '#0A0A0A', 'Shows, ensayos, público cantando, la carta, el vuelo.'), ('México', 30, '#C8A97E', '#0A0A0A', 'La campaña: insinuar, preguntar, revelar, vender.'),
       ('Futuro', 20, '#7A6038', '#F1EFEA', 'Fragmentos de canciones propias, el cuaderno, el estudio.'), ('Vida', 10, '#333', '#F1EFEA', 'Bitácora: viajes, lo cotidiano, familia si él quiere.')]
etapas = [('Etapa 1 · ene a mar 2027', 70), ('Etapa 2', 55), ('Etapa 3', 40), ('Etapa 4', 30)]
pages.append(('', f'''{hd(3,'Carga a bordo')}
<p class="lab">Carga a bordo</p>
<h1>Qué lleva la cuenta de Seba de enero a marzo</h1>
<p class="lead" style="max-width:620px">Cuatro tipos de contenido en @sebastianmolinaokey. El homenaje sigue siendo la mayor parte; el futuro empieza a ocupar lugar.</p>
<div style="display:flex;height:92px;margin:30px 0 14px;border-radius:10px;overflow:hidden">
{''.join(f'<div style="width:{p}%;background:{c};color:{t};padding:14px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:15px">{n}</b><span class="bb" style="font-size:36px">{p}%</span></div>' for n,p,c,t,_ in mix)}
</div>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px">{''.join(f'<div><b>{n}</b><p class="mut" style="font-size:14px">{d}</p></div>' for n,p,c,t,d in mix)}</div>
<div class="box" style="margin-top:36px">
<p class="lab">Plan de transición del deck · homenaje y propio</p>
<h2 style="margin-bottom:16px">El futuro gana altura por etapas, según responda el público</h2>
{''.join(f'<div style="display:grid;grid-template-columns:190px minmax(0,1fr);gap:14px;align-items:center;margin-bottom:10px"><span style="font-size:14px">{n}</span><div style="display:flex;height:30px;border-radius:6px;overflow:hidden;font-size:13px;font-weight:600"><span style="width:{a}%;background:#D8D6CF;padding:6px 10px">Homenaje {a}%</span><span style="width:{100-a}%;background:#7A6038;color:#F1EFEA;padding:6px 10px">Propio {100-a}%</span></div></div>' for n,a in etapas)}
<p class="mut" style="font-size:13.5px;margin-top:10px">Cada salto de etapa se decide con datos de alcance y retención, no por calendario. México y Vida cuentan dentro del homenaje y de lo propio según la pieza.</p>
</div>
''', 'Carga a bordo'))

# 6 ESTADO DE LA AERONAVE -------------------------------------------
pages.append(('', f'''{hd(4,'Estado de la aeronave')}
<p class="lab">Estado de la aeronave · sus redes hoy</p>
<h1>Hay comunidad y material; falta un plan de vuelo</h1>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin:8px 0 24px">
{''.join(f'<div class="box" style="padding:16px"><span class="bb" style="font-size:44px;color:#7A6038">{n}</span><p class="mut" style="font-size:14px">{t}</p></div>' for n,t in [('160 mil','seguidores en Instagram, cuenta verificada'),('2.556','publicaciones: shows, TV, radio y ruta'),('Ago 2025','últimas fechas cargadas en el Linktree')])}
</div>
<div class="g2">
<div>
<p class="lab">Lo que muestran las capturas (diciembre de 2026)</p>
<ul style="font-size:14.5px">
<li>Bio: «Soñador | Padre · Aprendiz · Interpreto a Ricardo Arjona · Creador de @vivoarjonashow · Fechas abajo», con #YoSoyRicardoArjona y #YoMeLlamoCo.</li>
<li>Foto de perfil: el logo de VIVO ARJONA con su rostro y el de Arjona.</li>
<li>Destacados: VIVO ARJONA, Televisión, Conciertos, Con Ricardo.</li>
<li>Publicaciones: escenario, TV y radio con banda, selfies de ruta, ferias y un show en Malala Restobar (miércoles 25 de noviembre).</li>
</ul>
<p class="lab" style="margin-top:16px">Lo que ya funciona</p>
<p style="font-size:14.5px">El tono de diario de ruta, a cámara y con humor; la prueba social de TV y teatros; y el formato restobar, semilla de Arjona a la carta.</p>
</div>
<div>
<p class="lab">Ajustes antes del despegue</p>
<div style="background:#fff;border:1px solid #D8D6CF;border-radius:16px;padding:18px">
<div style="display:flex;gap:14px;align-items:center"><div style="width:64px;height:64px;border-radius:50%;background:#0A0A0A;display:grid;place-items:center;flex:none;box-shadow:0 0 0 3px #C8A97E">{mono(26)}</div>
<div><b>sebastianmolinaokey</b><p class="mut" style="font-size:13px">Sebastián Molina</p></div></div>
<p style="font-size:14.5px;margin-top:14px;line-height:1.5">Cantante<br>Experiencia Arjona en vivo<br>Canciones propias en 2027<br>Próximo destino: México<br><span style="color:#7A6038">sebastianmolina.com</span></p>
<div style="display:flex;gap:6px;margin-top:14px">{''.join(f'<div style="text-align:center;font-size:11.5px;line-height:1.25;flex:1"><div style="width:46px;height:46px;border-radius:50%;border:2px solid #D8D6CF;margin:0 auto 4px;display:grid;place-items:center;background:#0A0A0A">{plane(20) if i==0 else ""}</div>{t}</div>' for i,t in enumerate(['México 2027','Shows','Canciones','Prensa','Con Ricardo']))}</div>
</div>
<ul style="font-size:14px;margin-top:14px"><li>Foto de perfil: Seba solo; el logo de VIVO ARJONA queda para @vivoarjonashow.</li><li>Sacar #YoSoyRicardoArjona: ahora el mensaje es «soy Sebastián».</li><li>Enlace a la web en lugar del Linktree.</li></ul>
</div>
</div>
''', 'Sus redes hoy'))

# 7-8 LA WEB ---------------------------------------------------------------
def ph(src, cap):
    return f'<div style="display:flex;flex-direction:column;align-items:center;gap:10px"><div class="phone"><img src="img/{src}" alt="{e(cap)}"></div><p style="font-size:13.5px;text-align:center;color:#B8B8B7;max-width:200px">{cap}</p></div>'

pages.append(('dk', f'''{hd(5,'La web')}
<p class="lab">La web · prototipo</p>
<h1>Una web con dos puertas: Presente y Futuro</h1>
<p class="lead mut" style="max-width:640px">Es la casa de la campaña: cada pieza de redes lleva a una sección. Pensada primero para el celular, donde llega casi todo el tráfico.</p>
<div style="display:flex;justify-content:space-between;gap:16px;margin-top:34px">
{ph('m-inicio.jpg','Inicio: nombre, frase y acceso a México 2027')}{ph('m-presente.jpg','Presente: la Experiencia Arjona por formato')}{ph('m-mexico.jpg','México 2027: tarjeta de embarque y ciudad')}
</div>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:16px;margin-top:30px">
<div class="box"><p class="lab">Una sola puerta de embarque</p><p style="font-size:14px;color:#D8D6CF">El enlace de la bio lleva a la web, no a un árbol de enlaces.</p></div>
<div class="box"><p class="lab">Cada pieza, su sección</p><p style="font-size:14px;color:#D8D6CF">Los guiones cierran con «link en la bio» hacia México, Presente o Futuro.</p></div>
<div class="box"><p class="lab">Datos propios</p><p style="font-size:14px;color:#D8D6CF">La ciudad elegida y el correo del single quedan en la base de Seba.</p></div>
</div>
''', 'La web'))

pages.append(('', f'''{hd(5,'La web')}
<div style="display:grid;grid-template-columns:200px minmax(0,1fr);gap:34px;align-items:start">
<div style="display:flex;flex-direction:column;gap:22px">{ph('m-futuro.jpg','Futuro: primer single 2027').replace('#B8B8B7','#5d5c58')}{ph('m-contacto.jpg','Contratación por tipo de show').replace('#B8B8B7','#5d5c58')}</div>
<div>
<p class="lab">Mapa del sitio</p>
<h2 style="margin-bottom:16px">Seis secciones, cada una con su destino en redes</h2>
{''.join(f'<div style="border-top:1px solid #D8D6CF;padding:12px 0"><div style="display:flex;justify-content:space-between;gap:10px"><b style="font-size:16px">{n}</b><span class="bb" style="font-size:20px;color:#7A6038">{c}</span></div><p class="mut" style="font-size:14px;margin-top:2px">{d}</p></div>' for n,d,c in [('Inicio','Nombre, «Canciones. Historias. Verdad.», frase rectora y botón a México.','MX07'),('Presente','VIVO ARJONA, Íntimo, a la carta, Sinfónico y Acústico, con botón de contratación y aviso de homenaje.','PR01–PR10'),('Futuro','Frase de Seba, primer single 2027 con aviso por correo, Live Session y El Diván.','FU01–FU08'),('México 2027','Tarjeta de embarque y elección de ciudad; fechas cuando se anuncien.','MX01–MX12'),('Agenda','Próximas fechas y las últimas realizadas (Argentina, agosto de 2025).','MX08 · MX11'),('Contratación','Formulario por tipo de show, ciudad y cantidad de personas; enlaces a redes.','PR03 · MX08')])}
<div class="box" style="margin-top:18px;font-size:14px"><b>Estado:</b> prototipo en el repositorio (propuestas/sebastian-molina/web/). Falta conectar el formulario y la lista de correo, comprar el dominio y reemplazar las imágenes conceptuales por una sesión de fotos real.</div>
</div></div>
''', 'La web'))

# 9 RUTA DE VUELO ---------------------------------------------------------
wps = [('BUE', 'Insinuar', '28 dic a 10 ene', 'Pistas sin decir el destino: la valija, la hora de allá, la canción que le piden desde México.', 'MX01 · MX02 · MX03 · PR07 · FU01'),
       ('?', 'Preguntar', '11 a 17 ene', '«¿A qué ciudad voy?» en comentarios e historias. La gente elige y comparte.', 'MX04 · MX05 · MX06 · PR01'),
       ('✓', 'Revelar', '18 a 24 ene', 'Tarjeta de embarque con ciudades y meses, anuncio oficial y venta abierta. Se prende la pauta.', 'MX07 · MX08 · PR02 · PR04'),
       ('$', 'Vender', 'desde 25 ene', 'Cuenta regresiva, dedicatorias y pedidos del público.', 'MX09 · MX11 · MX12 · PR06 · PR09'),
       ('MID GDL', 'Escalas', 'febrero', 'Arjona a la carta en Mérida y Guadalajara: contenido de cada noche para vender el vuelo grande.', 'PR08 · PR10 · RE01'),
       ('MEX', 'El vuelo', 'marzo', 'VIVO ARJONA, cierre en la Ciudad de México y estreno en vivo de la primera canción propia (a confirmar).', 'FU06 · FU07 · FU08')]
rows = ''
for i, (code, n, d, t, gs) in enumerate(wps):
    last = i == len(wps) - 1
    big = i in (0, len(wps) - 1)
    rows += (f'<div style="display:grid;grid-template-columns:86px 30px minmax(0,1fr);gap:16px;position:relative;padding-bottom:{0 if last else 12}px">'
             f'<div style="text-align:right"><span class="bb" style="font-size:{30 if big else 22}px;color:{"#C8A97E" if big else "#8E8D89"}">{code}</span></div>'
             f'<div style="position:relative">{"" if last else "<span style=\'position:absolute;left:14px;top:26px;bottom:-18px;border-left:2px dashed #C8A97E\'></span>"}'
             f'<span style="position:absolute;left:5px;top:4px;width:20px;height:20px;border-radius:50%;border:2px solid #C8A97E;background:{"#C8A97E" if big else "#0A0A0A"}"></span></div>'
             f'<div class="box" style="padding:11px 18px"><div style="display:flex;justify-content:space-between;gap:10px;align-items:baseline"><b style="font-size:18px;color:#F1EFEA">{n}</b><span class="st">{d}</span></div>'
             f'<p style="font-size:14.5px;color:#D8D6CF;margin-top:4px">{t}</p><p style="font-size:13px;color:#C8A97E;margin-top:6px">Guiones: {gs}</p></div></div>')
pages.append(('dk', f'''{hd(6,'Ruta de vuelo')}
<p class="lab">Ruta de vuelo · campaña en redes</p>
<h1>Próximo destino: México</h1>
<p class="lead mut" style="max-width:620px;margin-bottom:20px">Seba no anuncia de golpe: deja pistas, pregunta a qué ciudad ir y recién entonces revela el vuelo. Revelar exige salas confirmadas con Gerardo Sherry.</p>
{rows}
''', 'Ruta de vuelo'))

# 10 TABLERO: calendario ------------------------------------------------
cal = [('28 dic', 'Insinuar', 'MX01 lun · PR07 mié · MX03 sáb · FU01 dom', 'RE01 diario'), ('04 ene', 'Insinuar', 'MX02 lun · PR03 mié · FU02 vie · PR05 dom', 'RE01 · primera encuesta'),
       ('11 ene', 'Preguntar', 'MX04 lun · PR01 mié · MX06 vie · FU03 dom', 'MX05 encuestas'), ('18 ene', 'Revelar', 'MX07 lun · MX08 mar · PR02 jue · PR04 sáb', 'Vivo de 30 min el martes'),
       ('25 ene', 'Vender', 'MX12 · PR09 · FU04 · PR06', 'RE02 · MX11'), ('01 feb', 'Vender', 'MX09 · PR10 · FU05 · RE03', 'RE01 · RE02'),
       ('08 feb', 'Escalas', 'Pieza local y resumen de cada ciudad · PR08 · RE04', 'RE01 · MX11'), ('MAR', 'El vuelo', 'FU07 estreno en vivo · FU06 · FU08', 'Cobertura de cada VIVO ARJONA')]
flap = lambda s: '<span class="flap">' + ''.join(f'<span>{c}</span>' for c in s.replace(' ', '\u00a0')) + '</span>'
pages.append(('dk', f'''{hd(7,'Tablero de salidas')}
<p class="lab">Tablero de salidas · calendario</p>
<h1>Ocho semanas, cuatro reels por semana</h1>
<div class="board" style="margin-top:10px"><table>
<thead><tr><th>Semana</th><th>Movimiento</th><th>Reels y TikTok</th><th>Historias y vivos</th></tr></thead>
<tbody>{''.join(f'<tr><td style="width:150px">{flap(w)}</td><td class="st" style="width:96px">{m}</td><td style="font-size:14px">{r}</td><td style="font-size:13.5px;color:#B8B8B7;width:150px">{h}</td></tr>' for w,m,r,h in cal)}</tbody>
</table></div>
<p style="font-size:14px;color:#B8B8B7;margin-top:18px">Ritmo base: 4 reels por semana (los mismos en TikTok y Facebook), historias todos los días y un vivo cada dos semanas. La pauta de cada ciudad se prende con «Revelar».</p>
''', 'Calendario'))

# 11 PORTAL GUIONES ------------------------------------------------------
f1 = [g for g in G if g.get('f1')]
pages.append(('dk', f'''{hd(8,'Tarjetas de embarque')}
<p class="lab">Tarjetas de embarque · guiones disparadores</p>
<h1>34 guiones para que Seba grabe con sus palabras</h1>
<p class="lead mut" style="max-width:640px">No son textos para leer: son disparadores. Cada tarjeta trae el gancho de los primeros segundos, lo que tiene que tocar y el cierre. Si suena leído, se graba otra vez.</p>
<div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:30px 0">
{''.join(f'<div style="background:{GC[k]};color:{"#0A0A0A" if k=="mx" else "#F1EFEA"};border-radius:10px;padding:14px"><span class="bb" style="font-size:40px">{sum(1 for g in G if g["g"]==k)}</span><p style="font-size:14px;font-weight:600">{GN[k]}</p></div>' for k in GN)}
</div>
<div class="box"><p class="lab">Fase 1 · grabar antes del 10 de enero</p>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 24px;margin-top:8px">{''.join(f'<p style="margin:0;font-size:15px"><span class="bb" style="color:#C8A97E;font-size:20px">{g["c"]}</span>&nbsp; {e(g["t"])}</p>' for g in f1)}</div></div>
<div class="box" style="margin-top:16px"><p class="lab">Cómo leer cada tarjeta</p>
<p style="font-size:14.5px">Arriba: grupo y momento de la campaña. Centro: objetivo, gancho, qué dice, texto en pantalla, cierre, caption y cómo grabarlo. Talón: código, formato, duración y el sello <b style="color:#e0646d">Fase 1</b> si va primero. La franja roja «antes de grabar» marca lo que hay que confirmar con Seba. En la <a href="interactivo.html" style="color:#C8A97E">versión interactiva</a> se filtran por grupo y se copian con un botón.</p></div>
''', 'Guiones'))


def card(g):
    tc = '#0A0A0A' if g['g'] == 'mx' else '#fff'
    fm = g['fm'].split(' · ')
    stub = (f'<span class="code" style="color:{GC[g["g"]] if g["g"]!="mx" else "#7A6038"}">{g["c"]}</span>'
            f'<div class="fld"><small>Formato</small><b>{e(fm[0])}</b></div>' + (f'<div class="fld"><small>Duración</small><b>{e(fm[1])}</b></div>' if len(fm) > 1 else '') +
            (f'<div class="stamp">FASE 1<br>grabar ya</div>' if g.get('f1') else '') + '<div class="bars" style="height:40px;margin-top:auto"></div>')
    oj = f'<p class="ojo"><b>Antes de grabar:</b> {e(g["oj"])}</p>' if g.get('oj') else ''
    return (f'<article class="gu"><div class="tp" style="background:{GC[g["g"]]};color:{tc}"><span>{GN[g["g"]]} · {e(g["cu"])}</span><span>Tarjeta de embarque</span></div>'
            f'<div class="m"><h3>{e(g["t"])}</h3>'
            f'<div class="fld"><small>Objetivo</small>{e(g["ob"])}</div>'
            f'<div class="fld"><small>Gancho · primeros 3 segundos</small><div class="hook">{e(g["gh"])}</div></div>'
            f'<div class="fld"><small>Qué dice o hace</small><ol>{"".join(f"<li>{e(d)}</li>" for d in g["di"])}</ol></div>'
            f'<div class="two"><div class="fld"><small>Texto en pantalla</small>{e(g["pa"])}</div><div class="fld"><small>Cierre</small>{e(g["ci"])}</div>'
            f'<div class="fld"><small>Caption</small>{e(g["cp"])}</div>'
            f'<div class="fld"><small>Cómo grabarlo</small>{e(g["gr"])}</div></div>{oj}</div>'
            f'<div class="s">{stub}</div></article>')


# 12 CHECKLIST y 13 PENDIENTES y CONTRAPORTADA se agregan después de los guiones
check = ('', f'''{hd(9,'Lista de verificación')}
<p class="lab">Lista de verificación previa al vuelo</p>
<h1>Cómo habla Seba en esta etapa</h1>
<div class="g2" style="margin-top:10px">
<div class="box"><h2 style="margin-bottom:14px">Sí</h2><ul class="chk si" style="font-size:14.5px">
<li>Firmar todo lo del presente: «un espectáculo de Sebastián Molina».</li><li>Nombrar a Arjona con gratitud: «el autor de estas canciones», «Ricardo».</li>
<li>Hablar como argentino en cámara; escribir textos y captions en «tú» para México.</li><li>Subtítulos siempre: la mayoría mira sin sonido.</li>
<li>Cara y frase en los primeros dos segundos.</li><li>Usar comentarios y mensajes reales, con permiso si se muestra un nombre.</li></ul></div>
<div class="box"><h2 style="margin-bottom:14px">No</h2><ul class="chk no" style="font-size:14.5px">
<li>«Soy Arjona», «el doble de Arjona», «el regreso de Arjona».</li><li>Audios, fotos o videos originales de Arjona en las piezas.</li>
<li>Aprovechar su gira o comparar públicos y entradas.</li><li>Estereotipos de México: sombreros, bigotes, frases de película.</li>
<li>Prometer fechas o ciudades que no estén cerradas.</li><li>Inventar historias: si algo no pasó, ese guion no se graba.</li></ul></div>
</div>
<div class="box" style="margin-top:24px"><h2 style="margin-bottom:14px">Equipaje de mano: kit de grabación</h2>
<div class="g2" style="gap:6px 26px"><ul class="chk si" style="font-size:14.5px"><li>Celular en vertical, cámara trasera, 4K a 30 cuadros.</li><li>Luz de ventana de costado o una lámpara cálida.</li><li>Micrófono corbatero inalámbrico para lo hablado.</li></ul>
<ul class="chk si" style="font-size:14.5px"><li>Tres tomas de cada guion; la tercera sin mirar el papel.</li><li>Canciones en vivo, fragmentos de 15 a 30 segundos.</li><li>Material crudo el mismo día, con el código del guion en el nombre.</li></ul></div></div>
''', 'Verificación')

pend = ('', f'''{hd(10,'Pendientes')}
<p class="lab">Pendientes antes del despegue</p>
<h1>Datos que no podemos inventar</h1>
<p class="lead" style="max-width:620px;margin-bottom:22px">Sin estos datos, algunas piezas no se graban o no se publican.</p>
{''.join(f'<div class="box" style="display:grid;grid-template-columns:minmax(0,1fr) 150px;gap:16px;align-items:center;margin-bottom:12px;padding:16px 20px"><div><b style="font-size:16px">{t}</b><p class="mut" style="font-size:14px;margin-top:2px">{d}</p></div><div style="text-align:right"><span class="st" style="color:#7A6038">{q}</span></div></div>' for t,d,q in [
('Ciudades, salas y fechas de México','Con Gerardo Sherry. Sin esto no hay «Revelar».','Antes del 18 ene'),
('Historia real de Seba','Primera vez que cantó Arjona, si conoció a Ricardo, si participó en «Yo Soy» o «Yo Me Llamo».','Antes de grabar PR05'),
('Canciones propias','Cuántas hay, cuál está lista para mostrar y si se estrena en vivo en México.','Antes de grabar FU01'),
('Arjona Íntimo','Aforo y si convive con Arjona a la carta.','Antes de la web'),
('Cifras de VIVO ARJONA','Desde 2013, más de 10 países, más de 100 ciudades: dato del tablero a verificar.','Antes de prensa'),
('Seguidores de México','Porcentaje y ciudades desde las estadísticas de sus redes, para fijar metas.','Antes de la pauta'),
('Consulta legal','Uso del nombre «Arjona» en los formatos y derechos de las canciones en redes.','Antes de anunciar')])}
''', 'Pendientes')

back = ('dk', f'''
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;text-align:center">
{plane(56,'#C8A97E',0)}
<p class="bb" style="font-size:72px;color:#F1EFEA">Buen vuelo</p>
{mono(72)}
<p class="lead" style="color:#C8A97E;font-style:italic">Canciones. Historias. Verdad.</p>
</div>
<div style="position:absolute;left:60px;right:60px;bottom:50px;text-align:center;font-size:14px;color:#B8B8B7">Propuesta de Fabricio Ortega · Dirección creativa · @Fabbenok<br><span class="tagx" style="margin-top:10px">NEXO PRODUCE</span></div>
''', None)


def render(pages_list):
    total = len(pages_list)
    out = []
    for i, (cls, body, name) in enumerate(pages_list, 1):
        ft = '' if name is None else f'<div class="ft"><span>Sebastián Molina · Presente y Futuro</span><span>{name}</span><span>{i:02d}</span></div>'
        out.append(f'<section class="pg {cls}">{body}{ft}</section>')
    return out


def doc(sections, title='Presente y Futuro: redes y guiones'):
    return f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="{SEARCH}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,400..700;1,400..700&family=Bebas+Neue&display=swap">
<style>{CSS}</style></head><body>
{''.join(sections)}
<script>{{const f=()=>{{const z=Math.min(1,(window.innerWidth-24)/794);document.querySelectorAll('.pg').forEach(p=>p.style.zoom=z)}};if(!window.matchMedia('print').matches){{f();addEventListener('resize',f)}}}}</script>
</body></html>'''


if len(sys.argv) > 1 and sys.argv[1] == 'measure':
    cards = ''.join(f'<div class="mc" data-c="{g["c"]}" style="width:674px;margin:0 auto">{card(g)}</div>' for g in G)
    open('measure.html', 'w').write(doc([f'<section style="background:#F1EFEA;padding:20px">{cards}</section>']))
    print('measure.html')
    sys.exit()

hts = json.load(open('heights.json'))
AVAIL = 1123 - 70 - 46 + 16  # alto útil (el último margen inferior de tarjeta no cuenta)
gpages, cur, h = [], [], 0
for g in G:
    ch = hts[g['c']] + 16
    if cur and h + ch > AVAIL:
        gpages.append(cur); cur, h = [], 0
    cur.append(g); h += ch
gpages.append(cur)
gp = []
for grp in gpages:
    k = grp[0]['g']
    gp.append(('gp', hd(8, f'Guiones · {GN[k]}') + ''.join(card(g) for g in grp), f'Guiones · {GN[k]}'))

all_pages = pages[:]
all_pages += gp + [check, pend, back]
# índice con páginas reales
pn = {}
for i, (cls, body, name) in enumerate(all_pages, 1):
    if name and name not in pn:
        pn[name] = i
gate_pages = {1: pn['Briefing'], 2: pn['Dos rutas'], 3: pn['Carga a bordo'], 4: pn['Sus redes hoy'], 5: pn['La web'], 6: pn['Ruta de vuelo'], 7: pn['Calendario'], 8: pn['Guiones'], 9: pn['Verificación'], 10: pn['Pendientes']}
rows = ''.join(f'<tr><td style="width:96px">{flap(f"{g:02d}")}</td><td style="font-size:16px">{n}</td><td style="width:90px">{flap(f"{gate_pages[g]:02d}")}</td><td class="st" style="width:110px">{s}</td></tr>' for g, n, _, s in idx)
all_pages[1] = ('dk', f'''<div class="hd"><span><b>SM 2027</b>&nbsp;&nbsp; BUE → MEX · Lanzamiento de carrera</span><span>Salidas</span></div>
<p class="lab">Tablero de salidas</p>
<h1>Plan de vuelo</h1>
<p class="lead mut" style="max-width:600px;margin-bottom:24px">Diez puertas, de la idea a los guiones. Cada una indica la hoja donde empieza.</p>
<div class="board"><table><thead><tr><th>Puerta</th><th>Destino</th><th>Hoja</th><th>Estado</th></tr></thead><tbody>{rows}</tbody></table></div>
''', 'Plan de vuelo')
open(OUT + 'index.html', 'w').write(doc(render(all_pages)))
print(len(all_pages), 'hojas;', len(gp), 'de guiones:', [len(x) for x in gpages])
