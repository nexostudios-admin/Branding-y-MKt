"""Tráiler promocional (38 s, 24 fps) de la Temporada Summer 2027 de Tercer Tiempo.
Uso: python3 build_trailer.py <carpeta_fuentes> v|h  -> _trailer_v.html / _trailer_h.html
v = vertical 1080x1920 (principal) · h = horizontal 1920x1080.
Se graba cuadro por cuadro con Playwright llamando a setT(t)."""
import base64, math, pathlib, random, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
ORI = sys.argv[2]
V = ORI == 'v'
W, H = (1080, 1920) if V else (1920, 1080)
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
random.seed(2027)
DUR = 38

# ---------- mundo (1920 x 2400) ----------
def palmera(flip, cls):
    hojas = ''.join(f'<path d="M0 0 C {dx*0.4} {dy*0.4 - 60}, {dx*0.8} {dy*0.6 - 40}, {dx} {dy}" stroke="#1f5a2c" stroke-width="34" fill="none" stroke-linecap="round"/>'
                    f'<path d="M0 0 C {dx*0.4} {dy*0.4 - 60}, {dx*0.8} {dy*0.6 - 40}, {dx} {dy}" stroke="#3f8f3a" stroke-width="16" fill="none" stroke-linecap="round" stroke-dasharray="6 10"/>'
                    for dx, dy in [(-260, 40), (-210, 120), (-120, 170), (40, 190), (190, 120), (250, 30), (150, -60), (-140, -50)])
    s = -1 if flip else 1
    return f'''<svg class="palm {cls}" viewBox="-300 -120 600 1100" aria-hidden="true"><g transform="scale({s},1)">
<path d="M-40 980 C -20 700, 10 400, 60 20" stroke="#5b3a22" stroke-width="46" fill="none" stroke-linecap="round"/>
<path d="M-40 980 C -20 700, 10 400, 60 20" stroke="#7a5233" stroke-width="30" fill="none" stroke-linecap="round" stroke-dasharray="14 22"/>
<g transform="translate(60 20)"><g class="copa">{hojas}<circle cx="-8" cy="22" r="16" fill="#6b4423"/><circle cx="18" cy="26" r="15" fill="#7d5230"/><circle cx="4" cy="42" r="14" fill="#5e3a1d"/></g></g></g></svg>'''

# palmeras y guirnalda según formato
if V:
    PW, PH, PTOP, PL = 800, 1466, 560, -160
    LX0, LX1, LY, LS = 330, 1590, 760, 170
else:
    PW, PH, PTOP, PL = 560, 1026, 960, -200
    LX0, LX1, LY, LS = 60, 1860, 1060, 140

def guirnalda(n, x0, x1, y, sag, cls=''):
    out = f'<path d="M{x0} {y} Q {(x0+x1)/2} {y+2*sag} {x1} {y}" stroke="#3a2a1a" stroke-width="3" fill="none"/>'
    for i in range(n):
        u = i / (n - 1); x = x0 + u * (x1 - x0); yy = y + 4 * sag * u * (1 - u)
        col = ['#ffd36b', '#ff8fb1', '#8ff0ff', '#fff3b0'][i % 4]
        out += (f'<g class="bon {cls}" data-i="{i}"><circle cx="{x:.0f}" cy="{yy+14:.0f}" r="10" fill="#5a4a3a"/>'
                f'<circle class="bulb" cx="{x:.0f}" cy="{yy+14:.0f}" r="10" fill="{col}" style="animation-delay:{-(i*0.37)%1.5:.2f}s"/></g>')
    return out

nubes = ''
for i, (x, y, w) in enumerate([(120, 180, 420), (1250, 120, 520), (700, 420, 300), (1500, 560, 360), (200, 760, 340), (980, 900, 260), (1380, 1180, 300), (260, 1300, 220)]):
    nubes += f'<div class="nube" style="left:{x}px;top:{y}px;width:{w}px;height:{w*0.15:.0f}px;animation-duration:{6+i%3*1.5}s;animation-delay:{-i*0.9}s"></div>'

aves = ''.join(f'<svg class="ave" style="top:{y}px;width:{w}px;animation-delay:{d}s" viewBox="0 0 70 30" aria-hidden="true"><path d="M2 20 Q 18 2 35 18 Q 52 2 68 20" stroke="#2b2b3a" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'
               for y, w, d in [(980, 70, 0), (1060, 50, -5), (520, 60, -9), (1240, 44, -13)])

