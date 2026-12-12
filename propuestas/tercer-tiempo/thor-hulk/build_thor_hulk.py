"""Identidad de la sección «Thor pregunta, Hulk castiga» de Tercer Tiempo.

Genera cuatro piezas en SVG dentro de HTML (cuadrado 1:1, horizontal para zócalos,
compacta para pantalla y vertical 4:5 para redes) y las exporta a PNG con Playwright.
Usa símbolos genéricos (martillo, rayos, impacto) y no dibuja personajes de Marvel.

Uso: python3 build_thor_hulk.py <carpeta_de_fuentes>
"""
import base64, sys, pathlib, subprocess, json

AQUI = pathlib.Path(__file__).parent
FUENTES = pathlib.Path(sys.argv[1])
IMG = AQUI.parent / "prospeccion" / "img"

def b64(p):
    return base64.b64encode(pathlib.Path(p).read_bytes()).decode()

FONTS = f"""@font-face{{font-family:Bungee;src:url(data:font/ttf;base64,{b64(FUENTES/'Bungee.ttf')})}}
@font-face{{font-family:Anton;src:url(data:font/ttf;base64,{b64(FUENTES/'Anton.ttf')})}}"""
TT = "data:image/png;base64," + b64(IMG / "tt-logo.png")
NEXO = "data:image/png;base64," + b64(IMG / "nexo.png")

AZUL, AZUL2, CIAN = "#0a2a7a", "#1f7bff", "#bfe6ff"
VERDE, VERDE2, LIMA = "#08361a", "#21b33a", "#b8ff3c"
NEON = "#3ff02a"

DEFS = f"""<defs>
<linearGradient id="gAzul" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{AZUL2}"/><stop offset="1" stop-color="{AZUL}"/></linearGradient>
<linearGradient id="gVerde" x1="1" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{VERDE2}"/><stop offset="1" stop-color="{VERDE}"/></linearGradient>
<linearGradient id="gMetal" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#eef3f8"/><stop offset=".45" stop-color="#9aa6b4"/><stop offset=".55" stop-color="#6b7684"/><stop offset="1" stop-color="#c9d1da"/></linearGradient>
<radialGradient id="gLuzA" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{CIAN}" stop-opacity=".55"/><stop offset="1" stop-color="{CIAN}" stop-opacity="0"/></radialGradient>
<radialGradient id="gLuzV" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{LIMA}" stop-opacity=".45"/><stop offset="1" stop-color="{LIMA}" stop-opacity="0"/></radialGradient>
<pattern id="pDots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="3.2" fill="#fff" opacity=".09"/></pattern>
<filter id="fGlow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="7" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="fSombra" x="-20%" y="-20%" width="140%" height="160%"><feDropShadow dx="0" dy="10" stdDeviation="8" flood-color="#000" flood-opacity=".7"/></filter>
</defs>"""

