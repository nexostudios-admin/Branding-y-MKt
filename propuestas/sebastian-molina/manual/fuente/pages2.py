# -*- coding: utf-8 -*-
from common import *

P2 = []


def lum(h):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= .03928 else ((v + .055) / 1.055) ** 2.4
    r, g, b = rgb(h)
    return .2126 * ch(r) + .7152 * ch(g) + .0722 * ch(b)


def cr(a, b):
    la, lb = sorted([lum(a), lum(b)], reverse=True)
    return (la + .05) / (lb + .05)


# 11 LOGOTIPO PRINCIPAL
P2.append(('lt', f'''
{hd('05', 'Logotipo principal')}
<h1>El nombre, escrito con su propio acento</h1>
<div style="height:330px;background:{BL};border:1px solid #C9C7C0;display:flex;align-items:center;justify-content:center;margin-top:6px">{logo(56, NE, CH, 2, 'center')}</div>
<div style="height:330px;background:{NE};display:flex;align-items:center;justify-content:center;margin-top:16px">{logo(56, BL, CH, 2, 'center')}</div>
<div class="g3" style="margin-top:24px">
<div><h3>Tipografía</h3><p>Montserrat Light en mayúsculas, con interletrado amplio: se lee como la firma de un autor, no como el logo de una banda.</p></div>
<div><h3>La tilde</h3><p>Única pieza de color. Más larga y más inclinada que una tilde común, con el mismo grosor que el trazo de las letras.</p></div>
<div><h3>Por qué funciona</h3><p>Es reconocible a distancia, se reproduce en una tinta y no se parece a ninguna identidad de VIVO ARJONA.</p></div>
</div>
''', 'Logotipo principal'))

# 12 CONSTRUCCIÓN
P2.append(('lt', f'''
{hd('06', 'Construcción y proporciones')}
<h1>Una regla: todo se mide con la altura de la mayúscula</h1>
<div style="position:relative;height:330px;background-color:{BL};background-image:linear-gradient(#C9C7C0 1px,transparent 1px),linear-gradient(90deg,#C9C7C0 1px,transparent 1px);background-size:28px 28px;border:1px solid #C9C7C0;display:flex;align-items:center;justify-content:center">{logo(56, NE, CH, 2, 'center')}</div>
<p class="cap">Retícula de módulo x = altura de la mayúscula (en este dibujo, 40 px para un cuerpo de 56 px).</p>
<div class="g2" style="margin-top:20px">
<table class="tbl"><tr><th>Medida</th><th>Valor</th></tr>
<tr><td>Altura de mayúscula</td><td>x</td></tr>
<tr><td>Interletrado</td><td>0,32 em (≈ 0,45 x)</td></tr>
<tr><td>Interlineado</td><td>1,28 em (≈ 1,8 x)</td></tr>
<tr><td>Largo de la tilde</td><td>0,5 em (≈ 0,7 x)</td></tr>
<tr><td>Ángulo de la tilde</td><td>28° sobre la horizontal</td></tr>
<tr><td>Grosor de la tilde</td><td>igual al trazo de la letra</td></tr>
<tr><td>Separación tilde–vértice</td><td>≈ 0,25 x</td></tr>
<tr><td>Alineación</td><td>centrada; MOLINA bajo el eje de SEBASTIÁN</td></tr></table>
<div style="display:flex;align-items:center;justify-content:center;background:#E4E2DC">
<svg width="300" height="290" viewBox="0 0 300 290" aria-label="Detalle de la A con la tilde a 28 grados">
<path d="M70 250 L150 60 L230 250 M100 180 H200" fill="none" stroke="{NE}" stroke-width="5"/>
<line x1="165" y1="48" x2="255" y2="0" stroke="{CH}" stroke-width="5" transform="translate(0,6)"/>
<line x1="165" y1="54" x2="270" y2="54" stroke="{CHD}" stroke-width="1" stroke-dasharray="4 4"/>
<path d="M235 54 A 70 70 0 0 0 228 33" fill="none" stroke="{CHD}" stroke-width="1.2"/>
<text x="240" y="44" font-size="14" fill="{CHD}">28°</text>
<line x1="40" y1="60" x2="40" y2="250" stroke="{CHD}" stroke-width="1"/><text x="18" y="160" font-size="14" fill="{CHD}">x</text>
<text x="190" y="280" font-size="13" fill="#55544F">0,25 x de aire</text></svg></div>
</div>
''', 'Construcción'))

