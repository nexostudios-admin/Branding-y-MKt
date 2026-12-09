"""Generador del sistema de logotipos 3T.

Convierte glifos de Montserrat (OFL) a trazados vectoriales y compone todas
las variantes del identificador. Los SVG resultantes no dependen de ninguna
fuente instalada.

Uso:  python3 logos.py   (desde esta carpeta)
Salida: ../02_LOGOTIPOS/*.svg
"""
from pathlib import Path
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "03_RECURSOS/Tipografias/Montserrat[wght].ttf"
OUT = ROOT / "02_LOGOTIPOS"
OUT.mkdir(exist_ok=True)

VERDE = "#172B27"
OCRE = "#D6A642"
GRAFITO = "#30383A"
BLANCO = "#F2F1EB"
NEGRO = "#000000"
WHITE = "#FFFFFF"

_cache = {}


def font(weight):
    if weight not in _cache:
        f = TTFont(FONT)
        _cache[weight] = instantiateVariableFont(f, {"wght": weight})
    return _cache[weight]


def glyph(fnt, ch):
    return fnt.getBestCmap()[ord(ch)]


def glyph_bounds(fnt, ch):
    gs = fnt.getGlyphSet()
    bp = BoundsPen(gs)
    gs[glyph(fnt, ch)].draw(bp)
    return bp.bounds  # xMin, yMin, xMax, yMax (font units)


def glyph_path(fnt, ch, x, y, size):
    """Trazado SVG del glifo con origen de línea base en (x, y)."""
    upm = fnt["head"].unitsPerEm
    s = size / upm
    gs = fnt.getGlyphSet()
    pen = SVGPathPen(gs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    gs[glyph(fnt, ch)].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
    return pen.getCommands()


def advance(fnt, ch, size):
    upm = fnt["head"].unitsPerEm
    return fnt["hmtx"][glyph(fnt, ch)][0] * size / upm


def text_run(text, weight, size, x, y, tracking=0.0, width=None, anchor="start"):
    """Devuelve (path_d, ancho). tracking en em. Si width se da, se justifica
    con espaciado de letras para ocupar exactamente ese ancho (óptico)."""
    fnt = font(weight)
    upm = fnt["head"].unitsPerEm
    chars = list(text)
    advs = [advance(fnt, c, size) for c in chars]
    # ancho óptico: desde el borde izquierdo del primer glifo al derecho del último
    b0 = glyph_bounds(fnt, chars[0]) if chars[0] != " " else (0, 0, 0, 0)
    bl = glyph_bounds(fnt, chars[-1])
    lsb = b0[0] * size / upm
    rsb = advs[-1] - bl[2] * size / upm
    n = len(chars) - 1
    natural = sum(advs) - lsb - rsb
    track = tracking * size
    if width is not None:
        track = (width - natural) / n
    total = natural + track * n
    if anchor == "middle":
        x0 = x - total / 2
    elif anchor == "end":
        x0 = x - total
    else:
        x0 = x
    cx = x0 - lsb
    d = []
    for c, a in zip(chars, advs):
        if c != " ":
            d.append(glyph_path(fnt, c, cx, y, size))
        cx += a + track
    return " ".join(d), total


def mark_3t(x, y_base, size, weight=800):
    """Identificador 3T. Devuelve dict con paths del 3 y la T y caja óptica."""
    fnt = font(weight)
    upm = fnt["head"].unitsPerEm
    s = size / upm
    b3 = glyph_bounds(fnt, "3")
    bT = glyph_bounds(fnt, "T")
    gap = size * 0.035
    x3 = x - b3[0] * s
    p3 = glyph_path(fnt, "3", x3, y_base, size)
    right3 = x3 + b3[2] * s
    xT = right3 + gap - bT[0] * s
    pT = glyph_path(fnt, "T", xT, y_base, size)
    right = xT + bT[2] * s
    top = y_base - max(b3[3], bT[3]) * s
    bottom = y_base - min(b3[1], bT[1]) * s
    return {"p3": p3, "pT": pT, "x0": x, "x1": right, "top": top, "bottom": bottom,
            "w": right - x, "h": bottom - top}


def svg(w, h, body, title, bg=None):
    rect = f'<rect width="100%" height="100%" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.1f} {h:.1f}" '
            f'width="{w:.0f}" height="{h:.0f}" role="img" aria-label="{title}">\n'
            f'<title>{title}</title>\n{rect}\n{body}\n</svg>\n')


