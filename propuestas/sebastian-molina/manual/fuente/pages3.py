# -*- coding: utf-8 -*-
from common import *

P3 = []
MK = "font-family:Montserrat,sans-serif;font-size:11px;line-height:1.35"


def phone(inner, bg=NE):
    return f'<div class="phone" style="background:{bg}">{inner}</div>'


def av(size=44):
    return f'<div style="width:{size}px;height:{size}px;border-radius:50%;background:{NE};border:1px solid #444;display:flex;align-items:center;justify-content:center;flex:none">{mono(round(size*.42), BL, CH)}</div>'


def btn(t, fill=False):
    st = f'background:{CH};color:{NE}' if fill else f'border:1px solid #555;color:{BL}'
    return f'<div style="{st};{MK};padding:8px 10px;text-align:center;font-weight:600">{t}</div>'


def ls_lock(c=BL, size=1.0):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:{round(6*size)}px">{logo(round(11*size), c, CH, 1)}'
            f'<div style="width:{round(40*size)}px;height:1px;background:{CH}"></div>'
            f'<p style="font-size:{round(13*size)}px;letter-spacing:.45em;color:{c};font-weight:300;margin-right:-.45em">LIVE SESSION</p></div>')


def dv_lock(c=BL, size=1.0):
    return (f'<div style="display:flex;flex-direction:column;align-items:center;gap:{round(4*size)}px">{DIVAN(round(90*size), CH, 2.4)}'
            f'<p class="pf2 it" style="font-size:{round(34*size)}px;color:{c};line-height:1">El Diván</p>'
            f'<p style="font-size:{max(8,round(8*size))}px;letter-spacing:.2em;color:{c};text-transform:uppercase;margin-right:-.2em;white-space:nowrap">una conversación con Sebastián</p></div>')


# 24 APLICACIONES DIGITALES
card = phone(f'''<div style="padding:34px 18px;display:flex;flex-direction:column;gap:12px;align-items:center">{av(64)}
{logo(11, BL, CH, 2, 'center')}<p style="{MK};color:#A9A8A3">Cantante y autor</p>
<div style="width:100%;display:flex;flex-direction:column;gap:7px;margin-top:6px">{btn('Contratación', True)}{btn('Prensa y entrevistas')}{btn('Management')}{btn('Guardar contacto')}</div>
<p style="{MK};color:#8E8D89;text-align:center">[correo] · [teléfono]</p></div>''')
bio = phone(f'''<div style="padding:30px 16px;display:flex;flex-direction:column;gap:8px">
<div style="height:110px;position:relative;overflow:hidden"><img src="img/r_musical.jpg" alt="" style="width:100%;height:100%;object-fit:cover"><span class="tg r" style="font-size:10px">Real</span></div>
{logo(10, BL, CH, 1)}
{btn('Escuchar el nuevo single', True)}{btn('Live Session · Nº 01')}{btn('El Diván · Ep. I')}{btn('Próximos shows')}
<div style="{MK};border:1px dashed #8E1F2B;color:#CFCDC6;padding:7px 10px;text-align:center">VIVO ARJONA · contratación</div></div>''')
P3.append(('lt', f'''
{hd('15', 'Aplicaciones digitales')}
<h1>La marca en la mano</h1>
<div style="display:flex;gap:40px;justify-content:center">
<div class="col" style="align-items:center">{card}<p class="cap">Tarjeta digital de contacto</p></div>
<div class="col" style="align-items:center">{bio}<p class="cap">Página de enlaces propia (reemplaza a Linktree)</p></div>
</div>
<div class="g3" style="margin-top:26px">
<div><h3>Íconos de app y favicon</h3><div class="row" style="gap:14px;align-items:flex-end">
<div style="width:72px;height:72px;border-radius:16px;background:{NE};display:flex;align-items:center;justify-content:center">{mono(30, BL, CH)}</div>
<div style="width:40px;height:40px;border-radius:8px;background:{NE};display:flex;align-items:center;justify-content:center">{tilde(26, CH, 3)}</div>
<div style="width:20px;height:20px;background:{NE};display:flex;align-items:center;justify-content:center">{tilde(14, CH, 2)}</div></div>
<p class="cap">72, 40 y 20 px: monograma arriba de 32 px; tilde por debajo.</p></div>
<div><h3>Firma de correo</h3><div class="box" style="background:#fff">
<p style="color:{NE};font-weight:600">Sebastián Molina</p><p class="cap" style="margin:0">Cantante y autor<br>Management: [nombre]</p>
<div style="margin-top:8px">{logo(8, NE, CH, 1)}</div></div></div>
<div><h3>Perfil en plataformas de audio</h3><div style="height:120px;background:{NE};position:relative;overflow:hidden;display:flex;align-items:flex-end;padding:12px">
<img src="img/c_hero2.jpg" alt="" style="position:absolute;right:0;top:0;height:100%;width:50%;object-fit:cover;object-position:center 20%"><div style="position:absolute;inset:0;background:linear-gradient(90deg,{NE} 45%,transparent)"></div>
<div style="position:relative;z-index:2"><p style="{MK};color:#A9A8A3">Artista verificado</p><p class="pf2" style="color:{BL};font-size:16px">Sebastián Molina</p></div><span class="tg c" style="left:auto;right:8px;font-size:10px">Conceptual</span></div></div>
</div>
''', 'Aplicaciones digitales'))

