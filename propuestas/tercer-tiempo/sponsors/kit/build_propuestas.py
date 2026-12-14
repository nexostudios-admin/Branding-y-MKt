"""Un PDF de 3 páginas por comercio de la prospección (prospeccion/prospectos.json):
1) invitación con su nombre, 2) su columna y el plan con un zócalo de muestra, 3) niveles y social media.
Uso: python3 build_propuestas.py <carpeta_fuentes> <carpeta_salida>  -> <salida>/html/<id>.html"""
import base64, json, pathlib, sys, html as H
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1]); OUT = pathlib.Path(sys.argv[2]); VERT = len(sys.argv) > 3 and sys.argv[3] == 'vertical'; (OUT / 'html').mkdir(parents=True, exist_ok=True)
L = AQUI / 'img' / 'lite'
def b(n):
    p = L / n; mime = 'image/png' if n.endswith('.png') else 'image/jpeg'
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()
fb = lambda n: base64.b64encode((F / n).read_bytes()).decode()
e = lambda s: H.escape(str(s or ''))
PROS = json.loads((AQUI.parent.parent / 'prospeccion' / 'prospectos.json').read_text())
GRUPOS = {'dulce': ('Dulce y café', 'Nostalgia', 1), 'comida': ('Comida y bebida', 'La picada', 2),
          'deporte': ('Deporte y cancha', 'Vestuario', 3), 'servicios': ('Facha y servicios', 'Facha de domingo', 4)}
NIVELES = [('Nivel 1', 'Domingo de prueba', 'Consultanos', ['1 pase en vivo', 'Zócalo con tu @', 'Producto en la mesa', 'Clip con la mención']),
    ('Nivel 2', 'Columna del mes', 'Plata o producto', ['Tu columna 1 domingo por mes', 'Logo y mosca ese domingo', 'Pase en vivo y zócalo', '1 clip para tus redes']),
    ('Nivel 3', 'La Ronda', '$150.000 / mes', ['4 emisiones', '2 pases en vivo por noche', 'Zócalo con tu @ por noche', 'Código de descuento y reporte']),
    ('Nivel 4', 'La Mesa Visitante', '$300.000 / mes', ['Todo lo de La Ronda, con 3 pases', 'Un momento con tu nombre', 'Grabación en tu local + 3 reels', 'Exclusividad de rubro'])]
SOCIAL = [('Piezas con tu marca', 'Historias, posts y placas de promo, con el mismo diseño de los zócalos del programa.'),
    ('Reels de tu paso por el programa', 'Los mejores momentos de tu marca al aire, en vertical y listos para subir.'),
    ('Grabación en tu local', 'Vamos con cámara de Nexo y armamos contenido de tu comercio, tu gente y tus productos.'),
    ('Sorteos y concursos', 'Del anuncio al ganador: lo sorteamos en el vivo y te dejamos las piezas para tus redes.'),
    ('Calendario y reporte', 'Planificamos el mes de publicaciones y te contamos qué funcionó.')]
