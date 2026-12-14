"""Piezas de cierre de Tercer Tiempo: zócalo de despedida, placa de créditos y créditos en movimiento.
Uso: python3 build_cierre.py <carpeta_fuentes>  -> escribe _zocalo.html, _creditos.html, _rodante.html"""
import base64, pathlib, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
IMG = AQUI.parent / 'prospeccion' / 'img'
TT, NEXO = b(IMG / 'tt-logo.png'), b(IMG / 'nexo.png')
FONTS = f"""@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b(F/'Anton.ttf')})}}
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}"""
PROX = {'fecha': 'Domingo 20/12', 'hora': '21 h', 'que': 'Especial de Navidad'}

CREDITOS = [
    ('Conducción', ['Fede Aguirre']),
    ('Co-conducción', ['Guido Arellano']),
    ('Panelistas', ['Nico Lahargou', 'Diego Ojeda', 'Juan Carnez', 'Ezequiel Papagol']),
    ('Producción general', ['Fabricio Ortega']),
    ('Producción ejecutiva', ['Nexo Studios', 'Staff de Tercer Tiempo']),
    ('Operación técnica', ['Néstor "El Mago"']),
    ('Asistente de operación técnica', ['Ciro Silva']),
    ('Sonido', ['Larry']),
    ('Community manager', ['Mica Liporacci']),
]
FONDO = """background:radial-gradient(60% 70% at 15% 10%,rgba(63,240,42,.18),transparent 60%),radial-gradient(50% 60% at 90% 95%,rgba(33,179,58,.22),transparent 60%),#05070a"""
PUNTOS = """radial-gradient(circle,rgba(255,255,255,.06) 1.5px,transparent 2px) 0 0/18px 18px"""

# ---------- zócalo de despedida ----------
CAL = f'<svg class="cal" viewBox="0 0 100 100"><rect x="6" y="14" width="88" height="80" rx="12" fill="#fff"/><rect x="6" y="14" width="88" height="26" rx="12" fill="#3ff02a"/><rect x="6" y="30" width="88" height="10" fill="#3ff02a"/><rect x="24" y="4" width="10" height="20" rx="4" fill="#05070a"/><rect x="66" y="4" width="10" height="20" rx="4" fill="#05070a"/><text x="50" y="35" text-anchor="middle" font-family="Bungee" font-size="16" fill="#06140a">DIC</text><text x="50" y="84" text-anchor="middle" font-family="Anton" font-size="46" fill="#05070a">20</text></svg>'
zocalo = f"""<!doctype html><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0;background:transparent}}
.f{{position:relative;width:1920px;height:1080px;overflow:hidden}}
.z{{position:absolute;left:84px;bottom:78px;display:flex;align-items:stretch;filter:drop-shadow(0 10px 24px rgba(0,0,0,.55))}}
.tab{{position:absolute;left:22px;top:-34px;height:34px;padding:0 18px;display:flex;align-items:center;background:#3ff02a;color:#06140a;font:400 19px/1 Bungee;letter-spacing:.06em;clip-path:polygon(0 0,100% 0,calc(100% - 14px) 100%,0 100%)}}
.strip{{width:12px;background:linear-gradient(#b8ff3c,#21b33a)}}
.p{{display:flex;align-items:center;gap:30px;height:150px;padding:0 46px 0 28px;background:linear-gradient(100deg,rgba(18,18,18,.96),rgba(30,30,30,.94))}}
.cal{{height:108px;transform:rotate(-6deg);filter:drop-shadow(0 6px 0 rgba(0,0,0,.45))}}
.t{{display:flex;flex-direction:column;gap:8px;color:#fff}}
.t .a{{font:400 58px/1 Anton;text-transform:uppercase}}
.t .a em{{font-style:normal;color:#b8ff3c}}
.t .b{{font:400 30px/1 Anton;letter-spacing:.06em;color:#d6d6d6;text-transform:uppercase}}
.t .b span{{color:#3ff02a}}
.tt{{display:flex;align-items:center;padding:0 22px;background:#0b0f0c;border-left:2px solid rgba(63,240,42,.35)}}
.tt img{{height:112px}}
</style><div class="f"><div class="z"><div class="tab">¡GRACIAS POR ACOMPAÑARNOS!</div><div class="strip"></div>
<div class="p">{CAL}<div class="t"><div class="a">Los esperamos <em>el domingo que viene</em></div>
<div class="b"><span>{PROX['fecha']} · {PROX['hora']}</span> · {PROX['que']} · YouTube</div></div></div>
<div class="tt"><img src="data:image/png;base64,{TT}" alt="Tercer Tiempo"></div></div></div>"""

# ---------- placa de créditos ----------
def bloque(rol, nombres, cls=''):
    return f'<div class="c {cls}"><div class="r">{rol}</div>' + ''.join(f'<div class="n">{n}</div>' for n in nombres) + '</div>'