def write(name, content):
    (OUT / name).write_text(content, encoding="utf-8")
    print("  ", name)


# ---------------------------------------------------------------- variantes

def principal(c3, cT, ctext, bg=None, pad=40):
    """Lockup principal: 3T + descriptor en dos líneas justificado al ancho."""
    size = 300
    m = mark_3t(pad, pad + 0.70 * size, size)
    # recalcular base para que el tope óptico quede en pad
    shift = pad - m["top"]
    m = mark_3t(pad, pad + 0.70 * size + shift, size)
    w = m["w"]
    tsize = size * 0.105
    y1 = m["bottom"] + tsize * 2.35
    y2 = y1 + tsize * 1.75
    l1, _ = text_run("COOPERATIVA", 500, tsize, pad, y1, width=w)
    l2, _ = text_run("DE TRABAJO", 500, tsize, pad, y2, width=w)
    H = y2 + pad
    W = w + pad * 2
    body = (f'<path fill="{c3}" d="{m["p3"]}"/>\n<path fill="{cT}" d="{m["pT"]}"/>\n'
            f'<path fill="{ctext}" d="{l1} {l2}"/>')
    return W, H, body


def horizontal(c3, cT, ctext, crule, bg=None, pad=40, claim=True):
    size = 300
    m = mark_3t(pad, 0, size)
    shift = pad - m["top"]
    m = mark_3t(pad, shift, size)
    rule_x = m["x1"] + size * 0.17
    tx = rule_x + size * 0.17
    tsize = size * 0.118
    # bloque de texto centrado verticalmente respecto del 3T
    cy = (m["top"] + m["bottom"]) / 2
    lines = ["COOPERATIVA", "DE TRABAJO"]
    lh = tsize * 1.55
    nlines = 2 + (1 if claim else 0)
    block = lh * (nlines - 1) + tsize * 0.72
    ytop = cy - block / 2 + tsize * 0.72
    l1, w1 = text_run(lines[0], 600, tsize, tx, ytop, tracking=0.28)
    l2, _ = text_run(lines[1], 600, tsize, tx, ytop + lh, width=w1)
    d_claim = ""
    if claim:
        csize = tsize * 0.70
        cl, _ = text_run("TRABAJO QUE TRANSFORMA.", 700, csize, tx, ytop + lh * 2 + tsize * 0.05, width=w1)
        d_claim = f'\n<path fill="{OCRE if ctext == BLANCO else ctext}" d="{cl}"/>'
    W = tx + w1 + pad
    H = m["bottom"] + pad
    rule = (f'<rect x="{rule_x - size*0.008:.2f}" y="{m["top"]:.2f}" width="{size*0.016:.2f}" '
            f'height="{m["h"]:.2f}" fill="{crule}"/>')
    body = (f'<path fill="{c3}" d="{m["p3"]}"/>\n<path fill="{cT}" d="{m["pT"]}"/>\n{rule}\n'
            f'<path fill="{ctext}" d="{l1} {l2}"/>{d_claim}')
    return W, H, body