social = ''.join(f'<div class="sm"><span>{i+1:02d}</span><div><b>{t}</b><p>{d}</p></div></div>' for i, (t, d) in enumerate(SOCIAL))
PIN = '<svg class="mini" viewBox="0 0 24 32"><path d="M12 0C5.4 0 0 5.3 0 11.9 0 20.8 12 32 12 32s12-11.2 12-20.1C24 5.3 18.6 0 12 0zm0 16.5a4.6 4.6 0 1 1 0-9.2 4.6 4.6 0 0 1 0 9.2z" fill="#3ff02a"/></svg>'
IG = '<svg class="mini" viewBox="0 0 24 24"><rect x="2" y="2" width="20" height="20" rx="6" fill="none" stroke="#3ff02a" stroke-width="2.4"/><circle cx="12" cy="12" r="4.6" fill="none" stroke="#3ff02a" stroke-width="2.4"/><circle cx="17.6" cy="6.4" r="1.5" fill="#3ff02a"/></svg>'
IMG = {k: b(v) for k, v in dict(tt='tt-logo.png', nexo='nexo-studios.png', vivo='vivo.jpg', zt='z-tostado.jpg', zl='z-leon.jpg', ttl='tt-limpio.png').items()}
FONTS = f"@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{fb('Anton.ttf')})}}@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{fb('Bungee.ttf')})}}"
CSS = """@page{size:1600px 900px;margin:0}*{box-sizing:border-box}
html,body{margin:0;background:#05070a;color:#fff;font-family:system-ui,'Segoe UI',Roboto,sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.pg{position:relative;width:1600px;height:900px;overflow:hidden;page-break-after:always;padding:56px 70px 0;background:radial-gradient(55% 60% at 8% 0%,rgba(63,240,42,.22),transparent 60%),radial-gradient(45% 55% at 100% 100%,rgba(33,179,58,.18),transparent 60%),#05070a}
.pg::before{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.05) 1.5px,transparent 2px) 0 0/18px 18px;pointer-events:none}
.pg>*{position:relative}
.tag{display:inline-block;font:400 21px/1 Bungee;color:#06140a;background:#3ff02a;padding:10px 20px 8px;clip-path:polygon(0 0,100% 0,calc(100% - 12px) 100%,0 100%);letter-spacing:.04em}
h1,h2{font-family:Anton;font-weight:400;text-transform:uppercase;margin:0;line-height:.98}
h2{font-size:56px;margin:14px 0 8px}h1 em,h2 em{font-style:normal;color:#3ff02a}
.lead{font-size:22px;line-height:1.42;color:#d9e2d9;margin:0}.lead b{color:#fff}
.pie{position:absolute;left:0;right:0;bottom:0;height:64px;padding:0 70px;display:flex;align-items:center;gap:34px;background:#0b0f0c;border-top:2px solid rgba(63,240,42,.4);font-size:18px;color:#b9c4b9}
.pie img{height:30px}.pie b{color:#fff;font-weight:600}.pie i{margin-left:auto;font:400 18px Bungee;color:#3ff02a;font-style:normal}
.p1{display:grid;grid-template-columns:640px 1fr;gap:54px}
.logo{width:230px;display:block;margin:-14px 0 6px}
.para{font:400 22px/1 Bungee;color:#ffd23f;letter-spacing:.05em;margin:16px 0 8px}
h1.nom{color:#3ff02a;margin:0 0 10px}
.ficha{font-size:19px;color:#b9c4b9;margin:0 0 18px;line-height:1.4}.ficha b{color:#fff;font-weight:600}
.datos{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:22px}
.dato{background:rgba(12,18,14,.9);border:2px solid rgba(63,240,42,.35);border-radius:16px;padding:14px 16px 12px}
.dato b{display:block;font:400 42px/1 Anton;color:#3ff02a}.dato span{display:block;font-size:16px;line-height:1.3;color:#cfd8cf;margin-top:6px}
.dato i{display:block;font:400 11px/1 Bungee;color:#ffd23f;margin-top:5px;font-style:normal}
.foto{position:relative;margin-top:64px}
.foto .marco{border-radius:18px;overflow:hidden;border:3px solid #3ff02a;box-shadow:0 0 60px rgba(63,240,42,.25),0 20px 40px rgba(0,0,0,.6)}
.foto img{display:block;width:100%}
.foto .vivo{position:absolute;top:-18px;left:24px;font:400 20px/1 Bungee;background:#e8301c;color:#fff;padding:9px 16px 7px;border-radius:8px;box-shadow:0 6px 0 #6b120a;z-index:2}
.foto p{font-size:20px;line-height:1.4;color:#d9e2d9;margin:16px 4px 0}.foto p b{color:#fff}
.p2{display:grid;grid-template-columns:minmax(0,1fr) 450px;gap:40px;margin-top:20px}
.idea{padding:22px 28px!important;background:linear-gradient(160deg,rgba(63,240,42,.14),rgba(12,18,14,.95) 50%);border:3px solid #3ff02a;border-radius:22px;padding:26px 30px}
.idea small{font:400 16px/1 Bungee;color:#ffd23f;letter-spacing:.05em}
.idea h3{font:400 50px/1 Anton;text-transform:uppercase;margin:10px 0 12px;color:#3ff02a}
.idea p{font-size:21px;line-height:1.45;margin:0 0 14px;color:#eef3ee}
.idea .ap{font-size:18px;color:#cfd8cf;margin:0}.idea .ap b{color:#fff}
.pasos{display:grid;gap:10px;align-content:start}
.paso{display:flex;gap:16px;align-items:flex-start;background:rgba(12,18,14,.9);border:2px solid rgba(255,255,255,.1);border-radius:16px;padding:12px 16px}
.paso span{flex:none;width:44px;height:44px;border-radius:50%;background:#3ff02a;color:#06140a;display:grid;place-items:center;font:400 18px/1 Bungee}
.paso b{display:block;font:400 23px/1.05 Anton;text-transform:uppercase}.paso p{margin:4px 0 0;font-size:16px;line-height:1.32;color:#d0d9d0}
.zw{margin-top:26px}
.zw .lab{font:400 16px/1 Bungee;color:#3ff02a;letter-spacing:.05em;margin:0 0 44px}
.z{position:relative;display:flex;height:132px;width:100%}
.z .tab{position:absolute;left:20px;top:-30px;height:30px;padding:0 16px;display:flex;align-items:center;background:#3ff02a;color:#06140a;font:400 16px/1 Bungee;letter-spacing:.06em;clip-path:polygon(0 0,100% 0,calc(100% - 12px) 100%,0 100%)}
.z .st{width:11px;background:linear-gradient(#b8ff3c,#21b33a)}
.z .p{flex:1;display:flex;align-items:center;gap:26px;padding:0 30px 0 26px;background:linear-gradient(100deg,rgba(18,18,18,.98),rgba(30,30,30,.96));overflow:hidden}
.z .n{font:400 42px/1 Anton;text-transform:uppercase;max-width:430px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.z .n.s{font-size:32px}.z .n.xs{font-size:26px}
.z .sep{width:3px;height:80px;background:#3ff02a;border-radius:2px;flex:none}
.z .t{display:flex;flex-direction:column;gap:8px;min-width:0}
.z .a{display:flex;align-items:center;gap:12px;font:400 36px/1 Anton;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.z .a.s{font-size:28px}
.z .bb{font:400 22px/1 Anton;letter-spacing:.06em;color:#d6d6d6;text-transform:uppercase;padding-left:48px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.mini{height:34px;flex:none}
.z .tt{width:180px;flex:none;display:flex;align-items:center;justify-content:center;background:radial-gradient(circle at 50% 45%,rgba(63,240,42,.18),transparent 70%),#0b0f0c;border-left:2px solid rgba(63,240,42,.45)}
.z .tt img{height:104px}
.otros{display:flex;gap:16px;margin-top:20px;align-items:center}.otros span{font:400 14px/1.2 Bungee;color:#8fa08f;width:120px}.otros img{height:62px;border-radius:6px}
.p3{display:grid;grid-template-columns:1fr 610px;gap:44px;margin-top:-18px}
.niv{display:grid;grid-template-columns:repeat(2,1fr);gap:16px;margin-top:20px}
.nv{position:relative;background:rgba(12,18,14,.92);border:2px solid rgba(255,255,255,.12);border-radius:16px;padding:18px 20px}
.nv.sug{border-color:#ffd23f;box-shadow:0 0 30px rgba(255,210,63,.22)}
.nv .rec{position:absolute;top:-14px;right:16px;font:400 13px/1 Bungee;background:#ffd23f;color:#141000;padding:7px 10px 5px;border-radius:6px}
.nv small{font:400 13px/1 Bungee;color:#8fa08f;letter-spacing:.06em}
.nv b{display:block;font:400 34px/1.05 Anton;text-transform:uppercase;margin-top:6px}
.nv em{display:block;font:400 27px/1 Anton;color:#ffd23f;font-style:normal;margin:6px 0 8px}
.nv ul{margin:0;padding:0 0 0 20px;font-size:17px;line-height:1.45;color:#d0d9d0}
.nota{font-size:16px;color:#9aa69a;margin:14px 2px 0;line-height:1.4}
.social{background:linear-gradient(160deg,rgba(63,240,42,.14),rgba(12,18,14,.95) 45%);border:3px solid #3ff02a;border-radius:24px;padding:22px 30px}
.social h2{font-size:46px;margin:12px 0 4px}.social .lead{font-size:18px}
.sm{display:flex;gap:16px;margin-top:11px;align-items:flex-start}
.sm span{flex:none;width:40px;height:40px;border-radius:50%;background:#3ff02a;color:#06140a;display:grid;place-items:center;font:400 17px/1 Bungee}
.sm b{display:block;font:400 23px/1.05 Anton;text-transform:uppercase}.sm p{margin:3px 0 0;font-size:16px;line-height:1.3;color:#d0d9d0}
.precio{margin-top:14px;padding-top:12px;border-top:1px solid rgba(63,240,42,.35);display:flex;justify-content:space-between;align-items:center;font-size:18px;color:#cfd8cf}
.precio b{white-space:nowrap;font:400 28px/1 Anton;color:#ffd23f;text-transform:uppercase}
.cta{margin-top:12px;font:400 26px/1.15 Anton;text-transform:uppercase}.cta em{font-style:normal;color:#3ff02a}"""