cond = bloque(*CREDITOS[0]) + bloque(*CREDITOS[1])
pan = '<div class="c pan"><div class="r">Panelistas</div><div class="row">' + ''.join(f'<div class="n">{n}</div>' for n in CREDITOS[2][1]) + '</div></div>'
staff = ''.join(bloque(r, n) for r, n in CREDITOS[3:])
creditos = f"""<!doctype html><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0}}
.f{{position:relative;width:1920px;height:1080px;overflow:hidden;{FONDO};color:#fff;font-family:Anton}}
.f::before{{content:"";position:absolute;inset:0;background:{PUNTOS}}}
.f>*{{position:relative}}
.top{{display:flex;justify-content:center;padding-top:40px}}
.top img{{height:230px}}
.k{{text-align:center;font:400 24px/1 Bungee;letter-spacing:.3em;color:#3ff02a;margin:12px 0 44px}}
.c{{text-align:center}}
.r{{font:400 20px/1 Bungee;letter-spacing:.14em;color:#3ff02a;text-transform:uppercase;margin-bottom:10px}}
.n{{font-size:38px;line-height:1.12;text-transform:uppercase;letter-spacing:.02em}}
.duo{{display:flex;justify-content:center;gap:140px}}
.duo .n{{font-size:66px}}
.pan{{margin:40px 0 44px}}
.pan .row{{display:flex;justify-content:center;gap:54px}}
.pan .n{{font-size:52px}}
.line{{width:1200px;height:2px;margin:0 auto 44px;background:linear-gradient(90deg,transparent,#3ff02a,transparent)}}
.staff{{display:grid;grid-template-columns:repeat(3,480px);justify-content:center;row-gap:40px;column-gap:40px}}
.staff .n{{font-size:40px}}
.foot{{position:absolute;left:0;right:0;bottom:30px;display:flex;justify-content:center;align-items:center;gap:24px;font:400 20px/1 Bungee;letter-spacing:.12em;color:#9aa49c}}
.foot img{{height:44px}}
</style><div class="f"><div class="top"><img src="data:image/png;base64,{TT}" alt="Tercer Tiempo"></div><div class="k">CRÉDITOS</div>
<div class="duo">{cond}</div>{pan}<div class="line"></div><div class="staff">{staff}</div>
<div class="foot">UNA PRODUCCIÓN DE <img src="data:image/png;base64,{NEXO}" alt="Nexo Studios"> Y TERCER TIEMPO</div></div>"""

# ---------- créditos en movimiento (se controla con window.setT(segundos)) ----------
items = ''.join(f'<div class="c"><div class="r">{r}</div>' + ''.join(f'<div class="n">{n}</div>' for n in ns) + '</div>' for r, ns in CREDITOS)
rodante = f"""<!doctype html><meta charset="utf-8"><style>{FONTS}
html,body{{margin:0}}
.f{{position:relative;width:1920px;height:1080px;overflow:hidden;{FONDO};color:#fff;font-family:Anton}}
.f::before{{content:"";position:absolute;inset:0;background:{PUNTOS}}}
.col{{position:absolute;left:0;right:0;top:0;display:flex;flex-direction:column;align-items:center;gap:54px;will-change:transform}}
.col img.tt{{height:300px}}
.c{{text-align:center}}
.r{{font:400 24px/1 Bungee;letter-spacing:.16em;color:#3ff02a;text-transform:uppercase;margin-bottom:14px}}
.n{{font-size:64px;line-height:1.1;text-transform:uppercase;letter-spacing:.02em}}
.nexo{{display:flex;flex-direction:column;align-items:center;gap:18px;font:400 22px/1 Bungee;letter-spacing:.2em;color:#9aa49c}}
.nexo img{{height:80px}}
.fin{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:28px;opacity:0}}
.fin img{{height:330px}}
.fin .a{{font-size:78px;text-transform:uppercase;text-align:center;line-height:1.05}}
.fin .a em{{font-style:normal;color:#b8ff3c}}
.fin .b{{font:400 30px/1 Bungee;letter-spacing:.1em;color:#3ff02a}}
.fade{{position:absolute;left:0;right:0;height:160px;pointer-events:none}}
.fade.t{{top:0;background:linear-gradient(#05070a,transparent)}}.fade.b{{bottom:0;background:linear-gradient(transparent,#05070a)}}
</style><div class="f"><div class="col" id="col"><img class="tt" src="data:image/png;base64,{TT}" alt="Tercer Tiempo">{items}
<div class="nexo">UNA PRODUCCIÓN DE<img src="data:image/png;base64,{NEXO}" alt="Nexo Studios"></div></div>
<div class="fade t"></div><div class="fade b"></div>
<div class="fin" id="fin"><img src="data:image/png;base64,{TT}" alt="Tercer Tiempo"><div class="a">¡Gracias por acompañarnos!<br><em>Los esperamos el domingo que viene</em></div><div class="b">{PROX['fecha'].upper()} · {PROX['hora'].upper()} · {PROX['que'].upper()}</div></div></div>
<script>
const col=document.getElementById('col'),fin=document.getElementById('fin');
const SCROLL=22, H=()=>col.scrollHeight;
window.DUR=SCROLL+6;
window.setT=t=>{{const y=1080-(1080+H())*Math.min(1,t/SCROLL);col.style.transform='translateY('+y+'px)';
 const f=Math.max(0,Math.min(1,(t-SCROLL+.6)/1));fin.style.opacity=f;fin.style.transform='scale('+(0.94+0.06*f)+')'}};
setT(0);
</script>"""
for nombre, h in [('_zocalo.html', zocalo), ('_creditos.html', creditos), ('_rodante.html', rodante)]:
    (AQUI / nombre).write_text(h, encoding='utf-8')
print('ok')