# 13 ÁREA DE SEGURIDAD + MÍNIMOS
mins = [('Logotipo principal', '30 mm', '160 px'), ('Versión horizontal', '45 mm', '220 px'), ('Versión secundaria', '35 mm', '180 px'),
        ('Monograma SM', '8 mm', '24 px'), ('Isotipo (tilde)', '5 mm', '16 px'), ('Firma', '25 mm', '120 px')]
P2.append(('lt', f'''
{hd('07 · 08', 'Área de seguridad y tamaños mínimos')}
<h1>Aire alrededor y nunca demasiado chico</h1>
<div style="height:300px;background:#E4E2DC;display:flex;align-items:center;justify-content:center">
<div style="outline:1.5px dashed {CHD};padding:30px 30px;position:relative">{logo(44, NE, CH, 2, 'center')}
<span style="position:absolute;top:4px;left:50%;font-size:13px;color:{CHD}">x</span><span style="position:absolute;left:8px;top:45%;font-size:13px;color:{CHD}">x</span></div></div>
<p class="cap">El área de seguridad es igual a x (la altura de la mayúscula) en los cuatro lados. Ningún texto, borde o imagen entra en ella.</p>
<div class="g2" style="margin-top:24px">
<table class="tbl"><tr><th>Versión</th><th>Impreso</th><th>Pantalla</th></tr>{''.join(f'<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>' for a,b,c in mins)}</table>
<div class="col" style="gap:18px">
<div><p class="cap" style="margin:0 0 6px">Logotipo principal a 160 px de ancho</p><div style="width:160px">{logo(12, NE, CH, 2, 'left', .32)}</div></div>
<div><p class="cap" style="margin:0 0 6px">Monograma a 24 px</p>{mono(24, NE, CH)}</div>
<div><p class="cap" style="margin:0 0 6px">Isotipo a 16 px</p>{tilde(16, CH, 2)}</div>
<p>Por debajo de estos tamaños se usa el monograma. El isotipo solo funciona solo como favicon, viñeta o marca de agua.</p>
</div></div>
''', 'Área y tamaños'))


# 14 SISTEMA DE VERSIONES
def tile(lbl, inner, bg=None, color=None, extra=''):
    bgc = bg or '#E4E2DC'
    lc = color or '#55544F'
    return f'<div style="position:relative;height:178px;background:{bgc};display:flex;align-items:center;justify-content:center;overflow:hidden;{extra}"><p style="position:absolute;left:12px;top:8px;font-size:13px;color:{lc};z-index:2">{lbl}</p>{inner}</div>'


hor = f'<div class="row" style="gap:10px">{mono(26, NE, CH)}<div style="width:1px;height:26px;background:#999"></div>{logo(10, NE, CH, 1)}</div>'
ver = f'<div class="col" style="align-items:center;gap:10px;margin-top:14px">{mono(30, NE, CH)}{logo(12, NE, CH, 2, "center")}</div>'
sec = f'<div class="col" style="align-items:center;gap:8px;margin-top:10px">{logo(11, NE, CH, 1)}<p class="pf2 it" style="font-size:14px;color:{CHD}">Canciones. Historias. Verdad.</p></div>'
foto = f'<img src="img/r_musical.jpg" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 20%"><div style="position:absolute;inset:0;background:linear-gradient(#000b,transparent 25%,transparent 45%,#000d)"></div><div style="position:relative;margin-top:90px">{logo(14, BL, CH, 2, "center")}</div><span class="tg r" style="z-index:3">Real</span>'
P2.append(('lt', f'''
{hd('05', 'Sistema de versiones')}
<h1>Diez versiones, una sola familia</h1>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px">
{tile('1 · Principal', logo(19, NE, CH, 2, 'center'))}
{tile('2 · Secundaria', sec)}
{tile('3 · Monograma', mono(64, NE, CH))}
{tile('4 · Isotipo: la tilde', tilde(80, CH))}
{tile('5 · Horizontal', hor)}
{tile('6 · Vertical', ver)}
{tile('7 · Monocromática', logo(19, NE, NE, 2, 'center'), BL, extra='border:1px solid #C9C7C0')}
{tile('8 · Negativa', logo(19, BL, CH, 2, 'center'), NE, '#A9A8A3')}
{tile('9 · Sobre fotografía', foto, '#222', BL)}
</div>
<div style="display:grid;grid-template-columns:2fr 1fr;gap:12px;margin-top:12px">
{tile('10 · Firma artística para fotos y video', '<img src="img/firma.jpg" alt="Firma Seba Molina" style="height:150px;object-fit:contain;margin-top:14px">', '#0B0A09', '#A9A8A3')}
<div class="box" style="background:#E4E2DC"><h3>Uso de la firma</h3><p>Cierre de videos, portadas, fotos firmadas y merch. Proviene del tablero: debe redibujarse en vector antes de usarse.</p></div>
</div>
''', 'Versiones'))

