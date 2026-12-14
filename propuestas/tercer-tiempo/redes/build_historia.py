"""Historia de Instagram (1080x1920) del sorteo de 2 entradas para Avengers: Doomsday.
Uso: python3 build_historia.py <carpeta_fuentes>  -> _historia.html"""
import base64, pathlib, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
TICKET = '<svg class="tk" viewBox="0 0 120 80"><path d="M8 4h104a4 4 0 0 1 4 4v18a14 14 0 0 0 0 28v18a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V54a14 14 0 0 0 0-28V8a4 4 0 0 1 4-4z" fill="#ffd23f" stroke="#05070a" stroke-width="4"/><path d="M84 10v60" stroke="#05070a" stroke-width="3" stroke-dasharray="6 5"/><text x="44" y="56" text-anchor="middle" font-family="Bungee" font-size="44" fill="#05070a">2</text></svg>'
PASOS = [('Conectate al vivo', 'Domingo 21 h por YouTube'), ('Comentá en el chat', 'Mientras estamos al aire'), ('¡Participás del sorteo!', 'Lo sorteamos en vivo')]
pasos = ''.join(f'<div class="paso"><span class="num">{i+1}</span><div><b>{t}</b><small>{s}</small></div></div>' for i, (t, s) in enumerate(PASOS))
html = f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b(F/'Anton.ttf')})}}
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}
html,body{{margin:0}}
.h{{position:relative;width:1080px;height:1920px;overflow:hidden;color:#fff;font-family:Anton;
 background:radial-gradient(70% 40% at 20% 8%,rgba(63,240,42,.28),transparent 60%),radial-gradient(60% 35% at 95% 45%,rgba(31,123,255,.22),transparent 60%),#05070a}}
.h::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.07) 2px,transparent 2.6px) 0 0/22px 22px}}
.h>*{{position:absolute;left:0;right:0}}
.logo{{top:150px;display:flex;justify-content:center}}.logo img{{width:600px;filter:drop-shadow(0 10px 30px rgba(0,0,0,.6))}}
.badge{{top:540px;display:flex;justify-content:center}}
.badge span{{font:400 64px/1 Bungee;color:#06140a;background:#3ff02a;padding:18px 40px 14px;transform:rotate(-4deg);box-shadow:0 10px 0 #0a3d10;clip-path:polygon(3% 0,100% 0,97% 100%,0 100%)}}
.tit{{top:680px;text-align:center;text-transform:uppercase}}
.tit .s{{font-size:104px;line-height:1;letter-spacing:.01em}}
.tit .e{{display:flex;justify-content:center;align-items:center;gap:26px;margin:6px 0 4px}}
.tit .e b{{font-weight:400;font-size:150px;line-height:.95;color:#b8ff3c;text-shadow:0 8px 0 #0a3d10}}
.tk{{height:118px;transform:rotate(-10deg);filter:drop-shadow(0 8px 0 rgba(0,0,0,.5))}}
.tit .p{{font-size:76px;line-height:1.05}}
.tit .c{{font:400 28px/1 Bungee;letter-spacing:.08em;color:#ffd23f;margin-top:18px}}
.pasos{{top:1120px;margin:0 70px;padding:30px 40px;display:grid;gap:22px;background:rgba(10,14,12,.88);border:3px solid #3ff02a;border-radius:28px;box-shadow:0 0 40px rgba(63,240,42,.25)}}
.paso{{display:flex;align-items:center;gap:28px}}
.num{{flex:none;width:84px;height:84px;border-radius:50%;background:#3ff02a;color:#06140a;display:grid;place-items:center;font:400 46px/1 Bungee}}
.paso b{{display:block;font-weight:400;font-size:56px;line-height:1;text-transform:uppercase}}
.paso small{{display:block;font:400 24px/1 Bungee;letter-spacing:.06em;color:#a9f59a;margin-top:8px}}
.elenco{{top:1470px;height:450px;background:url(data:image/jpeg;base64,{b(AQUI/'img'/'arte-elenco.jpg')}) center 12%/1180px auto no-repeat;
 -webkit-mask:linear-gradient(transparent,#000 30%);mask:linear-gradient(transparent,#000 30%)}}
.pill{{top:1700px;display:flex;justify-content:center}}
.pill span{{font:400 40px/1 Anton;letter-spacing:.06em;text-transform:uppercase;background:#05070a;border:3px solid #3ff02a;border-radius:99px;padding:18px 40px;box-shadow:0 10px 30px rgba(0,0,0,.6)}}
.pill em{{font-style:normal;color:#3ff02a}}
</style><div class="h">
<div class="logo"><img src="data:image/png;base64,{b(AQUI/'img'/'tt-logo.png')}" alt="Tercer Tiempo Streaming"></div>
<div class="badge"><span>¡SORTEO!</span></div>
<div class="tit"><div class="s">Sorteamos</div><div class="e">{TICKET}<b>2 entradas</b></div><div class="p">para Avengers: Doomsday</div><div class="c">EN CINES DESDE EL 16/12</div></div>
<div class="pasos">{pasos}</div>
<div class="elenco"></div>
<div class="pill"><span><em>●</em> En vivo · domingo 21 h · YouTube</span></div>
</div>"""
(AQUI / '_historia.html').write_text(html, encoding='utf-8')
