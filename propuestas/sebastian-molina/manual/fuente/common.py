# -*- coding: utf-8 -*-
SEARCH = ("Manual de identidad y universo visual de un cantante: rutas creativas, logotipo con la tilde como signo propio, "
          "paleta con códigos HEX, RGB y CMYK, tipografías, dirección fotográfica y aplicaciones. "
          "Páginas A4 verticales con estética editorial y cinematográfica, fondos negros y blanco cálido. "
          "Brand book, guía de marca, libro de estilo de artista.")

HEAD_FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
              '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300'
              '&family=Playfair+Display:ital,wght@0,400..700;1,400..700&family=Bebas+Neue&family=Syne:wght@500;700'
              '&family=Inter:wght@400;600&family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Nunito+Sans:wght@400;600&display=swap">')

NE, CA, GR, PI, BL, CH, CHD, CE, NI, PZ, VI = '#0A0A0A', '#1E1E1E', '#333333', '#D8D6CF', '#F1EFEA', '#C8A97E', '#7A6038', '#706F6B', '#B8B8B7', '#415161', '#8E1F2B'

CSS = """
/* VOICE elegante, íntima, editorial: un libro de marca de estudio
   IDEA un brand book impreso en A4, con la tilde de SEBASTIÁN como signo propio
   PICTURE el logotipo y sus aplicaciones dibujados en cada página
   COLOUR negro profundo, blanco cálido, grafito; champaña como único acento
   TYPE Montserrat Light espaciada + Playfair Display; Bebas Neue en placas
   LAYOUT páginas A4 de 210x297 mm apiladas; en pantalla chica se reducen enteras */
:root{color-scheme:light dark;--ne:#0A0A0A;--ca:#1E1E1E;--gr:#333333;--pi:#D8D6CF;--bl:#F1EFEA;--ch:#C8A97E;--chd:#7A6038;--ce:#706F6B;--ni:#B8B8B7;--pz:#415161;--vi:#8E1F2B}
@page{size:A4;margin:0}
*{box-sizing:border-box;min-width:0}
html,body{margin:0;background:#2a2a2a;-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{font:13px/1.55 'Montserrat',Arial,sans-serif;padding:16px 0}
.pg{width:794px;height:1123px;margin:0 auto 16px;position:relative;overflow:hidden;padding:64px 64px 80px;break-after:page}
@media print{body{padding:0;background:none}.pg{margin:0;zoom:1!important}}
.dk{background:var(--ne);color:var(--bl)}
.lt{background:var(--bl);color:var(--ne)}
.st{background:var(--pi);color:var(--ne)}
.ch{background:var(--ch);color:var(--ne)}
h1,h2,h3,p{margin:0}
.sec{font-size:13px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;margin-bottom:14px}
.dk .sec{color:var(--ch)}.lt .sec,.st .sec{color:var(--chd)}.ch .sec{color:var(--ne)}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:40px;line-height:1.08;letter-spacing:-.01em;margin-bottom:22px}
h2{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:24px;line-height:1.15;margin-bottom:8px}
h3{font-size:13px;font-weight:600;letter-spacing:.08em;text-transform:uppercase;margin-bottom:6px}
.dk h3{color:var(--ch)}.lt h3,.st h3{color:var(--chd)}
p+p{margin-top:8px}
.dk p,.dk li{color:#CFCDC6}.lt p,.lt li,.st p,.st li{color:#3A3936}
.lead{font-family:'Playfair Display',Georgia,serif;font-size:20px;line-height:1.4}
.dk .lead{color:var(--bl)}.lt .lead{color:var(--ne)}
.pf{position:absolute;left:64px;right:64px;bottom:30px;display:flex;justify-content:space-between;font-size:13px;letter-spacing:.06em}
.dk .pf{color:#8E8D89}.lt .pf,.st .pf{color:#62615D}.ch .pf{color:var(--ne)}
.g2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:28px}
.g3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:20px}
.g4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.row{display:flex;gap:20px;align-items:center}
.col{display:flex;flex-direction:column;gap:12px}
.box{padding:18px}
.dk .box{background:var(--ca)}.lt .box{background:#E4E2DC}.st .box{background:var(--bl)}
.ln{border-top:1px solid}.dk .ln{border-color:#333}.lt .ln,.st .ln{border-color:#C9C7C0}
ul{margin:0;padding-left:18px}li+li{margin-top:4px}
.lg{font-family:'Montserrat',sans-serif;font-weight:300;text-transform:uppercase;line-height:1.28;white-space:nowrap}
.lg span.w{display:block}
.acc{position:relative;display:inline-block}
.acc i{position:absolute;display:block;left:.3em;top:.13em;width:.5em;height:.045em;transform:rotate(-28deg);transform-origin:0 50%}
.mn{font-family:'Playfair Display',Georgia,serif;font-weight:600;line-height:1;letter-spacing:-.06em;white-space:nowrap}
.mn .acc i{left:.3em;top:.1em;width:.42em;height:.045em}
.ph{position:relative;overflow:hidden;background:#222}
img{object-position:50% 22%}
.ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.tg{position:absolute;left:8px;bottom:8px;font-size:13px;line-height:1.2;padding:3px 7px;font-weight:600;letter-spacing:.02em}
.tg.r{background:var(--bl);color:var(--ne)}
.tg.c{background:var(--ne);color:var(--ch);border:1px solid var(--ch)}
.sw{height:64px}
.code{font-size:13px;line-height:1.45}
.no{position:relative}
.no b.x{display:block;font-size:13px;color:var(--vi);margin-top:6px}
.ok b.v{display:block;font-size:13px;color:#2F5D3A;margin-top:6px}
.bb{font-family:'Bebas Neue',Impact,sans-serif;letter-spacing:.02em;line-height:1}
.pf2{font-family:'Playfair Display',Georgia,serif}
.it{font-style:italic}
.cap{font-size:13px;margin-top:6px}
.dk .cap{color:#A9A8A3}.lt .cap,.st .cap{color:#55544F}
svg text{font-family:'Montserrat',sans-serif}
.phone{width:200px;height:410px;border-radius:30px;border:6px solid #1a1a1a;background:var(--ne);overflow:hidden;position:relative;box-shadow:0 0 0 1px #444}
.tbl{width:100%;border-collapse:collapse;font-size:13px}
.tbl th{text-align:left;font-weight:600;padding:7px 8px 7px 0;border-bottom:1.5px solid}
.tbl td{padding:7px 8px 7px 0;vertical-align:top;border-bottom:1px solid}
.dk .tbl th{border-color:var(--ch);color:var(--ch)}.dk .tbl td{border-color:#333;color:#CFCDC6}
.lt .tbl th{border-color:var(--chd);color:var(--chd)}.lt .tbl td{border-color:#C9C7C0;color:#3A3936}
"""


