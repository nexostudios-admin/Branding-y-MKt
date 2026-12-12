# Carruseles de aporte de valor · diciembre 2026 · El Natural / Vital Grass
# Genera carruseles.html (todas las placas 1080x1350). render.js las exporta a PNG.
# Fuente de los datos: sitio (Universo Natural / Vital Grass), Tullo y Abera (2023).
import html

N = '../manual/img/n/'
F = '../sitio/img/'  # mismas fotos que la web (botella y caja regalo nuevas)
I = '../sitio/img/'

CSS = '''
@font-face{font-family:Cormorant;src:url(../manual/fonts/cormorant-garamond-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:Cormorant;src:url(../manual/fonts/cormorant-garamond-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Cormorant;src:url(../manual/fonts/cormorant-garamond-latin-700-normal.woff2);font-weight:700}
@font-face{font-family:Cormorant;src:url(../manual/fonts/cormorant-garamond-latin-500-italic.woff2);font-weight:500;font-style:italic}
@font-face{font-family:Montserrat;src:url(../manual/fonts/montserrat-latin-400-normal.woff2);font-weight:400}
@font-face{font-family:Montserrat;src:url(../manual/fonts/montserrat-latin-500-normal.woff2);font-weight:500}
@font-face{font-family:Montserrat;src:url(../manual/fonts/montserrat-latin-600-normal.woff2);font-weight:600}
@font-face{font-family:Allura;src:url(../manual/fonts/allura-latin-400-normal.woff2)}
:root{--bosque:#123F2B;--hoja:#397D3A;--brote:#88C34A;--arena:#EBD091;--tierra:#6C4A28;--marfil:#F4EFDF;--crudo:#FBF8F0;--ink:#1B2A21;--mut:#46564B;--linea:#D9D0B6}
*{box-sizing:border-box;margin:0;padding:0;font-variant-numeric:lining-nums!important}
body{background:#888;font-variant-numeric:lining-nums;font-family:Montserrat,sans-serif;color:var(--ink)}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;background:var(--marfil);margin:0 0 40px}
.s.crudo{background:var(--crudo)}
.s.bosque{background:var(--bosque);color:var(--crudo)}
.s.hoja{background:var(--hoja);color:var(--crudo)}
.hd{position:absolute;top:64px;left:96px;right:96px;display:flex;justify-content:space-between;align-items:center;z-index:3}
.hd img{height:58px}
.cnt{font:500 24px/1 Montserrat;letter-spacing:.06em;color:var(--mut)}
.bosque .cnt,.hoja .cnt{color:var(--arena)}
.ft{position:absolute;bottom:60px;left:96px;right:96px;display:flex;justify-content:space-between;align-items:center;font:500 24px/1 Montserrat;color:var(--mut);z-index:3}
.bosque .ft,.hoja .ft{color:rgba(251,248,240,.78)}
.ft b{font-weight:600;color:var(--hoja)}
.bosque .ft b,.hoja .ft b{color:var(--arena)}
.body{position:absolute;top:190px;left:96px;right:96px;bottom:150px;display:flex;flex-direction:column;justify-content:center}
.eb{font:italic 500 38px/1.2 Cormorant;color:var(--hoja);display:flex;align-items:center;gap:16px;margin-bottom:26px}
.eb::before{content:"";width:13px;height:13px;border-radius:50% 0;background:var(--brote);transform:rotate(45deg);flex:none}
.bosque .eb,.hoja .eb{color:var(--arena)}
h1,h2{font-family:Cormorant;font-weight:600;letter-spacing:-.01em;color:var(--bosque)}
.bosque h1,.bosque h2,.hoja h1,.hoja h2{color:var(--crudo)}
h1{font-size:112px;line-height:.98}
h2{font-size:94px;line-height:1.02;margin-bottom:36px}
h2 i,h1 i{font-style:italic;font-weight:500}
p{font-size:37px;line-height:1.48;color:var(--mut);max-width:860px}
.bosque p,.hoja p{color:rgba(251,248,240,.88)}
p b{color:var(--ink);font-weight:600}
.bosque p b,.hoja p b{color:var(--arena)}
p+p{margin-top:22px}
.big{font:600 250px/.9 Cormorant;font-variant-numeric:lining-nums;color:var(--hoja);letter-spacing:-.02em;margin-bottom:44px}
.big small{font-size:92px;font-weight:500;font-style:italic;margin-left:14px;letter-spacing:0}
.bosque .big{color:var(--brote)}
.rom{position:absolute;right:84px;top:150px;font:500 400px/1 Cormorant;text-transform:uppercase;color:var(--brote);opacity:.3;z-index:0;letter-spacing:-.02em}
.bosque .rom{opacity:.22}
.body>*{position:relative;z-index:1}
.nota{font-size:25px;line-height:1.45;color:var(--mut);margin-top:30px;max-width:880px}
.bosque .nota{color:rgba(251,248,240,.7)}
/* portada con foto */
.ph{position:absolute;left:0;right:0;top:0;height:810px;overflow:hidden}
.ph::after{content:"";position:absolute;left:0;right:0;bottom:0;height:120px;background:linear-gradient(rgba(18,63,43,0),rgba(18,63,43,.55))}
.ph img{width:100%;height:100%;object-fit:cover}
.pan{position:absolute;left:0;right:0;top:810px;bottom:0;background:var(--bosque);color:var(--crudo);padding:52px 96px 0}
.pan h1{color:var(--crudo);font-size:92px}
.pan .eb{color:var(--arena);margin-bottom:20px}
.pan p{color:rgba(251,248,240,.86);font-size:31px;margin-top:18px}
.pan .ft{bottom:56px;color:rgba(251,248,240,.8)}.pan .ft b{color:var(--arena)}
.pan .ft img{height:30px}
.tagp{position:absolute;top:56px;left:96px;background:var(--crudo);color:var(--bosque);font:600 22px/1 Montserrat;letter-spacing:.12em;padding:16px 22px;border-radius:40px;z-index:3}
/* mito */
.chip{display:inline-block;align-self:flex-start;font:600 24px/1 Montserrat;letter-spacing:.16em;padding:16px 26px;border-radius:40px;margin-bottom:40px}
.chip.mito{background:var(--tierra);color:var(--crudo)}
.chip.verdad{background:var(--hoja);color:var(--crudo)}
.chip.medias{background:var(--arena);color:var(--bosque)}
.q{font:italic 500 88px/1.04 Cormorant;font-variant-numeric:lining-nums;color:var(--bosque);margin-bottom:44px}
.rule{height:2px;background:var(--linea);margin:0 0 40px;width:100%}
.bars{margin-top:44px;display:grid;gap:26px}
.bar{display:grid;grid-template-columns:280px 1fr 160px;align-items:center;gap:22px;font:500 31px/1.2 Montserrat;color:var(--ink)}
.bar .t{height:40px;background:#E6DEC6;border-radius:4px;overflow:hidden}
.bar .t i{display:block;height:100%;background:#B9AE8E;border-radius:4px}
.bar.b .t i{background:var(--hoja)}.bar.b{color:var(--hoja);font-weight:600}
.bar .v{text-align:right;font-weight:600;white-space:nowrap}
/* sellos */
.sellos{display:grid;gap:30px;margin-top:10px}
.sel{display:grid;grid-template-columns:120px 1fr;gap:34px;align-items:center}
.sel img{width:120px;height:120px}
.sel b{display:block;font:600 52px/1.05 Cormorant;color:var(--bosque)}
.sel span{font-size:30px;line-height:1.4;color:var(--mut)}
/* tabla */
table{width:100%;border-collapse:collapse;font-size:31px}
td{padding:15px 0;border-bottom:2px solid var(--linea)}
td:last-child{text-align:right;font-weight:600;color:var(--bosque);white-space:nowrap}
/* lista */
ul.l{list-style:none;display:grid;gap:26px}
ul.l li{display:grid;grid-template-columns:30px 1fr;gap:20px;font-size:37px;line-height:1.4;color:var(--mut)}
ul.l li::before{content:"";width:15px;height:15px;border-radius:50% 0;background:var(--brote);transform:rotate(45deg);margin-top:16px}
.bosque ul.l li{color:rgba(251,248,240,.9)}
ul.l b{color:var(--ink);font-weight:600}
.bosque ul.l b{color:var(--arena)}
/* foto en placa */
.fr{width:100%;height:560px;border-radius:10px;overflow:hidden;margin-bottom:46px}
.fr img{width:100%;height:100%;object-fit:cover}
/* producto: foto vertical + texto */
.duo{display:grid;grid-template-columns:470px 1fr;gap:56px;align-items:center}
.duo .fr{height:630px;margin:0;box-shadow:0 18px 40px -24px rgba(18,63,43,.45)}
.duo p{font-size:36px}
/* cta */
.cta{text-align:center;align-items:center}
.cta img.lg{width:600px;margin:0 auto 60px}
.cta h2{font-size:78px}
.cta p{margin:0 auto;font-size:33px}
.btn{display:inline-block;margin-top:46px;background:var(--arena);color:var(--bosque);font:600 28px/1 Montserrat;letter-spacing:.04em;padding:28px 44px;border-radius:60px}
.leg{position:absolute;left:96px;right:96px;bottom:130px;text-align:center;font-size:21px;line-height:1.45;color:rgba(251,248,240,.62)}
.firma{font:400 92px/1 Allura;color:var(--hoja)}
.bosque .firma{color:var(--arena)}
.mol{display:flex;gap:60px;justify-content:center;margin:20px 0 40px}
.mol figure{text-align:center}
.mol figcaption{font:600 30px/1.3 Montserrat;color:var(--bosque);margin-top:14px}
.mol figcaption span{display:block;font-weight:400;font-size:25px;color:var(--mut)}
.pasos{display:grid;gap:22px;margin-top:12px}
.paso{display:grid;grid-template-columns:70px 1fr;gap:22px;align-items:baseline;border-top:2px solid rgba(251,248,240,.18);padding-top:20px}
.paso em{font:italic 500 56px/1 Cormorant;color:var(--arena)}
.paso b{font:600 46px/1.05 Cormorant;color:var(--crudo);display:block;margin-bottom:6px}
.paso span{font-size:31px;line-height:1.4;color:rgba(251,248,240,.82)}
'''

