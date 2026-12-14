"""Historias de Instagram (1080x1920) con los ganadores del sorteo.
Uso: python3 build_ganadores.py <carpeta_fuentes>  -> _ganador_<id>.html"""
import base64, pathlib, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
TROFEO = '<svg class="trofeo" viewBox="0 0 100 100"><path d="M28 10h44v26a22 22 0 0 1-44 0z" fill="#ffd23f" stroke="#05070a" stroke-width="4"/><path d="M28 18H14v8a16 16 0 0 0 16 16M72 18h14v8a16 16 0 0 1-16 16" fill="none" stroke="#ffd23f" stroke-width="6"/><rect x="44" y="56" width="12" height="14" fill="#ffd23f" stroke="#05070a" stroke-width="3"/><rect x="30" y="70" width="40" height="18" rx="4" fill="#ffd23f" stroke="#05070a" stroke-width="4"/><path d="M50 18l4 8 9 1-6.5 6 1.5 9-8-4.5-8 4.5 1.5-9-6.5-6 9-1z" fill="#05070a"/></svg>'
TICKET = '<svg class="ic" viewBox="0 0 120 80"><path d="M8 4h104a4 4 0 0 1 4 4v18a14 14 0 0 0 0 28v18a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V54a14 14 0 0 0 0-28V8a4 4 0 0 1 4-4z" fill="#ffd23f" stroke="#05070a" stroke-width="4"/><path d="M84 10v60" stroke="#05070a" stroke-width="3" stroke-dasharray="6 5"/><text x="44" y="56" text-anchor="middle" font-family="Bungee" font-size="44" fill="#05070a">2</text></svg>'
LEON = f'<div class="plate"><img src="data:image/png;base64,{b(AQUI.parent/"zocalos"/"img"/"birras-leon-logo-rojo.png")}" alt="Birras León"></div>'
GANADORES = [
    dict(id='MALVI', badge='¡TENEMOS GANADOR!', nombre='MALVI', glow='31,123,255',
         premio=f'{TICKET}<div><b>Ganó <em>2 entradas</em></b><b>para Avengers: Doomsday</b><small>En cines desde el 16/12</small></div>'),
    dict(id='FRANQUITO', badge='¡SEGUNDO PREMIO!', nombre='FRANQUITO', glow='232,48,28',
         premio=f'{LEON}<div><b>Ganó el <em>premio</em></b><b>de Birras León</b><small>Seguilos en @birrasleon</small></div>'),
]
def html(g):
    largo = len(g['nombre'])
    tam = 230 if largo <= 6 else 160
    return f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b(F/'Anton.ttf')})}}
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}
html,body{{margin:0}}
.h{{position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:Anton;
 background:radial-gradient(70% 40% at 20% 8%,rgba(63,240,42,.28),transparent 60%),radial-gradient(60% 35% at 90% 48%,rgba({g['glow']},.28),transparent 60%),#05070a}}
.h::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.07) 2px,transparent 2.6px) 0 0/22px 22px}}
.h>*{{position:absolute;left:0;right:0}}
.conf{{inset:0;pointer-events:none}}
.logo{{top:130px;display:flex;justify-content:center}}.logo img{{width:560px;filter:drop-shadow(0 10px 30px rgba(0,0,0,.6))}}
.badge{{top:500px;display:flex;justify-content:center}}
.badge span{{font:400 60px/1 Bungee;color:#06140a;background:#3ff02a;padding:18px 40px 14px;transform:rotate(-4deg);box-shadow:0 10px 0 #0a3d10;clip-path:polygon(3% 0,100% 0,97% 100%,0 100%)}}
.trofeo{{position:absolute;left:50%;top:640px;width:200px;margin-left:-100px;transform:rotate(-6deg);filter:drop-shadow(0 0 40px rgba(255,210,63,.5)) drop-shadow(0 10px 0 rgba(0,0,0,.5))}}
.fel{{top:870px;text-align:center;font-size:84px;line-height:1;text-transform:uppercase;letter-spacing:.02em}}
.nom{{top:965px;text-align:center;font-size:{tam}px;line-height:1;color:#ffd23f;letter-spacing:.03em;text-shadow:0 10px 0 #5a4300,0 0 60px rgba(255,210,63,.45)}}
.premio{{top:{965+tam+60}px;margin:0 70px;padding:34px 40px;display:flex;align-items:center;gap:34px;background:rgba(10,14,12,.9);border:3px solid #3ff02a;border-radius:28px;box-shadow:0 0 40px rgba(63,240,42,.25)}}
.premio .ic{{flex:none;height:120px;transform:rotate(-8deg)}}
.plate{{flex:none;background:#fff;border-radius:16px;padding:10px 14px;box-shadow:inset 0 0 0 4px #e8301c;transform:rotate(-4deg)}}.plate img{{height:130px;display:block}}
.premio b{{display:block;font-weight:400;font-size:56px;line-height:1.05;text-transform:uppercase}}
.premio em{{font-style:normal;color:#b8ff3c}}
.premio small{{display:block;font:400 26px/1 Bungee;letter-spacing:.06em;color:#ffd23f;margin-top:12px}}
.elenco{{top:1500px;height:420px;background:url(data:image/jpeg;base64,{b(AQUI/'img'/'arte-elenco.jpg')}) center 12%/1180px auto no-repeat;
 -webkit-mask:linear-gradient(transparent,#000 35%);mask:linear-gradient(transparent,#000 35%)}}
.pill{{top:1720px;display:flex;justify-content:center}}
.pill span{{font:400 38px/1 Anton;letter-spacing:.06em;text-transform:uppercase;background:#05070a;border:3px solid #3ff02a;border-radius:99px;padding:18px 40px;box-shadow:0 10px 30px rgba(0,0,0,.6)}}
.pill em{{font-style:normal;color:#3ff02a}}
</style><div class="h">
<svg class="conf" viewBox="0 0 1080 1920">{CONF}</svg>
<div class="logo"><img src="data:image/png;base64,{b(AQUI/'img'/'tt-logo.png')}" alt="Tercer Tiempo Streaming"></div>
<div class="badge"><span>{g['badge']}</span></div>
{TROFEO}
<div class="fel">¡Felicitaciones!</div>
<div class="nom">{g['nombre']}</div>
<div class="premio">{g['premio']}</div>
<div class="elenco"></div>
<div class="pill"><span><em>●</em> Gracias a todos por participar</span></div>
</div>"""
import random
random.seed(13)
COL = ['#3ff02a', '#ffd23f', '#1f7bff', '#ffffff', '#e8301c']
CONF = ''.join(f'<rect x="{random.randint(20,1060)}" y="{random.choice([random.randint(560,880), random.randint(60,480)])}" width="{random.randint(10,18)}" height="{random.randint(22,34)}" rx="3" fill="{random.choice(COL)}" opacity="{random.uniform(.55,.95):.2f}" transform="rotate({random.randint(-60,60)})" transform-origin="center" style="transform-box:fill-box"/>' for _ in range(70))
for g in GANADORES:
    (AQUI / f"_ganador_{g['id']}.html").write_text(html(g), encoding='utf-8')
print(' '.join(g['id'] for g in GANADORES))