VCSS = """@page{size:1080px 1920px;margin:0}
.pg{width:1080px;height:1920px;padding:70px 64px 0}
.pie{height:110px;padding:0 64px;flex-wrap:wrap;gap:4px 24px;align-content:center;font-size:19px}.pie img{height:34px}.pie i{position:absolute;right:64px;top:38px}
.p1{display:block}.logo{width:300px;margin:0 0 10px}
.lead{font-size:31px}.ficha{font-size:26px}h1.nom{font-size:calc(var(--n)*1.25)!important}.para{font-size:26px;margin-top:26px}
.datos{gap:14px}.dato b{font-size:52px}.dato span{font-size:20px}
.foto{margin-top:90px}.foto p{font-size:27px}.dato span{font-size:22px}
h2{font-size:72px}
.p2{display:block;margin-top:26px}.idea h3{margin-top:12px}.idea p{font-size:28px}.idea .ap{font-size:24px}
.zw{margin-top:40px}.zw .lab{font-size:20px}
.z{height:118px}.z .n{font-size:34px;max-width:330px}.z .n.s{font-size:27px}.z .n.xs{font-size:22px}.z .a{font-size:30px}.z .a.s{font-size:24px}.z .bb{font-size:19px;padding-left:44px}.z .tt{width:140px}.z .tt img{height:86px}.z .p{gap:18px;padding:0 20px}.z .sep{height:70px}.mini{height:30px}
.otros{flex-wrap:wrap}.otros span{width:100%}.otros img{height:auto;width:460px}
.pasos{margin-top:44px;gap:18px}.paso{padding:22px 24px}.paso b{font-size:34px}.paso p{font-size:24px}.paso span{width:52px;height:52px;font-size:20px}
.p3{display:block;margin-top:0}.nv{padding:24px 24px}.nv b{font-size:40px}.nv em{font-size:32px}.nv ul{font-size:22px}.nota{font-size:19px}
.social{margin-top:30px;padding:28px 34px}.social h2{font-size:58px}.social .lead{font-size:22px}.sm b{font-size:30px}.sm p{font-size:21px}.sm{margin-top:18px}.precio{font-size:21px}.precio b{font-size:32px}.cta{font-size:32px}
"""