# 15 USOS
mini = lambda st, c=NE, a=CH: f'<div style="{st}">{logo(15, c, a, 2, "center")}</div>'
bad = [
    ('Deformar o estirar', mini('transform:scaleX(1.45)')),
    ('Cambiar la tipografía', f'<div style="font-family:Georgia,serif;font-size:20px;letter-spacing:.1em;text-align:center;line-height:1.2">SEBASTIÁN<br>MOLINA</div>'),
    ('Usar el rojo de VIVO ARJONA', mini('', VI, VI)),
    ('Sumar íconos musicales', f'<div class="row" style="gap:10px"><svg width="22" height="36" viewBox="0 0 22 36" aria-label="ícono de micrófono"><rect x="5" y="1" width="12" height="20" rx="6" fill="{NE}"/><line x1="11" y1="21" x2="11" y2="34" stroke="{NE}" stroke-width="2"/></svg>{logo(14, NE, CH, 2)}</div>'),
    ('Sombras, brillos o contornos', mini('text-shadow:3px 3px 0 #C8A97E,0 0 8px #000')),
    ('Mover o girar la tilde', f'<div class="lg" style="font-size:15px;letter-spacing:.32em;text-align:center;color:{NE}"><span class="w">Sebasti<span class="acc">A<i style="background:{CH};transform:rotate(32deg);top:-.05em;left:-.05em"></i></span>n</span><span class="w">Molina</span></div>'),
]
good = [('Negro sobre blanco cálido', mini(''), BL), ('Blanco sobre negro', mini('', BL, CH), NE), ('Una tinta, para grabados y sellos', mini('', NE, NE), PI)]
P2.append(('lt', f'''
{hd('09', 'Usos correctos e incorrectos')}
<h1>Lo que protege la marca</h1>
<h2>Correcto</h2>
<div class="g3">{''.join(f'<div class="ok"><div style="height:130px;background:{bg};display:flex;align-items:center;justify-content:center;border:1px solid #C9C7C0">{h}</div><b class="v">Correcto: {t}</b></div>' for t,h,bg in good)}</div>
<h2 style="margin-top:28px">Incorrecto</h2>
<div class="g3" style="row-gap:22px">{''.join(f'<div class="no"><div style="height:130px;background:#E4E2DC;display:flex;align-items:center;justify-content:center;overflow:hidden">{h}</div><b class="x">Incorrecto: {t}</b></div>' for t,h in bad)}</div>
<p style="margin-top:24px">Tampoco: ubicarlo sobre fotos sin contraste, encerrarlo en formas, escribirlo en minúsculas, combinarlo con la imagen de Ricardo Arjona o con el logo de VIVO ARJONA en la misma pieza.</p>
''', 'Usos'))

# 16 VERSIONES CROMÁTICAS
combos = [('Positiva', BL, NE, CH, 'Uso principal en piezas claras'), ('Negativa', NE, BL, CH, 'Uso principal en piezas oscuras'),
          ('Champaña sobre negro', NE, CH, CH, 'Ediciones especiales, estampados'), ('Grafito sobre piedra', PI, GR, CHD, 'Papelería y prensa'),
          ('Una tinta negra', BL, NE, NE, 'Grabados, sellos, fax, prensa gráfica'), ('Una tinta blanca', GR, BL, BL, 'Bordados, serigrafía, sobre fotos')]
