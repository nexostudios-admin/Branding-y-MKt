"""Tráiler (38 s) e intro en loop (15 s) de la Temporada Summer 2027, hechos sobre el flyer oficial
(la barra de madera con los seis). La cámara recorre el flyer agrandado x4 y se suman animaciones encima.
Uso: python3 build_trailer2.py <carpeta_fuentes> v|h|loop  -> _t2_<modo>.html  (se graba con setT(t))."""
import base64, math, pathlib, random, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1]); MODO = sys.argv[2]
V = MODO == 'v'; LOOP = MODO == 'loop'
W, H = (1080, 1920) if V else (1920, 1080)
DUR = 15 if LOOP else 38
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
random.seed(2027)
K = 4  # px de mundo por px del flyer (864x1152)
IMG = f"data:image/jpeg;base64,{b(AQUI/'img'/'flyer-summer-2027-v2-x4.jpg')}"

# luces de la guirnalda (coordenadas del flyer)
BULBS = [(18,475),(40,492),(77,512),(102,522),(137,530),(161,533),(848,468),(823,490),(797,507),(772,520),(747,528),(725,533),(700,533),
         (695,557),(707,572),(715,572),(728,577),(743,577),(757,577)]
bulbs = ''.join(f'<i class="bulb" style="left:{(x-16)*K}px;top:{(y-16)*K}px;animation-delay:{-(i*0.53)%1.5:.2f}s"></i>' for i,(x,y) in enumerate(BULBS))
# destellos alrededor del logo
STARS = [(215,95,1.0),(655,70,0.8),(690,250,1.1),(190,300,0.7),(430,20,0.6),(560,350,0.9)]
star = '<svg viewBox="-50 -50 100 100"><path d="M0 -50 C 6 -8, 8 -6, 50 0 C 8 6, 6 8, 0 50 C -6 8, -8 6, -50 0 C -8 -6, -6 -8, 0 -50Z" fill="#fff"/></svg>'
stars = ''.join(f'<div class="star" data-i="{i}" style="left:{(x-12)*K}px;top:{(y-12)*K}px;width:{24*K*s:.0f}px;height:{24*K*s:.0f}px">{star}</div>' for i,(x,y,s) in enumerate(STARS))
gav = '<svg viewBox="0 0 70 30"><path d="M2 20 Q 18 2 35 18 Q 52 2 68 20" stroke="#2b2b3a" stroke-width="5" fill="none" stroke-linecap="round"/></svg>'
gaviotas = ''.join(f'<div class="gav" data-i="{i}" style="width:{w*K}px">{gav}</div>' for i, w in enumerate([22, 16, 19]))

# bokeh (pantalla)
bok = ''
for i in range(26):
    s = random.uniform(40, 170) * (1.4 if V else 1)
    bok += (f'<i class="bk" data-x="{random.uniform(0,W):.0f}" data-y="{random.uniform(0,H):.0f}" data-v="{random.uniform(-25,25):.1f}" data-p="{random.uniform(0,6.28):.2f}" '
            f'style="width:{s:.0f}px;height:{s:.0f}px;background:{random.choice(["#ffd36b","#ff9e6e","#fff3b0","#ff8fb1"])}"></i>')
# líneas de velocidad
R = math.hypot(W, H) / 2
lin = ''
for i in range(64):
    a = i / 64 * 2 * math.pi + random.uniform(-.03, .03); w = random.uniform(.008, .022); r0 = R * random.uniform(.55, .75)
    p = [(W/2 + R*1.1*math.cos(a-w), H/2 + R*1.1*math.sin(a-w)), (W/2 + R*1.1*math.cos(a+w), H/2 + R*1.1*math.sin(a+w)), (W/2 + r0*math.cos(a), H/2 + r0*math.sin(a))]
    lin += f'<polygon points="{" ".join(f"{x:.0f},{y:.0f}" for x,y in p)}" fill="#fff"/>'

if V:
    T1 = 'top:560px;font-size:78px'; T2 = 'top:680px;font-size:96px'
else:
    T1 = 'top:330px;font-size:76px'; T2 = 'top:440px;font-size:108px'

