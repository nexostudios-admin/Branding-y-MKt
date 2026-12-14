"""PDF de 3 páginas para invitar a comercios del barrio a ser sponsor de Tercer Tiempo
y ofrecerles el servicio de social media de Nexo Studios.
Uso: python3 build_kit.py <carpeta_fuentes>  -> _kit.html (se imprime con Playwright a 1600x900 px)"""
import base64, pathlib, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
IMG = AQUI / 'img'
def b(n):
    p = IMG / n if not isinstance(n, pathlib.Path) else n
    mime = 'image/png' if str(p).endswith('.png') else 'image/jpeg'
    return f"data:{mime};base64," + base64.b64encode(pathlib.Path(p).read_bytes()).decode()
fb = lambda n: base64.b64encode((F / n).read_bytes()).decode()

NIVELES = [
    ('Nivel 1', 'Domingo de prueba', 'Consultanos', ['1 pase en vivo', 'Zócalo con tu @', 'Producto en la mesa', 'Clip con la mención']),
    ('Nivel 2', 'Columna del mes', 'Plata o producto', ['Tu columna 1 domingo por mes', 'Logo y mosca ese domingo', 'Pase en vivo y zócalo', '1 clip para tus redes']),
    ('Nivel 3', 'La Ronda', '$150.000 / mes', ['4 emisiones', '2 pases en vivo por noche', 'Zócalo con tu @ por noche', 'Código de descuento y reporte']),
    ('Nivel 4', 'La Mesa Visitante', '$300.000 / mes', ['Todo lo de La Ronda, con 3 pases', 'Un momento con tu nombre', 'Grabación en tu local + 3 reels', 'Exclusividad de rubro']),
]
niveles = ''.join(f'<div class="nv{" top" if i==3 else ""}"><small>{lv}</small><b>{t}</b><em>{p}</em><ul>{"".join(f"<li>{x}</li>" for x in it)}</ul></div>' for i, (lv, t, p, it) in enumerate(NIVELES))

SOCIAL = [
    ('Piezas con tu marca', 'Historias, posts y placas de promo con diseño profesional, como las de la página anterior.'),
    ('Reels de tu paso por el programa', 'Editamos los mejores momentos de tu marca al aire, en vertical y listos para subir.'),
    ('Grabación en tu local', 'Vamos con cámara de Nexo y armamos contenido de tu comercio, tu gente y tus productos.'),
    ('Sorteos y concursos', 'Del anuncio al ganador: lo sorteamos en el vivo y te dejamos las piezas para tus redes.'),
    ('Calendario y reporte', 'Planificamos el mes de publicaciones y te contamos qué funcionó.'),
]
social = ''.join(f'<div class="sm"><span>{i+1:02d}</span><div><b>{t}</b><p>{d}</p></div></div>' for i, (t, d) in enumerate(SOCIAL))

ZOC = [('Zocalo_Sponsor_Tostado_recorte.png', 'Sponsor con dirección'),
       ('Zocalo_Sponsor_BirrasLeon_recorte.png', 'Sponsor con Instagram'),
       ('Zocalo_Sorteo_Avengers_recorte.png', 'Sorteo en vivo'),
       ('Zocalo_Ganador_Sorteo_recorte.png', 'Anuncio del ganador')]
zoc = ''.join(f'<figure><img src="{b(f)}"><figcaption>{c}</figcaption></figure>' for f, c in ZOC)

PIE = '''<div class="pie"><img src="{nexo}"><span>Nexo Studios · Hipólito Yrigoyen 4716, San Martín</span><span>WhatsApp <b>+54 9 11 6745-1909</b> · <b>@nexo.studios.ar</b></span><i>{n} / 3</i></div>'''

