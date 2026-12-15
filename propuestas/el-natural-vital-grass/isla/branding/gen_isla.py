#!/usr/bin/env python3
"""La Isla del Natural · sistema de marca y piezas de Instagram.

Genera piezas.html (logos, perfil, destacados, posteos, historias, stream) y copys.txt.
Cada <section class="p"> lleva data-out (ruta de salida relativa a out/) y su tamaño;
render.js la exporta a PNG. Después se genera manual.html con las piezas ya renderizadas.

Concepto: "bitácora de río". La Isla es hija de El Natural: comparte isotipo y tipografías,
y suma color propio (Río y Atardecer), el sello circular y las ondas del río como elemento gráfico.
"""
import re, math, json, pathlib

AQUI = pathlib.Path(__file__).parent
FONTS = "../../manual/fonts"
IMG = "../img"          # fotos de la isla (de la ficha: reemplazar por propias antes de publicar)
SITIO = "../../sitio/img"

C = dict(rio="#1E4D4F", rio2="#163B3D", bosque="#123F2B", junco="#EBD091", atardecer="#D9783F",
         marfil="#F4EFDF", crudo="#FBF8F0", brote="#88C34A", tinta="#1B2B26")

# Isotipo vectorizado (potrace, fill=currentColor)
_iso = (AQUI.parent.parent / "impresion/vec/isotipo.svg").read_text()
ISO_VB = re.search(r'viewBox="([^"]+)"', _iso).group(1)
ISO_G = re.search(r"(<g .*</g>)", _iso, re.S).group(1)


def iso(color, x, y, h):
    """Isotipo vectorial de alto h con esquina superior izquierda en (x, y), dentro de un SVG."""
    vb = [float(v) for v in ISO_VB.split()]
    w = h * vb[2] / vb[3]
    return f'<svg x="{x - w / 2:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" viewBox="{ISO_VB}" style="color:{color}">{ISO_G}</svg>'