def mic_mesa(x):
    return f'''<svg class="micm" style="left:{x-60}px" viewBox="0 0 120 250" aria-hidden="true"><g stroke="#111" stroke-width="6" stroke-linejoin="round">
<rect x="54" y="120" width="12" height="110" fill="#3a3a44"/><rect x="20" y="222" width="80" height="20" rx="8" fill="#2a2a33"/>
<rect x="28" y="10" width="64" height="120" rx="32" fill="#2a2a33"/><rect x="34" y="16" width="52" height="66" rx="26" fill="#9aa3ad"/>
<rect x="26" y="82" width="68" height="12" rx="4" fill="#ff8a4c"/></g><path d="M44 26 Q 40 50 46 70" stroke="#fff" stroke-width="6" fill="none" opacity=".6" stroke-linecap="round"/></svg>'''

# ---------- planos detalle (svg 1000x1000) ----------
MIC = '''<g class="mic"><g stroke="#111" stroke-linejoin="round" stroke-linecap="round">
<path d="M500 700 L500 800 L360 930 L200 1060" fill="none" stroke-width="56"/><path d="M500 700 L500 800 L360 930 L200 1060" fill="none" stroke="#4a4a55" stroke-width="32"/>
<ellipse cx="500" cy="600" rx="190" ry="46" fill="none" stroke-width="40"/><ellipse cx="500" cy="600" rx="190" ry="46" fill="none" stroke="#ffd36b" stroke-width="18"/>
<rect x="370" y="140" width="260" height="560" rx="130" fill="#2a2a33" stroke-width="14"/>
<rect x="388" y="158" width="224" height="300" rx="112" fill="#9aa3ad" stroke-width="10"/>
<g stroke="#6d7680" stroke-width="5" opacity=".9">''' + ''.join(f'<line x1="{400}" y1="{200+i*26}" x2="{600}" y2="{200+i*26}"/>' for i in range(10)) + '''</g>
<rect x="360" y="450" width="280" height="52" rx="12" fill="#ff8a4c" stroke-width="12"/>
<circle cx="500" cy="580" r="18" fill="#ff4f9a" stroke-width="8"/></g>
<path d="M430 200 Q 410 300 432 400" stroke="#fff" stroke-width="16" fill="none" opacity=".55" stroke-linecap="round"/>
<path d="M410 530 Q 404 600 414 660" stroke="#fff" stroke-width="12" fill="none" opacity=".25" stroke-linecap="round"/></g>
<g class="ondas" fill="none" stroke="#fff" stroke-width="16" stroke-linecap="round">
<path class="o1" d="M300 240 Q 240 330 300 420"/><path class="o2" d="M240 190 Q 150 330 240 470"/><path class="o3" d="M180 140 Q 60 330 180 520"/>
<path class="o1" d="M700 240 Q 760 330 700 420"/><path class="o2" d="M760 190 Q 850 330 760 470"/><path class="o3" d="M820 140 Q 940 330 820 520"/></g>'''

NOTA = '<g class="nota" stroke="#111" stroke-width="8" stroke-linejoin="round"><ellipse cx="0" cy="0" rx="34" ry="26" transform="rotate(-20)" fill="{c}"/><rect x="24" y="-150" width="14" height="150" fill="#111"/><path d="M31 -150 Q 90 -120 80 -60 Q 70 -100 38 -110" fill="{c}"/></g>'
AURIS = '''<g class="auris"><g stroke="#111" stroke-linejoin="round" stroke-linecap="round">
<path d="M230 600 C 230 220, 770 220, 770 600" fill="none" stroke-width="96"/>
<path d="M230 600 C 230 220, 770 220, 770 600" fill="none" stroke="#ff4f9a" stroke-width="60"/>
<path d="M300 380 C 360 300, 640 300, 700 380" fill="none" stroke="#ff9cc4" stroke-width="16" opacity=".8"/>
<rect x="120" y="520" width="170" height="300" rx="70" fill="#2a2a33" stroke-width="14"/>
<rect x="250" y="540" width="80" height="260" rx="36" fill="#ff8a4c" stroke-width="12"/>
<rect x="710" y="520" width="170" height="300" rx="70" fill="#2a2a33" stroke-width="14"/>
<rect x="670" y="540" width="80" height="260" rx="36" fill="#ff8a4c" stroke-width="12"/>
<circle cx="205" cy="670" r="34" fill="#ffd36b" stroke-width="10"/><circle cx="795" cy="670" r="34" fill="#ffd36b" stroke-width="10"/></g>
<path d="M150 580 Q 140 650 152 740" stroke="#fff" stroke-width="12" fill="none" opacity=".4" stroke-linecap="round"/></g>''' + ''.join(
    f'<g class="nt" data-k="{k}" transform="translate({x} 900)">{NOTA.format(c=c)}</g>'
    for k, (x, c) in enumerate([(130, '#ffd36b'), (860, '#8ff0ff'), (500, '#fff3b0'), (300, '#ff8fb1'), (720, '#ffd36b')]))