html = f"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Sponsors de barrio · Tercer Tiempo</title><style>
@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{fb('Anton.ttf')})}}
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{fb('Bungee.ttf')})}}
@page{{size:1600px 900px;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#05070a;color:#fff;font-family:system-ui,'Segoe UI',Roboto,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.pg{{position:relative;width:1600px;height:900px;overflow:hidden;page-break-after:always;padding:60px 70px 0;
 background:radial-gradient(55% 60% at 8% 0%,rgba(63,240,42,.22),transparent 60%),radial-gradient(45% 55% at 100% 100%,rgba(33,179,58,.18),transparent 60%),#05070a}}
.pg::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.05) 1.5px,transparent 2px) 0 0/18px 18px;pointer-events:none}}
.pg>*{{position:relative}}
.tag{{display:inline-block;font:400 22px/1 Bungee;color:#06140a;background:#3ff02a;padding:10px 20px 8px;clip-path:polygon(0 0,100% 0,calc(100% - 12px) 100%,0 100%);letter-spacing:.04em}}
h1,h2{{font-family:Anton;font-weight:400;text-transform:uppercase;margin:0;line-height:.98;letter-spacing:.01em}}
h1{{font-size:76px;margin:16px 0 14px}}h2{{font-size:58px;margin:16px 0 8px}}
h1 em,h2 em{{font-style:normal;color:#3ff02a}}
.lead{{font-size:23px;line-height:1.4;color:#d9e2d9;margin:0}}
.lead b{{color:#fff}}
.pie{{position:absolute;left:0;right:0;bottom:0;height:64px;padding:0 70px;display:flex;align-items:center;gap:34px;background:#0b0f0c;border-top:2px solid rgba(63,240,42,.4);font-size:18px;color:#b9c4b9}}
.pie img{{height:30px}}.pie b{{color:#fff;font-weight:600}}.pie i{{margin-left:auto;font:400 18px Bungee;color:#3ff02a;font-style:normal}}
/* p1 */
.p1{{display:grid;grid-template-columns:600px 1fr;gap:56px}}
.p1 .logo{{width:250px;display:block;margin:-20px 0 4px}}
.datos{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:24px}}
.dato{{background:rgba(12,18,14,.9);border:2px solid rgba(63,240,42,.35);border-radius:16px;padding:16px 16px 14px}}
.dato b{{display:block;font:400 46px/1 Anton;color:#3ff02a}}.dato span{{display:block;font-size:17px;line-height:1.3;color:#cfd8cf;margin-top:6px}}
.dato i{{display:block;font:400 12px/1 Bungee;color:#ffd23f;margin-top:6px;font-style:normal}}
.foto{{position:relative;margin-top:70px}}
.foto .marco{{border-radius:18px;overflow:hidden;border:3px solid #3ff02a;box-shadow:0 0 60px rgba(63,240,42,.25),0 20px 40px rgba(0,0,0,.6)}}
.foto img{{display:block;width:100%}}
.foto .vivo{{position:absolute;top:-18px;left:24px;font:400 20px/1 Bungee;background:#e8301c;color:#fff;padding:9px 16px 7px;border-radius:8px;box-shadow:0 6px 0 #6b120a}}
.foto p{{font-size:21px;line-height:1.4;color:#d9e2d9;margin:18px 4px 0}}.foto p b{{color:#fff}}
/* p2 */
.p2{{display:grid;grid-template-columns:1fr 470px;gap:50px;margin-top:26px}}
figure{{margin:0 0 4px}}figure img{{width:100%;display:block;margin:-16px 0 -14px}}
figcaption{{display:none}}
.hist{{display:flex;gap:22px;align-items:flex-start}}
.hist div{{flex:1;text-align:center}}
.hist img{{width:100%;border-radius:22px;border:3px solid #1b241b;box-shadow:0 20px 40px rgba(0,0,0,.6)}}
.hist span{{display:block;font:400 15px/1.2 Bungee;color:#3ff02a;margin-top:12px}}
/* p3 */
.p3{{display:grid;grid-template-columns:1fr 610px;gap:44px;margin-top:-20px}}
.niv{{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:20px}}
.nv{{background:rgba(12,18,14,.92);border:2px solid rgba(255,255,255,.12);border-radius:16px;padding:18px 20px}}
.nv.top{{border-color:#3ff02a;box-shadow:0 0 30px rgba(63,240,42,.2)}}
.nv small{{font:400 13px/1 Bungee;color:#8fa08f;letter-spacing:.06em}}
.nv b{{display:block;font:400 34px/1.05 Anton;text-transform:uppercase;margin-top:6px}}
.nv em{{display:block;font:400 27px/1 Anton;color:#ffd23f;font-style:normal;margin:6px 0 8px}}
.nv ul{{margin:0;padding:0 0 0 20px;font-size:17px;line-height:1.45;color:#d0d9d0}}
.nota{{font-size:16px;color:#9aa69a;margin:14px 2px 0;line-height:1.4}}
.social{{padding:22px 30px !important;background:linear-gradient(160deg,rgba(63,240,42,.14),rgba(12,18,14,.95) 45%);border:3px solid #3ff02a;border-radius:24px;padding:28px 32px}}
.social h2{{font-size:46px;margin:12px 0 4px}}
.social .lead{{font-size:18px}}
.sm{{display:flex;gap:16px;margin-top:11px;align-items:flex-start}}
.sm span{{flex:none;width:40px;height:40px;border-radius:50%;background:#3ff02a;color:#06140a;display:grid;place-items:center;font:400 17px/1 Bungee}}
.sm b{{display:block;font:400 23px/1.05 Anton;text-transform:uppercase}}.sm p{{margin:3px 0 0;font-size:16px;line-height:1.3;color:#d0d9d0}}
.precio{{margin-top:14px;padding-top:12px;border-top:1px solid rgba(63,240,42,.35);display:flex;justify-content:space-between;align-items:center;font-size:18px;color:#cfd8cf}}
.precio b{{white-space:nowrap;font:400 28px/1 Anton;color:#ffd23f;text-transform:uppercase}}
.cta{{margin-top:12px;font:400 26px/1.15 Anton;text-transform:uppercase}}.cta em{{font-style:normal;color:#3ff02a}}
</style><body>

<section class="pg"><div class="p1">
 <div>
  <img class="logo" src="{b('tt-logo.png')}" alt="Tercer Tiempo Streaming">
  <span class="tag">SPONSORS DE BARRIO</span>
  <h1>Tu comercio, <em>en la mesa</em> de Tercer Tiempo</h1>
  <p class="lead">El streaming de amigos de <b>San Martín</b>. Seis en la mesa, charla, juegos y sorteos, <b>domingos de 21 a 23 h por YouTube</b>, desde Nexo Studios. Buscamos comercios del barrio que quieran que su gente los vea en vivo.</p>
  <div class="datos">
   <div class="dato"><b>+100</b><span>personas en vivo en cada emisión</span></div>
   <div class="dato"><b>2 h</b><span>de programa en vivo, todos los domingos</span></div>
   <div class="dato"><b>24</b><span>clips por mes para redes</span><i>OBJETIVO</i></div>
  </div>
 </div>
 <div class="foto">
  <span class="vivo">● AL AIRE</span>
  <div class="marco"><img src="{b('vivo-tostado.jpg')}" alt="Tostado Café Club al aire en Tercer Tiempo"></div>
  <p><b>Así salió Tostado Café Club, de Av. Cabildo:</b> su café en la mesa, en manos de los conductores, y su zócalo con la dirección mientras se lo nombra.</p>
 </div>
</div>{PIE.format(nexo=b('nexo-studios.png'), n=1)}</section>

<section class="pg">
 <span class="tag">ASÍ SE VE TU MARCA</span>
 <h2>Zócalos e historias <em>con tu nombre</em></h2>
 <p class="lead">Los diseñamos con tu logo y tus datos, y salen en pantalla mientras la mesa habla de vos. Estos ya salieron al aire.</p>
 <div class="p2">
  <div>{zoc}</div>
  <div class="hist">
   <div><img src="{b('Historia_Sorteo_Avengers_1080x1920.jpg')}"><span>HISTORIA DEL SORTEO</span></div>
   <div><img src="{b('Historia_Ganador_MALVI_1080x1920.jpg')}"><span>HISTORIA DEL GANADOR</span></div>
  </div>
 </div>
{PIE.format(nexo=b('nexo-studios.png'), n=2)}</section>

<section class="pg"><div class="p3">
 <div>
  <span class="tag">CÓMO SUMARTE</span>
  <h2>Entrás de a poco, <em>subís con resultados</em></h2>
  <div class="niv">{niveles}</div>
  <p class="nota">Precios por mes, 4 emisiones. Aceptamos parte en producto. El domingo de prueba y la columna del mes se arman con cada comercio.</p>
 </div>
 <div class="social">
  <span class="tag">NUEVO · SOCIAL MEDIA</span>
  <h2>Y te armamos <em>las redes</em></h2>
  <p class="lead">El mismo equipo que diseña los zócalos del programa puede llevar el Instagram de tu comercio.</p>
  {social}
  <div class="precio"><span>Combinable con cualquier nivel</span><b>Presupuesto a medida</b></div>
  <div class="cta">Escribinos y <em>te esperamos en la mesa</em></div>
 </div>
</div>{PIE.format(nexo=b('nexo-studios.png'), n=3)}</section>
</body></html>"""
(AQUI / '_kit.html').write_text(html, encoding='utf-8')
