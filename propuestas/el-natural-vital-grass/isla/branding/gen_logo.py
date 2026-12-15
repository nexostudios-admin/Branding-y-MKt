#!/usr/bin/env python3
"""Logo de La Isla del Natural: versiones en SVG puro, lámina de diseño (PDF vertical 1080×1920) y vec.json
para exportar cada versión a PDF/SVG vectorial (vec.js + pdftocairo, con el texto convertido en curvas)."""
import json, pathlib
from gen_isla import C, iso, ondas, sello, CSS

AQUI = pathlib.Path(__file__).parent


def monograma(fg, cx=500, y=40, h=300, mound=True):
    """Brote (isotipo El Natural) + isla + río. Devuelve elementos SVG (sin <svg>)."""
    w = h * 0.8
    s = iso(fg, cx, y, h)
    by = y + h * 0.985
    s += f'<path d="M{cx - w * .52:.1f} {by + 6:.1f} Q{cx} {by - 34:.1f} {cx + w * .52:.1f} {by + 6:.1f}" fill="none" stroke="{fg}" stroke-width="{h * .03:.1f}" stroke-linecap="round"/>' if mound else ""
    s += ondas(cx, by + h * .17, w * 1.18, fg, n=3, gap=h * .1, amp=h * .032, per=h * .2, sw=h * .026, decre=.22)
    return s


def principal(f_iso, f_script, f_caps, guias=False):
    vb = "0 0 1000 1080"
    s = monograma(f_iso, 500, 30, 300)
    s += f'<text x="500" y="735" text-anchor="middle" font-family="Allura" font-size="270" fill="{f_script}">La Isla</text>'
    s += f'<text x="511" y="850" text-anchor="middle" font-family="Cormorant" font-weight="700" font-size="70" letter-spacing="22" fill="{f_caps}">DEL NATURAL</text>'
    s += ondas(500, 915, 360, f_caps, n=2, gap=28, amp=9, per=58, sw=6.5, decre=.3)
    return vb, s


def horizontal(f_iso, f_script, f_caps):
    vb = "0 0 1500 470"
    s = monograma(f_iso, 190, 40, 300)
    s += f'<rect x="398" y="70" width="4" height="330" fill="{f_caps}" opacity=".35"/>'
    s += f'<text x="460" y="250" font-family="Allura" font-size="230" fill="{f_script}">La Isla</text>'
    s += f'<text x="468" y="345" font-family="Cormorant" font-weight="700" font-size="62" letter-spacing="19" fill="{f_caps}">DEL NATURAL</text>'
    s += ondas(460 + 160, 395, 320, f_caps, n=2, gap=26, amp=8, per=54, sw=6, decre=.3)
    return vb, s


def mono(f):
    return "0 0 1000 1000", monograma(f, 500, 150, 520)


def sello_svg(bg, fg, ic, txt=True):
    inner = sello(bg, fg, iso_col=ic, txt=txt)
    inner = inner[inner.index(">") + 1: inner.rindex("</svg>")]
    return "0 0 1000 1000", inner


def svg(vb_s, w=None, h=None, style=""):
    vb, s = vb_s
    a = f' width="{w}"' if w else ""
    a += f' height="{h}"' if h else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{a} style="display:block;overflow:visible;{style}">{s}</svg>'


COLORES = {
    "color": (C["bosque"], C["rio"], C["rio"]),
    "crema": (C["junco"], C["junco"], C["marfil"]),
    "rio": (C["rio"], C["rio"], C["rio"]),
    "bosque": (C["bosque"], C["bosque"], C["bosque"]),
    "blanco": ("#FFFFFF",) * 3,
    "negro": ("#111111",) * 3,
}
VEC = []
for n, (a, b, c) in COLORES.items():
    VEC.append((f"principal-{n}", principal(a, b, c)))
    VEC.append((f"horizontal-{n}", horizontal(a, b, c)))
    VEC.append((f"monograma-{n}", mono(a)))
for n, (bg, fg, ic) in {"rio": (C["rio"], C["junco"], C["junco"]), "bosque": (C["bosque"], C["junco"], C["junco"]),
                        "marfil": (C["marfil"], C["rio"], C["bosque"]), "atardecer": (C["atardecer"], C["marfil"], C["marfil"])}.items():
    VEC.append((f"sello-{n}", sello_svg(bg, fg, ic)))
json.dump([{"nombre": n, "vb": vb, "svg": s} for n, (vb, s) in VEC], open(AQUI / "vec.json", "w"))

