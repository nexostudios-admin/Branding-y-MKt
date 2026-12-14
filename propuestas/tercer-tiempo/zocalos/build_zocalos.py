"""Zócalos animados de Tercer Tiempo (entrada, permanencia y salida en 10 s).
Uso: python3 build_zocalos.py <carpeta_fuentes>  -> escribe _<id>.html por zócalo (los renderiza render.js)."""
import base64, pathlib, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
IMG = AQUI / 'img'
FONTS = f"""@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b(F/'Anton.ttf')})}}
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}"""
LOGO_TT = b(IMG / 'tt-logo-limpio.png')

PIN = '<svg class="mini" viewBox="0 0 24 32"><path d="M12 0C5.4 0 0 5.3 0 11.9 0 20.8 12 32 12 32s12-11.2 12-20.1C24 5.3 18.6 0 12 0zm0 16.5a4.6 4.6 0 1 1 0-9.2 4.6 4.6 0 0 1 0 9.2z" fill="#3ff02a"/></svg>'
IG = '<svg class="mini" viewBox="0 0 24 24"><rect x="2" y="2" width="20" height="20" rx="6" fill="none" stroke="#3ff02a" stroke-width="2.4"/><circle cx="12" cy="12" r="4.6" fill="none" stroke="#3ff02a" stroke-width="2.4"/><circle cx="17.6" cy="6.4" r="1.5" fill="#3ff02a"/></svg>'
TICKET = '<svg class="ico tk" viewBox="0 0 120 80"><path d="M8 4h104a4 4 0 0 1 4 4v18a14 14 0 0 0 0 28v18a4 4 0 0 1-4 4H8a4 4 0 0 1-4-4V54a14 14 0 0 0 0-28V8a4 4 0 0 1 4-4z" fill="#ffd23f" stroke="#05070a" stroke-width="4"/><path d="M84 10v60" stroke="#05070a" stroke-width="3" stroke-dasharray="6 5"/><text x="44" y="56" text-anchor="middle" font-family="Bungee" font-size="44" fill="#05070a">2</text></svg>'
CAL = '<svg class="ico cal" viewBox="0 0 100 100"><rect x="6" y="14" width="88" height="80" rx="12" fill="#fff"/><rect x="6" y="14" width="88" height="26" rx="12" fill="#3ff02a"/><rect x="6" y="30" width="88" height="10" fill="#3ff02a"/><rect x="24" y="4" width="10" height="20" rx="4" fill="#05070a"/><rect x="66" y="4" width="10" height="20" rx="4" fill="#05070a"/><text x="50" y="35" text-anchor="middle" font-family="Bungee" font-size="16" fill="#06140a">DIC</text><text x="50" y="84" text-anchor="middle" font-family="Anton" font-size="46" fill="#05070a">20</text></svg>'