def vertical(c3, cT, ctext, legal=False, pad=40):
    size = 300
    m0 = mark_3t(0, 0, size)
    w3t = m0["w"]
    tsize = size * 0.082
    desc, wdesc = text_run("COOPERATIVA DE TRABAJO", 600, tsize, 0, 0, tracking=0.30)
    W_in = max(w3t, wdesc)
    if legal:
        lsize = tsize * 0.62
        _, wl = text_run("3T DE LIMPIEZA Y RECICLADO LIMITADA", 600, lsize, 0, 0, tracking=0.16)
        W_in = max(W_in, wl + lsize * 6)
    W = W_in + pad * 2
    cx = W / 2
    m = mark_3t(cx - w3t / 2, 0, size)
    m = mark_3t(cx - w3t / 2, pad - m["top"], size)
    y = m["bottom"] + tsize * 2.3
    desc, _ = text_run("COOPERATIVA DE TRABAJO", 600, tsize, cx, y, tracking=0.30, anchor="middle")
    parts = [f'<path fill="{c3}" d="{m["p3"]}"/>', f'<path fill="{cT}" d="{m["pT"]}"/>',
             f'<path fill="{ctext}" d="{desc}"/>']
    if legal:
        y += lsize * 2.6
        lg, wl = text_run("3T DE LIMPIEZA Y RECICLADO LIMITADA", 600, lsize, cx, y, tracking=0.16, anchor="middle")
        bar_w = lsize * 2.2
        gap = lsize * 1.0
        by = y - lsize * 0.42
        parts.append(f'<path fill="{ctext}" d="{lg}"/>')
        parts.append(f'<rect x="{cx - wl/2 - gap - bar_w:.2f}" y="{by:.2f}" width="{bar_w:.2f}" height="{lsize*0.16:.2f}" fill="{cT}"/>')
        parts.append(f'<rect x="{cx + wl/2 + gap:.2f}" y="{by:.2f}" width="{bar_w:.2f}" height="{lsize*0.16:.2f}" fill="{cT}"/>')
        y += tsize * 0.4
    csize = tsize * 0.95
    y += csize * 2.6
    cl, wcl = text_run("TRABAJO QUE TRANSFORMA.", 700, csize, cx, y, tracking=0.12, anchor="middle")
    parts.append(f'<path fill="{OCRE if ctext == BLANCO else ctext}" d="{cl}"/>')
    H = y + pad
    return W, H, "\n".join(parts)


def reducida(c3, cT, pad=20):
    size = 300
    m = mark_3t(pad, 0, size)
    m = mark_3t(pad, pad - m["top"], size)
    W = m["w"] + pad * 2
    H = m["h"] + pad * 2
    return W, H, f'<path fill="{c3}" d="{m["p3"]}"/>\n<path fill="{cT}" d="{m["pT"]}"/>'