PIE = '<div class="pie"><img src="{nexo}"><span>Nexo Studios · Hipólito Yrigoyen 4716, San Martín</span><span>WhatsApp <b>+54 9 11 6745-1909</b> · <b>@nexo.studios.ar</b></span><i>{n} / 3</i></div>'
ORD = {1: 'primer', 2: 'segundo', 3: 'tercer', 4: 'cuarto'}

def nom_size(n):
    l = len(n)
    return 104 if l <= 12 else 88 if l <= 18 else 72 if l <= 26 else 58 if l <= 36 else 46

def doc(p):
    g = GRUPOS.get(p['grupo'], GRUPOS['servicios']); wk = g[2]
    nombre = p['nombre']; dirx = (p.get('dir') or '').split(' (')[0]
    dist = p.get('dist')
    dist_t = '' if dist is None else (('' if p.get('distMed') else '≈ ') + str(dist).replace('.', ',') + ' km del estudio')
    ficha = ' · '.join(x for x in [f"<b>{e(p['rubro'])}</b>", e(dirx), e(dist_t)] if x)
    ig = (p.get('ig') or '').strip()
    aporte = p.get('aporte') or ''
    if aporte.startswith('Aporta '): aporte = aporte[7:]
    nivel = p.get('nivel') or 'Domingo de prueba'
    # zócalo de muestra
    ln = len(nombre); ncls = '' if ln <= 16 else ' s' if ln <= 24 else ' xs'
    if ig:
        a = f'{IG}{e(ig)}'; bb = e(dirx or p.get('localidad') or 'San Martín')
    else:
        a = f'{PIN}{e(dirx or "San Martín")}'; bb = e(p.get('localidad') or 'San Martín')
    acls = '' if len(ig or dirx) <= 22 else ' s'
    niveles = ''.join(f'<div class="nv{" sug" if t == nivel else ""}">{"<span class=rec>PARA ARRANCAR</span>" if t == nivel else ""}<small>{lv}</small><b>{t}</b><em>{pr}</em><ul>{"".join(f"<li>{x}</li>" for x in it)}</ul></div>' for lv, t, pr, it in NIVELES)
    pie = lambda n: PIE.format(nexo=IMG['nexo'], n=n)
    return f"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Tercer Tiempo · Propuesta para {e(nombre)}</title><style>{FONTS}{CSS}
