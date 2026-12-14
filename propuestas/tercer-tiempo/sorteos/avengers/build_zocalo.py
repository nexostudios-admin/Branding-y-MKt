"""Zócalo del sorteo de 2 entradas para Avengers: Doomsday. Uso: python3 build_zocalo.py <carpeta_fuentes>"""
import base64, pathlib, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
TT = AQUI.parents[1] / 'prospeccion' / 'img' / 'tt-logo.png'
css = f"""@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b(F/'Anton.ttf')})}}
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}"""
TICKET = '<svg class="tk" viewBox="0 0 120 80"><path d="M8 4h104a4 4 0 0 1 4 4v18a14 14 0 0 0 0 28v18a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V54a14 14 0 0 0 0-28V8a4 4 0 0 1 4-4z" fill="#ffd23f" stroke="#05070a" stroke-width="4"/><path d="M84 10v60" stroke="#05070a" stroke-width="3" stroke-dasharray="6 5"/><text x="44" y="56" text-anchor="middle" font-family="Bungee" font-size="44" fill="#05070a">2</text></svg>'
html = f"""<!doctype html><meta charset="utf-8"><style>{css}
html,body{{margin:0;background:transparent}}
.f{{position:relative;width:1920px;height:1080px;overflow:hidden}}
.z{{position:absolute;left:84px;bottom:78px;display:flex;align-items:stretch;filter:drop-shadow(0 10px 24px rgba(0,0,0,.55))}}
.tab{{position:absolute;left:22px;top:-34px;height:34px;padding:0 18px;display:flex;align-items:center;background:#3ff02a;color:#06140a;font:400 19px/1 Bungee;letter-spacing:.06em;clip-path:polygon(0 0,100% 0,calc(100% - 14px) 100%,0 100%)}}
.strip{{width:12px;background:linear-gradient(#1f7bff,#21b33a)}}
.p{{position:relative;display:flex;align-items:center;gap:28px;height:150px;padding:0 44px 0 28px;overflow:hidden;
 background:linear-gradient(115deg,rgba(10,42,122,.97) 0%,rgba(8,20,40,.97) 46%,rgba(8,30,14,.97) 54%,rgba(8,54,26,.97) 100%)}}
.p::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.07) 1.5px,transparent 2px) 0 0/14px 14px}}
.p>*{{position:relative}}
.tk{{height:104px;transform:rotate(-8deg);filter:drop-shadow(0 6px 0 rgba(0,0,0,.45))}}
.t{{display:flex;flex-direction:column;gap:8px;color:#fff}}
.t .a{{font:400 56px/1 Anton;letter-spacing:.01em;text-transform:uppercase}}
.t .a em{{font-style:normal;color:#b8ff3c}}
.t .b{{font:400 29px/1 Anton;letter-spacing:.06em;color:#dfe8f5;text-transform:uppercase}}
.t .b span{{color:#ffd23f}}
.tt{{display:flex;align-items:center;padding:0 22px;background:#0b0f0c;border-left:2px solid rgba(63,240,42,.35)}}
.tt img{{height:112px}}
</style><div class="f"><div class="z"><div class="tab">¡SORTEO EN EL VIVO!</div><div class="strip"></div>
<div class="p">{TICKET}<div class="t"><div class="a">Sorteamos <em>2 entradas</em> para Avengers: Doomsday</div>
<div class="b">En cines desde el <span>miércoles 16/12</span> · Quedate en el vivo</div></div></div>
<div class="tt"><img src="data:image/png;base64,{b(TT)}" alt="Tercer Tiempo"></div></div></div>"""
(AQUI / '_zocalo.html').write_text(html, encoding='utf-8')