def ondas(cx, y, w, color, n=3, gap=26, amp=9, per=64, sw=7, decre=0.2):
    """n líneas de agua centradas en cx; cada una más corta que la anterior."""
    out = []
    for i in range(n):
        ww = w * (1 - decre * i)
        x0 = cx - ww / 2
        k = max(2, int(ww // per))
        p = per if k * per <= ww else ww / k
        x0 = cx - k * p / 2
        d = f"M{x0:.1f} {y + i * gap:.1f}"
        for j in range(k):
            d += f" q{p / 4:.1f} {-amp} {p / 2:.1f} 0 t{p / 2:.1f} 0"
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round"/>')
    return "".join(out)


def sello(bg, fg, ring=True, size=1000, txt=True, iso_col=None):
    """Sello circular: isotipo sobre la isla y el agua, con texto en anillo."""
    iso_col = iso_col or fg
    s = [f'<svg viewBox="0 0 1000 1000" width="{size}" height="{size}" xmlns="http://www.w3.org/2000/svg">']
    s.append(f'<circle cx="500" cy="500" r="496" fill="{bg}"/>')
    if ring:
        s.append(f'<circle cx="500" cy="500" r="462" fill="none" stroke="{fg}" stroke-width="5"/>')
        s.append(f'<circle cx="500" cy="500" r="330" fill="none" stroke="{fg}" stroke-width="3" opacity=".55"/>')
    if txt:
        s.append('<defs><path id="arc1" d="M110 500 A390 390 0 0 1 890 500"/><path id="arc2" d="M140 500 A360 360 0 0 0 860 500"/></defs>')
        s.append(f'<text font-family="Cormorant" font-weight="700" font-size="70" letter-spacing="15" fill="{fg}" text-anchor="middle"><textPath href="#arc1" startOffset="50%">LA ISLA DEL NATURAL</textPath></text>')
        s.append(f'<text font-family="Montserrat" font-weight="600" font-size="38" letter-spacing="12" fill="{fg}" text-anchor="middle" dominant-baseline="hanging"><textPath href="#arc2" startOffset="50%">DELTA DE TIGRE</textPath></text>')
        s.append(f'<circle cx="122" cy="560" r="9" fill="{fg}"/><circle cx="878" cy="560" r="9" fill="{fg}"/>')
    s.append(iso(iso_col, 500, 238, 300))
    s.append(f'<path d="M352 560 Q500 518 648 560" fill="none" stroke="{fg}" stroke-width="9" stroke-linecap="round"/>')
    s.append(ondas(500, 610, 300, fg, n=3, gap=34, amp=10, per=60, sw=8, decre=0.22))
    s.append('</svg>')
    return "".join(s)


def marca_agua(fg, size=200):
    """Monograma: isotipo + agua, sin círculo."""
    return (f'<svg viewBox="0 0 400 420" width="{size}" height="{size * 1.05:.0f}">' + iso(fg, 200, 0, 250)
            + f'<path d="M110 285 Q200 258 290 285" fill="none" stroke="{fg}" stroke-width="9" stroke-linecap="round"/>'
            + ondas(200, 330, 230, fg, n=3, gap=30, amp=9, per=56, sw=8, decre=0.24) + '</svg>')


def palabra(c_script, c_caps, escala=1.0, onda=None, alinear="center"):
    """Logotipo tipográfico: 'La Isla' (Allura) + 'DEL NATURAL' (Cormorant) + agua."""
    e = escala
    o = onda or c_caps
    return f'''<div class="pal" style="text-align:{alinear};line-height:1">
  <div style="font-family:Allura;font-size:{230 * e:.0f}px;line-height:.78;color:{c_script}">La Isla</div>
  <div style="font-family:Cormorant;font-weight:700;font-size:{62 * e:.0f}px;letter-spacing:.32em;margin:{18 * e:.0f}px 0 0 .32em;color:{c_caps}">DEL NATURAL</div>
  <svg width="{360 * e:.0f}" height="{70 * e:.0f}" viewBox="0 0 360 70" style="display:block;margin:{16 * e:.0f}px {'auto' if alinear == 'center' else '0'} 0">{ondas(180, 20, 330, o, n=2, gap=26, amp=8, per=55, sw=6, decre=0.3)}</svg>
</div>'''


def horizontal(c_iso, c_script, c_caps, h=300):
    e = h / 300
    return f'''<div style="display:flex;align-items:center;gap:{40 * e:.0f}px">
  {marca_agua(c_iso, 260 * e)}
  <div style="width:{4 * e:.0f}px;height:{240 * e:.0f}px;background:{c_caps};opacity:.35"></div>
  {palabra(c_script, c_caps, .82 * e, alinear="left")}
</div>'''


# ---------------------------------------------------------------- piezas
P = []  # (out, w, h, html, transparente)


def pieza(out, w, h, html, tr=False, bg=None):
    P.append((out, w, h, html, tr, bg))


def foto(src, pos="50% 50%", extra=""):
    return f'<img src="{src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:{pos};{extra}">'


# 01 Logos (transparentes, se exportan a 2x)
for nombre, (a, b, c) in {
    "color-sobre-claro": (C["bosque"], C["rio"], C["rio"]),
    "crema-sobre-oscuro": (C["junco"], C["junco"], C["marfil"]),
    "una-tinta-rio": (C["rio"], C["rio"], C["rio"]),
    "una-tinta-blanco": ("#FFFFFF", "#FFFFFF", "#FFFFFF"),
}.items():
    pieza(f"01 Logo/Principal/la-isla-principal-{nombre}.png", 1100, 1150,
          f'<div class="c" style="flex-direction:column;gap:40px">{marca_agua(a, 330)}{palabra(b, c, 1.25)}</div>', tr=True)
    pieza(f"01 Logo/Horizontal/la-isla-horizontal-{nombre}.png", 1500, 520,
          f'<div class="c">{horizontal(a, b, c, 330)}</div>', tr=True)
    pieza(f"01 Logo/Monograma/la-isla-monograma-{nombre}.png", 700, 740,
          f'<div class="c">{marca_agua(a, 620)}</div>', tr=True)
for nombre, (bg, fg, ic) in {
    "rio": (C["rio"], C["junco"], C["junco"]),
    "bosque": (C["bosque"], C["junco"], C["junco"]),
    "marfil": (C["marfil"], C["rio"], C["bosque"]),
    "atardecer": (C["atardecer"], C["marfil"], C["marfil"]),
}.items():
    pieza(f"01 Logo/Sello/la-isla-sello-{nombre}.png", 1000, 1000, sello(bg, fg, iso_col=ic), tr=True)

# 02 Foto de perfil (IG recorta en círculo)
pieza("02 Perfil/la-isla-foto-de-perfil.png", 1080, 1080,
      f'<div class="c" style="background:{C["rio"]}">{sello(C["rio"], C["junco"], ring=False, txt=False, size=1080)}</div>')
pieza("02 Perfil/la-isla-foto-de-perfil-con-sello.png", 1080, 1080,
      f'<div class="c" style="background:{C["rio"]}">{sello(C["rio"], C["junco"], size=1080)}</div>')

# 03 Destacados: tapas 1080x1920 con el contenido dentro del círculo central
DEST = [("Llegada", C["rio"], C["junco"], "01"), ("La isla", C["bosque"], C["junco"], "02"),
        ("Stream", C["atardecer"], C["marfil"], "03"), ("Encuentros", C["junco"], C["rio"], "04"),
        ("Mentorías", C["marfil"], C["bosque"], "05"), ("Vital Grass", C["bosque"], C["junco"], "06")]
for nom, bg, fg, n in DEST:
    if nom == "Vital Grass":
        centro = f'<img src="../../marca/04 Vital Grass/vital-grass-crema.png" style="width:760px">'
    elif nom == "Mentorías":
        centro = f'{marca_agua(fg, 560)}'
    else:
        centro = (f'<div style="font-family:Cormorant;font-weight:700;font-size:{200 if len(nom) < 9 else 160}px;line-height:1;color:{fg}">{nom}</div>'
                  f'<svg width="300" height="70" viewBox="0 0 300 70" style="margin-top:50px;transform:scale(1.9)">{ondas(150, 22, 270, fg, n=2, gap=26, amp=8, per=54, sw=7)}</svg>')
    pieza(f"03 Destacados/{n}-{nom.lower().replace(' ', '-').replace('í', 'i')}.png", 1080, 1920,
          f'<div class="c" style="background:{bg};flex-direction:column;text-align:center">{centro}</div>')


# 04 Posteos de lanzamiento 1080x1350 (orden de publicación)
def marco(fg, inner, bg="transparent", mostrar=True):
    cab = (f'<div style="position:absolute;left:70px;right:70px;top:62px;display:flex;justify-content:space-between;align-items:center;'
           f'font-family:Montserrat;font-weight:600;font-size:22px;letter-spacing:.2em;color:{fg}">'
           f'<span>LA ISLA DEL NATURAL</span><span>{marca_agua(fg, 56)}</span></div>') if mostrar else ""
    pie = (f'<div style="position:absolute;left:70px;right:70px;bottom:58px;display:flex;justify-content:space-between;'
           f'font-family:Montserrat;font-weight:500;font-size:22px;color:{fg};opacity:.9"><span>@laisladelnatural</span><span>Delta de Tigre</span></div>')
    return f'<div style="position:absolute;inset:0;background:{bg}">{inner}{cab}{pie}</div>'


velo = 'background:linear-gradient(180deg,rgba(14,40,40,.55) 0%,rgba(14,40,40,0) 26%,rgba(14,40,40,0) 50%,rgba(14,40,40,.85) 100%)'
POSTS = [
    ("01-bienvenidos", marco(C["junco"], f'''
      <div class="c" style="flex-direction:column;gap:44px;padding-top:20px">{sello(C["rio"], C["junco"], size=560)}
      <div style="font-family:Cormorant;font-weight:600;font-size:64px;line-height:1.05;color:{C["marfil"]};text-align:center;max-width:820px">Bienvenidos a la isla<br>de El Natural</div></div>''', C["rio"])),
    ("02-a-20-minutos", marco(C["marfil"], f'''{foto(IMG + "/atardecer.jpg", "50% 60%")}<div style="position:absolute;inset:0;{velo}"></div>
      <div style="position:absolute;left:70px;right:70px;bottom:150px;color:{C["marfil"]}">
      <div style="font-family:Allura;font-size:120px;line-height:.9;color:{C["junco"]}">A 20 minutos</div>
      <div style="font-family:Cormorant;font-weight:600;font-size:66px;line-height:1.05">de Tigre, el río<br>cambia el ritmo.</div></div>''')),
    ("03-capitulo-1", marco(C["junco"], f'''<div style="position:absolute;left:0;right:0;top:0;height:760px;overflow:hidden">{foto(IMG + "/casa.jpg", "50% 60%")}</div>
      <div style="position:absolute;left:70px;right:70px;top:820px;color:{C["marfil"]}">
      <div style="font-family:Montserrat;font-weight:600;font-size:26px;letter-spacing:.24em;color:{C["junco"]}">CAPÍTULO 1</div>
      <div style="font-family:Allura;font-size:170px;line-height:.9;color:{C["junco"]};margin-top:6px">La llegada</div>
      <div style="font-family:Montserrat;font-size:36px;line-height:1.4;margin-top:20px;max-width:860px">Así empieza la isla: la lancha, el muelle y el primer recorrido.</div></div>''', C["bosque"], mostrar=False)),
    ("04-lema", marco(C["rio"], f'''<div class="c" style="flex-direction:column;text-align:center;padding:0 90px">
      <svg width="420" height="80" viewBox="0 0 420 80" style="transform:scale(1.3)">{ondas(210, 24, 380, C["atardecer"], n=2, gap=28, amp=9, per=60, sw=7)}</svg>
      <div style="font-family:Cormorant;font-weight:600;font-size:128px;line-height:1;color:{C["rio"]};margin-top:60px">Volver<br>a la tierra<br>es volver<br>a vos.</div>
      <div style="font-family:Montserrat;font-weight:500;font-size:26px;color:{C["bosque"]};margin-top:40px">El Natural</div></div>''', C["marfil"])),
    ("05-tres-muelles", marco(C["marfil"], f'''{foto(IMG + "/muelle-deck.jpg", "50% 55%")}<div style="position:absolute;inset:0;{velo}"></div>
      <div style="position:absolute;left:70px;right:70px;bottom:150px;color:{C["marfil"]}">
      <div style="font-family:Cormorant;font-weight:600;font-size:70px;line-height:1.04">Tres muelles, un bosque<br>de bambú y mucho<br>por construir.</div></div>''')),
    ("06-stream", marco(C["rio"], f'''<div class="c" style="flex-direction:column;text-align:center">
      <div style="display:inline-flex;align-items:center;gap:14px;background:{C["rio"]};color:{C["marfil"]};font-family:Montserrat;font-weight:700;font-size:26px;letter-spacing:.2em;padding:14px 26px;border-radius:50px"><span style="width:16px;height:16px;border-radius:50%;background:{C["atardecer"]};box-shadow:0 0 0 5px rgba(217,120,63,.35)"></span>PRÓXIMAMENTE</div>
      <div style="font-family:Allura;font-size:240px;line-height:.85;color:{C["rio"]};margin-top:50px">Stream</div>
      <div style="font-family:Cormorant;font-weight:700;font-size:92px;line-height:1;color:{C["rio"]}">desde la Isla</div>
      <div style="font-family:Montserrat;font-size:30px;line-height:1.45;color:{C["tinta"]};margin-top:36px;max-width:760px">El programa de El Natural, en vivo desde el Delta.</div></div>''', C["atardecer"])),
    ("07-cultivo-vivo", marco(C["junco"], f'''<div style="position:absolute;left:70px;right:70px;top:190px;color:{C["marfil"]}">
      <div style="font-family:Montserrat;font-weight:600;font-size:26px;letter-spacing:.24em;color:{C["brote"]}">CULTIVO VIVO</div>
      <div style="font-family:Cormorant;font-weight:600;font-size:84px;line-height:1.02;margin-top:20px">De la semilla<br>al vaso, acá<br>en la isla.</div>
      <div style="display:grid;grid-template-columns:repeat(2,1fr);gap:22px 30px;margin-top:60px;font-family:Montserrat;font-size:32px">
      {"".join(f'<div style="border-top:2px solid rgba(235,208,145,.35);padding-top:18px"><b style="font-family:Cormorant;font-size:54px;color:{C["junco"]};display:block;line-height:1">{i + 1}</b>{t}</div>' for i, t in enumerate(["Remojar las semillas", "Sembrar en bandeja", "Regar y esperar", "Cortar y exprimir"]))}
      </div></div>
      <div style="position:absolute;left:0;right:0;bottom:0;height:330px;overflow:hidden">{foto(IMG + "/sendero.jpg", "50% 60%")}<div style="position:absolute;inset:0;background:linear-gradient(180deg,{C["bosque"]},rgba(18,63,43,0) 45%,rgba(18,63,43,.7))"></div></div>''', C["bosque"])),
    ("08-mentorias", marco(C["bosque"], f'''<div style="position:absolute;left:70px;right:70px;top:190px;color:{C["tinta"]}">
      <div style="font-family:Montserrat;font-weight:600;font-size:26px;letter-spacing:.24em;color:{C["rio"]}">MENTORÍAS · ENERO</div>
      <div style="font-family:Cormorant;font-weight:600;font-size:88px;line-height:1.02;color:{C["bosque"]};margin-top:20px">Cultivá tu propio<br>pasto de trigo.</div>
      <div style="font-family:Montserrat;font-size:31px;line-height:1.5;margin-top:30px;max-width:860px">Un video gratis con el paso a paso y un kit para armar tu cajón en casa.</div>
      <div style="display:flex;flex-wrap:wrap;gap:14px;margin-top:44px">{"".join(f'<span style="background:{C["bosque"]};color:{C["junco"]};font-family:Montserrat;font-weight:600;font-size:27px;padding:12px 24px;border-radius:40px">{t}</span>' for t in ["Bandeja", "Semillas", "Tierra", "Botellita", "Cuchara de madera", "PDF paso a paso"])}</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px;margin-top:70px">
      <div style="border-top:3px solid {C["bosque"]};padding-top:20px"><div style="font-family:Cormorant;font-weight:700;font-size:52px;color:{C["bosque"]};line-height:1">Video gratis</div><div style="font-family:Montserrat;font-size:28px;margin-top:8px">en YouTube</div></div>
      <div style="border-top:3px solid {C["bosque"]};padding-top:20px"><div style="font-family:Cormorant;font-weight:700;font-size:52px;color:{C["bosque"]};line-height:1">Kit y máquinas</div><div style="font-family:Montserrat;font-size:28px;margin-top:8px">en Liberty</div></div></div>
      </div>''', C["junco"])),
    ("09-familia", marco(C["marfil"], f'''<div style="position:absolute;right:0;top:0;bottom:0;width:520px;overflow:hidden">{foto(SITIO + "/botella.jpg", "50% 40%")}</div>
      <div style="position:absolute;left:70px;width:440px;top:220px;color:{C["marfil"]}">
      <div style="font-family:Montserrat;font-weight:600;font-size:24px;letter-spacing:.22em;color:{C["junco"]}">DE LA FAMILIA DE</div>
      <img src="../../marca/04 Vital Grass/vital-grass-crema.png" style="width:400px;margin:34px 0 24px">
      <div style="font-family:Cormorant;font-weight:600;font-size:58px;line-height:1.05">Lo que crece en la isla llega a tu vaso.</div>
      <div style="font-family:Montserrat;font-weight:600;font-size:28px;color:{C["junco"]};margin-top:34px">@elnaturalvitalgrass</div></div>''', C["rio"])),
]
for n, h in POSTS:
    pieza(f"04 Posteos de lanzamiento/{n}.png", 1080, 1350, h)

# 05 Historias 1080x1920 (texto fuera de las zonas de interfaz: 250 arriba, 340 abajo)
HIST = [
    ("01-nueva-cuenta", f'''<div class="c" style="background:{C["rio"]};flex-direction:column;text-align:center;padding:0 90px">
      <div style="font-family:Montserrat;font-weight:600;font-size:30px;letter-spacing:.24em;color:{C["junco"]}">NUEVA CUENTA</div>
      <div style="margin:50px 0">{sello(C["rio"], C["junco"], size=640)}</div>
      <div style="font-family:Cormorant;font-weight:600;font-size:76px;line-height:1.05;color:{C["marfil"]}">Seguí el proceso<br>desde el primer día</div>
      <div style="margin-top:50px;background:{C["junco"]};color:{C["rio"]};font-family:Montserrat;font-weight:700;font-size:36px;padding:22px 44px;border-radius:60px">@laisladelnatural</div></div>'''),
    ("02-en-vivo", f'''<div style="position:absolute;inset:0;background:{C["rio2"]}">{foto(IMG + "/mesa-rio.jpg", "50% 50%", "opacity:.55")}</div>
      <div class="c" style="flex-direction:column;text-align:center;padding:0 90px;background:linear-gradient(180deg,rgba(22,59,61,.2),rgba(22,59,61,.85))">
      <div style="display:inline-flex;align-items:center;gap:16px;background:{C["atardecer"]};color:#fff;font-family:Montserrat;font-weight:700;font-size:32px;letter-spacing:.2em;padding:16px 32px;border-radius:50px"><span style="width:18px;height:18px;border-radius:50%;background:#fff"></span>EN VIVO</div>
      <div style="font-family:Allura;font-size:260px;line-height:.85;color:{C["junco"]};margin-top:60px">Stream</div>
      <div style="font-family:Cormorant;font-weight:700;font-size:104px;line-height:1;color:{C["marfil"]}">desde la Isla</div>
      <div style="font-family:Montserrat;font-size:34px;color:{C["marfil"]};margin-top:40px">Entrá ahora · YouTube e Instagram</div></div>'''),
    ("03-preguntale-a-la-isla", f'''<div style="position:absolute;inset:0;background:{C["junco"]}"></div>
      <div style="position:absolute;left:90px;right:90px;top:330px;text-align:center">
      {marca_agua(C["rio"], 170)}
      <div style="font-family:Cormorant;font-weight:700;font-size:96px;line-height:1;color:{C["rio"]};margin-top:30px">Preguntale<br>a la isla</div>
      <div style="font-family:Montserrat;font-size:32px;line-height:1.45;color:{C["tinta"]};margin-top:30px">Lo respondemos en el próximo Stream desde la Isla.</div>
      <div style="margin:60px auto 0;width:820px;height:420px;border:4px dashed {C["rio"]};border-radius:40px;display:grid;place-items:center;font-family:Montserrat;font-size:26px;color:{C["rio"]};opacity:.7">Espacio para el sticker de preguntas</div></div>'''),
    ("04-bitacora", f'''<div style="position:absolute;inset:0;background:{C["marfil"]}"></div>
      <div style="position:absolute;left:60px;right:60px;top:250px;height:1060px;border-radius:30px;overflow:hidden">{foto(IMG + "/bosque-luz.jpg")}</div>
      <div style="position:absolute;left:90px;right:90px;top:1350px">
      <div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font-family:Allura;font-size:130px;line-height:.9;color:{C["rio"]}">Bitácora</div><div style="font-family:Montserrat;font-weight:600;font-size:30px;letter-spacing:.16em;color:{C["atardecer"]}">DÍA __</div></div>
      <svg width="900" height="40" viewBox="0 0 900 40">{ondas(450, 18, 900, C["rio"], n=1, amp=7, per=60, sw=5)}</svg></div>'''),
]
for n, h in HIST:
    pieza(f"05 Historias/{n}.png", 1080, 1920, h)

# 06 Stream: miniatura YouTube, banner YouTube, portada de vivo
pieza("06 Stream desde la Isla/miniatura-youtube-episodio-1.png", 1280, 720, f'''
  <div style="position:absolute;right:0;top:0;bottom:0;width:640px;overflow:hidden">{foto(IMG + "/muelle-deck.jpg", "50% 55%")}</div>
  <div style="position:absolute;left:0;top:0;bottom:0;width:700px;background:{C["rio"]};clip-path:polygon(0 0,100% 0,88% 100%,0 100%)"></div>
  <div style="position:absolute;left:64px;top:70px;width:560px;color:{C["marfil"]}">
  <div style="display:inline-block;background:{C["atardecer"]};color:#fff;font-family:Montserrat;font-weight:700;font-size:24px;letter-spacing:.18em;padding:10px 20px;border-radius:40px">EPISODIO 1</div>
  <div style="font-family:Allura;font-size:170px;line-height:.85;color:{C["junco"]};margin-top:30px">Stream</div>
  <div style="font-family:Cormorant;font-weight:700;font-size:78px;line-height:1">desde la Isla</div>
  <div style="font-family:Montserrat;font-weight:600;font-size:40px;margin-top:34px;color:#EBD091">La llegada</div></div>''')
pieza("06 Stream desde la Isla/banner-youtube-2560x1440.png", 2560, 1440, f'''
  <div style="position:absolute;inset:0;background:{C["rio"]}"></div>
  <svg width="2560" height="1440" style="position:absolute;inset:0">{"".join(ondas(1280, 1040 + i * 60, 2600, C["rio2"], n=1, amp=12, per=90, sw=10) for i in range(6))}{"".join(ondas(1280, 340 - i * 60, 2600, C["rio2"], n=1, amp=12, per=90, sw=10) for i in range(5))}</svg>
  <div class="c" style="gap:70px">{marca_agua(C["junco"], 300)}
  <div><div style="font-family:Allura;font-size:220px;line-height:.85;color:{C["junco"]}">Stream desde la Isla</div>
  <div style="font-family:Montserrat;font-weight:600;font-size:40px;letter-spacing:.2em;color:{C["marfil"]};margin-top:26px">LA ISLA DEL NATURAL · DELTA DE TIGRE</div></div></div>''')
pieza("06 Stream desde la Isla/portada-vivo-1080x1920.png", 1080, 1920, f'''
  <div style="position:absolute;inset:0;background:{C["rio"]}"></div>
  <div class="c" style="flex-direction:column;text-align:center">
  {sello(C["rio"], C["junco"], size=520)}
  <div style="font-family:Allura;font-size:240px;line-height:.85;color:{C["junco"]};margin-top:60px">Stream</div>
  <div style="font-family:Cormorant;font-weight:700;font-size:100px;line-height:1;color:{C["marfil"]}">desde la Isla</div>
  <div style="font-family:Montserrat;font-size:34px;color:{C["marfil"]};margin-top:40px;opacity:.9">Ya empezamos</div></div>''')

# ---------------------------------------------------------------- HTML
CSS = f'''
@font-face{{font-family:Cormorant;font-weight:600;src:url({FONTS}/cormorant-garamond-latin-600-normal.woff2)}}
@font-face{{font-family:Cormorant;font-weight:700;src:url({FONTS}/cormorant-garamond-latin-700-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:400;src:url({FONTS}/montserrat-latin-400-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:500;src:url({FONTS}/montserrat-latin-500-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:600;src:url({FONTS}/montserrat-latin-600-normal.woff2)}}
@font-face{{font-family:Montserrat;font-weight:700;src:url({FONTS}/montserrat-latin-700-normal.woff2)}}
@font-face{{font-family:Allura;src:url({FONTS}/allura-latin-400-normal.woff2)}}
*{{box-sizing:border-box}}body{{margin:0;background:transparent}}
.p{{position:relative;overflow:hidden;margin:0 0 40px;font-family:Montserrat}}
.p.tr{{background:transparent}}
.c{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}
svg{{overflow:visible}}
'''


def html():
    secs = []
    for out, w, h, inner, tr, bg in P:
        secs.append(f'<section class="p{" tr" if tr else ""}" data-out="{out}" data-tr="{1 if tr else 0}" style="width:{w}px;height:{h}px">{inner}</section>')
    return f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>La Isla del Natural · piezas</title><style>{CSS}</style></head><body>{"".join(secs)}</body></html>'


(AQUI / "piezas.html").write_text(html())
json.dump({"C": C}, open(AQUI / "colores.json", "w"))
print(len(P), "piezas")
