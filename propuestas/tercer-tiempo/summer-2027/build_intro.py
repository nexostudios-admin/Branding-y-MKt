"""Intro animada en loop (15 s, 1920x1080) de la Temporada Summer 2027 de Tercer Tiempo.
Uso: python3 build_intro.py <carpeta_fuentes>  -> _intro.html (se graba cuadro por cuadro con Playwright)"""
import base64, pathlib, sys, random
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
DUR = 15
random.seed(27)

def palmera(flip):
    hojas = ''.join(f'<path d="M0 0 C {dx*0.4} {dy*0.4 - 60}, {dx*0.8} {dy*0.6 - 40}, {dx} {dy}" stroke="#1f5a2c" stroke-width="34" fill="none" stroke-linecap="round"/>'
                    f'<path d="M0 0 C {dx*0.4} {dy*0.4 - 60}, {dx*0.8} {dy*0.6 - 40}, {dx} {dy}" stroke="#3f8f3a" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="6 10"/>'
                    for dx, dy in [(-260, 40), (-210, 120), (-120, 170), (40, 190), (190, 120), (250, 30), (150, -60), (-140, -50)])
    s = -1 if flip else 1
    return f'''<svg class="palm {'r' if flip else 'l'}" viewBox="-300 -120 600 1100" aria-hidden="true"><g transform="scale({s},1)">
<path d="M-40 980 C -20 700, 10 400, 60 20" stroke="#5b3a22" stroke-width="46" fill="none" stroke-linecap="round"/>
<path d="M-40 980 C -20 700, 10 400, 60 20" stroke="#7a5233" stroke-width="30" fill="none" stroke-linecap="round" stroke-dasharray="14 22"/>
<g class="copa" transform="translate(60 20)">{hojas}<circle cx="-8" cy="22" r="16" fill="#6b4423"/><circle cx="18" cy="26" r="15" fill="#7d5230"/><circle cx="4" cy="42" r="14" fill="#5e3a1d"/></g></g></svg>'''

luces = ''
N = 22
for i in range(N):
    x = 60 + i * (1800 / (N - 1)); y = 70 + 90 * (1 - ((x - 960) / 900) ** 2)
    col = ['#ffd36b', '#ff8fb1', '#8ff0ff', '#fff3b0'][i % 4]
    luces += f'<circle class="bulb" cx="{x:.0f}" cy="{y+14:.0f}" r="9" fill="{col}" style="animation-delay:{-(i*0.37)%1.5:.2f}s"/>'