H = 'elnaturalvitalgrass'
esc = html.escape


class Car:
    def __init__(s, key, fecha, titulo):
        s.key, s.fecha, s.titulo, s.sl = key, fecha, titulo, []

    def add(s, cls, inner, rom=None, swipe=True, chrome=True):
        s.sl.append((cls, inner, rom, swipe, chrome))
        return s

    def html(s):
        out, n = [], len(s.sl)
        for i, (cls, inner, rom, swipe, chrome) in enumerate(s.sl, 1):
            dark = 'bosque' in cls or 'hoja' in cls
            iso = N + ('isotipo-crema.png' if dark else 'isotipo.png')
            h = ''
            if chrome and 'class="pan"' not in inner:
                h = (f'<div class="hd"><img src="{iso}" alt=""><span class="cnt">{i} / {n}</span></div>'
                     f'<div class="ft"><span>@{H}</span>'
                     + (f'<span>Deslizá <b>→</b></span>' if i < n and swipe else '<span>El Natural · Nordelta</span>')
                     + '</div>')
            r = f'<div class="rom">{rom}</div>' if rom else ''
            out.append(f'<section class="s {cls}" id="{s.key}-{i:02d}">{h}{r}{inner}</section>')
        return '\n'.join(out)


def portada(foto, eb, t, sub, tag=None, pos='center'):
    tg = f'<span class="tagp">{tag}</span>' if tag else ''
    return ('', f'''{tg}<div class="ph"><img src="{F}{foto}" style="object-position:{pos}" alt=""></div>
<div class="pan"><div class="eb">{eb}</div><h1>{t}</h1><p>{sub}</p>
<div class="ft"><span>@{H}</span><span>Deslizá <b>→</b></span></div></div>''')