# 25 INSTAGRAM
grid_imgs = [('r_musical.jpg', 'r'), None, ('r_ruta.jpg', 'r'), None, ('r_expo.jpg', 'r'), ('r_radio.jpg', 'r'), ('r_exterior.jpg', 'r'), ('r_tv.jpg', 'r'), None]
typo_tiles = [f'<div style="background:{NE};height:100%;display:flex;align-items:center;justify-content:center">{tilde(30, CH, 3)}</div>',
              f'<div style="background:{BL};height:100%;display:flex;align-items:center;justify-content:center;padding:6px"><p class="pf2 it" style="font-size:12px;color:{NE};text-align:center">Acento propio</p></div>',
              f'<div style="background:{GR};height:100%;display:flex;align-items:center;justify-content:center"><p class="bb" style="font-size:15px;color:{BL}">EP. I</p></div>']
cells, t = [], 0
for g in grid_imgs:
    if g:
        cells.append(f'<div style="height:62px;overflow:hidden"><img src="img/{g[0]}" alt="" style="width:100%;height:100%;object-fit:cover"></div>')
    else:
        cells.append(f'<div style="height:62px">{typo_tiles[t]}</div>'); t += 1
hl = ['Música', 'Sessions', 'El Diván', 'Shows', 'Prensa']
ig = phone(f'''<div style="padding:28px 10px 0">
<div class="row" style="gap:10px">{av(52)}<div style="{MK};color:{BL}"><b>sebastianmolinaokey</b><br>Sebastián Molina</div></div>
<p style="{MK};color:#CFCDC6;margin-top:8px">Cantante y autor.<br>VIVO ARJONA fue el primer capítulo. Lo que viene es propio.<br><span style="color:{CH}">sebastianmolina.com</span></p>
<div class="row" style="gap:6px;margin-top:8px">{''.join(f'<div style="text-align:center"><div style="width:30px;height:30px;border-radius:50%;border:1px solid {CH};display:flex;align-items:center;justify-content:center">{tilde(14, CH, 2)}</div><p style="font-size:8px;color:#CFCDC6;margin-top:2px">{h}</p></div>' for h in hl)}</div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:2px;margin-top:8px">{''.join(cells)}</div></div>''')
reel = lambda img, k, t1, t2: f'<div class="ph" style="width:118px;height:210px"><img src="img/{img}" alt=""><div style="position:absolute;inset:0;background:linear-gradient(transparent 40%,#000e)"></div><div style="position:absolute;left:10px;right:10px;bottom:36px"><p class="bb" style="font-size:22px;color:{BL}">{t1}</p><p style="{MK};color:{CH}">{t2}</p></div><span class="tg {k}" style="font-size:10px">{"Real" if k=="r" else "Conceptual"}</span></div>'
story1 = f'<div style="width:118px;height:210px;background:{NE};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:10px">{tilde(40, CH, 3)}<p class="pf2" style="font-size:16px;color:{BL};text-align:center">Nueva canción</p><p style="{MK};color:#A9A8A3">viernes · 20 h</p></div>'
story2 = f'<div style="width:118px;height:210px;background:{BL};display:flex;flex-direction:column;justify-content:center;gap:10px;padding:12px">{DIVAN(60, CHD, 3)}<p class="pf2 it" style="font-size:15px;color:{NE}">¿Cuándo supiste que la música era tu camino?</p></div>'
P3.append(('dk', f'''
{hd('16', 'Redes sociales · Instagram')}
<h1>Un feed que se lee como un libro de fotos</h1>
<div style="display:flex;gap:30px">
<div class="col" style="align-items:center"><div style="zoom:1.3">{ig}</div><p class="cap">Perfil y feed: una pieza tipográfica cada tres fotos</p></div>
<div class="col" style="flex:1;gap:16px">
<div><h3>Portadas de reels</h3><div class="row" style="gap:10px">{reel('r_musical.jpg','r','LIVE SESSION','Nº 01 · Despertar')}{reel('c_foto2.jpg','c','EL DIVÁN','Ep. I · El comienzo')}{reel('r_ruta.jpg','r','ESCRITO EN LA RUTA','Diario de gira')}</div></div>
<div><h3>Historias</h3><div class="row" style="gap:10px">{story1}{story2}</div></div>
<p>Reglas: texto en Montserrat o Bebas, nunca más de seis palabras sobre la imagen; la tilde como sticker propio; los destacados con el isotipo.</p>
</div></div>
''', 'Instagram'))