def isotipo(cframe, c3, cT, cstripe, size=400, fill_bg=None):
    """Hexágono-refugio: techo (cubierta), muros y dos franjas de obra en ocre.
    Lectura: espacio construido + territorio + trabajo."""
    R = size * 0.46
    cx = cy = size / 2
    import math
    def P(angle_deg, r=R):
        a = math.radians(angle_deg)
        return (cx + r * math.cos(a), cy + r * math.sin(a))
    # vértices hexágono punta arriba (ángulos SVG: y hacia abajo)
    top, ur, lr, bot, ll, ul = P(-90), P(-30), P(30), P(90), P(150), P(-150)
    t = size * 0.058  # espesor del trazo
    def fmt(p):
        return f"{p[0]:.2f},{p[1]:.2f}"
    # techo: ul -> top -> ur, con pequeños aleros verticales
    eave = size * 0.035
    roof = f"M{ul[0]:.2f},{ul[1]+eave:.2f} L{fmt(ul)} L{fmt(top)} L{fmt(ur)} L{ur[0]:.2f},{ur[1]+eave:.2f}"
    gap = size * 0.075
    # muro izquierdo + base izquierda: desde ul+gap bajando hasta ll y luego a bot
    wall_l = f"M{ul[0]:.2f},{ul[1]+eave+gap:.2f} L{fmt(ll)} L{fmt(bot)}"
    # muro derecho: corto, desde ur+gap hasta antes de lr
    wall_r_end = (lr[0], lr[1] - size * 0.06)
    wall_r = f"M{ur[0]:.2f},{ur[1]+eave+gap:.2f} L{fmt(wall_r_end)}"
    # franjas ocre paralelas a la arista bot->lr, desplazadas hacia adentro
    dx, dy = lr[0] - bot[0], lr[1] - bot[1]
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    nx, ny = uy, -ux  # normal hacia adentro (arriba)
    stripes = []
    for k, off in enumerate((0, t * 1.9)):
        sx = bot[0] + ux * (t * 1.6) + nx * off
        sy = bot[1] + uy * (t * 1.6) + ny * off
        ex = lr[0] - ux * (t * 0.2) + nx * off
        ey = lr[1] - uy * (t * 0.2) + ny * off
        stripes.append(f'<path d="M{sx:.2f},{sy:.2f} L{ex:.2f},{ey:.2f}" stroke="{cstripe}" stroke-width="{t*0.82:.2f}" stroke-linecap="butt"/>')
    # 3T interior
    msize = size * 0.335
    m = mark_3t(0, 0, msize)
    x0 = cx - m["w"] / 2 - size * 0.012
    m = mark_3t(x0, 0, msize)
    yb = cy - size * 0.035 - (m["top"] + m["bottom"]) / 2
    m = mark_3t(x0, yb, msize)
    stroke = f'stroke="{cframe}" stroke-width="{t:.2f}" fill="none" stroke-linejoin="miter" stroke-miterlimit="10"'
    inner = (f'<path d="{roof}" {stroke}/>\n<path d="{wall_l}" {stroke}/>\n<path d="{wall_r}" {stroke}/>\n'
             + "\n".join(stripes) + "\n"
             f'<path fill="{c3}" d="{m["p3"]}"/>\n<path fill="{cT}" d="{m["pT"]}"/>')
    if not fill_bg:
        return size, size, inner
    hexd = "M" + " L".join(fmt(P(a, size * 0.495)) for a in (-90, -30, 30, 90, 150, -150)) + " Z"
    k = 0.74
    body = (f'<path d="{hexd}" fill="{fill_bg}"/>\n'
            f'<g transform="translate({cx*(1-k):.2f} {cy*(1-k):.2f}) scale({k})">\n{inner}\n</g>')
    return size, size, body


def avatar(bgc, c3, cT, size=1080):
    """Avatar para redes: cuadrado verde con 3T centrado (recorte circular seguro)."""
    msize = size * 0.50
    m = mark_3t(0, 0, msize)
    x0 = size / 2 - m["w"] / 2
    m = mark_3t(x0, 0, msize)
    yb = size / 2 - (m["top"] + m["bottom"]) / 2
    m = mark_3t(x0, yb, msize)
    body = (f'<rect width="{size}" height="{size}" fill="{bgc}"/>\n'
            f'<path fill="{c3}" d="{m["p3"]}"/>\n<path fill="{cT}" d="{m["pT"]}"/>')
    return size, size, body


def favicon(size=64):
    msize = size * 0.62
    m = mark_3t(0, 0, msize)
    x0 = size / 2 - m["w"] / 2
    m = mark_3t(x0, 0, msize)
    yb = size / 2 - (m["top"] + m["bottom"]) / 2
    m = mark_3t(x0, yb, msize)
    return size, size, (f'<rect width="{size}" height="{size}" rx="{size*0.16:.1f}" fill="{VERDE}"/>\n'
                        f'<path fill="{BLANCO}" d="{m["p3"]}"/>\n<path fill="{OCRE}" d="{m["pT"]}"/>')


DIAG = ROOT / "01_MANUAL/Archivo_Editable/diagramas"