def txt(eb, t, body, big=None, extra='', cls=''):
    b = f'<div class="big">{big}</div>' if big else ''
    return (cls, f'<div class="body">{b}<div class="eb">{eb}</div><h2>{t}</h2>{body}{extra}</div>')


def cta(t, p, boton='Pedí tu shot por mensaje', legal=True):
    lg = ('<p class="leg">Vital Grass es un alimento. Esta información es educativa y no reemplaza '
          'la consulta con un profesional de la salud.</p>') if legal else ''
    return ('bosque', f'''<div class="body cta"><img class="lg" src="{N}el-natural-apilado-crema.png" alt="El Natural">
<h2>{t}</h2><p>{p}</p><span class="btn">{boton}</span></div>{lg}''')


def mito(kind, q, a, bars='', fuente=''):
    lab = {'mito': 'MITO', 'verdad': 'VERDAD', 'medias': 'A MEDIAS'}[kind]
    fu = f'<p class="nota">{fuente}</p>' if fuente else ''
    return ('crudo' if kind != 'verdad' else '', f'''<div class="body"><span class="chip {kind}">{lab}</span>
<div class="q">“{q}”</div><div class="rule"></div><p>{a}</p>{bars}{fu}</div>''')


def bars(rows):
    mx = max(r[1] for r in rows)
    out = ''.join(f'<div class="bar {"b" if k else ""}"><span>{l}</span><div class="t"><i style="width:{max(v / mx * 100, 1.2):.1f}%"></i></div><span class="v">{lab}</span></div>'
                  for k, (l, v, lab) in enumerate(rows))
    return f'<div class="bars">{out}</div>'