P2.append(('dk', f'''
{hd('10', 'Versiones cromáticas')}
<h1>Seis combinaciones aprobadas</h1>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px">
{''.join(f'<div><div style="height:180px;background:{bg};display:flex;align-items:center;justify-content:center;border:1px solid #333">{logo(20, fg, ac, 2, "center")}</div><p style="margin-top:6px;color:{BL};font-weight:600">{n}</p><p class="cap" style="margin-top:0">{d}</p></div>' for n,bg,fg,ac,d in combos)}
</div>
<p style="margin-top:18px">Sobre fotografía: solo en zonas oscuras o claras parejas. Si la foto no lo permite, se agrega un degradado negro al 60 % detrás del logotipo.</p>
''', 'Versiones cromáticas'))

# 17 PALETA
prin = [('Negro profundo', NE, 'fondo principal'), ('Grafito', GR, 'superficies, textos secundarios'), ('Piedra', PI, 'papelería, fondos claros'),
        ('Blanco cálido', BL, 'fondo claro, textos sobre negro'), ('Champaña', CH, 'color de identidad: la tilde y los detalles')]
secd = [('Carbón', CA), ('Ceniza', CE), ('Niebla', NI), ('Pizarra', PZ), ('Champaña oscuro', CHD), ('Vino', VI)]


def chip(n, h, d=None, big=True):
    r, g, b = rgb(h)
    c, m, y, k = cmyk(h)
    tc = BL if lum(h) < .3 else NE
    hh = 120 if big else 70
    return (f'<div><div style="height:{hh}px;background:{h};border:1px solid #C9C7C0;padding:10px;display:flex;align-items:flex-end"><p style="color:{tc};font-weight:600">{n}</p></div>'
            f'<p class="code" style="margin-top:6px;color:#3A3936">HEX {h}<br>RGB {r} {g} {b}<br>CMYK {c} {m} {y} {k}</p>'
            + (f'<p class="cap" style="margin-top:2px">{d}</p>' if d else '') + '</div>')


bar = [(NE, 55), (BL, 25), (GR, 10), (PI, 6), (CH, 4)]
P2.append(('lt', f'''
{hd('11', 'Paleta de colores')}
<h1>Elegancia sin lujo artificial</h1>
<h2>Principal</h2>
<div style="display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px">{''.join(chip(n,h,d) for n,h,d in prin)}</div>
<h2 style="margin-top:22px">Secundaria</h2>
<div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:10px">{''.join(chip(n,h,None,False) for n,h in secd)}</div>
<h2 style="margin-top:22px">Proporción en una pieza típica</h2>
<div style="display:flex;height:34px;border:1px solid #C9C7C0">{''.join(f'<div style="width:{w}%;background:{c}"></div>' for c,w in bar)}</div>
<p class="cap">Negro 55 % · blanco cálido 25 % · grafito 10 % · piedra 6 % · champaña 4 %.</p>
<div class="g2" style="margin-top:14px;gap:20px">
<p><b>Contraste.</b> Champaña sobre negro: {cr(CH,NE):.1f}:1, apto para texto. Champaña sobre blanco cálido: {cr(CH,BL):.1f}:1, solo para detalles; para texto se usa champaña oscuro ({cr(CHD,BL):.1f}:1).</p>
<p><b>Vino</b> solo en detalles mínimos, nunca como color dominante: el rojo pertenece a VIVO ARJONA. CMYK calculado como referencia; se ajusta con prueba de imprenta.</p>
</div>
''', 'Paleta'))