def diagramas():
    """Diagramas técnicos del manual: construcción, área de seguridad."""
    DIAG.mkdir(parents=True, exist_ok=True)
    pad = 160
    size = 300
    m = mark_3t(pad, 0, size)
    m = mark_3t(pad, pad - m["top"], size)
    x = m["h"] / 4  # módulo x = 1/4 de la altura del 3T
    w = m["w"]
    tsize = size * 0.105
    y1 = m["bottom"] + tsize * 2.35
    y2 = y1 + tsize * 1.75
    l1, _ = text_run("COOPERATIVA", 500, tsize, pad, y1, width=w)
    l2, _ = text_run("DE TRABAJO", 500, tsize, pad, y2, width=w)
    bottom = y2
    W, H = w + pad * 2, bottom + pad
    logo = (f'<path fill="{VERDE}" d="{m["p3"]}"/><path fill="{OCRE}" d="{m["pT"]}"/>'
            f'<path fill="{VERDE}" d="{l1} {l2}"/>')
    # --- construcción: retícula de módulos x
    g = []
    nx = int((W) / x) + 2
    ny = int((H) / x) + 2
    ox = pad % x
    oy = (m["top"]) % x
    for i in range(nx):
        g.append(f'<line x1="{ox + i*x:.2f}" y1="0" x2="{ox + i*x:.2f}" y2="{H:.2f}"/>')
    for j in range(ny):
        g.append(f'<line x1="0" y1="{oy + j*x:.2f}" x2="{W:.2f}" y2="{oy + j*x:.2f}"/>')
    grid = f'<g stroke="#8B9391" stroke-width="0.8" opacity="0.55">{"".join(g)}</g>'
    guides = (f'<g stroke="{OCRE}" stroke-width="1.6" fill="none" stroke-dasharray="6 5">'
              f'<rect x="{pad:.2f}" y="{m["top"]:.2f}" width="{w:.2f}" height="{m["h"]:.2f}"/>'
              f'<line x1="0" y1="{bottom:.2f}" x2="{W:.2f}" y2="{bottom:.2f}"/></g>')
    def label(xx, yy, t, anchor="middle"):
        return (f'<text x="{xx:.2f}" y="{yy:.2f}" font-family="Montserrat" font-weight="600" font-size="22" '
                f'fill="{GRAFITO}" text-anchor="{anchor}">{t}</text>')
    wx = w / x
    dims = (label(pad + w / 2, m["top"] - 30, f"{wx:.1f}x") +
            label(pad - 30, (m["top"] + m["bottom"]) / 2 + 8, "4x", "end") +
            label(pad - 30, (m["bottom"] + bottom) / 2 + 8, f"{(bottom-m['bottom'])/x:.1f}x", "end") +
            f'<rect x="{W - pad + 30:.2f}" y="{m["top"]:.2f}" width="{x:.2f}" height="{x:.2f}" fill="{OCRE}" opacity="0.85"/>' +
            label(W - pad + 30 + x / 2, m["top"] + x + 34, "x"))
    (DIAG / "construccion.svg").write_text(svg(W, H, grid + logo + guides + dims, "Construcción del logotipo"))
    # --- área de seguridad: x alrededor
    sa = (f'<rect x="{pad - x:.2f}" y="{m["top"] - x:.2f}" width="{w + 2*x:.2f}" height="{bottom - m["top"] + 2*x:.2f}" '
          f'fill="{OCRE}" fill-opacity="0.16" stroke="{OCRE}" stroke-width="2" stroke-dasharray="8 6"/>'
          f'<rect x="{pad:.2f}" y="{m["top"]:.2f}" width="{w:.2f}" height="{bottom - m["top"]:.2f}" fill="{BLANCO}"/>')
    marks = ""
    for (xx, yy) in [(pad - x, m["top"] - x), (pad + w, m["top"] - x), (pad - x, bottom), (pad + w, bottom)]:
        marks += (f'<rect x="{xx:.2f}" y="{yy:.2f}" width="{x:.2f}" height="{x:.2f}" fill="none" stroke="{VERDE}" stroke-width="1.5"/>'
                  f'<text x="{xx + x/2:.2f}" y="{yy + x/2 + 9:.2f}" font-family="Montserrat" font-weight="600" font-size="24" fill="{VERDE}" text-anchor="middle">x</text>')
    (DIAG / "area_seguridad.svg").write_text(svg(W, H, sa + logo + marks, "Área de seguridad"))
    print("   diagramas ->", DIAG)