def mol():
    def ring(c, lab):
        pts = ''
        import math
        for k in range(4):
            a = math.pi / 4 + k * math.pi / 2
            x, y = 150 + 92 * math.cos(a), 150 + 92 * math.sin(a)
            pent = ' '.join(f'{x + 34 * math.cos(a + j * 2 * math.pi / 5):.1f},{y + 34 * math.sin(a + j * 2 * math.pi / 5):.1f}' for j in range(5))
            pts += f'<polygon points="{pent}" fill="none" stroke="#123F2B" stroke-width="5"/>'
            pts += f'<line x1="150" y1="150" x2="{150 + 58 * math.cos(a):.1f}" y2="{150 + 58 * math.sin(a):.1f}" stroke="#123F2B" stroke-width="4" stroke-dasharray="6 6"/>'
        return (f'<svg width="300" height="300" viewBox="0 0 300 300"><circle cx="150" cy="150" r="138" fill="none" stroke="#D9D0B6" stroke-width="3"/>{pts}'
                f'<circle cx="150" cy="150" r="40" fill="{c}"/><text x="150" y="163" text-anchor="middle" font-family="Montserrat" font-weight="600" font-size="36" fill="#FBF8F0">{lab}</text></svg>')
    return (f'<div class="mol"><figure>{ring("#397D3A", "Mg")}<figcaption>Clorofila<span>magnesio al centro</span></figcaption></figure>'
            f'<figure>{ring("#8A3B2B", "Fe")}<figcaption>Hemoglobina<span>hierro al centro</span></figcaption></figure></div>')


def sellos(items):
    return '<div class="sellos">' + ''.join(
        f'<div class="sel"><img src="{I}{ic}" alt=""><div><b>{t}</b><span>{d}</span></div></div>' for ic, t, d in items) + '</div>'


def prod(f, txt, pos='center'):
    return f'<div class="duo"><div class="fr"><img src="{F}{f}" style="object-position:{pos}" alt=""></div><div><p>{txt}</p></div></div>'


def foto(f, pos='center'):
    return f'<div class="fr"><img src="{F}{f}" style="object-position:{pos}" alt=""></div>'


C = []

# 1 · Lunes 14 · Qué es el pasto de trigo
c = Car('01-que-es', 'Lunes 14 de diciembre', 'Qué es el pasto de trigo')
c.add(*portada('botella.jpg', 'Universo Natural', '¿Qué es el pasto<br>de trigo?', 'Lo que conviene saber antes de tu primer shot.', pos='center 22%'))
c.add(*txt('Es una planta joven', 'El trigo en sus <i>primeros días.</i>',
           '<p>Es la planta de trigo (<i>Triticum aestivum</i>) recién brotada. Se siembra en bandejas y se cosecha <b>a los 8 a 10 días</b>, antes de que forme el tallo con nudos.</p>',
           big='8–10<small>días</small>'))