# 18 TIPOGRAFÍA
roles = [
    ('Institucional', 'Montserrat Light 300 y Medium 500', '<span class="lg" style="font-size:22px;letter-spacing:.3em">Sebastián Molina</span>', 'Logotipo, firmas, credenciales, prensa'),
    ('Editorial', 'Playfair Display 400–600 y cursiva', '<span class="pf2" style="font-size:26px">Hay caminos que se <i>encuentran</i></span>', 'Títulos de dossier, manifiesto, citas, web'),
    ('Titulares', 'Bebas Neue', '<span class="bb" style="font-size:34px">EP. 01 · DESPERTAR</span>', 'Placas de episodio, carteles, miniaturas'),
    ('Redes', 'Montserrat Medium 500 y SemiBold 600', '<span style="font-weight:600;font-size:20px">Nueva Live Session este jueves</span>', 'Textos sobre reels, historias, carruseles'),
    ('Digital', 'Montserrat 400 / sistema como respaldo', '<span style="font-size:16px">Escuchar · Contratar · Prensa</span>', 'Web, botones, formularios, apps'),
]
P2.append(('lt', f'''
{hd('12', 'Sistema tipográfico')}
<h1>Tres familias, cinco funciones</h1>
<div class="col" style="gap:0">{''.join(f'<div style="display:grid;grid-template-columns:150px 1fr;gap:20px;padding:16px 0;border-bottom:1px solid #C9C7C0"><div><h3>{r}</h3><p class="cap" style="margin:0">{f}</p></div><div><div style="color:{NE};line-height:1.2">{s}</div><p class="cap">{u}</p></div></div>' for r,f,s,u in roles)}</div>
<div class="g2" style="margin-top:22px">
<div><h3>Jerarquía de referencia</h3><p>Título 40 / subtítulo 24 / texto 13–16 / nota 11–13 (impreso en pt, pantalla en px). Interlineado de texto 1,5.</p></div>
<div><h3>Por qué tres</h3><p>El tablero proponía también Poppins para lo digital. Montserrat cubre esa función con mejor coherencia y menos peso de carga. Todas son libres (licencia OFL).</p></div>
</div>
''', 'Tipografía'))

# 19 FOTOGRAFÍA PRINCIPIOS
P2.append(('dk', f'''
{hd('13', 'Dirección fotográfica')}
<h1>El artista en el centro, tal como es</h1>
<div class="g2">
<div class="col" style="gap:14px">
<div><h3>Luz</h3><p>Una sola fuente, lateral o de ventana. Sombras que no se rellenan. Contraluz cálido en escenario.</p></div>
<div><h3>Color</h3><p>Negros profundos, piel real, un toque cálido de champaña. Nada de filtros de moda.</p></div>
<div><h3>Lentes y encuadre</h3><p>35 mm para contexto, 50–85 mm para retrato. Aire alrededor del sujeto; mirada fuera de cuadro.</p></div>
<div><h3>Vestuario</h3><p>Negro, grafito y tierra, sin logos. Sus collares y anillos propios. Nunca vestuario que remita al de Arjona.</p></div>
<div><h3>Gesto</h3><p>Momentos entre gestos: antes de cantar, después del aplauso, escuchando.</p></div>
</div>
<div class="col" style="gap:14px">
{fig('r_musical.jpg', '100%', 330, 'r', None, 'center 15%')}
<div class="box"><h3>Identidad física: innegociable</h3>
<p><b style="color:{BL}">Se permite:</b> corrección de color y exposición, quitar polvo y marcas temporales.</p>
<p><b style="color:{BL}">No se permite:</b> cambiar la forma del rostro, rejuvenecer, alisar la piel, modificar ojos, cuerpo o cabello, ni usar IA generativa sobre su cara. Las imágenes conceptuales de los tableros son guías de estilo: no se publican como fotos de Sebastián.</p></div>
</div></div>
''', 'Fotografía'))

# 20 NUEVE REGISTROS
reg = [('Institucional', 'c_foto0.jpg', 'c', 'Fondo neutro oscuro, 85 mm, mirada a cámara.'),
       ('Editorial', 'c_foto1.jpg', 'c', 'Clave baja, luz lateral, primer plano.'),
       ('Musical', 'r_musical.jpg', 'r', 'Cantando, cerca, micrófono fuera de foco.'),
       ('Backstage', 'r_radio.jpg', 'r', 'Radio, TV, camarín; sin posar.'),
       ('Documental', 'r_ruta.jpg', 'r', 'La ruta y los viajes, luz disponible.'),
       ('Exteriores', 'r_exterior.jpg', 'r', 'Luz natural, hora dorada, horizonte.'),
       ('Urbana', 'r_expo.jpg', 'r', 'Ciudad y eventos, 35 mm, gente alrededor.'),
       ('Prensa', 'c_foto7.jpg', 'c', 'Retrato limpio en vertical y horizontal.'),
       ('Portadas', 'c_foto8.jpg', 'c', 'Formato cuadrado, espacio para título.')]