def consola():
    s = '<g class="cons"><g stroke="#111" stroke-linejoin="round" stroke-width="12">'
    s += '<rect x="410" y="70" width="180" height="76" rx="20" fill="#5a1220"/><rect class="aire" x="410" y="70" width="180" height="76" rx="20" fill="#ff3b4a"/>'
    s += '<path d="M60 300 L940 300 L980 900 L20 900 Z" fill="#2b2f3a" stroke-width="14"/><path d="M20 900 L980 900 L980 950 L20 950 Z" fill="#1b1e26"/>'
    s += '</g><text x="500" y="122" text-anchor="middle" font-family="Bungee" font-size="34" fill="#fff">AL AIRE</text>'
    for i in range(8):
        x = 120 + i * 108
        s += f'<g stroke="#111" stroke-width="6">'
        for k in range(2):
            s += f'<circle cx="{x}" cy="{360+k*70}" r="24" fill="{["#ff8a4c","#8ff0ff"][k]}"/><line class="kn" data-p="{(i*0.7+k)%3:.2f}" x1="{x}" y1="{360+k*70}" x2="{x}" y2="{340+k*70}" stroke="#111" stroke-width="7" stroke-linecap="round"/>'
        s += f'<rect x="{x-9}" y="510" width="18" height="300" rx="9" fill="#111"/></g>'
        s += f'<g class="fad" data-i="{i}" data-x="{x}"><rect x="{x-30}" y="0" width="60" height="44" rx="10" fill="#e9eef3" stroke="#111" stroke-width="7"/><rect x="{x-30}" y="18" width="60" height="7" fill="#ff4f9a"/></g>'
        for j in range(8):
            c = '#4cd964' if j < 5 else ('#ffd23f' if j < 7 else '#ff3b4a')
            s += f'<rect class="led" data-i="{i}" data-j="{j}" x="{x+26}" y="{790-j*34}" width="16" height="26" rx="4" fill="{c}" stroke="#111" stroke-width="3"/>'
    return s + '</g>'

def rayos(n, c1, c2):
    st = ', '.join(f'{c1} {i*360/n:.2f}deg {(i+0.5)*360/n:.2f}deg, {c2} {(i+0.5)*360/n:.2f}deg {(i+1)*360/n:.2f}deg' for i in range(n))
    return f'conic-gradient({st})'

# líneas de velocidad (primeros planos)
R = math.hypot(W, H) / 2
lin = ''
for i in range(64):
    a = i / 64 * 2 * math.pi + random.uniform(-.03, .03); w = random.uniform(.008, .022); r0 = R * random.uniform(.55, .75)
    p = [(W/2 + R*1.1*math.cos(a-w), H/2 + R*1.1*math.sin(a-w)), (W/2 + R*1.1*math.cos(a+w), H/2 + R*1.1*math.sin(a+w)), (W/2 + r0*math.cos(a), H/2 + r0*math.sin(a))]
    lin += f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x,y in p)}" fill="#fff"/>'

# guirnalda del cierre (espacio de pantalla)
FIN_L = guirnalda(16 if V else 20, 40, W-40, 40 if V else 30, 70 if V else 60, 'fin')