c.add(*txt('No es el grano', 'Es la hoja, <i>no la harina.</i>',
           '<p>De ese brote se prensa el jugo: un líquido verde intenso que conserva <b>la clorofila, las vitaminas y los minerales</b> de la hoja.</p><p>Por eso nada tiene que ver con el pan ni con la harina.</p>'))
c.add(*txt('El verde de las plantas', '¿Y la <i>clorofila</i>?',
           '<p>Es el pigmento que usan las plantas para <b>transformar la luz en energía</b>.</p><p>Es lo que le da al jugo su verde intenso.</p>', cls='bosque'))
c.add(*txt('Un ritual simple', 'Se toma fresco, <i>en frío.</i>',
           '<p>El jugo fresco pierde nutrientes con el tiempo, por eso se conserva en la heladera y se toma rápido.</p><p><b>Un shot de 30 ml al día</b>, idealmente por la mañana.</p>',
           big='30<small>ml</small>'))
c.add(*txt('Quiénes somos', 'Cultivamos lo que <i>ofrecemos.</i>',
           f'<p>Sembramos, cosechamos y prensamos en frío nuestro propio pasto de trigo, en Nordelta. De la semilla a la botella.</p><img src="{N}el-natural.png" style="width:640px;margin-top:56px" alt="El Natural">', cls='crudo'))
c.add(*cta('Guardalo y compartilo.', 'Para quien siempre pregunta qué es ese shot verde.'))
C.append(c)

# 2 · Miércoles 16 · Del brote a la botella
c = Car('02-proceso', 'Miércoles 16 de diciembre', 'Del brote a la botella')
c.add(*portada('local.jpg', 'Cultivo propio · Nordelta', 'Del brote<br>a la botella.', 'Un proceso corto, a la vista. Así hacemos Vital Grass.', pos='center'))
c.add(*txt('Paso uno', 'Semilla.', '<p>Granos de trigo sembrados juntos en bandejas, sobre sustrato húmedo.</p><p>Todo empieza en nuestro cultivo de Nordelta.</p>'), rom='i')
c.add(*txt('Paso dos', 'Brote.', '<p>Crece unos días con <b>luz y agua</b>. Nada más.</p><p>En una semana la bandeja ya es un pasto verde y parejo.</p>'), rom='ii')
c.add(*txt('Paso tres', 'Cosecha.', '<p>Se corta joven, <b>a los 8 a 10 días</b>, en su verde más intenso y antes de que forme el tallo con nudos.</p>', cls='crudo'), rom='iii')
c.add(*txt('Paso cuatro', 'Prensado en frío.', '<p>Se extrae el jugo de la hoja y <b>se envasa fresco</b>, sin agua ni aditivos.</p><p>Después, siempre refrigerado hasta tu mañana.</p>', cls='bosque'), rom='iv')
c.add(*txt('Lo que nos define', 'Cuatro <i>sellos.</i>', sellos([
    ('organico_bosque.svg', 'Cultivo propio', 'De la semilla a la botella, en Nordelta.'),
    ('prensado-en-frio_bosque.svg', 'Prensado en frío', 'Extraído y envasado fresco.'),
    ('100-natural_bosque.svg', '100 % natural', 'Solo jugo de brotes de trigo.'),
    ('sin-aditivos_bosque.svg', 'Sin aditivos', 'Sin azúcar agregada ni conservantes.')]), cls='crudo'))
c.add(*cta('Origen visible.', 'Sabés de dónde viene cada shot y quién lo cultivó.', legal=False))
C.append(c)

# 3 · Viernes 18 · Mitos y verdades
c = Car('03-mitos', 'Viernes 18 de diciembre', 'Mitos y verdades')
c.add(*portada('tarjetas.jpg', 'Ciencia, sin exagerar', 'Mitos y verdades<br>del pasto de trigo.', 'Seis frases que circulan, chequeadas con datos.'))
c.add(*mito('mito', 'Tiene más vitamina C que una naranja.', 'El jugo tiene unos <b>3,6 mg</b> cada 100 g. La naranja, unos <b>50 mg</b>: casi catorce veces más.',
            bars([('Naranja', 50, '≈ 50 mg'), ('Pasto de trigo', 3.6, '3,6 mg')]), 'Vitamina C cada 100 g.'))