# 26 YOUTUBE
th = lambda inner: f'<div style="width:100%;aspect-ratio:16/9;position:relative;overflow:hidden;background:{NE}">{inner}</div>'
ls_th = th(f'<img src="img/r_musical.jpg" alt="" style="position:absolute;right:0;top:0;width:55%;height:100%;object-fit:cover;object-position:center 25%"><div style="position:absolute;inset:0;background:linear-gradient(90deg,{NE} 45%,transparent 75%)"></div><div style="position:absolute;left:16px;top:50%;transform:translateY(-50%)"><p class="bb" style="font-size:30px;color:{BL}">DESPERTAR</p><p style="font-size:11px;letter-spacing:.3em;color:{CH}">LIVE SESSION · Nº 01</p></div><span class="tg r" style="left:auto;right:8px">Real</span>')
dv_th = th(f'<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">{DIVAN(150, CH, 2.4)}</div><div style="position:absolute;left:16px;bottom:14px"><p class="pf2 it" style="font-size:22px;color:{BL}">El comienzo</p><p style="font-size:11px;letter-spacing:.25em;color:{CH}">EL DIVÁN · EP. I</p></div>')
vc_th = th(f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:space-between"><div style="height:14%;background:#000"></div><div style="text-align:center"><p class="pf2" style="font-size:24px;color:{BL}">Título de la canción</p><p style="font-size:11px;letter-spacing:.3em;color:{CH}">VIDEOCLIP OFICIAL</p></div><div style="height:14%;background:#000"></div></div>')
P3.append(('lt', f'''
{hd('16', 'Redes sociales · YouTube')}
<h1>El canal como sala de cine</h1>
<div style="background:{NE};padding:0 0 16px">
<div style="height:120px;position:relative;overflow:hidden;display:flex;align-items:center;justify-content:center"><img src="img/c_hero.jpg" alt="" style="position:absolute;left:0;top:0;height:100%;width:30%;object-fit:cover;opacity:.9"><div style="position:absolute;inset:0;background:linear-gradient(90deg,transparent 15%,{NE} 32%)"></div><div style="position:relative">{logo(20, BL, CH, 1)}</div><span class="tg c">Conceptual</span></div>
<div class="row" style="padding:12px 16px;gap:14px">{av(56)}<div><p style="color:{BL};font-weight:600">Sebastián Molina</p><p style="{MK};color:#A9A8A3">Live Sessions, El Diván y canciones propias · [suscriptores]</p></div></div>
<div class="row" style="padding:0 16px;gap:20px">{''.join(f'<p style="{MK};color:{BL if i==0 else "#8E8D89"};border-bottom:{"2px solid "+CH if i==0 else "none"};padding-bottom:4px">{x}</p>' for i,x in enumerate(["Inicio","Live Session","El Diván","Videoclips","Shorts"]))}</div>
</div>
<div class="g3" style="margin-top:20px">
<div>{ls_th}<p class="cap">Miniatura de Live Session</p></div>
<div>{dv_th}<p class="cap">Miniatura de El Diván</p></div>
<div>{vc_th}<p class="cap">Videoclip: placa de título</p></div>
</div>
<div class="g2" style="margin-top:20px">
<p><b>Miniaturas.</b> Fondo negro, una sola foto, un título de una o dos palabras en Bebas y la sub-marca en Montserrat espaciada. El rostro de Sebastián, nunca deformado ni recortado con IA.</p>
<p><b>Videoclips.</b> Placa de título con bandas de cine; créditos al cierre con autor, compositor, productor y director. Firma artística en el último cuadro.</p>
</div>
<h2 style="margin-top:22px">Estructura del canal</h2>
<table class="tbl"><tr><th>Lista</th><th>Contenido</th><th>Ritmo de referencia</th></tr>
<tr><td>Live Session</td><td>Episodios completos y canciones sueltas</td><td>1 episodio por mes</td></tr>
<tr><td>El Diván</td><td>Temporada 1, ocho episodios</td><td>1 cada dos semanas</td></tr>
<tr><td>Videoclips</td><td>Canciones propias</td><td>con cada lanzamiento</td></tr>
<tr><td>Shorts</td><td>Preguntas, fragmentos, ruta</td><td>3 por semana</td></tr>
<tr><td>VIVO ARJONA</td><td>Archivo del espectáculo, en lista aparte</td><td>sin publicación fija</td></tr></table>
''', 'YouTube'))

# 27 LIVE SESSION IDENTIDAD
ls_cover = lambda n, t, img, k: f'<div class="ph" style="width:100%;height:250px"><img src="img/{img}" alt="" style="object-position:center 25%"><div style="position:absolute;inset:0;background:linear-gradient(transparent 35%,#000e)"></div><div style="position:absolute;left:14px;bottom:34px"><p style="font-size:11px;letter-spacing:.3em;color:{CH}">LIVE SESSION · Nº {n}</p><p class="bb" style="font-size:34px;color:{BL}">{t}</p></div><span class="tg {k}">{"Real" if k=="r" else "Conceptual"}</span></div>'
P3.append(('dk', f'''
{hd('17', 'Live Session')}
<h1>Sebastián Molina · Live Session</h1>
<div class="g2" style="align-items:center">
<div style="height:220px;background:{CA};display:flex;align-items:center;justify-content:center">{ls_lock(BL, 1.6)}</div>
<div><h3>Identidad del formato</h3><p>Música en estado puro: una sala, una canción, una toma. El logotipo secundario usa el nombre completo y una línea champaña que se dibuja al empezar cada episodio.</p>
<p><b style="color:{BL}">Títulos:</b> canción en Bebas, número de sesión en Montserrat espaciada. Cada episodio tiene número; nunca fecha.</p></div>
</div>
<h2 style="margin-top:26px">Portadas de episodio</h2>
<div class="g3">{ls_cover('01','DESPERTAR','r_musical.jpg','r')}{ls_cover('02','TÍTULO','c_foto2.jpg','c')}{ls_cover('03','TÍTULO','r_radio.jpg','r')}</div>
<h2 style="margin-top:26px">Placa de canción</h2>
<div style="height:120px;background:#2b2b2b;position:relative;overflow:hidden"><img src="img/c_foto2.jpg" alt="" style="width:100%;height:100%;object-fit:cover;opacity:.45"><div style="position:absolute;left:24px;bottom:20px;display:flex;gap:16px;align-items:center"><div style="width:2px;height:46px;background:{CH}"></div><div><p class="pf2" style="font-size:22px;color:{BL}">Despertar</p><p style="{MK};color:#CFCDC6">Letra y música: [autor] · Sebastián Molina, voz · [músicos]</p></div></div><span class="tg c" style="left:auto;right:8px">Conceptual</span></div>
<p class="cap">Los títulos de ejemplo vienen del tablero; los nombres de canciones se completan con el repertorio real.</p>
''', 'Live Session'))

# 28 LIVE SESSION ESCENOGRAFÍA
plan_ls = f'''<svg width="330" height="300" viewBox="0 0 330 300" aria-label="Planta de escenografía de Live Session">
<rect x="0" y="0" width="330" height="300" fill="{CA}"/>
<path d="M60 150 A105 105 0 0 1 270 150" fill="none" stroke="#444" stroke-width="1" stroke-dasharray="4 4"/>
<circle cx="165" cy="190" r="16" fill="{CH}"/><text x="165" y="226" text-anchor="middle" font-size="12" fill="{BL}">Sebastián</text>
<circle cx="85" cy="120" r="11" fill="#888"/><text x="85" y="102" text-anchor="middle" font-size="11" fill="#CFCDC6">guitarra</text>
<circle cx="165" cy="72" r="11" fill="#888"/><text x="165" y="54" text-anchor="middle" font-size="11" fill="#CFCDC6">piano</text>
<circle cx="245" cy="120" r="11" fill="#888"/><text x="245" y="102" text-anchor="middle" font-size="11" fill="#CFCDC6">cuerdas</text>
<g fill="{BL}" font-size="11"><rect x="155" y="270" width="20" height="14"/><text x="182" y="281">A fija</text>
<rect x="40" y="245" width="20" height="14" transform="rotate(-30 50 252)"/><text x="20" y="276">B slider</text>
<rect x="275" y="235" width="20" height="14" transform="rotate(30 285 242)"/><text x="262" y="272">C tele</text>
<rect x="210" y="255" width="12" height="20"/><text x="228" y="290">D 9:16</text></g>
<g fill="none" stroke="{CH}" stroke-width="1.4"><circle cx="40" cy="40" r="8"/><circle cx="290" cy="40" r="8"/><circle cx="120" cy="200" r="6"/><circle cx="215" cy="200" r="6"/></g>
<text x="20" y="22" font-size="11" fill="{CH}">prácticos</text></svg>'''
vert = f'<div class="ph" style="width:150px;height:267px"><img src="img/r_musical.jpg" alt=""><div style="position:absolute;inset:0;background:linear-gradient(transparent 50%,#000e)"></div><div style="position:absolute;left:10px;right:10px;bottom:34px">{logo(8, BL, CH, 1)}<p class="bb" style="font-size:24px;color:{BL};margin-top:4px">DESPERTAR</p></div><span class="tg r" style="font-size:10px">Real</span></div>'
P3.append(('dk', f'''
{hd('17', 'Live Session · escenografía y piezas')}
<h1>Una sala con músicos a la vista</h1>
<div style="display:flex;gap:26px">
<div>{plan_ls}<p class="cap">Planta: semicírculo de músicos, cuatro cámaras y lámparas en cuadro.</p></div>
<div class="col" style="flex:1;gap:12px">
<div><h3>Escenografía</h3><p>Madera, alfombra oscura, lámparas de pie y cables ordenados a la vista. Sin pantallas ni logos gigantes.</p></div>
<div><h3>Iluminación</h3><p>Luz principal cálida (3.200 K) lateral, lámparas prácticas en cuadro, contraluz suave. Sin luces de color ni movimientos.</p></div>
<div><h3>Cámaras</h3><p>A fija general, B en slider lento, C teleobjetivo sobre rostro y manos, D vertical dedicada.</p></div>
</div></div>
<div style="display:flex;gap:26px;margin-top:26px;align-items:flex-start">
<div class="col" style="align-items:center">{vert}<p class="cap">Vertical 9:16</p></div>
<div class="col" style="flex:1">
<div style="aspect-ratio:16/9;background:{NE};border:1px solid #333;display:flex;align-items:center;justify-content:center;flex-direction:column;gap:14px">{ls_lock(BL, 1.2)}<p class="bb" style="font-size:40px;color:{BL}">DESPERTAR</p></div>
<p class="cap">Placa de apertura horizontal: la línea champaña se dibuja y aparece el título.</p></div>
</div>
''', 'Live Session'))

# 29 EL DIVÁN IDENTIDAD
q_card = f'<div style="aspect-ratio:1;background:{NE};padding:22px;display:flex;flex-direction:column;justify-content:space-between;border:1px solid #333"><p style="font-size:11px;letter-spacing:.3em;color:{CH}">EL DIVÁN · PREGUNTA</p><p class="pf2 it" style="font-size:22px;line-height:1.25;color:{BL}">¿Cuándo supiste que la música era tu camino?</p>{DIVAN(60, CH, 3)}</div>'
P3.append(('lt', f'''
{hd('18', 'El Diván')}
<h1>El diván como protagonista</h1>
<div class="g2" style="align-items:center">
<div style="height:250px;background:{NE};display:flex;align-items:center;justify-content:center">{dv_lock(BL, 1.25)}</div>
<div><h3>Identidad del programa</h3><p>El dibujo del diván, en una sola línea champaña, es el isotipo del programa: reconocible, propio y sin ningún cliché musical.</p>
<p><b>Títulos:</b> “El Diván” en Playfair cursiva; episodios con número romano y título de una o dos palabras.</p>
<p><b>Tono:</b> introspección, no terapia. Nunca se usan elementos de consultorio ni de parodia psicológica.</p></div>
</div>
<div class="g3" style="margin-top:26px">
<div>{q_card}<p class="cap">Placa de pregunta</p></div>
<div><div style="aspect-ratio:1;background:#E4E2DC;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px"><p class="pf2 it" style="font-size:54px;color:{CHD}">I</p><p class="pf2" style="font-size:24px;color:{NE}">El comienzo</p><p style="font-size:11px;letter-spacing:.3em;color:#55544F">EL DIVÁN</p></div><p class="cap">Sistema de títulos</p></div>
<div><div class="ph" style="width:100%;aspect-ratio:1"><img src="img/c_foto4.jpg" alt=""><div style="position:absolute;inset:0;background:linear-gradient(transparent 45%,#000e)"></div><div style="position:absolute;left:14px;bottom:36px"><p style="font-size:11px;letter-spacing:.3em;color:{CH}">EP. II</p><p class="pf2 it" style="font-size:20px;color:{BL}">El día que me parecí a otro</p></div><span class="tg c">Conceptual</span></div><p class="cap">Portada de episodio</p></div>
</div>
<h2 style="margin-top:26px">Paleta y materiales del set</h2>
<div class="g4">{''.join(f'<div><div style="height:70px;background:{c}"></div><p style="margin-top:6px;color:{NE};font-weight:600">{n}</p><p class="cap" style="margin:0">{d}</p></div>' for c,n,d in [(NE,'Penumbra','el fondo, siempre'),('#3B2A26','Terciopelo','tapizado del diván'),(CH,'Tungsteno','la lámpara y el isotipo'),(PI,'Archivo','proyección del pasado')])}</div>
''', 'El Diván'))

# 30 EL DIVÁN ESCENOGRAFÍA
plan_dv = f'''<svg width="330" height="300" viewBox="0 0 330 300" aria-label="Planta de escenografía de El Diván">
<rect width="330" height="300" fill="{CA}"/>
<rect x="20" y="20" width="290" height="10" fill="#555"/><text x="165" y="48" text-anchor="middle" font-size="11" fill="#CFCDC6">pared de proyección del archivo</text>
<g transform="translate(105 120) scale(.6)">{DIVAN(200, CH, 3).split('>',1)[1].rsplit('</svg>',1)[0]}</g>
<text x="165" y="196" text-anchor="middle" font-size="12" fill="{BL}">diván</text>
<circle cx="250" cy="130" r="9" fill="none" stroke="{CH}" stroke-width="1.5"/><text x="262" y="134" font-size="11" fill="{CH}">lámpara</text>
<polygon points="165,290 150,270 180,270" fill="{BL}"/><text x="186" y="284" font-size="11" fill="{BL}">proyector</text>
<g fill="{BL}" font-size="11"><rect x="40" y="225" width="20" height="14"/><text x="30" y="256">A tres cuartos</text>
<rect x="270" y="225" width="20" height="14"/><text x="245" y="256">C tele</text>
<rect x="155" y="64" width="20" height="14"/><text x="182" y="75">B cenital</text></g>
<path d="M40 110 L110 140" stroke="#888" stroke-dasharray="3 3"/><text x="22" y="104" font-size="11" fill="#CFCDC6">voz que pregunta</text></svg>'''
rl = lambda inner: f'<div style="width:160px;height:284px;background:{NE};border:1px solid #333;position:relative;overflow:hidden">{inner}</div>'
r1 = rl(f'<div style="position:absolute;inset:16px;display:flex;flex-direction:column;justify-content:center;gap:12px">{DIVAN(70, CH, 3)}<p class="pf2 it" style="font-size:15px;color:{BL}">¿Sentiste orgullo o miedo?</p></div>')
r2 = rl(f'<img src="img/c_foto4.jpg" alt="" style="width:100%;height:100%;object-fit:cover"><p style="position:absolute;left:10px;right:10px;bottom:40px;{MK};color:{BL};background:#000a;padding:4px">“Las dos cosas. Primero orgullo…”</p><span class="tg c" style="font-size:10px">Conceptual</span>')
r3 = rl(f'<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">{dv_lock(BL, .62)}<p style="{MK};color:{CH}">Ep. II completo en YouTube</p></div>')
P3.append(('dk', f'''
{hd('18', 'El Diván · escenografía, luz y reels')}
<h1>Un escenario vacío, una lámpara, un diván</h1>
<div style="display:flex;gap:26px">
<div>{plan_dv}<p class="cap">Planta: el diván al centro, el archivo proyectado detrás.</p></div>
<div class="col" style="flex:1;gap:12px">
<div><h3>Escenografía</h3><p>Teatro o sala vacía en penumbra, un diván de época en terciopelo oscuro, una lámpara de pie y una pared donde se proyecta el archivo personal y de giras.</p></div>
<div><h3>Iluminación</h3><p>Una luz suave a 45° como si viniera de una ventana, la lámpara encendida en cuadro y el proyector como única luz del fondo. Tres niveles de negro.</p></div>
<div><h3>Transiciones</h3><p>Del archivo proyectado a pantalla completa y de vuelta a la sala: del pasado al presente sin efectos.</p></div>
</div></div>
<h2 style="margin-top:24px">Sistema de reels</h2>
<div class="row" style="gap:14px;align-items:flex-start">{r1}{r2}{r3}<p style="flex:1">Tres piezas por pregunta: la pregunta sola, la respuesta subtitulada y el cierre que lleva al episodio. Subtítulos en Montserrat sobre una franja negra al 60 %.</p></div>
''', 'El Diván'))

# 31 WEB
nav = ''.join(f'<span style="{MK};color:#CFCDC6">{x}</span>' for x in ['Música', 'Live Sessions', 'El Diván', 'VIVO ARJONA', 'Shows', 'Prensa', 'Contacto'])
P3.append(('lt', f'''
{hd('19', 'Web institucional')}
<h1>El centro digital internacional</h1>
<div style="border:1px solid #C9C7C0;background:#fff">
<div style="height:22px;background:#E4E2DC;display:flex;align-items:center;gap:6px;padding:0 10px"><i style="width:8px;height:8px;border-radius:4px;background:#C9C7C0"></i><i style="width:8px;height:8px;border-radius:4px;background:#C9C7C0"></i><span style="{MK};color:#55544F;margin-left:10px">sebastianmolina.com</span></div>
<div style="height:300px;background:{NE};position:relative;overflow:hidden">
<img src="img/r_musical.jpg" alt="" style="position:absolute;right:0;top:0;width:45%;height:100%;object-fit:cover;object-position:center 20%"><div style="position:absolute;inset:0;background:linear-gradient(90deg,{NE} 50%,transparent 85%)"></div>
<div style="position:absolute;left:0;right:0;top:0;height:44px;background:#0A0A0Aee;padding:0 24px;display:flex;justify-content:space-between;align-items:center;z-index:2">{mono(18, BL, CH)}<div class="row" style="gap:14px">{nav}<span style="{MK};color:{CH}">ES / EN</span></div></div>
<div style="position:absolute;left:28px;top:96px">{logo(26, BL, CH, 2)}<p class="pf2 it" style="font-size:16px;color:{CH};margin-top:14px">Canciones. Historias. Verdad.</p>
<div class="row" style="gap:10px;margin-top:18px"><div style="{MK};background:{CH};color:{NE};padding:8px 16px;font-weight:600">Escuchar</div><div style="{MK};border:1px solid {BL};color:{BL};padding:8px 16px">Contratar</div></div></div>
<span class="tg r" style="left:auto;right:8px;z-index:3">Real</span></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:#C9C7C0">{''.join(f'<div style="background:{BL};padding:12px 14px"><p style="{MK};color:{CHD};letter-spacing:.15em">{a}</p><p class="pf2" style="font-size:15px;color:{NE}">{b}</p></div>' for a,b in [('LIVE SESSION','Nº 01 · Despertar'),('EL DIVÁN','Ep. I · El comienzo'),('PRÓXIMO SHOW','[Ciudad · fecha · sala]')])}</div>
</div>
<div class="g3" style="margin-top:22px">
<div><h3>Arquitectura</h3><ol style="margin:0;padding-left:18px"><li>Home</li><li>Sobre Sebastián</li><li>Música</li><li>Live Sessions</li><li>El Diván</li><li>VIVO ARJONA</li><li>Shows y contratación</li><li>Prensa (EPK)</li><li>Contacto</li></ol></div>
<div><h3>Experiencia</h3><p>Video en silencio de una Live Session en la portada, navegación de una línea, español e inglés desde el lanzamiento, agenda conectada a una sola fuente y kit de prensa descargable.</p></div>
<div><h3>Tecnología sugerida</h3><p>Sitio estático (Astro o Next.js) con gestor de contenidos editable, alojamiento con CDN, analítica respetuosa de la privacidad y formulario de contacto separado por tipo de pedido.</p></div>
</div>
<div class="g3" style="margin-top:20px">{''.join(f'<div style="height:120px;background:{bg};padding:14px;border:1px solid #C9C7C0"><p style="{MK};letter-spacing:.15em;color:{lc}">{a}</p><p class="pf2" style="font-size:16px;color:{tc};margin-top:6px">{b}</p>{"".join(f"<div style=\'height:4px;background:{lc}55;margin-top:7px;width:{w}%\'></div>" for w in [100,80,92])}</div>' for bg,lc,tc,a,b in [(NE,CH,BL,'SOBRE SEBASTIÁN','El manifiesto y la biografía'),(BL,CHD,NE,'SHOWS Y CONTRATACIÓN','Agenda, formatos, formulario'),(PI,CHD,NE,'PRENSA','Fotos, bios, rider, dossier')])}</div>
''', 'Web'))

# 32 COMERCIALES I
cover = lambda bg, inner: f'<div style="aspect-ratio:1;background:{bg};position:relative;overflow:hidden">{inner}</div>'
c1 = cover(NE, f'<div style="position:absolute;inset:16px;display:flex;flex-direction:column;justify-content:space-between">{logo(9, BL, CH, 1)}<div>{tilde(36, CH, 3)}<p class="pf2" style="font-size:22px;color:{BL};margin-top:8px">Título del single</p></div></div>')
c2 = cover('#222', f'<img src="img/c_foto5.jpg" alt="" style="width:100%;height:100%;object-fit:cover"><div style="position:absolute;left:14px;top:14px">{logo(9, BL, CH, 1)}</div><span class="tg c">Conceptual</span>')
c3 = cover(PI, f'<div style="position:absolute;inset:16px;display:flex;flex-direction:column;justify-content:space-between"><p class="pf2 it" style="font-size:24px;color:{NE}">Acento propio</p><div>{logo(9, NE, CH, 1)}<p style="{MK};color:#55544F;margin-top:4px">EP · 2027</p></div></div>')
dossier = f'<div style="display:flex;gap:8px"><div style="width:150px;height:300px;background:{NE};padding:16px;display:flex;flex-direction:column;justify-content:space-between">{logo(10, BL, CH, 2)}<p style="font-size:11px;letter-spacing:.25em;color:{CH}">DOSSIER DE PRENSA</p></div><div style="width:150px;height:300px;background:#fff;padding:14px;border:1px solid #C9C7C0"><p class="pf2" style="font-size:15px;color:{NE}">Biografía</p><div style="height:100px;margin:8px 0;position:relative;overflow:hidden"><img src="img/r_musical.jpg" alt="" style="width:100%;height:100%;object-fit:cover"></div>{"".join(f"<div style=\'height:4px;background:#D8D6CF;margin-top:6px;width:{w}%\'></div>" for w in [100,92,96,70,100,85,100,90,60,95,88,100,70])}</div></div>'
epk = f'<div style="height:300px;background:#fff;border:1px solid #C9C7C0;padding:16px;display:flex;gap:14px"><div class="ph" style="width:110px;height:266px;flex:none"><img src="img/c_foto7.jpg" alt=""><span class="tg c" style="font-size:9px">Concept.</span></div><div style="flex:1"><p style="font-size:10px;letter-spacing:.25em;color:{CHD}">PRESS KIT · ENGLISH</p><div style="margin:6px 0">{logo(10, NE, CH, 1)}</div><p style="{MK};color:#3A3936">Argentine singer-songwriter. After more than a decade touring Latin America [to be confirmed], he now presents his own songs in concert and in the Live Session series.</p><p style="{MK};color:{CHD};margin-top:6px">Booking · Press · Management</p></div></div>'
P3.append(('lt', f'''
{hd('20', 'Aplicaciones comerciales · música y prensa')}
<h1>Portadas, dossier y prensa internacional</h1>
<h2>Portadas de canciones</h2>
<div class="g3">{c1}{c2}{c3}</div>
<p class="cap">Tres sistemas de portada: tipográfico con la tilde, fotográfico con el logotipo arriba, y editorial para EP. Títulos de ejemplo.</p>
<div class="g2" style="margin-top:22px">
<div><h2>Dossier de prensa</h2>{dossier}</div>
<div><h2>Prensa internacional</h2>{epk}</div>
</div>
<p style="margin-top:18px">El dossier va en español e inglés, con biografías de 50, 150 y 400 palabras, fotos en alta, rider técnico y enlaces. Toda cifra de trayectoria se verifica antes de imprimirse.</p>
''', 'Comerciales I'))

# 33 COMERCIALES II
tee = f'''<svg width="190" height="200" viewBox="0 0 190 200" aria-label="Remera negra con el logotipo"><path d="M60 10 L30 22 L5 60 L32 74 L42 58 L42 192 L148 192 L148 58 L158 74 L185 60 L160 22 L130 10 C 122 26, 68 26, 60 10 Z" fill="{NE}"/></svg>'''
tote = f'<div style="width:150px;height:170px;background:{PI};position:relative;margin-top:30px;display:flex;align-items:center;justify-content:center"><div style="position:absolute;top:-30px;left:40px;width:70px;height:40px;border:5px solid {PI};border-bottom:none;border-radius:30px 30px 0 0"></div><p class="pf2 it" style="font-size:17px;color:{NE};text-align:center;padding:10px">Hay caminos que se encuentran.</p></div>'
cred = f'<div style="display:flex;flex-direction:column;align-items:center"><div style="width:10px;height:40px;background:{CH}"></div><div style="width:130px;height:190px;background:{NE};padding:14px;display:flex;flex-direction:column;justify-content:space-between;border:1px solid #333">{mono(28, BL, CH)}<div><p class="bb" style="font-size:28px;color:{BL}">BACKSTAGE</p><p style="{MK};color:{CH}">[Ciudad · fecha]</p></div></div></div>'
cred2 = f'<div style="display:flex;flex-direction:column;align-items:center"><div style="width:10px;height:40px;background:{GR}"></div><div style="width:130px;height:190px;background:{BL};padding:14px;display:flex;flex-direction:column;justify-content:space-between;border:1px solid #C9C7C0">{mono(28, NE, CH)}<div><p class="bb" style="font-size:28px;color:{NE}">PRENSA</p><p style="{MK};color:#55544F">[Nombre · medio]</p></div></div></div>'
poster = f'<div style="width:230px;height:330px;background:{NE};position:relative;overflow:hidden"><img src="img/r_musical.jpg" alt="" style="position:absolute;top:0;width:100%;height:60%;object-fit:cover;object-position:center 20%"><div style="position:absolute;inset:0;background:linear-gradient(transparent 35%,{NE} 62%)"></div><div style="position:absolute;left:14px;right:14px;bottom:16px">{logo(12, BL, CH, 2)}<p class="pf2 it" style="font-size:13px;color:{CH};margin-top:6px">En concierto</p><p class="bb" style="font-size:20px;color:{BL};margin-top:6px">[CIUDAD] · [FECHA]</p><p style="{MK};color:#CFCDC6">[Sala] · Entradas: [enlace]</p></div><span class="tg r" style="top:8px;bottom:auto;font-size:10px">Real</span></div>'
stage = f'<div style="height:150px;background:#000;position:relative;overflow:hidden"><div style="position:absolute;left:12%;right:12%;top:14px;height:84px;background:{NE};border:2px solid #333;display:flex;align-items:center;justify-content:center;gap:16px">{tilde(30, CH, 3)}{logo(10, BL, CH, 1)}</div><div style="position:absolute;left:0;right:0;bottom:0;height:34px;background:#1a1a1a"></div><div style="position:absolute;left:48%;bottom:30px;width:10px;height:36px;background:#555"></div></div>'
P3.append(('lt', f'''
{hd('20', 'Aplicaciones comerciales · show y merch')}
<h1>Del escenario a la remera</h1>
<div style="display:flex;gap:24px;align-items:flex-start">
<div class="col" style="align-items:center">{poster}<p class="cap">Cartel de espectáculo</p></div>
<div class="col" style="align-items:center">{cred}<p class="cap">Credencial de backstage</p></div>
<div class="col" style="align-items:center">{cred2}<p class="cap">Credencial de prensa</p></div>
</div>
<div style="display:flex;gap:24px;align-items:flex-end;margin-top:20px">
<div class="col" style="align-items:center;position:relative">{tee}<div style="position:absolute;top:80px">{logo(8, BL, CH, 2, 'center')}</div><p class="cap">Remera</p></div>
<div class="col" style="align-items:center">{tote}<p class="cap">Bolsa de tela</p></div>
<div class="col" style="flex:1">{stage}<p class="cap">Escenario: pantalla con la tilde y el logotipo</p></div>
</div>
<p style="margin-top:16px">En el merch el logotipo va chico, a la altura del pecho, o se usa una frase del manifiesto. Nunca la cara del artista ni la de Ricardo Arjona.</p>
''', 'Comerciales II'))

# 34 VIVO ARJONA
fm = [('VIVO ARJONA', 'desde 2013'), ('ÍNTIMO ARJONA', 'desde 2016'), ('SINFÓNICO ARJONA', 'desde 2018'), ('ACÚSTICO ARJONA', 'desde 2021')]
P3.append(('lt', f'''
{hd('Arquitectura', 'VIVO ARJONA, propiedad diferenciada')}
<h1>Conservar el show, separar la marca</h1>
<div class="g2">
<div class="col" style="gap:14px">
<p class="lead">VIVO ARJONA es el primer capítulo y sigue vivo: un catálogo de espectáculos con identidad propia, que se vende y se comunica aparte.</p>
<ul><li>Conserva su rojo, su tipografía y su cuenta propia.</li><li>Se firma siempre así: “un espectáculo de Sebastián Molina”, con el logotipo chico y en una tinta.</li><li>Nunca comparte pieza, avatar, portada ni color dominante con la marca SEBASTIÁN MOLINA.</li><li>En la web tiene su sección y su formulario de contratación.</li><li>La imagen de Ricardo Arjona se usa solo en material de VIVO ARJONA, nunca en la marca personal.</li></ul>
<table class="tbl" style="margin-top:6px"><tr><th>Formato</th><th>Desde</th></tr>{''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a,b in fm)}</table>
<p class="cap">Años tomados del tablero de experiencias; se confirman con el artista.</p>
</div>
<div class="col" style="align-items:center">
<div style="width:300px;height:420px;background:#111;position:relative;overflow:hidden;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px">
<img src="img/vivo_arjona.jpg" alt="Logo de VIVO ARJONA con Sebastián Molina" style="width:240px;height:212px;object-fit:contain">
<p class="bb" style="font-size:22px;color:#E8E6E1">[CIUDAD] · [FECHA]</p>
<div style="display:flex;flex-direction:column;align-items:center;gap:6px;margin-top:10px"><p style="font-size:10px;letter-spacing:.3em;color:#A9A8A3">UN ESPECTÁCULO DE</p>{logo(10, '#E8E6E1', '#E8E6E1', 1)}</div>
<span class="tg r">Material existente</span></div>
<p class="cap">Cartel de VIVO ARJONA con la firma de endoso en una tinta.</p>
</div></div>
''', 'VIVO ARJONA'))

# 35 CONTRAPORTADA
P3.append(('dk', f'''
<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px">
{mono(90, BL, CH)}
<img src="img/firma_simple.jpg" alt="Firma Seba Molina" style="width:300px;height:92px;object-fit:contain">
<p class="pf2 it" style="font-size:20px;color:{CH}">Canciones. Historias. Verdad.</p>
</div>
<div style="position:absolute;left:64px;right:64px;bottom:48px;display:flex;flex-direction:column;align-items:center;gap:10px;font-size:13px;color:#8E8D89;text-align:center">
<p style="color:#C9C7C0">Propuesta de Fabricio Ortega · Dirección creativa · @Fabbenok</p>
<span style="display:inline-block;border:1px solid #C8A97E;color:#C8A97E;padding:3px 9px;font-size:10px;letter-spacing:.22em;font-weight:600">NEXO PRODUCE</span>
<p style="font-size:11px">Manual de identidad · versión 1.0 · Diciembre 2026</p></div>
''', 'Contraportada'))