TROFEO = '<svg class="ico tr" viewBox="0 0 100 100"><path d="M28 10h44v26a22 22 0 0 1-44 0z" fill="#ffd23f" stroke="#05070a" stroke-width="4"/><path d="M28 18H14v8a16 16 0 0 0 16 16M72 18h14v8a16 16 0 0 1-16 16" fill="none" stroke="#ffd23f" stroke-width="6"/><rect x="44" y="56" width="12" height="14" fill="#ffd23f" stroke="#05070a" stroke-width="3"/><rect x="30" y="70" width="40" height="18" rx="4" fill="#ffd23f" stroke="#05070a" stroke-width="4"/><path d="M50 18l4 8 9 1-6.5 6 1.5 9-8-4.5-8 4.5 1.5-9-6.5-6 9-1z" fill="#05070a"/></svg>'
PANEL_OSCURO = 'linear-gradient(100deg,rgba(18,18,18,.96),rgba(30,30,30,.94))'
PANEL_AV = 'linear-gradient(115deg,rgba(10,42,122,.97) 0%,rgba(8,20,40,.97) 46%,rgba(8,30,14,.97) 54%,rgba(8,54,26,.97) 100%)'
ZOCALOS = [
    dict(id='Sponsor_Tostado', tab='SPONSOR DE TERCER TIEMPO', panel=PANEL_OSCURO, strip='#b8ff3c,#21b33a', sep='#3ff02a',
         izq=f'<img class="ico" style="height:104px" src="data:image/png;base64,{b(IMG/"tostado-logo-blanco.png")}" alt="Tostado Café Club">',
         a=f'{PIN}Av. Cabildo 2700', b_='Esquina Pedro Rivera', sangria=True),
    dict(id='Sponsor_BirrasLeon', tab='SPONSOR DE TERCER TIEMPO', panel=PANEL_OSCURO, strip='#b8ff3c,#21b33a', sep='#e8301c',
         izq=f'<div class="ico plate"><img src="data:image/png;base64,{b(IMG/"birras-leon-logo-rojo.png")}" alt="Birras León"></div>',
         a=f'{IG}@birrasleon', b_='Venta de bebidas · Flores, CABA', sangria=True),
    dict(id='Sorteo_Avengers', tab='¡SORTEO EN EL VIVO!', panel=PANEL_AV, strip='#1f7bff,#21b33a', sep=None,
         izq=TICKET, a='Sorteamos <em>2 entradas</em> para Avengers: Doomsday',
         b_='Comentá en el chat del vivo y participá · En cines desde el <span>16/12</span>', sangria=False),
    dict(id='Despedida_Domingo', tab='¡GRACIAS POR ACOMPAÑARNOS!', panel=PANEL_OSCURO, strip='#b8ff3c,#21b33a', sep=None,
         izq=CAL, a='Los esperamos <em>el domingo que viene</em>',
         b_='<span>Domingo 20/12 · 21 h</span> · Especial de Navidad · YouTube', sangria=False),
    dict(id='Ganador_Sorteo', tab='¡TENEMOS GANADOR!', panel=PANEL_AV, strip='#1f7bff,#21b33a', sep=None,
         izq=TROFEO, a='<span>¡Felicitaciones <em class="g">MALVI</em>!</span>',
         b_='Ganó <span>2 entradas</span> para Avengers: Doomsday · En cines desde el <span>16/12</span>', sangria=False),
    dict(id='Ganador_BirrasLeon', tab='¡TENEMOS GANADOR!', panel=PANEL_OSCURO, strip='#b8ff3c,#21b33a', sep='#e8301c',
         izq=f'<div class="ico plate"><img src="data:image/png;base64,{b(IMG/"birras-leon-logo-rojo.png")}" alt="Birras León"></div>',
         a='<span>¡Felicitaciones <em class="g">FRANQUITO</em>!</span>',
         b_='Ganó el premio de <span>Birras León</span> · Seguilos en <span>@birrasleon</span>', sangria=False),
]