html = f"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Tercer Tiempo · Summer 2027 · intro</title><style>
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}
@font-face{{font-family:Marker;src:url(data:font/ttf;base64,{b(F/'PermanentMarker.ttf')})}}
html,body{{margin:0;background:#000}}
.s{{position:relative;width:1920px;height:1080px;overflow:hidden;background:linear-gradient(#1f9fc6 0%,#62c3d6 30%,#bfe3d6 46%,#ffd79a 58%,#ff9e6e 66%,#ff7d6b 69%)}}
.s>*{{position:absolute}}
.sun{{left:740px;top:470px;width:440px;height:440px;border-radius:50%;background:linear-gradient(#fff3a6,#ffc35c 45%,#ff7a6b);box-shadow:0 0 120px 40px rgba(255,190,110,.55);animation:sol 5s ease-in-out infinite alternate}}
.sun::after{{content:"";position:absolute;inset:0;border-radius:50%;background:repeating-linear-gradient(transparent 0 26px,rgba(255,125,107,.55) 26px 32px);-webkit-mask:linear-gradient(transparent 55%,#000 56%);mask:linear-gradient(transparent 55%,#000 56%)}}
.nube{{background:#fff;border-radius:999px;filter:blur(2px);opacity:.85}}
.n1{{left:150px;top:150px;width:300px;height:46px;animation:nube 7.5s ease-in-out infinite alternate}}
.n2{{left:1400px;top:110px;width:380px;height:52px;animation:nube 7.5s ease-in-out infinite alternate-reverse}}
.n3{{left:1180px;top:250px;width:200px;height:30px;opacity:.6;animation:nube 5s ease-in-out infinite alternate}}
.mar{{left:0;right:0;top:690px;height:180px;background:linear-gradient(#2bb6c6,#1d8fb0 60%,#3fc3c0);overflow:hidden}}
.mar i{{position:absolute;left:-200px;right:-200px;height:6px;border-radius:3px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.75) 0 70px,transparent 70px 200px);animation:ola 15s linear infinite}}
.mar i:nth-child(2){{animation-direction:reverse;opacity:.6}}
.reflejo{{left:860px;top:690px;width:200px;height:170px;background:repeating-linear-gradient(transparent 0 12px,rgba(255,220,140,.7) 12px 18px);-webkit-mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);animation:brilla 2.5s ease-in-out infinite alternate}}
.espuma{{left:0;right:0;top:850px;height:40px;background:radial-gradient(40px 20px at 40px 0,#fff 60%,transparent 62%) 0 0/80px 40px repeat-x;opacity:.85;animation:espuma 3s ease-in-out infinite alternate}}
.arena{{left:0;right:0;top:870px;bottom:0;background:linear-gradient(#f3d39a,#e7b874)}}
.palm{{top:-40px;width:560px;height:1100px;transform-origin:50% 100%}}
.palm.l{{left:-200px;animation:mece 5s ease-in-out infinite alternate}}
.palm.r{{right:-200px;animation:mece 5s ease-in-out -2.5s infinite alternate}}
.luces{{left:0;top:0;width:1920px;height:260px}}
.bulb{{animation:blink 1.5s ease-in-out infinite alternate;filter:drop-shadow(0 0 10px currentColor)}}
.ave{{top:260px;left:-120px;width:70px;animation:vuela 15s linear infinite}}
.ave.b{{top:330px;width:50px;animation-delay:-6s}}
.elenco{{left:300px;width:1320px;bottom:118px;animation:sube .9s cubic-bezier(.2,1.25,.4,1) .8s both,bob 2.5s ease-in-out 2s infinite alternate,baja .7s cubic-bezier(.6,0,.9,.4) 14.1s forwards}}
.elenco img{{width:100%;display:block}}
.mesa{{left:0;right:0;bottom:0;height:140px;background:linear-gradient(#b0773f,#8a5a2e 12%,#7a4e27);box-shadow:0 -6px 0 #c58a4f,0 -18px 30px rgba(0,0,0,.25);display:flex;align-items:center;justify-content:center;gap:34px}}
.mesa::before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 238px,rgba(0,0,0,.25) 238px 242px)}}
.mesa span{{position:relative;font:400 30px/1 Bungee;color:#fff1d6;letter-spacing:.06em;text-shadow:0 3px 0 #4a2c12}}
.mesa b{{position:relative;font:400 20px/1 Bungee;color:#ffd36b;letter-spacing:.08em}}
.mesa .pt{{width:12px;height:12px;border-radius:50%;background:#ffd36b;position:relative}}
.mesa{{animation:mesa .6s ease-out .4s both}}
.logo{{left:760px;top:14px;width:400px;animation:logo .9s cubic-bezier(.2,1.3,.4,1) .2s both,flota 2.5s ease-in-out 1.4s infinite alternate,salida .5s ease-in 14.3s forwards}}
.strm{{left:0;right:0;top:296px;text-align:center;font:400 28px/1 Bungee;color:#fff;letter-spacing:.3em;text-shadow:0 3px 0 #b24a2b;animation:entra .6s ease-out 1s both,salida .4s ease-in 14.2s forwards}}
.strm::before,.strm::after{{content:"";display:inline-block;width:70px;height:6px;border-radius:3px;background:#ff9e4a;vertical-align:middle;margin:0 18px 6px}}
.temp{{left:0;right:0;top:340px;text-align:center;font:400 58px/1 Bungee;color:#fff;-webkit-text-stroke:3px #173a4d;paint-order:stroke fill;text-shadow:0 6px 0 #173a4d;animation:entra .6s cubic-bezier(.2,1.3,.4,1) 1.3s both,salida .4s ease-in 14.1s forwards}}
.prox{{left:0;right:0;top:408px;text-align:center;animation:pop .7s cubic-bezier(.2,1.5,.4,1) 1.7s both,salida .4s ease-in 14s forwards}}
.prox span{{display:inline-block;font:400 104px/1 Marker;background:linear-gradient(90deg,#ff4f9a,#ff8a4c 50%,#ffd23f);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:4px #3a1530;paint-order:stroke fill;filter:drop-shadow(0 7px 0 #3a1530);animation:late 1.25s ease-in-out 2.4s infinite alternate}}
@keyframes sol{{to{{transform:scale(1.04);box-shadow:0 0 150px 60px rgba(255,190,110,.6)}}}}
@keyframes nube{{to{{transform:translateX(60px)}}}}
@keyframes ola{{to{{transform:translateX(200px)}}}}
@keyframes brilla{{to{{opacity:.45}}}}
@keyframes espuma{{to{{transform:translateY(6px);opacity:.6}}}}
@keyframes mece{{from{{transform:rotate(-1.6deg)}}to{{transform:rotate(1.6deg)}}}}
@keyframes blink{{from{{opacity:.35}}to{{opacity:1}}}}
@keyframes vuela{{0%{{transform:translate(0,0)}}50%{{transform:translate(1100px,-40px)}}100%{{transform:translate(2200px,10px)}}}}
@keyframes sube{{from{{transform:translateY(560px)}}to{{transform:none}}}}
@keyframes bob{{to{{transform:translateY(-6px)}}}}
@keyframes baja{{from{{transform:translateY(-6px)}}to{{transform:translateY(600px)}}}}
@keyframes mesa{{from{{transform:translateY(140px)}}to{{transform:none}}}}
@keyframes logo{{from{{transform:scale(0) rotate(-200deg);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes flota{{to{{transform:translateY(-8px) rotate(1deg)}}}}
@keyframes entra{{from{{transform:translateY(30px);opacity:0}}to{{transform:none;opacity:1}}}}
@keyframes pop{{from{{transform:scale(.2) rotate(-8deg);opacity:0}}to{{transform:rotate(-3deg);opacity:1}}}}
@keyframes late{{to{{transform:scale(1.06)}}}}
@keyframes salida{{to{{transform:scale(.6);opacity:0}}}}
</style><div class="s">
<div class="sun"></div><div class="nube n1"></div><div class="nube n2"></div><div class="nube n3"></div>
<div class="mar"><i style="top:30px"></i><i style="top:80px"></i><i style="top:130px;animation-duration:7.5s"></i></div>
<div class="reflejo"></div><div class="espuma"></div><div class="arena"></div>
<svg class="ave" viewBox="0 0 70 30" aria-hidden="true"><path d="M2 20 Q 18 2 35 18 Q 52 2 68 20" stroke="#2b2b3a" stroke-width="5" fill="none" stroke-linecap="round"/></svg>
<svg class="ave b" viewBox="0 0 70 30" aria-hidden="true"><path d="M2 20 Q 18 2 35 18 Q 52 2 68 20" stroke="#2b2b3a" stroke-width="5" fill="none" stroke-linecap="round"/></svg>
{palmera(False)}{palmera(True)}
<svg class="luces" viewBox="0 0 1920 260" aria-hidden="true"><path d="M60 70 Q 960 250 1860 70" stroke="#3a2a1a" stroke-width="3" fill="none"/>{luces}</svg>
<div class="elenco"><img src="data:image/png;base64,{b(AQUI/'img'/'elenco-summer.png')}" alt="La mesa de Tercer Tiempo"></div>
<div class="mesa"><b>EN VIVO POR</b><span>KICK</span><i class="pt"></i><span>YOUTUBE</span><i class="pt"></i><span>TWITCH</span></div>
<img class="logo" src="data:image/png;base64,{b(AQUI/'img'/'tt-summer-logo.png')}" alt="Tercer Tiempo">
<div class="strm">STREAMING</div>
<div class="temp">TEMPORADA SUMMER 2027</div>
<div class="prox"><span>¡PRÓXIMAMENTE!</span></div>
</div>
<script>window.setT=t=>document.getAnimations().forEach(a=>{{a.pause();a.currentTime=t*1000}});</script></html>"""
(AQUI / '_intro.html').write_text(html, encoding='utf-8')