def rayo(x, y, s=1, rot=0, w=7):
    """Rayo zigzag con brillo."""
    pts = "0,0 34,70 10,78 52,170 22,176 70,290"
    return (f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" filter="url(#fGlow)">'
            f'<polyline points="{pts}" fill="none" stroke="{CIAN}" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<polyline points="{pts}" fill="none" stroke="#fff" stroke-width="{w/2.5}" stroke-linejoin="round"/></g>')

def martillo(x, y, s=1, rot=-28):
    """Martillo de guerra genérico, levantado."""
    wraps = "".join(f'<line x1="-18" y1="{70+i*26}" x2="18" y2="{84+i*26}" stroke="#2b1a0c" stroke-width="6"/>' for i in range(8))
    return f'''<g transform="translate({x},{y}) rotate({rot}) scale({s})" filter="url(#fSombra)">
<circle cx="0" cy="-20" r="230" fill="url(#gLuzA)"/>
<rect x="-19" y="40" width="38" height="260" rx="9" fill="#7a5130" stroke="#0a0f1e" stroke-width="6"/>{wraps}
<rect x="-30" y="292" width="60" height="30" rx="9" fill="url(#gMetal)" stroke="#0a0f1e" stroke-width="6"/>
<rect x="-130" y="-95" width="260" height="140" rx="20" fill="url(#gMetal)" stroke="#0a0f1e" stroke-width="8"/>
<rect x="-108" y="-74" width="216" height="98" rx="12" fill="none" stroke="#ffffff" stroke-opacity=".55" stroke-width="4"/>
<path d="M-130,-25 H130" stroke="#0a0f1e" stroke-opacity=".35" stroke-width="5"/>
<circle cx="0" cy="-25" r="18" fill="none" stroke="#0a0f1e" stroke-opacity=".5" stroke-width="5"/>
</g>'''

def impacto(x, y, s=1, texto="¡PUM!", rot=-8):
    """Estallido de cómic verde con onomatopeya."""
    import math
    def estrella(R, r, n=16, off=0):
        p = []
        for i in range(n * 2):
            a = math.pi * i / n + off
            rr = R if i % 2 == 0 else r
            jit = 1 + (0.12 if i % 4 == 0 else -0.05 if i % 4 == 2 else 0)
            p.append(f"{math.cos(a)*rr*jit:.1f},{math.sin(a)*rr*jit:.1f}")
        return " ".join(p)
    return f'''<g transform="translate({x},{y}) rotate({rot}) scale({s})" filter="url(#fSombra)">
<circle r="250" fill="url(#gLuzV)"/>
<polygon points="{estrella(215,135)}" fill="#0b0f0a" />
<polygon points="{estrella(200,125)}" fill="{VERDE2}" stroke="#0b0f0a" stroke-width="8" stroke-linejoin="round"/>
<polygon points="{estrella(140,95,12,.2)}" fill="{LIMA}" stroke="#0b0f0a" stroke-width="6" stroke-linejoin="round"/>
<text y="24" text-anchor="middle" font-family="Bungee" font-size="66" fill="#0b0f0a">{texto}</text>
</g>'''

def titulo(x, y, palabra, sub, color, size, anchor="middle", sub_size=None, sub_dy=None):
    sub_size = sub_size or size * 0.52
    sub_dy = sub_dy or size * 0.78
    st = f'paint-order="stroke" stroke="{color}" stroke-linejoin="round"'
    return f'''<g filter="url(#fSombra)">
<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="Bungee" font-size="{size}" fill="#fff" {st} stroke-width="{size*0.11:.0f}">{palabra}</text>
<text x="{x}" y="{y+sub_dy:.0f}" text-anchor="{anchor}" font-family="Bungee" font-size="{sub_size:.0f}" fill="#fff" {st} stroke-width="{sub_size*0.16:.0f}">{sub}</text>
</g>'''

def amp(x, y, r=62):
    return f'''<g transform="translate({x},{y})" filter="url(#fGlow)"><circle r="{r}" fill="#05070a" stroke="{NEON}" stroke-width="{r*0.11:.0f}"/>
<text y="{r*0.42:.0f}" text-anchor="middle" font-family="Bungee" font-size="{r*1.25:.0f}" fill="#fff">&amp;</text></g>'''

def firma(x, y, h=34, anchor="middle", ancho_total=None):
    """Firma institucional: logo TT + texto + logo Nexo."""
    tw = h * 11.3
    w = h * 1.66 + 16 + tw + 16 + h * 3.65
    x0 = x - w / 2 if anchor == "middle" else (x - w if anchor == "end" else x)
    return f'''<g opacity=".95"><image href="{TT}" x="{x0:.0f}" y="{y-h*.82:.0f}" width="{h*1.66:.0f}" height="{h:.0f}"/>
<text x="{x0+h*1.66+16:.0f}" y="{y:.0f}" font-family="Anton" font-size="{h*0.78:.0f}" letter-spacing="2" fill="#fff">TERCER TIEMPO <tspan fill="{NEON}">|</tspan> NEXO STUDIOS</text>
<image href="{NEXO}" x="{x0+h*1.66+16+tw+16:.0f}" y="{y-h*.82:.0f}" width="{h*3.65:.0f}" height="{h:.0f}"/></g>'''

def grieta(pts, w=10):
    p = " ".join(f"{a},{b}" for a, b in pts)
    return (f'<g filter="url(#fGlow)"><polyline points="{p}" fill="none" stroke="{NEON}" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<polyline points="{p}" fill="none" stroke="#fff" stroke-width="{w/2.6:.1f}" stroke-linejoin="round"/></g>')

def zigzag(x0, y0, x1, y1, n=9, amp_=26):
    pts = []
    for i in range(n + 1):
        t = i / n
        dx, dy = x1 - x0, y1 - y0
        L = (dx * dx + dy * dy) ** .5
        nx, ny = -dy / L, dx / L
        o = 0 if i in (0, n) else (amp_ if i % 2 else -amp_)
        pts.append((round(x0 + dx * t + nx * o), round(y0 + dy * t + ny * o)))
    return pts

def cuadrado(W=1080, H=1080, alto_extra=0, redes=False):
    H = H + alto_extra
    yA, yB = 610 + alto_extra * .45, 390 + alto_extra * .45   # línea de corte: (0,yA) a (W,yB)
    top = f'<polygon points="0,0 {W},0 {W},{yB} 0,{yA}" fill="url(#gAzul)"/>'
    bot = f'<polygon points="0,{yA} {W},{yB} {W},{H} 0,{H}" fill="url(#gVerde)"/>'
    marco = f'<rect x="14" y="14" width="{W-28}" height="{H-28}" rx="34" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="6"/>'
    cy = (yA + yB) / 2
    t1y = 240 + alto_extra * .25
    t2y = 790 + alto_extra * .62
    extra = ""
    if redes:
        extra = f'<text x="{W/2}" y="{H-118}" text-anchor="middle" font-family="Anton" font-size="44" letter-spacing="3" fill="#fff">TRIVIA MARVEL · DOMINGOS 21 H</text>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}
<rect width="{W}" height="{H}" fill="#05070a"/>{top}{bot}
<rect width="{W}" height="{H}" fill="url(#pDots)"/>
{martillo(830, 170 + alto_extra*.2, .78, 24)}{rayo(700, 30, .9, -12)}
{impacto(220, H-300 - alto_extra*.1, .78, "¡PUM!", -10)}
{grieta(zigzag(0, yA, W, yB, 11, 22))}
{titulo(70, t1y, "THOR", "PREGUNTA", "#0a2a7a", 190, "start", 104, 118)}
{titulo(W-70, t2y, "HULK", "CASTIGA", "#063a14", 190, "end", 104, 118)}
{amp(W/2, cy, 66)}
{extra}
<rect x="0" y="{H-86}" width="{W}" height="86" fill="#05070a" opacity=".82"/>
{firma(W/2, H-31, 34)}
{marco}</svg>'''

def horizontal(W=1920, H=420):
    xm = W / 2
    left = f'<polygon points="0,0 {xm+70},0 {xm-70},{H} 0,{H}" fill="url(#gAzul)"/>'
    right = f'<polygon points="{xm+70},0 {W},0 {W},{H} {xm-70},{H}" fill="url(#gVerde)"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}
<rect width="{W}" height="{H}" fill="#05070a"/>{left}{right}<rect width="{W}" height="{H}" fill="url(#pDots)"/>
{martillo(150, 150, .62, -24)}{rayo(250, -20, .7, -8)}
{impacto(W-160, 200, .66, "¡PUM!", 8)}
{grieta(zigzag(xm+70, 0, xm-70, H, 7, 18))}
{titulo(330, 190, "THOR", "PREGUNTA", "#0a2a7a", 150, "start", 80, 92)}
{titulo(W-330, 190, "HULK", "CASTIGA", "#063a14", 150, "end", 80, 92)}
{amp(xm, H/2-20, 58)}
<rect x="0" y="{H-58}" width="{W}" height="58" fill="#05070a" opacity=".8"/>
{firma(xm, H-18, 28)}
<rect x="8" y="8" width="{W-16}" height="{H-16}" rx="26" fill="none" stroke="#fff" stroke-opacity=".9" stroke-width="5"/></svg>'''

def compacta(W=720, H=220):
    xm = W * .5
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{DEFS}
<clipPath id="cp"><rect x="6" y="6" width="{W-12}" height="{H-12}" rx="{(H-12)/2}"/></clipPath>
<g clip-path="url(#cp)"><rect width="{W}" height="{H}" fill="#05070a"/>
<polygon points="0,0 {xm+40},0 {xm-40},{H} 0,{H}" fill="url(#gAzul)"/><polygon points="{xm+40},0 {W},0 {W},{H} {xm-40},{H}" fill="url(#gVerde)"/>
<rect width="{W}" height="{H}" fill="url(#pDots)"/>{grieta(zigzag(xm+40, 0, xm-40, H, 5, 12), 7)}</g>
{titulo(xm-38, 100, "THOR", "PREGUNTA", "#0a2a7a", 74, "end", 40, 52)}
{titulo(xm+38, 100, "HULK", "CASTIGA", "#063a14", 74, "start", 40, 52)}
{amp(xm, H/2, 30)}
<rect x="6" y="6" width="{W-12}" height="{H-12}" rx="{(H-12)/2}" fill="none" stroke="#fff" stroke-width="5"/></svg>'''

PIEZAS = {
    "ThorPregunta_HulkCastiga_1x1": cuadrado(),
    "ThorPregunta_HulkCastiga_Horizontal": horizontal(),
    "ThorPregunta_HulkCastiga_Compacta": compacta(),
    "ThorPregunta_HulkCastiga_Redes_4x5": cuadrado(alto_extra=270, redes=True),
}

if __name__ == "__main__":
    out = AQUI
    for nombre, svg in PIEZAS.items():
        (out / f"{nombre}.html").write_text(f"<!doctype html><meta charset=utf-8><style>{FONTS}html,body{{margin:0;background:transparent}}svg{{display:block}}</style>{svg}")
    print(json.dumps(list(PIEZAS)))