c.add(*mito('mito', 'Tiene más hierro que la espinaca.', 'Tiene unos <b>0,6 mg</b> cada 100 g. La espinaca, unos <b>2,7 mg</b>.',
            bars([('Espinaca', 2.7, '≈ 2,7 mg'), ('Pasto de trigo', 0.6, '0,6 mg')]), 'Hierro cada 100 g.'))
c.add(*mito('mito', 'Es 70 % clorofila.', 'Los análisis encuentran entre <b>42 y 71 mg</b> cada 100 g de jugo. Es <b>menos del 0,1 %</b>.<br>Igual alcanza para teñirlo de verde intenso.'))
c.add(*mito('verdad', 'No tiene azúcar ni cafeína.', 'Unas <b>21 kcal</b> cada 100 g, <b>sin azúcar agregada ni cafeína</b>. Un shot de 30 ml es apenas un trago.'))
c.add(*mito('medias', 'Hay que tomarlo en ayunas.', 'Es una costumbre muy linda para empezar el día, pero <b>no hay estudios</b> que muestren que en ayunas funcione mejor. Tomalo cuando te quede cómodo.'))
c.add(*mito('mito', 'Si te cae mal, son toxinas saliendo.', '<b>No.</b> Si algo te cae mal, suspendelo y consultá con un profesional de la salud.'))
c.add(*cta('Lo que se sabe, y lo que no.', 'Datos de la revisión de Tullo y Abera (2023). Más en Universo Natural, en nuestra web.', boton='Leer Universo Natural'))
C.append(c)

# 4 · Lunes 21 · Ritual verde en las fiestas
c = Car('04-ritual', 'Lunes 21 de diciembre', 'Tu ritual verde en las fiestas')
c.add(*portada('sachet.jpg', 'Ritual de diciembre', 'Tu ritual verde,<br>también en las fiestas.', 'Cuatro formas de sumar el shot en días de calor y mesas largas.', pos='center 28%'))
c.add(*txt('La medida', 'Un shot, <i>30 ml.</i>', '<p>Es todo lo que hace falta. Si es tu primera vez, <b>empezá con medio shot</b> y vas viendo.</p>', big='½<small>para empezar</small>'))
c.add(*txt('Forma uno', 'Solo, <i>de un trago.</i>', '<p>La versión clásica. Bien frío, apenas sacado de la heladera, para arrancar la mañana.</p>', cls='crudo'), rom='i')
c.add(*txt('Forma dos', 'En un licuado.', '<p>Con <b>banana y frutos rojos</b>. El sabor a pasto se suaviza y queda un desayuno de verano.</p>'), rom='ii')
c.add(*txt('Forma tres', 'Con agua de coco <i>bien fría.</i>', '<p>Para las tardes de calor de diciembre: el shot en un vaso de agua de coco con hielo.</p>', cls='bosque'), rom='iii')
c.add(*txt('Forma cuatro', 'En sachet, <i>para llevar.</i>', prod('sachet.jpg', 'Práctico para llevar en las escapadas de fin de año. Siempre en frío.')))
c.add(*txt('Para no olvidar', 'Siempre <i>en frío.</i>', '<ul class="l"><li><span>Guardalo en la <b>heladera</b> y tomalo rápido.</span></li><li><span>El jugo fresco pierde clorofila y vitaminas con el tiempo.</span></li><li><span>La fecha de cada presentación figura <b>en el envase</b>.</span></li></ul>', cls='crudo'))
c.add(*cta('Felices fiestas, en verde.', 'Contanos cómo lo tomás vos y etiquetanos.'))
C.append(c)