# medidas de textos según formato
if V:
    T1 = 'top:520px;font-size:78px'; T2 = 'top:640px;font-size:96px'
    LOGO4 = (540, 250, 640); LOGO5 = (540, 190, 760)
    FINCSS = '''.f-strm{top:760px;font-size:34px}.f-temp{top:830px;font-size:96px;line-height:1.02}
.f-prox{top:1080px}.f-prox span{font-size:100px}.f-disp{top:1600px;font-size:34px}
.fin .sun{left:190px;top:1180px;width:700px;height:700px}.fin .mar{top:1520px}.fin .arena{top:1780px}
.fin .palm{width:620px;height:1136px;top:1060px}.fin .palm.l{left:-330px}.fin .palm.r{right:-330px}'''
else:
    T1 = 'top:300px;font-size:72px'; T2 = 'top:400px;font-size:104px'
    LOGO4 = (960, 30, 380); LOGO5 = (960, 40, 440)
    FINCSS = '''.f-strm{top:370px;font-size:28px}.f-temp{top:420px;font-size:64px}
.f-prox{top:500px}.f-prox span{font-size:120px}.f-disp{top:930px;font-size:28px}
.fin .sun{left:700px;top:560px;width:520px;height:520px}.fin .mar{top:790px}.fin .arena{top:980px}
.fin .palm{width:560px;height:1026px;top:120px}.fin .palm.l{left:-200px}.fin .palm.r{right:-200px}'''

TEMP = 'TEMPORADA<br>SUMMER 2027' if V else 'TEMPORADA SUMMER 2027'
PERS = [475, 630, 875, 1025, 1270, 1430]