h1.nom{{--n:{nom_size(nombre)}px;font-size:{nom_size(nombre)}px}}{VCSS if VERT else ''}</style><body>
<section class="pg"><div class="p1"><div>
 <img class="logo" src="{IMG['tt']}" alt="Tercer Tiempo Streaming">
 <span class="tag">SPONSORS DE BARRIO</span>
 <div class="para">PROPUESTA PARA</div>
 <h1 class="nom">{e(nombre)}</h1>
 <p class="ficha">{ficha}</p>
 <p class="lead">Hacemos <b>Tercer Tiempo</b>, el streaming de amigos de San Martín: seis en la mesa, charla, juegos y sorteos, <b>domingos de 21 a 23 h por YouTube</b>, desde Nexo Studios. Queremos que tu comercio tenga su lugar en la mesa.</p>
 <div class="datos"><div class="dato"><b>+100</b><span>personas en vivo en cada emisión</span></div><div class="dato"><b>2 h</b><span>de programa en vivo, todos los domingos</span></div><div class="dato"><b>24</b><span>clips por mes para redes</span><i>OBJETIVO</i></div></div>
</div><div class="foto"><span class="vivo">● AL AIRE</span><div class="marco"><img src="{IMG['vivo']}" alt="Un sponsor al aire en Tercer Tiempo"></div>
 <p><b>Así sale un sponsor del barrio:</b> Tostado Café Club, de Av. Cabildo, con su café en la mesa y su zócalo con la dirección mientras se lo nombra.</p></div>
