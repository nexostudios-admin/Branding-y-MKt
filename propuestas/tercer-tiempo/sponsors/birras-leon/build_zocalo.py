"""Zócalo de sponsor Birras León para Tercer Tiempo. Uso: python3 build_zocalo.py <carpeta_fuentes>"""
import base64, pathlib, sys
AQUI = pathlib.Path(__file__).parent
F = pathlib.Path(sys.argv[1])
b = lambda p: base64.b64encode(pathlib.Path(p).read_bytes()).decode()
TT = AQUI.parents[1] / 'prospeccion' / 'img' / 'tt-logo.png'
css = f"""@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b(F/'Anton.ttf')})}}
@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b(F/'Bungee.ttf')})}}"""
html = f"""<!doctype html><meta charset="utf-8"><style>{css}
html,body{{margin:0;background:transparent}}
.f{{position:relative;width:1920px;height:1080px;overflow:hidden}}
.z{{position:absolute;left:84px;bottom:78px;display:flex;align-items:stretch;filter:drop-shadow(0 10px 24px rgba(0,0,0,.55))}}
.tab{{position:absolute;left:22px;top:-34px;height:34px;padding:0 18px;display:flex;align-items:center;background:#3ff02a;color:#06140a;font:400 19px/1 Bungee;letter-spacing:.06em;clip-path:polygon(0 0,100% 0,calc(100% - 14px) 100%,0 100%)}}
.strip{{width:12px;background:linear-gradient(#b8ff3c,#21b33a)}}
.p{{display:flex;align-items:center;gap:34px;height:150px;padding:0 40px 0 18px;background:linear-gradient(100deg,rgba(18,18,18,.96),rgba(30,30,30,.94));border-top:2px solid rgba(255,255,255,.08)}}
.plate{{background:#fff;border-radius:14px;padding:8px 14px;display:flex;align-items:center;box-shadow:inset 0 0 0 3px #e8301c}}
.logo{{height:114px}}
.sep{{width:3px;height:92px;background:#e8301c;border-radius:2px}}
.t{{display:flex;flex-direction:column;gap:6px;color:#fff}}
.t .a{{font:400 50px/1 Anton;letter-spacing:.01em;display:flex;align-items:center;gap:14px}}
.t .a svg{{height:40px}}
.t .b{{font:400 30px/1 Anton;letter-spacing:.06em;color:#cfcfcf;text-transform:uppercase;padding-left:46px}}
.tt{{display:flex;align-items:center;padding:0 22px;background:#0b0f0c;border-left:2px solid rgba(63,240,42,.35)}}
.tt img{{height:112px}}
</style><div class="f"><div class="z"><div class="tab">SPONSOR DE TERCER TIEMPO</div><div class="strip"></div>
<div class="p"><div class="plate"><img class="logo" src="data:image/png;base64,{b(AQUI/'birras-leon-logo-rojo.png')}" alt="Birras León"></div><div class="sep"></div>
<div class="t"><div class="a"><svg viewBox="0 0 24 24"><rect x="2" y="2" width="20" height="20" rx="6" fill="none" stroke="#3ff02a" stroke-width="2.4"/><circle cx="12" cy="12" r="4.6" fill="none" stroke="#3ff02a" stroke-width="2.4"/><circle cx="17.6" cy="6.4" r="1.5" fill="#3ff02a"/></svg>@birrasleon</div><div class="b">Venta de bebidas · Flores, CABA</div></div></div>
<div class="tt"><img src="data:image/png;base64,{b(TT)}" alt="Tercer Tiempo"></div></div></div>"""
(AQUI / '_zocalo.html').write_text(html, encoding='utf-8')