def logo(size=40, color=NE, acc=CH, lines=2, align='left', ls=.32):
    a = f'<span class="acc">A<i style="background:{acc}"></i></span>'
    sty = f'font-size:{size}px;color:{color};letter-spacing:{ls}em;text-align:{align};margin-right:-{ls}em'
    if lines == 2:
        return f'<div class="lg" style="{sty}"><span class="w">Sebasti{a}n</span><span class="w">Molina</span></div>'
    return f'<div class="lg" style="{sty}">Sebasti{a}n&nbsp;Molina</div>'


def mono(size=60, color=NE, acc=CH):
    return f'<div class="mn" style="font-size:{size}px;color:{color}">S<span class="acc">M<i style="background:{acc}"></i></span></div>'


def tilde(w=60, color=CH, thick=None):
    t = thick or max(2, round(w * .11))
    return (f'<svg width="{w}" height="{round(w*.6)}" viewBox="0 0 100 60" aria-label="Isotipo: la tilde">'
            f'<line x1="8" y1="52" x2="92" y2="8" stroke="{color}" stroke-width="{t*100/w:.1f}" stroke-linecap="butt"/></svg>')


def fig(src, w, h, kind='r', label=None, pos='center 22%'):
    lab = label or ('Fotografía real · Instagram' if kind == 'r' else 'Imagen conceptual · tablero')
    tag = '' if kind is None else f'<span class="tg {kind}">{lab}</span>'
    W = f'{w}px' if isinstance(w, int) else w
    H = f'{h}px' if isinstance(h, int) else h
    return f'<div class="ph" style="width:{W};height:{H}"><img src="img/{src}" alt="" style="object-position:{pos}">{tag}</div>'


def hd(num, name):
    return f'<p class="sec">{num} · {name}</p>'


def rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))


def cmyk(h):
    r, g, b = [x / 255 for x in rgb(h)]
    k = 1 - max(r, g, b)
    if k >= .999:
        return (0, 0, 0, 100)
    c, m, y = [(1 - x - k) / (1 - k) for x in (r, g, b)]
    return tuple(round(v * 100) for v in (c, m, y, k))


def DIVAN(w=180, color=CH, sw=2.2):
    return (f'<svg width="{w}" height="{round(w*.5)}" viewBox="0 0 200 100" aria-label="El diván, dibujo de línea">'
            f'<g fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M24 62 C 14 40, 22 20, 46 22 C 64 24, 70 40, 66 58"/>'
            '<path d="M24 62 H176 V74 H24 Z"/><path d="M66 58 H150"/>'
            '<path d="M150 58 C 152 46, 168 44, 176 52 V62"/>'
            '<path d="M34 74 L30 88 M166 74 L170 88"/></g></svg>')