# ------------------------------------------------------------ lámina (1080×1920)
def guias():
    """Construcción del logo principal sobre la grilla de 1000×1080."""
    g = []
    col = C["atardecer"]
    g.append(f'<line x1="500" y1="-10" x2="500" y2="1000" stroke="{col}" stroke-width="2" stroke-dasharray="8 8"/>')
    for y, t in [(30, "tope del brote"), (326, "isla"), (735, "base de la firma"), (850, "base de DEL NATURAL")]:
        g.append(f'<line x1="40" y1="{y}" x2="960" y2="{y}" stroke="{col}" stroke-width="1.6" opacity=".7"/>'
                 f'<text x="968" y="{y + 7}" font-family="Montserrat" font-size="22" fill="{col}">{t}</text>')
    g.append(f'<circle cx="500" cy="180" r="150" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="4 6"/>')
    g.append(f'<rect x="60" y="-30" width="880" height="1010" fill="none" stroke="{col}" stroke-width="2" stroke-dasharray="14 10"/>')
    g.append(f'<text x="70" y="-42" font-family="Montserrat" font-size="22" fill="{col}">área de resguardo = x</text>')
    g.append(f'<line x1="0" y1="800" x2="60" y2="800" stroke="{col}" stroke-width="2"/><text x="14" y="790" font-family="Montserrat" font-weight="600" font-size="26" fill="{col}">x</text>')
    return "".join(g)


def pag(bg, fg, inner, n):
    pie = f'''<div style="position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;font-family:Montserrat;font-size:20px;color:{fg};opacity:.7;border-top:1.5px solid currentColor;padding-top:18px"><span>La Isla del Natural · Diseño de logo · Nexo Social Media</span><span>{n:02d}</span></div>'''
    return f'<section class="h" style="background:{bg};color:{fg}">{inner}{pie}</section>'


def t(txt, s=28, extra=""):
    return f'<p style="font-family:Montserrat;font-size:{s}px;line-height:1.5;margin:0 0 18px;{extra}">{txt}</p>'


def h2(txt, s=78):
    return f'<h2 style="font-family:Cormorant;font-weight:600;font-size:{s}px;line-height:1.02;margin:0 0 26px">{txt}</h2>'


cap = lambda x, col=C["atardecer"]: f'<div style="font-family:Montserrat;font-weight:600;font-size:24px;color:{col};margin-bottom:16px">{x}</div>'

partes = [
    ("El brote", "El isotipo de El Natural, sin cambios. Es la casa madre y lo que se cultiva.", f'<svg viewBox="0 0 400 400" width="150" height="150">{iso(C["bosque"], 200, 20, 360)}</svg>'),
    ("La isla", "Una curva de tierra donde el brote echa raíz: el lugar que se construye.", f'<svg viewBox="0 0 400 140" width="170" height="70"><path d="M40 110 Q200 20 360 110" fill="none" stroke="{C["bosque"]}" stroke-width="14" stroke-linecap="round"/></svg>'),
    ("El río", "Tres ondas que se acortan: el Delta, el viaje en lancha y el ritmo del agua.", f'<svg viewBox="0 0 400 160" width="170" height="70">{ondas(200, 40, 340, C["rio"], n=3, gap=38, amp=12, per=64, sw=11)}</svg>'),
    ("La firma", "“La Isla” en Allura, la misma letra de Vital Grass. “DEL NATURAL” en Cormorant, como El Natural.", f'<div style="font-family:Allura;font-size:76px;line-height:.8;white-space:nowrap;color:{C["rio"]}">La Isla</div>'),
]