def html(z):
    sep = f'<div class="sep" style="background:{z["sep"]}"></div>' if z['sep'] else ''
    return f"""<!doctype html><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0;background:transparent}}
.f{{position:relative;width:1920px;height:1080px;overflow:hidden}}
.z{{position:absolute;left:84px;bottom:78px;width:1630px;display:flex;align-items:stretch;animation:salir .6s cubic-bezier(.6,0,.9,.4) 8.8s both}}
.sh{{position:absolute;inset:0;box-shadow:0 10px 30px rgba(0,0,0,.55);animation:aparece .5s .2s both}}
.tab{{position:absolute;left:22px;top:-34px;height:34px;padding:0 18px;display:flex;align-items:center;background:#3ff02a;color:#06140a;font:400 19px/1 Bungee;letter-spacing:.06em;clip-path:polygon(0 0,100% 0,calc(100% - 14px) 100%,0 100%);animation:tab .4s cubic-bezier(.2,1.4,.4,1) .7s both}}
.strip{{position:relative;width:12px;background:linear-gradient({z['strip']});transform-origin:bottom;animation:strip .35s cubic-bezier(.3,0,.2,1) 0s both}}
.p{{position:relative;flex:1;display:flex;align-items:center;gap:30px;height:150px;padding:0 44px 0 26px;overflow:hidden;background:{z['panel']};animation:abre .65s cubic-bezier(.7,0,.2,1) .15s both}}
.p::before{{content:"";position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.06) 1.5px,transparent 2px) 0 0/14px 14px}}
.p::after{{content:"";position:absolute;top:0;bottom:0;left:0;width:220px;background:linear-gradient(100deg,transparent,rgba(255,255,255,.16),transparent);transform:translateX(-260px) skewX(-18deg);animation:brillo 3.5s linear 1.6s 2 both}}
.p>*{{position:relative}}
.ico{{animation:pop .55s cubic-bezier(.2,1.5,.4,1) .5s both}}
.tk{{height:104px}}.tr{{height:112px}}
.t .a em.g{{color:#ffd23f;font-size:72px;letter-spacing:.03em;text-shadow:0 0 18px rgba(255,210,63,.45)}}.cal{{height:108px}}
.plate{{background:#fff;border-radius:14px;padding:8px 14px;display:flex;align-items:center;box-shadow:inset 0 0 0 3px #e8301c}}
.plate img{{height:114px}}
.sep{{width:3px;height:92px;border-radius:2px;transform-origin:center;animation:sep .4s ease-out .75s both}}
.t{{display:flex;flex-direction:column;gap:8px;color:#fff}}
.t .a{{font:400 {62 if z['sangria'] else 56}px/1 Anton;text-transform:{'none' if z['sangria'] else 'uppercase'};display:flex;align-items:center;gap:14px;animation:entra .5s cubic-bezier(.2,.8,.2,1) .7s both}}
.t .a em{{font-style:normal;color:#b8ff3c}}
.mini{{height:40px;flex:none}}
.t .b{{font:400 {36 if z['sangria'] else 30}px/1 Anton;letter-spacing:.06em;color:#d6d6d6;text-transform:uppercase;{'padding-left:54px;' if z['sangria'] else ''}animation:entra .5s cubic-bezier(.2,.8,.2,1) .85s both}}
.t .b span{{color:{'#ffd23f' if z['id'] in ('Sorteo_Avengers','Ganador_Sorteo') else '#3ff02a'}}}
.tt{{position:relative;width:250px;display:flex;align-items:center;justify-content:center;overflow:hidden;background:radial-gradient(circle at 50% 45%,rgba(63,240,42,.18),transparent 70%),#0b0f0c;border-left:2px solid rgba(63,240,42,.45);animation:tt .55s cubic-bezier(.7,0,.2,1) .35s both}}
.tt img{{position:relative;height:124px;width:auto;animation:logo .6s cubic-bezier(.2,1.3,.4,1) .38s both, respira 3s ease-in-out 1.5s infinite alternate}}

@keyframes strip{{from{{transform:scaleY(0)}}to{{transform:none}}}}
@keyframes abre{{from{{clip-path:inset(0 100% 0 0)}}to{{clip-path:inset(0 0 0 0)}}}}
@keyframes aparece{{from{{opacity:0}}to{{opacity:1}}}}
@keyframes tab{{from{{transform:translateY(34px);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes pop{{from{{transform:scale(0) rotate(-25deg);opacity:0}}to{{transform:rotate({'-8deg' if z['id']=='Sorteo_Avengers' else ('-5deg' if z['id']=='Ganador_Sorteo' else ('-6deg' if z['id']=='Despedida_Domingo' else '0deg'))});opacity:1}}}}
@keyframes sep{{from{{transform:scaleY(0)}}to{{transform:none}}}}
@keyframes entra{{from{{transform:translateX(-50px);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes tt{{from{{clip-path:inset(0 0 0 100%)}}to{{clip-path:inset(0 0 0 0)}}}}
@keyframes logo{{from{{transform:scale(1.7);opacity:0;filter:brightness(3)}}to{{transform:none;opacity:1;filter:none}}}}
@keyframes respira{{from{{transform:none}}to{{transform:scale(1.05);filter:brightness(1.15)}}}}
@keyframes brillo{{0%{{transform:translateX(-260px) skewX(-18deg)}}35%,100%{{transform:translateX(1700px) skewX(-18deg)}}}}
@keyframes salir{{to{{transform:translateX(-115%);opacity:0}}}}
</style><div class="f"><div class="z"><div class="sh"></div><div class="tab">{z['tab']}</div><div class="strip"></div>
<div class="p">{z['izq']}{sep}<div class="t"><div class="a">{z['a']}</div><div class="b">{z['b_']}</div></div></div>
<div class="tt"><img src="data:image/png;base64,{LOGO_TT}" alt="Tercer Tiempo"></div></div></div>
<script>window.setT=t=>document.getAnimations().forEach(a=>{{a.pause();a.currentTime=t*1000}});</script>"""

for z in ZOCALOS:
    (AQUI / f"_{z['id']}.html").write_text(html(z), encoding='utf-8')
print(' '.join(z['id'] for z in ZOCALOS))