html = f"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Tercer Tiempo · Summer 2027 · tráiler</title><style>
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}
@font-face{{font-family:Marker;src:url(data:font/ttf;base64,{b(F/'PermanentMarker.ttf')})}}
html,body{{margin:0;background:#000}}
#v{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#0f6fa8}}
#v>*{{position:absolute}}
#mundo{{left:0;top:0;width:1920px;height:2400px;transform-origin:0 0;background:linear-gradient(#0f6fa8 0%,#1f9fc6 37%,#62c3d6 55%,#bfe3d6 62.5%,#ffd79a 67.5%,#ff9e6e 70.4%,#ff7d6b 71.25%)}}
#mundo>*,.fin>*{{position:absolute}}
.sun{{left:740px;top:1490px;width:440px;height:440px;border-radius:50%;background:linear-gradient(#fff3a6,#ffc35c 45%,#ff7a6b);box-shadow:0 0 120px 40px rgba(255,190,110,.55);animation:sol 5s ease-in-out infinite alternate}}
.sun::after{{content:"";position:absolute;inset:0;border-radius:50%;background:repeating-linear-gradient(transparent 0 26px,rgba(255,125,107,.55) 26px 32px);-webkit-mask:linear-gradient(transparent 55%,#000 56%);mask:linear-gradient(transparent 55%,#000 56%)}}
.nube{{background:#fff;border-radius:999px;filter:blur(2px);opacity:.85;animation:nube 7s ease-in-out infinite alternate}}
.mar{{left:0;right:0;top:1710px;height:180px;background:linear-gradient(#2bb6c6,#1d8fb0 60%,#3fc3c0);overflow:hidden}}
.mar i{{position:absolute;left:-200px;right:-200px;height:6px;border-radius:3px;background:repeating-linear-gradient(90deg,rgba(255,255,255,.75) 0 70px,transparent 70px 200px);animation:ola 10s linear infinite}}
.mar i:nth-child(2){{animation-direction:reverse;opacity:.6}}
.reflejo{{left:860px;top:1710px;width:200px;height:170px;background:repeating-linear-gradient(transparent 0 12px,rgba(255,220,140,.7) 12px 18px);-webkit-mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);mask:linear-gradient(90deg,transparent,#000 30%,#000 70%,transparent);animation:brilla 2.5s ease-in-out infinite alternate}}
.espuma{{left:0;right:0;top:1870px;height:40px;background:radial-gradient(40px 20px at 40px 0,#fff 60%,transparent 62%) 0 0/80px 40px repeat-x;opacity:.85;animation:espuma 3s ease-in-out infinite alternate}}
.arena{{left:0;right:0;top:1890px;bottom:0;background:linear-gradient(#f3d39a,#e7b874)}}
#mundo .palm{{top:{PTOP}px;width:{PW}px;height:{PH}px}}
#mundo .palm.l{{left:{PL}px}}#mundo .palm.r{{right:{PL}px}}
.copa{{animation:mece 2.5s ease-in-out infinite alternate}}
.palm.r .copa{{animation-delay:-1.2s}}
.luces{{left:0;top:0;width:1920px;height:2400px;pointer-events:none}}
.fin .luces{{width:{W}px;height:{H}px}}
.bulb{{animation:blink 1.5s ease-in-out infinite alternate}}
.ave{{left:-120px;animation:vuela 19s linear infinite}}
.elenco{{left:300px;width:1320px;top:1542px}}
.elenco img{{width:100%;display:block}}
.micm{{top:1760px;width:120px;height:250px}}
.mesa{{left:0;right:0;top:1960px;bottom:0;background:linear-gradient(#b0773f,#8a5a2e 4%,#7a4e27);box-shadow:0 -6px 0 #c58a4f,0 -18px 30px rgba(0,0,0,.25)}}
.mesa::before{{content:"";position:absolute;inset:0;background:repeating-linear-gradient(90deg,transparent 0 238px,rgba(0,0,0,.25) 238px 242px)}}
.mesa img{{position:absolute;left:855px;top:14px;width:210px;filter:drop-shadow(0 6px 0 rgba(0,0,0,.35))}}
.txt{{left:0;right:0;text-align:center;opacity:0}}
.t1{{{T1};font-family:Bungee;color:#fff;-webkit-text-stroke:4px #173a4d;paint-order:stroke fill;text-shadow:0 7px 0 #173a4d;letter-spacing:.02em}}
.t1 span{{display:inline-block;opacity:0;margin:0 .14em}}
.t2{{{T2};font-family:Marker}}
.grad{{display:inline-block;background:linear-gradient(90deg,#ff4f9a,#ff8a4c 50%,#ffd23f);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:4px #3a1530;paint-order:stroke fill;filter:drop-shadow(0 7px 0 #3a1530)}}
.det{{left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;opacity:0}}
.det .bg{{position:absolute;left:50%;top:50%;width:{2*max(W,H)}px;height:{2*max(W,H)}px;margin:-{max(W,H)}px 0 0 -{max(W,H)}px;border-radius:50%}}
.det .bg::after{{content:"";position:absolute;inset:0;background:radial-gradient(closest-side,transparent 30%,rgba(40,10,40,.55))}}
.det svg{{position:absolute;left:{(W-min(W,H)*0.9)/2:.0f}px;top:{(H-min(W,H)*0.9)/2:.0f}px;width:{min(W,H)*0.9:.0f}px;height:{min(W,H)*0.9:.0f}px;overflow:visible}}
#d1 .bg{{background:{rayos(24,'#ff9e4a','#ffb766')}}}
#d2 .bg{{background:{rayos(24,'#1fb5c4','#3fd0d0')}}}
#d3 .bg{{background:{rayos(24,'#c2408f','#d95aa6')}}}
.vel{{left:0;top:0;width:{W}px;height:{H}px;opacity:0}}
.wipe{{left:0;top:-20%;width:{W}px;height:140%;opacity:1;transform:translateX(-200%);background:linear-gradient(90deg,transparent 0 8%,#ffd23f 8% 30%,#ff8a4c 30% 52%,#ff4f9a 52% 74%,#173a4d 74% 92%,transparent 92%)}}
.wipe>div{{width:100%;height:100%;transform:skewX(-14deg)}}
.flash{{left:0;top:0;width:{W}px;height:{H}px;background:#fff;opacity:0}}
.vig{{left:0;top:0;width:{W}px;height:{H}px;background:radial-gradient(ellipse at center,transparent 55%,rgba(20,5,30,.38));pointer-events:none}}
.fin{{left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;opacity:0;background:linear-gradient(#1f8fc0 0%,#62c3d6 30%,#ffd79a 62%,#ff9e6e 70%,#ff7d6b 74%)}}
.fin .mar{{height:auto;bottom:0}}
.fin .reflejo{{display:none}}
.fintxt{{left:0;right:0;text-align:center;opacity:0}}
.f-strm{{font-family:Bungee;color:#fff;letter-spacing:.3em;text-shadow:0 3px 0 #b24a2b}}
.f-strm::before,.f-strm::after{{content:"";display:inline-block;width:70px;height:6px;border-radius:3px;background:#ff9e4a;vertical-align:middle;margin:0 18px 6px}}
.f-temp{{font-family:Bungee;color:#fff;-webkit-text-stroke:4px #173a4d;paint-order:stroke fill;text-shadow:0 7px 0 #173a4d}}
.f-prox span{{font-family:Marker}}
.f-disp span{{display:inline-block;font-family:Bungee;color:#fff3d6;background:rgba(23,58,77,.82);border:4px solid #ffd36b;border-radius:999px;padding:.55em 1.2em;letter-spacing:.04em}}
{FINCSS}
#logo{{position:absolute;left:0;top:0;opacity:0;transform-origin:50% 50%;filter:drop-shadow(0 10px 18px rgba(30,10,40,.35))}}
#negro{{left:0;top:0;width:{W}px;height:{H}px;background:#000;opacity:0}}
@keyframes sol{{to{{transform:scale(1.04);box-shadow:0 0 150px 60px rgba(255,190,110,.6)}}}}
@keyframes nube{{to{{transform:translateX(70px)}}}}
@keyframes ola{{to{{transform:translateX(200px)}}}}
@keyframes brilla{{to{{opacity:.45}}}}
@keyframes espuma{{to{{transform:translateY(6px);opacity:.6}}}}
@keyframes mece{{from{{transform:rotate(-3deg)}}to{{transform:rotate(3deg)}}}}
@keyframes blink{{from{{opacity:.55}}to{{opacity:1}}}}
@keyframes vuela{{0%{{transform:translate(0,0)}}50%{{transform:translate(1100px,-40px)}}100%{{transform:translate(2200px,10px)}}}}
</style><div id="v">
<div id="mundo">
<div class="sun"></div>{nubes}
<div class="mar"><i style="top:30px"></i><i style="top:80px"></i><i style="top:130px;animation-duration:5s"></i></div>
<div class="reflejo"></div><div class="espuma"></div><div class="arena"></div>{aves}
{palmera(False,'l')}{palmera(True,'r')}
<svg class="luces" viewBox="0 0 1920 2400" aria-hidden="true">{guirnalda(22, LX0, LX1, LY, LS)}</svg>
<div class="elenco" id="elenco"><img src="data:image/png;base64,{b(AQUI/'img'/'elenco-summer-hd.png')}" alt="Los seis de Tercer Tiempo"></div>
{mic_mesa(760)}{mic_mesa(1150)}
<div class="mesa"><img src="data:image/png;base64,{b(AQUI/'img'/'tt-summer-logo.png')}" alt=""></div>
</div>
<div class="txt t1" id="t1"><span>EL</span><span>VERANO</span><span>TIENE</span></div>
<div class="txt t2" id="t2"><span class="grad">UNA NUEVA HISTORIA.</span></div>
<svg class="vel" id="vel" viewBox="0 0 {W} {H}" aria-hidden="true">{lin}</svg>
<div class="det" id="d1"><div class="bg"></div><svg viewBox="0 0 1000 1000" aria-hidden="true">{MIC}</svg></div>
<div class="det" id="d2"><div class="bg"></div><svg viewBox="0 0 1000 1000" aria-hidden="true">{AURIS}</svg></div>
<div class="det" id="d3"><div class="bg"></div><svg viewBox="0 0 1000 1000" aria-hidden="true">{consola()}</svg></div>
<div class="fin" id="fin"><div class="sun"></div><div class="mar"><i style="top:30px"></i><i style="top:80px"></i><i style="top:130px;animation-duration:5s"></i></div><div class="espuma" style="display:none"></div><div class="arena"></div>
{palmera(False,'l')}{palmera(True,'r')}<svg class="luces" viewBox="0 0 {W} {H}" aria-hidden="true">{FIN_L}</svg>
<div class="fintxt f-strm" id="f1">STREAMING</div>
<div class="fintxt f-temp" id="f2">{TEMP}</div>
<div class="fintxt f-prox" id="f3"><span class="grad">¡PRÓXIMAMENTE!</span></div>
<div class="fintxt f-disp" id="f4"><span>Disponible en YouTube, Twitch y Kick</span></div>
</div>
<img id="logo" src="data:image/png;base64,{b(AQUI/'img'/'tt-summer-logo.png')}" alt="Tercer Tiempo">
<div class="vig"></div>
<div class="wipe" id="wipe"><div></div></div>
<div class="flash" id="flash"></div>
<div id="negro"></div>
</div>
<script>
const W={W},H={H},V={'true' if V else 'false'},PERS={PERS};
const cl=x=>Math.max(0,Math.min(1,x)),sg=(t,a,b)=>cl((t-a)/(b-a));
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,eo=x=>1-Math.pow(1-x,3);
const bk=x=>{{const c=1.7,c3=c+1;return 1+c3*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
const $=id=>document.getElementById(id);
// cámara: [t0,t1,[cx,cy,z],[cx,cy,z],easing]
const ZW=V?0.8:1, CY=V?1200:1590;
const CUTS=[7,13];const SH=[];
const C=[[0,6.8,V?[960,700,1.15]:[960,640,1.3],[960,CY,ZW],io],
         [7,13,V?[960,1500,0.95]:[960,1600,1.05],V?[960,1700,1.15]:[960,1690,1.3],io]];
// montaje: 9 planos de 1.5 s (personas y detalles)
const ORD=['p0','d1','p1','p2','d2','p3','d3','p4','p5'];
ORD.forEach((k,i)=>{{const t0=13+i*1.5;CUTS.push(t0);SH.push([t0,t0+1.5,k]);
  if(k[0]=='p'){{const x=PERS[+k[1]],z=V?2.05:2.35,dx=(i%2?-1:1)*(V?30:40);
    C.push([t0,t0+1.5,[x-dx,V?1705:1690,z*1.14],[x+dx,V?1705:1690,z],eo]);}}}});
C.push([26.5,29.6,C[C.length-1][3],[960,CY,ZW],io]);
C.push([29.6,38,[960,CY,ZW],[960,CY-(V?40:30),ZW*1.04],x=>x]);
function cam(t){{let s=C[0];for(const c of C)if(t>=c[0])s=c;const p=s[4](sg(t,s[0],s[1]));
  const a=s[2],b=s[3];let z=Math.exp(Math.log(a[2])+(Math.log(b[2])-Math.log(a[2]))*p),cx=a[0]+(b[0]-a[0])*p,cy=a[1]+(b[1]-a[1])*p;
  z=Math.max(z,Math.max(W/1920,H/2400));cx=Math.max(W/2/z,Math.min(1920-W/2/z,cx));cy=Math.max(H/2/z,Math.min(2400-H/2/z,cy));
  $('mundo').style.transform=`translate(${{W/2-cx*z}}px,${{H/2-cy*z}}px) scale(${{z}})`;}}
const LOGO4={list(LOGO4)},LOGO5={list(LOGO5)};
function render(t){{
  cam(t);
  // guirnaldas encendiéndose
  document.querySelectorAll('#mundo .bon').forEach(g=>{{const i=+g.dataset.i;g.style.opacity=t<0.1?0:cl((t-2.4-i*0.09)/0.12)}});
  document.querySelectorAll('#mundo .bon').forEach(g=>{{const c=g.children[1];c.style.opacity='';}});
  document.querySelectorAll('.fin .bon').forEach(g=>{{const i=+g.dataset.i;g.style.opacity=cl((t-31.2-i*0.05)/0.1)}});
  // elenco: aparece detrás de la barra
  const ue=sg(t,7.5,8.4);$('elenco').style.transform=`translateY(${{t<7.5?520:(1-bk(ue))*520+Math.sin(t*Math.PI*2/1.5)*4*sg(t,8.4,9)}}px)`;
  // escena 1: textos
  [...$('t1').children].forEach((s,i)=>{{const p=sg(t,2.6+i*0.3,2.9+i*0.3);s.style.opacity=p;s.style.transform=`translateY(${{(1-eo(p))*40}}px)`}});
  const o1=1-sg(t,6.4,6.85);$('t1').style.opacity=o1;$('t2').style.opacity=sg(t,3.7,3.9)*o1;
  const p2=sg(t,3.7,4.3);$('t2').style.transform=`scale(${{(0.3+0.7*bk(p2))*(1+0.25*sg(t,6.4,6.85))}}) rotate(${{-3+3*(1-p2)}}deg)`;
  $('t1').style.transform=`scale(${{1+0.25*sg(t,6.4,6.85)}})`;
  // planos detalle
  ['d1','d2','d3'].forEach(id=>$(id).style.opacity=0);let pv=0;
  for(const [a,b,k] of SH){{if(t>=a&&t<b){{const lt=t-a;
    if(k[0]=='d'){{const d=$(k);d.style.opacity=1;d.querySelector('.bg').style.transform=`rotate(${{lt*14}}deg) scale(${{1+lt*0.05}})`;
      const g=d.querySelector('svg');g.style.transform=`scale(${{1.12-0.08*eo(sg(lt,0,1.5))}})`;
      if(k=='d1'){{const m=d.querySelector('.mic');m.setAttribute('transform',`translate(0 ${{(1-bk(sg(lt,0,.45)))*520}}) rotate(${{Math.sin(lt*3)*3}} 500 900)`);
        d.querySelectorAll('.ondas path').forEach((p,i)=>{{const ph=((lt*2-(+p.classList[0][1])*0.18)%1+1)%1;p.style.opacity=lt<.4?0:(1-ph);}})}}
      if(k=='d2'){{const a=d.querySelector('.auris');const be=Math.abs(Math.sin(lt*Math.PI*2));a.setAttribute('transform',`translate(500 520) scale(${{bk(sg(lt,0,.4))*(1+0.04*be)}}) rotate(${{Math.sin(lt*4)*4}}) translate(-500 -520)`);
        d.querySelectorAll('.nt').forEach(n=>{{const k2=+n.dataset.k,q=sg(lt,0.15+k2*0.18,1.4+k2*0.1);const x=[130,860,500,300,720][k2];n.setAttribute('transform',`translate(${{x+Math.sin(q*6+k2)*30}} ${{900-q*780}}) scale(${{0.8+0.2*k2%2}})`);n.style.opacity=q>0?Math.min(1,(1-q)*3):0}})}}
      if(k=='d3'){{d.querySelector('.aire').style.opacity=lt>0.35?(0.75+0.25*Math.sin(lt*20)):0;
        d.querySelectorAll('.fad').forEach(f=>{{const i=+f.dataset.i;const y=520+(0.5+0.45*Math.sin(lt*(2+i*0.37)+i))*240;f.setAttribute('transform',`translate(0 ${{y}})`)}});
        d.querySelectorAll('.kn').forEach(n=>{{const ang=Math.sin(lt*2+(+n.dataset.p))*120;const x=+n.getAttribute('x1'),y=+n.getAttribute('y1');n.setAttribute('transform',`rotate(${{ang}} ${{x}} ${{y}})`)}});
        d.querySelectorAll('.led').forEach(l=>{{const i=+l.dataset.i,j=+l.dataset.j;const lv=Math.floor(4+3.9*Math.abs(Math.sin(lt*7.3+i*1.7)*Math.cos(lt*3.1+i)));l.style.opacity=j<=lv?1:0.18}});}}
    }} else pv=1-sg(lt,0,0.45);
  }}}}
  $('vel').style.opacity=pv*0.55;
  // barridos y destellos en cada corte
  let wx=-200;for(const c of CUTS){{if(t>c-0.2&&t<c+0.2){{wx=-130+260*sg(t,c-0.2,c+0.2)}}}}
  $('wipe').style.transform=`translateX(${{wx}}%)`;
  $('flash').style.opacity=Math.max(0,1-Math.abs(t-7)/0.25)*0.9+Math.max(0,1-Math.abs(t-30.9)/0.3)*0.7;
  // logo (escena 4) y cierre (escena 5)
  let L=LOGO4,lo=0,ls=1;
  if(t>=28){{const p=sg(t,28,28.8);lo=cl(p*3);ls=bk(p);}}
  if(t>=30.9){{const q=io(sg(t,30.9,31.7));L=LOGO4.map((v,i)=>v+(LOGO5[i]-v)*q);}}
  const lg=$('logo');lg.style.width=L[2]+'px';lg.style.left=(L[0]-L[2]/2)+'px';lg.style.top=L[1]+'px';lg.style.opacity=lo;
  lg.style.transform=`scale(${{ls}}) rotate(${{(1-ls)*-200+(t>31.7?Math.sin((t-31.7)*2.4)*1.2:0)}}deg) translateY(${{t>29?Math.sin((t-29)*2.5)*6:0}}px)`;
  $('fin').style.opacity=sg(t,30.8,31.0);
  [['f1',31.6],['f2',32.0],['f3',32.6],['f4',33.5]].forEach(([id,a])=>{{const e=$(id),p=sg(t,a,a+0.6);e.style.opacity=cl(p*2);
    e.style.transform=id=='f3'?`scale(${{(0.2+0.8*bk(p))*(1+0.05*Math.max(0,Math.sin((t-a-0.6)*5)))}}) rotate(-3deg)`:`translateY(${{(1-bk(p))*50}}px)`}});
  $('negro').style.opacity=sg(t,37.4,38);
}}
window.setT=t=>{{document.getAnimations().forEach(a=>{{a.pause();a.currentTime=t*1000}});render(t)}};
setT(0);
</script></html>"""
(AQUI / f'_trailer_{ORI}.html').write_text(html, encoding='utf-8')
print('ok', ORI, W, H)