# 5 · Miércoles 23 · Regalá un ritual
c = Car('05-regalos', 'Miércoles 23 de diciembre', 'Regalá un ritual')
c.add(*portada('kit.jpg', 'Guía de regalos', 'Regalá<br>algo vivo.', 'Ideas para regalar un ritual verde esta Navidad.', pos='center 42%'))
c.add(*txt('Para compartir', 'Caja regalo.', prod('kit.jpg', 'Dos botellas en su caja, listas para regalar el ritual verde.', 'center 50%')))
c.add(*txt('Para empezar el año', 'Vital Grass <i>en caja.</i>', prod('caja.jpg', 'Nuestra presentación en caja, para la heladera de quien quieras.', 'center 40%'), cls='crudo'))
c.add(*txt('Para quien viaja', 'Sachet.', prod('sachet.jpg', 'Práctico para llevar a donde vayas.', 'center 40%')))
c.add(*txt('Para el día a día', 'Shot <i>en botella.</i>', prod('botella.jpg', 'Listo para tomar. El ritual de cada mañana.', 'center 50%'), cls='crudo'))
c.add(*txt('Cómo pedir', 'En tres pasos.', '''<div class="pasos">
<div class="paso"><em>i</em><div><b>Escribinos</b><span>Por mensaje: shot, sachet, caja o caja regalo.</span></div></div>
<div class="paso"><em>ii</em><div><b>Coordinamos</b><span>Te confirmamos stock, forma de pago y entrega en zona norte.</span></div></div>
<div class="paso"><em>iii</em><div><b>Lo recibís</b><span>Producto refrigerado, llega fresco.</span></div></div></div>''', cls='bosque'))
c.add(*cta('Regalá lo natural.', 'Presentaciones y precios se confirman al pedir.', legal=False))
C.append(c)

# 6 · Sábado 26 · Historia
c = Car('06-historia', 'Sábado 26 de diciembre', 'Del laboratorio a tu mañana')
c.add(*portada('cartel.jpg', 'Historia', 'Del laboratorio<br>a tu mañana.', 'Cómo el pasto de trigo pasó de un estudio agrícola a un ritual diario.'))
c.add(*txt('Kansas · Charles F. Schnabel', 'El químico que <i>lo estudió.</i>', '<p>Alimentó gallinas ponedoras con brotes tiernos de pasto, cosechados antes de formar el tallo con nudos. Después lo deshidrató, lo molió y lo vendió en polvo con la marca <b>Cerophyl</b>.</p>', big='1930'))
c.add(*txt('Boston · Ann Wigmore', 'La mujer que lo hizo <i>ritual.</i>', '<p>Notó que no digerimos la fibra del pasto entero, pero sí podemos aprovechar su jugo. Adaptó un molinillo manual de hierro y fundó el <b>Hippocrates Health Institute</b>.</p>', big='1956', cls='crudo'))
c.add(*txt('The Wheatgrass Book', 'Bandejas <i>en casa.</i>', '<p>Wigmore publica su libro y enseña a cultivar el pasto en casa y a tomar el jugo fresco cada día.</p><p>Nace el <b>shot verde</b> como ritual diario.</p>', big='1985'))
c.add(*txt('Hoy', 'Y lo cultivamos <i>en Nordelta.</i>', '<p>Se toma en juguerías de Estados Unidos, Canadá, Reino Unido, Australia, Alemania y Japón.</p><p>Nosotros lo cultivamos y lo prensamos en frío acá, cerca tuyo.</p>', cls='bosque'))
c.add(*cta('Una historia de casi cien años.', 'La versión completa está en Universo Natural, en nuestra web.', boton='Leer la historia', legal=False))
C.append(c)

# 7 · Lunes 28 · Qué tiene un shot
c = Car('07-que-tiene', 'Lunes 28 de diciembre', 'Qué tiene el pasto de trigo')
c.add(*portada('brillo.jpg', 'Ciencia, sin exagerar', 'Qué tiene<br>el brote.', 'Composición, una curiosidad química y lo que todavía se estudia.', pos='center 55%'))
c.add(*txt('Bien documentado', 'Lo que trae <i>el brote.</i>', '<ul class="l"><li><span><b>Clorofila</b>, el pigmento verde.</span></li><li><span>Vitaminas <b>A, C, E</b> y del <b>grupo B</b>.</span></li><li><span>Potasio, fósforo, magnesio, calcio, hierro y zinc.</span></li><li><span><b>17 aminoácidos</b>, entre ellos los esenciales.</span></li><li><span>Enzimas antioxidantes, como la SOD.</span></li></ul>'))
c.add(*txt('Valores de referencia', 'Cada 100 g <i>de jugo.</i>', '''<table>
<tr><td>Energía</td><td>21 kcal</td></tr><tr><td>Clorofila</td><td>42 a 71 mg</td></tr><tr><td>Potasio</td><td>147 mg</td></tr>
<tr><td>Fósforo</td><td>75 mg</td></tr><tr><td>Magnesio</td><td>24 mg</td></tr><tr><td>Calcio</td><td>24 mg</td></tr><tr><td>Hierro</td><td>0,6 mg</td></tr><tr><td>Vitamina C</td><td>3,6 mg</td></tr></table>''',
           extra='<p class="nota">Tullo y Abera (2023). Varían con la variedad y el cultivo; no son el análisis de Vital Grass.</p>', cls='crudo'))