P2.append(('dk', f'''
{hd('13', 'Dirección fotográfica · registros')}
<h1>Nueve registros, una misma luz</h1>
<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px">
{''.join(f'<div>{fig(s, "100%", 192, k, "Real" if k=="r" else "Conceptual")}<p style="margin-top:6px;color:{BL};font-weight:600">{n}</p><p class="cap" style="margin-top:0">{d}</p></div>' for n,s,k,d in reg)}
</div>
<p class="cap" style="margin-top:10px">Las fotos reales vienen de capturas del perfil público y tienen baja resolución. La sesión de fotos de la etapa 1 cubre los nueve registros.</p>
''', 'Registros'))

# 21 RECURSOS GRÁFICOS
P2.append(('lt', f'''
{hd('14', 'Recursos gráficos')}
<h1>Pocos recursos, siempre los mismos</h1>
<div class="g2" style="row-gap:26px">
<div><div style="height:150px;background:{NE};display:flex;flex-direction:column;justify-content:center;gap:14px;padding:24px">
<div class="row" style="gap:12px">{tilde(26, CH, 2)}<p style="color:{BL}">Viñeta</p></div>
<div class="row" style="gap:12px"><p class="pf2 it" style="color:{BL};font-size:20px">Separador de capítulo</p>{tilde(40, CH, 2)}</div></div>
<h3 style="margin-top:10px">La tilde</h3><p>Viñeta, separador, marca de agua y animación de entrada: se dibuja de izquierda a derecha en medio segundo.</p></div>
<div><div style="height:150px;background:#000;display:flex;flex-direction:column;justify-content:space-between"><div style="height:24px;background:{NE};border-bottom:1px solid #333"></div><p style="color:{BL};text-align:center;font-size:13px">Formato 2,39:1</p><div style="height:24px;background:{NE};border-top:1px solid #333"></div></div>
<h3 style="margin-top:10px">Bandas de cine</h3><p>En video y portadas de YouTube se usan bandas negras para el formato panorámico.</p></div>
<div><div style="height:150px;background:{NE};display:flex;align-items:center;justify-content:center;gap:24px"><p class="pf2 it" style="font-size:44px;color:{CH}">II</p><p class="pf2" style="color:{BL};font-size:20px">Lo que construí</p></div>
<h3 style="margin-top:10px">Numeración de capítulos</h3><p>Números romanos en Playfair cursiva para capítulos, episodios y secciones del dossier.</p></div>
<div><div style="height:150px;background:{NE};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px"><p style="font-size:13px;letter-spacing:.3em;color:#A9A8A3">VOZ</p><p class="lg" style="font-size:16px;letter-spacing:.3em;color:{BL}">Sebastián Molina</p><p style="font-size:13px;letter-spacing:.3em;color:#A9A8A3;margin-top:8px">GUITARRA</p><p class="lg" style="font-size:16px;letter-spacing:.3em;color:{BL}">[Nombre]</p></div>
<h3 style="margin-top:10px">Créditos de cine</h3><p>Rol pequeño arriba, nombre espaciado abajo. Siempre con autor y compositor de cada canción.</p></div>
</div>
<div class="g2" style="margin-top:22px"><p><b>Grano.</b> Grano fino al 3–5 % sobre fotos y fondos negros, para quitar el brillo digital.</p><p><b>Márgenes.</b> Márgenes amplios: nunca menos de 1/12 del ancho de la pieza.</p></div>
''', 'Recursos gráficos'))