</div>{pie(1)}</section>

<section class="pg"><span class="tag">LA IDEA PARA {e(nombre).upper()}</span>
 <h2>Tu columna, <em>tu domingo del mes</em></h2>
 <div class="p2"><div>
  <div class="idea"><small>COLUMNA {e(g[1]).upper()} · {e(g[0]).upper()}</small><h3 style="font-size:{50 if len(p.get('col') or '')<=28 else 40 if len(p.get('col') or '')<=44 else 32}px">{e(p.get('col') or 'Tu columna')}</h3><p>{e(p.get('desc'))}</p><p class="ap"><b>Qué ponés vos:</b> {e(aporte[0].lower() + aporte[1:] if aporte else 'producto o servicio para la columna')}.</p></div>
  <div class="zw"><p class="lab">ASÍ SE VERÍA TU ZÓCALO AL AIRE</p>
   <div class="z"><div class="tab">SPONSOR DE TERCER TIEMPO</div><div class="st"></div><div class="p"><div class="n{ncls}">{e(nombre)}</div><div class="sep"></div><div class="t"><div class="a{acls}">{a}</div><div class="bb">{bb}</div></div></div><div class="tt"><img src="{IMG['ttl']}" alt="Tercer Tiempo"></div></div>
   <div class="otros"><span>YA SALIERON AL AIRE</span><img src="{IMG['zt']}" alt="Zócalo de Tostado Café Club"><img src="{IMG['zl']}" alt="Zócalo de Birras León"></div></div>
 </div><div class="pasos">
  <div class="paso"><span>1</span><div><b>Arrancamos con un domingo de prueba</b><p>Pase en vivo, zócalo con tu @, tu producto en la mesa y un clip con la mención.</p></div></div>
  <div class="paso"><span>2</span><div><b>Tu columna, el {ORD[wk]} domingo de cada mes</b><p>Cada semana del mes tiene su rubro, así no se pisan comercios. El tuyo es el de {e(g[0]).lower()}.</p></div></div>
  <div class="paso"><span>3</span><div><b>Te llevás contenido para tus redes</b><p>El clip de tu columna, listo para subir. Si querés, también te llevamos el Instagram.</p></div></div>
  <div class="paso"><span>4</span><div><b>Medimos y crecemos juntos</b><p>Conectados, vistas del clip y comentarios. Con resultados, pasás a La Ronda o a La Mesa Visitante.</p></div></div>
 </div></div>
{pie(2)}</section>

<section class="pg"><div class="p3"><div>
 <span class="tag">CÓMO SUMARTE</span><h2>Entrás de a poco, <em>subís con resultados</em></h2>
 <div class="niv">{niveles}</div>
 <p class="nota">Precios por mes, 4 emisiones. Aceptamos parte en producto. El domingo de prueba y la columna del mes se arman con cada comercio. La columna es una idea para conversar: la ajustamos con vos.</p>
</div><div class="social"><span class="tag">NUEVO · SOCIAL MEDIA</span><h2>Y te armamos <em>las redes</em></h2>
 <p class="lead">El mismo equipo que diseña los zócalos del programa puede llevar el Instagram de {e(nombre)}.</p>{social}
 <div class="precio"><span>Combinable con cualquier nivel</span><b>Presupuesto a medida</b></div>
 <div class="cta">Escribinos y <em>te esperamos en la mesa</em></div></div>
</div>{pie(3)}</section></body></html>"""

for p in PROS:
    (OUT / 'html' / f"{p['id']}.html").write_text(doc(p), encoding='utf-8')
json.dump([{'id': p['id'], 'nombre': p['nombre'], 'grupo': p['grupo'], 'prioridad': p.get('prioridad')} for p in PROS], open(OUT / 'indice.json', 'w'), ensure_ascii=False)
print(len(PROS))