c.add(*txt('Curiosidad química', 'Dos moléculas <i>parecidas.</i>', f'{mol()}<p>La clorofila y la hemoglobina tienen un anillo casi igual. Cambia el átomo del centro. <b>Es un parecido de forma, no un efecto en el cuerpo.</b></p>'))
c.add(*txt('En estudio', 'Lo que <i>todavía</i> no se sabe.', '<p>Su acción antioxidante, su relación con el colesterol y la glucosa, su efecto en la digestión.</p><p>La mayoría de los estudios son de laboratorio o en animales. <b>No alcanzan para prometer efectos.</b></p>', cls='bosque'))
c.add(*txt('Lo que no decimos', 'Es un <i>alimento.</i>', '<p>Vital Grass no cura, no trata ni previene enfermedades, y no reemplaza ninguna indicación médica.</p><p>Si estás en un tratamiento, tomás medicación, estás embarazada o sos celíaco, <b>consultá antes</b>.</p>', cls='crudo'))
c.add(*cta('Información clara, sin promesas.', 'Así comunicamos lo que hacemos. Guardalo para tenerlo a mano.'))
C.append(c)

# 8 · Miércoles 30 · Cultivá en casa
c = Car('08-cultiva', 'Miércoles 30 de diciembre', 'Cultivá en casa')
c.add(*portada('botella.jpg', 'Intención 2027', 'Cultivá tu pasto<br>de trigo en casa.', 'Lo que hacemos en Nordelta, en tu ventana. Cinco pasos, unos diez días.', pos='center 100%'))
c.add(*txt('Lo que necesitás', 'Antes de <i>empezar.</i>', '<ul class="l"><li><span><b>Semillas de trigo</b></span></li><li><span>Una <b>bandeja</b></span></li><li><span><b>Sustrato</b></span></li><li><span>Luz indirecta y unos <b>10 días</b></span></li></ul>', cls='crudo'))
c.add(*txt('Paso uno', 'Remojo.', '<p>Dejá las semillas en agua de <b>8 a 12 horas</b>.</p>'), rom='i')
c.add(*txt('Paso dos', 'Siembra.', '<p>Esparcilas <b>bien juntas</b> sobre una bandeja con sustrato húmedo.</p>', cls='crudo'), rom='ii')
c.add(*txt('Paso tres', 'Brote.', '<p>Regá suave todos los días y dales <b>luz indirecta</b>.</p>'), rom='iii')
c.add(*txt('Paso cuatro', 'Cosecha.', '<p>A los <b>8 a 10 días</b>, cuando miden unos 15 cm, cortá un centímetro arriba del sustrato.</p>', cls='crudo'), rom='iv')
c.add(*txt('Paso cinco', 'Jugo.', '<p>Prensalo con un extractor lento o un molinillo manual y <b>tomalo enseguida</b>.</p>', cls='bosque'), rom='v')
c.add(*cta('Feliz 2027, volvé a la tierra.', 'En 2027 hacemos talleres para cultivar en casa. Las fechas salen primero por acá.', boton='Activá las notificaciones', legal=False))
C.append(c)

open('carruseles.html', 'w').write(
    f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Carruseles diciembre</title><style>{CSS}</style></head><body>'
    + '\n'.join(c.html() for c in C) + '</body></html>')
import json
json.dump([{'key': c.key, 'fecha': c.fecha, 'titulo': c.titulo, 'n': len(c.sl)} for c in C], open('carruseles.json', 'w'), ensure_ascii=False, indent=1)
print(sum(len(c.sl) for c in C), 'placas')