# 22 VOZ DE MARCA
voz = [('Cómo se presenta', 'En primera persona, con un dato concreto.', '“Soy Sebastián Molina. Hace años que canto en escenarios de Latinoamérica; ahora también canto lo que escribo.”'),
       ('Cómo habla de su pasado', 'Con gratitud y precisión, nunca como una jaula.', '“VIVO ARJONA me enseñó el oficio: sostener dos horas de show y mirar a la gente a los ojos.”'),
       ('Cómo comunica la nueva etapa', 'Como una suma, no como una salida.', '“No dejo nada. Sumo canciones.”'),
       ('Cómo presenta su música', 'Cada canción con su lugar y su momento.', '“Esta la escribí en un hotel de [ciudad], la noche después de una función.”'),
       ('Cómo habla de Ricardo Arjona', 'Con respeto. Sin compararse ni sugerir vínculos que no existen.', '“Le debo mucho a esas canciones. Las voy a seguir cantando. Lo de ahora es otra cosa: es mío.”'),
       ('Cómo se dirige a sus seguidores', 'De vos en Argentina; neutro con ustedes en lo internacional.', '“Gracias por estar desde el principio. Lo que sigue lo escuchamos juntos.”'),
       ('Ante medios y productores', 'En tercera persona, con datos verificables y sin adjetivos de más.', '“Cantante argentino con más de una década de giras [dato a confirmar]. Presenta repertorio propio en concierto y en formato Live Session.”')]
P2.append(('lt', f'''
{hd('Voz', 'Sistema de comunicación')}
<h1>Habla como canta: en primera persona</h1>
<div class="col" style="gap:0">{''.join(f'<div style="display:grid;grid-template-columns:190px 1fr;gap:18px;padding:11px 0;border-bottom:1px solid #C9C7C0"><div><p style="color:{NE};font-weight:600">{a}</p><p class="cap" style="margin:2px 0 0">{b}</p></div><p class="pf2 it" style="font-size:16px;color:{NE}">{c}</p></div>' for a,b,c in voz)}</div>
<p style="margin-top:16px"><b>Nunca:</b> frases de taza, promesas de éxito, “cumplí mi sueño”, comparaciones con Arjona, emojis en textos institucionales.</p>
''', 'Voz de marca'))

# 23 FRASES Y CONCEPTOS
fr = ['Canté mucho tiempo con otras palabras. Ahora escribo las mías.', 'El público se da cuenta cuando algo no es verdad. Lo aprendí en la ruta.',
      'Cada canción tiene un lugar y una fecha. Esta también.', 'No vengo a reemplazar nada. Vengo a sumar canciones.',
      'El escenario me enseñó a cantar. La vida me enseñó qué cantar.', 'Agradezco cada función. Por eso me animo a esta.',
      'Mi voz ya la conocen. Ahora quiero que conozcan lo que dice.', 'Hay cosas que solo se cuentan en primera persona.',
      'Escribo lo que vi desde la ventanilla del micro.', 'Este nombre lo llevo desde que nací. Ahora también lo canto.']
cc = [('Acento propio', 'concepto madre de la nueva etapa'), ('Primera persona', 'lanzamiento del primer single'), ('Lo que no cabía', 'canciones que no entraban en otro repertorio'),
      ('Tantas rutas, una voz', 'gira y archivo de viajes'), ('Desde el camarín', 'serie de backstage'), ('La sílaba que faltaba', 'teaser de la nueva identidad'),
      ('Mismo escenario, otras palabras', 'canciones propias en los shows'), ('Escrito en la ruta', 'cuaderno de letras en redes'), ('Antes del aplauso', 'Live Session'), ('Capítulo dos', 'campaña de presentación internacional')]
P2.append(('dk', f'''
{hd('Voz', 'Frases y conceptos de campaña')}
<h1>Diez frases, diez campañas</h1>
<div class="g2" style="gap:36px">
<div><h3>Frases institucionales</h3><ol style="margin:0;padding-left:22px">{''.join(f'<li style="color:{BL};margin-top:9px">{f}</li>' for f in fr)}</ol></div>
<div><h3>Conceptos de campaña</h3>{''.join(f'<div style="padding:8px 0;border-bottom:1px solid #333"><p class="bb" style="font-size:26px;color:{BL}">{a}</p><p class="cap" style="margin:0">{b}</p></div>' for a,b in cc)}</div>
</div>
''', 'Frases y conceptos'))