def main():
    print("Generando logotipos en", OUT)
    T = "3T Cooperativa de Trabajo"
    variants = {
        # principal
        "Logo_Principal.svg": principal(VERDE, OCRE, VERDE),
        "Logo_Principal_Negativo.svg": principal(BLANCO, OCRE, BLANCO),
        "Logo_Principal_Mono_Verde.svg": principal(VERDE, VERDE, VERDE),
        "Logo_Principal_Mono_Negro.svg": principal(NEGRO, NEGRO, NEGRO),
        "Logo_Principal_Mono_Blanco.svg": principal(WHITE, WHITE, WHITE),
        # horizontal
        "Logo_Horizontal.svg": horizontal(VERDE, OCRE, VERDE, OCRE),
        "Logo_Horizontal_Sin_Claim.svg": horizontal(VERDE, OCRE, VERDE, OCRE, claim=False),
        "Logo_Horizontal_Negativo.svg": horizontal(BLANCO, OCRE, BLANCO, OCRE),
        "Logo_Horizontal_Negativo_Sin_Claim.svg": horizontal(BLANCO, OCRE, BLANCO, OCRE, claim=False),
        "Logo_Horizontal_Mono_Verde.svg": horizontal(VERDE, VERDE, VERDE, VERDE),
        "Logo_Horizontal_Mono_Negro.svg": horizontal(NEGRO, NEGRO, NEGRO, NEGRO),
        "Logo_Horizontal_Mono_Blanco.svg": horizontal(WHITE, WHITE, WHITE, WHITE),
        # vertical
        "Logo_Vertical.svg": vertical(VERDE, OCRE, VERDE),
        "Logo_Vertical_Negativo.svg": vertical(BLANCO, OCRE, BLANCO),
        "Logo_Institucional.svg": vertical(VERDE, OCRE, VERDE, legal=True),
        "Logo_Institucional_Negativo.svg": vertical(BLANCO, OCRE, BLANCO, legal=True),
        # reducida
        "Logo_Reducido.svg": reducida(VERDE, OCRE),
        "Logo_Reducido_Negativo.svg": reducida(BLANCO, OCRE),
        "Logo_Reducido_Mono_Negro.svg": reducida(NEGRO, NEGRO),
        "Logo_Reducido_Mono_Blanco.svg": reducida(WHITE, WHITE),
        # isotipo
        "Isotipo.svg": isotipo(VERDE, VERDE, OCRE, OCRE),
        "Isotipo_Negativo.svg": isotipo(BLANCO, BLANCO, OCRE, OCRE),
        "Isotipo_Mono_Negro.svg": isotipo(NEGRO, NEGRO, NEGRO, NEGRO),
        "Isotipo_Mono_Blanco.svg": isotipo(WHITE, WHITE, WHITE, WHITE),
        "Isotipo_Sello_Verde.svg": isotipo(BLANCO, BLANCO, OCRE, OCRE, fill_bg=VERDE),
        "Isotipo_Sello_Ocre.svg": isotipo(VERDE, VERDE, VERDE, VERDE, fill_bg=OCRE),
        # redes
        "Avatar_Redes.svg": avatar(VERDE, BLANCO, OCRE),
        "Avatar_Redes_Claro.svg": avatar(BLANCO, VERDE, OCRE),
        "Favicon.svg": favicon(),
    }
    for name, (w, h, body) in variants.items():
        write(name, svg(w, h, body, T))
    diagramas()


if __name__ == "__main__":
    main()