html = f"""<!doctype html><html lang="es"><meta charset="utf-8"><title>Tercer Tiempo · Summer 2027</title><style>
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}
@font-face{{font-family:Marker;src:url(data:font/ttf;base64,{b(F/'PermanentMarker.ttf')})}}
html,body{{margin:0;background:#000}}
#v{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#e9a070}}
#v>*{{position:absolute}}
#fondo{{left:-10%;top:-10%;width:120%;height:120%;object-fit:cover;filter:blur(36px) brightness(.8) saturate(1.15)}}
#mundo{{left:0;top:0;width:{864*K}px;height:{1152*K}px;transform-origin:0 0;box-shadow:0 0 120px 30px rgba(40,10,30,.45)}}
#mundo>*{{position:absolute}}
#mundo>img{{left:0;top:0;width:{864*K}px;height:{1152*K}px}}
.bulb{{width:{32*K}px;height:{32*K}px;border-radius:50%;background:radial-gradient(closest-side,rgba(255,246,190,.95),rgba(255,214,120,.55) 35%,transparent);mix-blend-mode:screen;animation:blink 1.5s ease-in-out infinite alternate}}
.prox{{left:{185*K}px;top:{450*K}px;width:{500*K}px;height:{90*K}px;background:url({IMG}) -{185*K}px -{450*K}px/{864*K}px {1152*K}px;
  -webkit-mask:radial-gradient(closest-side,#000 82%,transparent);mask:radial-gradient(closest-side,#000 82%,transparent);transform-origin:50% 55%}}
.brillo{{left:{200*K}px;top:{25*K}px;width:{490*K}px;height:{345*K}px;overflow:hidden;-webkit-mask:radial-gradient(ellipse at 50% 45%,#000 55%,transparent 72%);mask:radial-gradient(ellipse at 50% 45%,#000 55%,transparent 72%)}}
.brillo i{{position:absolute;top:-20%;height:140%;width:{70*K}px;left:0;background:linear-gradient(90deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-18deg);mix-blend-mode:screen}}
.star{{opacity:0;filter:drop-shadow(0 0 {6*K}px #fff6c0)}}.star svg{{width:100%;height:100%}}
.gav{{left:0;top:0}}.gav svg{{width:100%}}
.bk{{border-radius:50%;filter:blur(8px);opacity:0;mix-blend-mode:screen;position:absolute;left:0;top:0}}
#bokeh{{left:0;top:0;width:{W}px;height:{H}px;pointer-events:none}}
.txt{{left:0;right:0;text-align:center;opacity:0}}
.t1{{{T1};font-family:Bungee;color:#fff;-webkit-text-stroke:4px #173a4d;paint-order:stroke fill;text-shadow:0 7px 0 #173a4d}}
.t1 span{{display:inline-block;opacity:0;margin:0 .14em}}
.t2{{{T2};font-family:Marker}}
.grad{{display:inline-block;background:linear-gradient(90deg,#ff4f9a,#ff8a4c 50%,#ffd23f);-webkit-background-clip:text;background-clip:text;color:transparent;-webkit-text-stroke:4px #3a1530;paint-order:stroke fill;filter:drop-shadow(0 7px 0 #3a1530)}}
.lado{{top:0;height:{H}px;width:{(W-864*H/1152)/2 if not V else 0:.0f}px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;font-family:Bungee;color:#fff;text-align:center;opacity:0}}
.lado b{{font-weight:400;font-size:30px;color:#ffd36b;letter-spacing:.12em;text-shadow:0 3px 0 #3a1530}}
.lado span{{font-size:52px;line-height:1.05;-webkit-text-stroke:3px #173a4d;paint-order:stroke fill;text-shadow:0 5px 0 #173a4d}}
#izq{{left:0}}#der{{right:0}}
#disp{{left:0;right:0;top:{1752 if V else 0}px;text-align:center;opacity:0;display:{'block' if V else 'none'}}}
#disp span{{display:inline-block;font:400 34px/1 Bungee;color:#fff3d6;background:rgba(23,58,77,.85);border:4px solid #ffd36b;border-radius:999px;padding:.6em 1.2em}}
.vel{{left:0;top:0;width:{W}px;height:{H}px;opacity:0}}
.wipe{{left:0;top:-20%;width:{W}px;height:140%;transform:translateX(-200%);background:linear-gradient(90deg,transparent 0 8%,#ffd23f 8% 30%,#ff8a4c 30% 52%,#ff4f9a 52% 74%,#173a4d 74% 92%,transparent 92%)}}
.flash{{left:0;top:0;width:{W}px;height:{H}px;background:#fff;opacity:0}}
.calido{{left:0;top:0;width:{W}px;height:{H}px;background:radial-gradient(ellipse at 50% 40%,rgba(255,200,120,.35),rgba(255,120,90,.25));mix-blend-mode:soft-light;opacity:0}}
.vig{{left:0;top:0;width:{W}px;height:{H}px;background:radial-gradient(ellipse at center,transparent 58%,rgba(20,5,30,.35))}}
#negro{{left:0;top:0;width:{W}px;height:{H}px;background:#000;opacity:0}}
@keyframes blink{{from{{opacity:.25}}to{{opacity:1}}}}
</style><div id="v">
<img id="fondo" src="{IMG}" alt="">
<div id="mundo"><img src="{IMG}" alt="Flyer Temporada Summer 2027 de Tercer Tiempo">{bulbs}<div class="prox" id="prox"></div><div class="brillo"><i id="sweep"></i></div>{stars}{gaviotas}</div>
<div id="bokeh">{bok}</div>
<div class="lado" id="izq"><b>DISPONIBLE EN</b><span>YOUTUBE<br>TWITCH<br>KICK</span></div>
<div class="lado" id="der"><b>TEMPORADA</b><span>SUMMER<br>2027</span></div>
<div id="disp"><span>Disponible en YouTube, Twitch y Kick</span></div>
<div class="calido" id="calido"></div>
<div class="txt t1" id="t1"><span>EL</span><span>VERANO</span><span>TIENE</span></div>
<div class="txt t2" id="t2"><span class="grad">UNA NUEVA HISTORIA.</span></div>
<svg class="vel" id="vel" viewBox="0 0 {W} {H}" aria-hidden="true">{lin}</svg>
<div class="vig"></div>
<div class="wipe" id="wipe"></div><div class="flash" id="flash"></div><div id="negro"></div>
</div>
<script>
const W={W},H={H},V={str(V).lower()},LOOP={str(LOOP).lower()},K={K};
const cl=x=>Math.max(0,Math.min(1,x)),sg=(t,a,b)=>cl((t-a)/(b-a));
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,eo=x=>1-Math.pow(1-x,3),lin=x=>x;
const bk=x=>{{const c=1.7,c3=c+1;return 1+c3*Math.pow(x-1,3)+c*Math.pow(x-1,2)}};
const $=id=>document.getElementById(id);
// cámara en coordenadas del flyer: [t0,t1,[cx,cy,z],[cx,cy,z],easing]; z = px de pantalla por px del flyer
const ZFULL=Math.min(W/864,H/1152);
const P=[[113,625],[255,645],[393,625],[503,628],[638,640],[737,628]];
const C=[],CUTS=[7,13],SH=[];
if(!LOOP){{
  C.push([0,7,V?[430,650,3.6]:[430,640,4.2],V?[432,640,2.2]:[432,640,2.5],io]);
  C.push([7,13,V?[432,600,1.75]:[432,690,2.25],V?[432,700,2.3]:[432,725,2.6],io]);
  const ORD=[['p',0],['d',[378,765,V?8:9]],['p',1],['p',2],['d',[540,772,V?7:8]],['p',3],['d',[432,925,V?3.2:4.6]],['p',4],['p',5]];
  ORD.forEach(([k,v],i)=>{{const t0=13+i*1.5;CUTS.push(t0);SH.push([t0,t0+1.5,k]);const s=i%2?-1:1;
    if(k=='p'){{const [x,y]=P[v],z=V?4.2:5.4,dy=V?130:45;C.push([t0,t0+1.5,[x-12*s,y+dy,z*1.15],[x+12*s,y+dy,z],eo]);}}
    else{{const [x,y,z]=v;C.push([t0,t0+1.5,[x+15*s,y,z*1.12],[x-15*s,y,z],eo]);}}}});
  C.push([26.5,29.8,C[C.length-1][3],[432,576,ZFULL],io]);
  C.push([29.8,38,[432,576,ZFULL],[432,560,ZFULL*1.05],lin]);
}}
function cam(t){{let cx=432,cy=576,z=ZFULL;
  if(LOOP){{z=ZFULL*(1.02+0.02*Math.sin(t/15*2*Math.PI));cy=576-6*Math.sin(t/15*2*Math.PI)}}
  else{{let s=C[0];for(const c of C)if(t>=c[0])s=c;const p=s[4](sg(t,s[0],s[1]));const a=s[2],b=s[3];
    z=Math.exp(Math.log(a[2])+(Math.log(b[2])-Math.log(a[2]))*p);cx=a[0]+(b[0]-a[0])*p;cy=a[1]+(b[1]-a[1])*p;
    const hw=W/2/z,hh=H/2/z; if(hw<=432)cx=Math.max(hw,Math.min(864-hw,cx)); if(hh<=576)cy=Math.max(hh,Math.min(1152-hh,cy));}}
  const m=z/K;$('mundo').style.transform=`translate(${{W/2-cx*z}}px,${{H/2-cy*z}}px) scale(${{m}})`;return z;}}
function render(t){{
  const z=cam(t);
  // desenfoque de la escena 1 (foco que se aclara al llegar a la barra)
  const bl=LOOP?0:30*(1-io(sg(t,5.6,7.0)));$('mundo').style.filter=bl>0.2?`blur(${{bl}}px) saturate(1.1)`:'';
  $('calido').style.opacity=LOOP?0:(1-sg(t,6.2,7.2));
  // bokeh: escena 1 y bandas laterales en el cierre / loop
  const bo=LOOP?0.55:Math.max(1-sg(t,6.4,7.0),sg(t,29,30.5)*0.5);
  document.querySelectorAll('.bk').forEach(e=>{{const x=+e.dataset.x,y=+e.dataset.y,v=+e.dataset.v,p=+e.dataset.p;
    const per=LOOP?15:38;const yy=((y-t*v*(LOOP?2:1)*(H/per)/20)%H+H)%H;e.style.transform=`translate(${{x+Math.sin(t/per*6.283+p)*30}}px,${{yy}}px)`;
    e.style.opacity=bo*(0.35+0.3*Math.sin(t/(LOOP?15:38)*6.283*3+p))}});
  // textos de apertura
  if(!LOOP){{[...$('t1').children].forEach((s,i)=>{{const p=sg(t,1.8+i*0.3,2.1+i*0.3);s.style.opacity=p;s.style.transform=`translateY(${{(1-eo(p))*40}}px)`}});
    const o1=1-sg(t,6.2,6.7);$('t1').style.opacity=o1;$('t2').style.opacity=sg(t,3.0,3.2)*o1;
    const p2=sg(t,3.0,3.6);$('t2').style.transform=`scale(${{(0.3+0.7*bk(p2))*(1+0.2*sg(t,6.2,6.7))}}) rotate(${{-3+3*(1-p2)}}deg)`;
    $('t1').style.transform=`scale(${{1+0.2*sg(t,6.2,6.7)}})`;}}
  // líneas de velocidad al entrar cada primer plano
  let pv=0;for(const [a,b,k] of SH)if(t>=a&&t<b&&k=='p')pv=1-sg(t-a,0,0.45);$('vel').style.opacity=pv*0.5;
  // barridos de color y destellos
  let wx=-200;for(const c of CUTS)if(t>c-0.2&&t<c+0.2)wx=-130+260*sg(t,c-0.2,c+0.2);
  $('wipe').style.transform=`translateX(${{wx}}%)`;
  $('flash').style.opacity=LOOP?0:Math.max(0,1-Math.abs(t-7)/0.25)*0.85;
  // brillo que cruza el logo
  const sw=LOOP?[2,9.5]:[28.6,33.2];let sx=-30;for(const a of sw)if(t>=a&&t<a+1.1)sx=-30+150*io(sg(t,a,a+1.1));
  $('sweep').style.left=sx+'%';
  // destellos
  const so=LOOP?1:sg(t,28.4,29.2);
  document.querySelectorAll('.star').forEach(e=>{{const i=+e.dataset.i;const ph=Math.sin((t*(LOOP?6.283*4/15:2.6))+i*1.7);
    e.style.opacity=so*Math.max(0,ph);e.style.transform=`scale(${{0.4+0.6*Math.max(0,ph)}}) rotate(${{t*40+i*30}}deg)`}});
  // PRÓXIMAMENTE late
  const pa=LOOP?1:sg(t,31,31.6);const pu=Math.max(0,Math.sin(t*(LOOP?6.283*10/15:5.2)));
  $('prox').style.transform=`scale(${{1+0.045*pa*pu}}) rotate(${{-1.2*pa*pu}}deg)`;
  // gaviotas
  document.querySelectorAll('.gav').forEach(e=>{{const i=+e.dataset.i,per=LOOP?15:19;const u=(((t+i*per/3)/per)%1);
    const x=(-40+u*950)*K,y=(150+i*55+Math.sin(u*12+i)*12)*K;e.style.transform=`translate(${{x}}px,${{y}}px) scaleY(${{0.8+0.2*Math.sin(t*9+i)}})`}});
  // bandas del cierre
  const lo=LOOP?1:sg(t,30.3,31.3);['izq','der'].forEach((id,i)=>{{const e=$(id);e.style.opacity=V?0:lo;e.style.transform=`translateY(${{(1-eo(lo))*40}}px)`}});
  if(V){{const d=sg(t,31.5,32.2);$('disp').style.opacity=d;$('disp').style.transform=`translateY(${{(1-bk(d))*60}}px)`}}
  $('negro').style.opacity=LOOP?0:sg(t,37.4,38);
}}
window.setT=t=>{{document.getAnimations().forEach(a=>{{a.pause();a.currentTime=t*1000}});render(t)}};
setT(0);
</script></html>"""
(AQUI / f'_t2_{MODO}.html').write_text(html, encoding='utf-8')
print('ok', MODO, W, H, DUR)