PAGS = [
    pag(C["rio"], C["marfil"], f'''
      <svg width="1080" height="1920" style="position:absolute;inset:0">{"".join(ondas(540, 1500 + i * 56, 1300, C["rio2"], n=1, amp=12, per=90, sw=10) for i in range(6))}</svg>
      <div style="position:absolute;left:80px;top:90px">{cap("Diseño de logo", C["junco"])}</div>
      <div style="position:absolute;left:140px;right:140px;top:300px">{svg(principal(C["junco"], C["junco"], C["marfil"]))}</div>
      <div style="position:absolute;left:80px;right:80px;top:1300px;text-align:center;font-family:Montserrat;font-size:30px;line-height:1.5;color:{C["marfil"]}">El logo de la nueva unidad de El Natural:<br>la isla del Delta de Tigre, sus encuentros, el Stream y las mentorías.</div>''', 1),
    pag(C["marfil"], C["tinta"], f'''
      <div style="position:absolute;left:80px;right:80px;top:110px">{cap("Concepto")}{h2("Un brote que echa raíz en una isla")}
      {t("El logo cuenta la idea en un solo gesto: lo que crece en El Natural encuentra un lugar propio en el río. Tiene cuatro partes, todas tomadas del sistema que ya existe.", 30)}
      <div style="margin-top:40px">{"".join(f'<div style="display:grid;grid-template-columns:200px 1fr;gap:40px;align-items:center;padding:30px 0;border-top:1.5px solid rgba(18,63,43,.18)"><div style="display:grid;place-items:center;min-height:150px">{ic}</div><div><div style="font-family:Cormorant;font-weight:700;font-size:50px;line-height:1;color:{C["rio"]}">{n}</div>{t(d, 27, "margin-top:10px")}</div></div>' for n, d, ic in partes)}</div>
      <div style="margin-top:20px;background:{C["rio"]};color:{C["marfil"]};border-radius:28px;padding:34px 40px;display:grid;grid-template-columns:auto 1fr;gap:40px;align-items:center">
        {svg(mono(C["junco"]), 170, 170)}{t("Juntas forman el monograma. Funciona solo, aun en tamaños chicos: foto de perfil, sticker, bordado o marca de agua.", 27, "margin:0")}</div></div>''', 2),
    pag(C["crudo"], C["tinta"], f'''
      <div style="position:absolute;left:80px;right:80px;top:110px">{cap("Construcción")}{h2("Proporciones y resguardo")}
      {t("Todo se alinea sobre un eje central. La unidad <b>x</b> es la altura de “DEL NATURAL”. Alrededor del logo queda libre, como mínimo, 1 x.", 29)}</div>
      <div style="position:absolute;left:150px;right:190px;top:560px">{svg((principal(C["bosque"], C["rio"], C["rio"])[0], principal(C["bosque"], C["rio"], C["rio"])[1] + guias()))}</div>
      <div style="position:absolute;left:80px;right:80px;top:1580px;display:grid;grid-template-columns:repeat(3,1fr);gap:30px">
        <div style="border-top:3px solid {C["rio"]};padding-top:16px"><b style="font-family:Cormorant;font-size:44px;color:{C["rio"]}">120 px</b>{t("ancho mínimo del logo principal · 30 mm impreso", 22)}</div>
        <div style="border-top:3px solid {C["rio"]};padding-top:16px"><b style="font-family:Cormorant;font-size:44px;color:{C["rio"]}">24 px</b>{t("ancho mínimo del monograma · 10 mm impreso", 22)}</div>
        <div style="border-top:3px solid {C["rio"]};padding-top:16px"><b style="font-family:Cormorant;font-size:44px;color:{C["rio"]}">1 x</b>{t("resguardo libre en los cuatro lados", 22)}</div></div>''', 3),
    pag(C["marfil"], C["tinta"], f'''
      <div style="position:absolute;left:80px;right:80px;top:110px">{cap("Versiones")}{h2("Cuatro formas, un mismo logo")}
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:20px">
        <div class="tl" style="background:{C["crudo"]};border:2px solid #e2dccb;height:560px">{svg(principal(C["bosque"], C["rio"], C["rio"]), 380)}<div class="lb">Principal · portadas y piezas verticales</div></div>
        <div class="tl" style="background:{C["rio"]};height:560px">{svg(sello_svg(C["rio"], C["junco"], C["junco"]), 420)}<div class="lb" style="color:{C["marfil"]}">Sello · perfil, stickers y eventos</div></div>
        <div class="tl" style="background:{C["bosque"]};height:300px">{svg(horizontal(C["junco"], C["junco"], C["marfil"]), 400)}<div class="lb" style="color:{C["marfil"]}">Horizontal · banners y firmas</div></div>
        <div class="tl" style="background:{C["junco"]};height:300px">{svg(mono(C["rio"]), 210)}<div class="lb">Monograma · tamaños chicos</div></div></div>
      {cap("Una tinta", C["rio"]).replace("margin-bottom:16px", "margin:44px 0 16px")}
      <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:18px">
        {"".join(f'<div class="tl" style="background:{bg};height:250px;{"border:2px solid #e2dccb;" if bg in ("#FFFFFF", C["marfil"]) else ""}">{svg(mono(fg), 150)}</div>' for bg, fg in [("#FFFFFF", C["rio"]), (C["rio"], "#FFFFFF"), (C["atardecer"], C["marfil"]), ("#FFFFFF", "#111111")])}</div>
      {t("Para bordado, grabado láser, sellos y estampa en una sola tinta se usan las versiones planas, sin degradés.", 24, "margin-top:26px")}</div>''', 4),
    pag(C["crudo"], C["tinta"], f'''
      <div style="position:absolute;left:80px;right:80px;top:110px">{cap("Aplicaciones")}{h2("Así se ve en la isla y en las redes")}
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:20px">
        <div class="tl" style="background:#fff;border:2px solid #e2dccb;height:420px;flex-direction:column;gap:20px">
          <div style="width:230px;height:230px;border-radius:50%;background:{C["rio"]};display:grid;place-items:center;box-shadow:0 0 0 6px #fff,0 0 0 10px #d62976">{svg(sello_svg(C["rio"], C["junco"], C["junco"], txt=False), 230)}</div>
          <div style="font-family:Montserrat;font-weight:700;font-size:26px">laisladelnatural</div><div class="lb">Foto de perfil</div></div>
        <div class="tl" style="background:{C["marfil"]};height:420px">
          <div style="filter:drop-shadow(0 14px 22px rgba(0,0,0,.25));transform:rotate(-8deg)"><div style="border-radius:50%;background:#fff;padding:12px">{svg(sello_svg(C["atardecer"], C["marfil"], C["marfil"]), 330)}</div></div><div class="lb">Sticker troquelado</div></div>
        <div class="tl" style="grid-column:span 2;height:470px;background:linear-gradient(180deg,#bcd3d6,#e9efe6 60%,#7d8f6e 60%,#5d6f50)">
          <div style="position:absolute;left:50%;top:330px;width:22px;height:200px;margin-left:-300px;background:#5a3f22"></div>
          <div style="position:absolute;left:50%;top:330px;width:22px;height:200px;margin-left:278px;background:#5a3f22"></div>
          <div style="position:relative;width:720px;height:260px;border-radius:14px;background:repeating-linear-gradient(180deg,#8a6236 0 50px,#7a552d 50px 52px),#8a6236;box-shadow:0 18px 30px rgba(0,0,0,.3);display:grid;place-items:center;margin-top:-40px">
            {svg(horizontal("#2b1a0c", "#2b1a0c", "#2b1a0c"), 600, style="opacity:.82;mix-blend-mode:multiply")}</div>
          <div class="lb">Cartel de madera en el muelle · logo horizontal grabado</div></div>
        <div class="tl" style="background:{C["bosque"]};height:400px">
          <div style="width:330px;height:330px;border-radius:24px;background:{C["junco"]};display:grid;place-items:center;box-shadow:0 14px 26px rgba(0,0,0,.3)">{svg(principal(C["rio"], C["rio"], C["rio"]), 230)}</div><div class="lb" style="color:{C["marfil"]}">Bolsa del kit de mentorías</div></div>
        <div class="tl" style="background:{C["rio"]};height:400px;flex-direction:column">
          <div style="display:inline-flex;align-items:center;gap:12px;background:{C["atardecer"]};color:#fff;font-family:Montserrat;font-weight:700;font-size:22px;letter-spacing:.18em;padding:10px 22px;border-radius:40px"><span style="width:14px;height:14px;border-radius:50%;background:#fff"></span>EN VIVO</div>
          <div style="font-family:Allura;font-size:130px;line-height:.9;color:{C["junco"]};margin-top:20px">Stream</div><div style="font-family:Cormorant;font-weight:700;font-size:54px;color:{C["marfil"]}">desde la Isla</div><div class="lb" style="color:{C["marfil"]}">Placa del programa</div></div></div>
      {t("Las aplicaciones son ilustrativas: muestran cómo se comporta el logo. Los materiales y medidas finales se definen con cada proveedor.", 22, "margin-top:24px;opacity:.75")}</div>''', 5),
]

LCSS = CSS + '''
@page{size:1080px 1920px;margin:0}
body{background:#fff}
.h{width:1080px;height:1920px;position:relative;overflow:hidden;break-after:page}
.h:last-child{break-after:auto}
.tl{position:relative;border-radius:24px;display:flex;align-items:center;justify-content:center;overflow:hidden}
.lb{position:absolute;left:22px;bottom:16px;font-family:Montserrat;font-weight:600;font-size:19px;color:#1E4D4F}
'''
(AQUI / "logo.html").write_text(
    f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>La Isla del Natural · Diseño de logo</title><style>{LCSS}</style></head>'
    f'<body data-pdf="00 Manual/Diseno_de_logo_La_Isla_del_Natural.pdf">{"".join(PAGS)}</body></html>')
print(len(VEC), "versiones ·", len(PAGS), "páginas")
