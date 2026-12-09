"""Mockups vectoriales de aplicación de marca 3T (propuestas, no elementos existentes)."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOGOS = ROOT / "02_LOGOTIPOS"
REL = "../../02_LOGOTIPOS"  # relativo al HTML del manual
ICO = "../../03_RECURSOS/Iconografia"

V, O, G, B = "#172B27", "#D6A642", "#30383A", "#F2F1EB"
VM, PI, AR = "#2A4640", "#8B9391", "#E3E0D5"


def aspect(name):
    s = (LOGOS / f"{name}.svg").read_text()
    w, h = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', s).groups())
    return h / w


def img(name, x, y, w, rel=REL):
    h = w * aspect(name)
    return f'<image href="{rel}/{name}.svg" x="{x}" y="{y:.2f}" width="{w}" height="{h:.2f}"/>'


def icon(name, x, y, s, color="blanco"):
    return f'<image href="{ICO}/svg_{color}/{name}.svg" x="{x}" y="{y}" width="{s}" height="{s}"/>'


def t(x, y, s, txt, fill=V, w=700, anchor="start", ls=0, fam="Montserrat"):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-weight="{w}" font-size="{s}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{ls}">{txt}</text>')


def wrap(vb, body, w="100%"):
    return f'<svg viewBox="{vb}" width="{w}" xmlns="http://www.w3.org/2000/svg">{body}</svg>'


SHADOW = '<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#000" opacity=".12"/>'


# ------------------------------------------------------------------ indumentaria
def polo(back=False):
    shape = "M95,22 L128,12 Q150,34 172,12 L205,22 L272,62 L246,118 L216,102 L216,300 L84,300 L84,102 L54,118 L28,62 Z"
    b = SHADOW.format(cx=150, cy=305, rx=80, ry=6)
    b += f'<path d="{shape}" fill="{V}"/>'
    b += f'<path d="M37,58 L62,113 M263,58 L238,113" stroke="{O}" stroke-width="4"/>'
    if not back:
        b += f'<path d="M128,12 Q150,42 172,12 L166,10 Q150,30 134,10 Z" fill="{VM}"/>'
        b += f'<path d="M150,34 L150,78" stroke="{VM}" stroke-width="2.5"/>'
        b += "".join(f'<circle cx="150" cy="{y}" r="2" fill="{B}" opacity=".6"/>' for y in (48, 62))
        b += img("Logo_Reducido_Negativo", 168, 74, 34)
    else:
        b += f'<path d="M128,12 Q150,24 172,12" stroke="{VM}" stroke-width="5" fill="none"/>'
        b += img("Logo_Principal_Negativo", 105, 82, 90)
        b += f'<rect x="84" y="262" width="132" height="5" fill="{O}"/>'
    return wrap("0 0 300 315", b)


def camisa():
    shape = ("M96,22 L130,10 L150,30 L170,10 L204,22 L262,56 L292,252 L262,258 L234,118 L220,300 "
             "L80,300 L66,118 L38,258 L8,252 L38,56 Z")
    b = SHADOW.format(cx=150, cy=305, rx=95, ry=6)
    b += f'<path d="{shape}" fill="{G}"/>'
    b += f'<path d="M130,10 L150,30 L138,46 L120,22 Z M170,10 L150,30 L162,46 L180,22 Z" fill="#262D2F"/>'
    b += f'<path d="M150,30 L150,300" stroke="#262D2F" stroke-width="2"/>'
    b += f'<rect x="98" y="112" width="40" height="46" fill="none" stroke="#262D2F" stroke-width="2"/>'
    b += f'<rect x="162" y="112" width="40" height="46" fill="none" stroke="#262D2F" stroke-width="2"/>'
    b += f'<path d="M98,112 h40 v12 h-40 Z M162,112 h40 v12 h-40 Z" fill="#283032"/>'
    b += f'<path d="M14,236 L290,236" stroke="none"/>'
    b += f'<path d="M10,240 L36,236 M290,240 L264,236" stroke="{O}" stroke-width="6"/>'
    b += f'<path d="M66,200 L234,200" stroke="#C9CCCC" stroke-width="9"/><path d="M66,200 L234,200" stroke="#9EA3A3" stroke-width="2"/>'
    b += img("Logo_Horizontal_Negativo_Sin_Claim", 164, 88, 44)
    return wrap("0 0 300 315", b)


def chaleco():
    shape = "M86,14 L122,14 L150,108 L178,14 L214,14 Q216,72 242,92 L242,300 L58,300 L58,92 Q84,72 86,14 Z"
    b = SHADOW.format(cx=150, cy=305, rx=90, ry=6)
    b += f'<path d="{shape}" fill="#D4E43A"/>'
    for y in (214, 258):
        b += f'<rect x="58" y="{y}" width="184" height="16" fill="#C9CCCC"/><rect x="58" y="{y+6}" width="184" height="4" fill="#A9AEAE"/>'
    b += f'<path d="M150,108 L150,300" stroke="#AFC02A" stroke-width="2"/>'
    b += f'<rect x="164" y="128" width="64" height="34" rx="3" fill="{V}"/>'
    b += img("Logo_Horizontal_Negativo_Sin_Claim", 168, 136, 56)
    return wrap("0 0 300 315", b)


def casco():
    b = SHADOW.format(cx=158, cy=180, rx=135, ry=8)
    b += f'<path d="M40,150 Q40,48 152,44 Q258,48 262,150 L292,156 Q298,166 286,170 L30,170 Q20,162 40,150 Z" fill="#FBFBF8" stroke="#D5D3CB" stroke-width="2"/>'
    b += f'<path d="M150,46 Q158,90 156,150" stroke="#E2E0D8" stroke-width="10" fill="none"/>'
    b += f'<path d="M40,150 L262,150" stroke="{V}" stroke-width="7"/>'
    b += img("Logo_Reducido", 70, 86, 66)
    b += f'<rect x="196" y="98" width="38" height="14" rx="2" fill="{O}"/>'
    return wrap("0 0 310 190", b)


# ------------------------------------------------------------------ vehículo
def camioneta():
    body = ("M28,172 L28,132 Q30,118 50,115 L150,108 L202,62 Q210,54 224,54 L332,54 Q344,54 350,64 "
            "L374,110 L576,110 Q586,110 586,122 L586,176 Q586,186 576,186 L28,186 Z")
    b = SHADOW.format(cx=305, cy=222, rx=290, ry=9)
    b += f'<defs><clipPath id="cb"><path d="{body}"/></clipPath></defs>'
    b += f'<path d="{body}" fill="#FAFAF7" stroke="#CFCDC5" stroke-width="2"/>'
    b += f'<g clip-path="url(#cb)"><rect x="0" y="152" width="600" height="40" fill="{V}"/>'
    b += f'<polygon points="440,110 476,110 418,190 382,190" fill="{O}"/>'
    b += f'<polygon points="488,110 508,110 450,190 430,190" fill="{V}"/></g>'
    b += f'<path d="M214,68 L282,68 L282,106 L172,106 Z" fill="#3B4A4E"/>'
    b += f'<path d="M292,68 L338,68 L358,106 L292,106 Z" fill="#3B4A4E"/>'
    b += f'<path d="M286,62 L286,150 M372,110 L372,186" stroke="#CFCDC5" stroke-width="2"/>'
    b += f'<rect x="262" y="118" width="14" height="4" rx="2" fill="#9EA3A3"/>'
    b += f'<path d="M34,124 L58,122 L58,132 L34,134 Z" fill="{O}" opacity=".9"/>'
    for cx in (122, 482):
        b += f'<circle cx="{cx}" cy="186" r="42" fill="#2A2F30"/><circle cx="{cx}" cy="186" r="33" fill="#1C1F20"/>'
        b += f'<circle cx="{cx}" cy="186" r="17" fill="#A6ABAB"/><circle cx="{cx}" cy="186" r="6" fill="#6E7474"/>'
    b += img("Logo_Horizontal_Sin_Claim", 186, 116, 92)
    b += t(48, 175, 11, "TRABAJO QUE TRANSFORMA.", O, 700, ls=1.2)
    return wrap("0 0 610 236", b)


# ------------------------------------------------------------------ señalética
def cartel_obra():
    b = f'<rect x="88" y="180" width="10" height="110" fill="#7D8383"/><rect x="302" y="180" width="10" height="110" fill="#7D8383"/>'
    b += f'<rect x="30" y="16" width="340" height="200" fill="{V}"/>'
    b += f'<polygon points="300,16 370,16 370,216 185,216" fill="{VM}" opacity=".7"/>'
    b += img("Logo_Horizontal_Negativo", 46, 30, 170)
    y = 108
    for lab in ("OBRA", "COMITENTE", "UBICACIÓN", "PLAZO"):
        b += t(46, y, 8.5, lab, O, 700, ls=1.4)
        b += f'<line x1="118" y1="{y+1}" x2="300" y2="{y+1}" stroke="{B}" stroke-opacity=".35" stroke-width="1"/>'
        b += t(122, y - 2, 8, "[completar]", PI, 500, fam="Inter")
        y += 20
    b += f'<rect x="30" y="196" width="340" height="20" fill="{O}"/>'
    b += t(46, 210, 9, "COOPERATIVA DE TRABAJO 3T · MATRÍCULA INAES 66345", V, 700, ls=1)
    return wrap("0 0 400 300", b)


def placa_sede():
    b = SHADOW.format(cx=150, cy=196, rx=130, ry=5)
    b += f'<rect x="20" y="20" width="260" height="170" rx="4" fill="{G}"/>'
    b += f'<rect x="20" y="20" width="8" height="170" fill="{O}"/>'
    b += img("Isotipo_Negativo", 44, 40, 62)
    b += t(118, 62, 10, "COOPERATIVA DE TRABAJO", B, 700, ls=1.2)
    b += t(118, 76, 7.4, "3T DE LIMPIEZA Y RECICLADO LIMITADA", PI, 600, ls=.8)
    b += f'<line x1="44" y1="120" x2="258" y2="120" stroke="{B}" stroke-opacity=".2"/>'
    b += t(44, 142, 9, "Gavilán 5125 · San Justo", B, 500, fam="Inter")
    b += t(44, 158, 9, "La Matanza · Provincia de Buenos Aires", B, 500, fam="Inter")
    b += t(44, 176, 7.6, "MATRÍCULA INAES N.º 66345", O, 700, ls=1)
    return wrap("0 0 300 205", b)


def senal():
    b = f'<rect x="146" y="150" width="8" height="100" fill="#7D8383"/>'
    b += f'<rect x="60" y="20" width="180" height="140" rx="4" fill="{O}"/>'
    b += f'<rect x="60" y="20" width="180" height="34" rx="4" fill="{V}"/><rect x="60" y="44" width="180" height="10" fill="{V}"/>'
    b += img("Logo_Horizontal_Negativo_Sin_Claim", 72, 27, 80)
    b += t(150, 90, 15, "PRECAUCIÓN", V, 800, "middle", 1)
    b += t(150, 112, 11, "PERSONAL TRABAJANDO", V, 700, "middle", .8)
    b += f'<path d="M84,128 h132" stroke="{V}" stroke-width="2"/>'
    b += t(150, 146, 7.4, "TRABAJO QUE TRANSFORMA.", V, 700, "middle", 1.2)
    return wrap("0 0 300 255", b)


# ------------------------------------------------------------------ papelería
def hoja():
    b = SHADOW.format(cx=110, cy=302, rx=95, ry=4)
    b += f'<rect x="10" y="4" width="200" height="283" fill="#fff" stroke="#DDDBD3"/>'
    b += img("Logo_Horizontal_Sin_Claim", 24, 20, 74)
    b += t(196, 30, 5, "San Justo, [fecha]", PI, 500, "end", fam="Inter")
    for i, w in enumerate([120, 170, 165, 172, 150, 0, 168, 170, 160, 110, 0, 170, 140]):
        if w:
            b += f'<rect x="24" y="{70 + i*10}" width="{w}" height="3" rx="1.5" fill="#D9D7CF"/>'
    b += f'<rect x="10" y="262" width="200" height="25" fill="{V}"/><rect x="10" y="262" width="34" height="2.5" fill="{O}"/>'
    b += t(24, 276, 4.6, "Gavilán 5125 · San Justo · La Matanza · Buenos Aires", B, 500, fam="Inter")
    b += t(24, 282, 4.2, "Matrícula INAES 66345 · [teléfono] · [correo]", PI, 500, fam="Inter")
    return wrap("0 0 220 306", b)


def tarjeta_frente():
    b = f'<rect x="4" y="4" width="170" height="110" rx="3" fill="{V}"/>'
    b += f'<polygon points="128,4 174,4 174,114 64,114" fill="{VM}" opacity=".6"/>'
    b += img("Logo_Principal_Negativo", 22, 22, 62)
    b += t(22, 102, 5.4, "TRABAJO QUE TRANSFORMA.", O, 700, ls=.8)
    return wrap("0 0 178 118", b)


def tarjeta_dorso():
    b = f'<rect x="4" y="4" width="170" height="110" rx="3" fill="#fff" stroke="#DDDBD3"/>'
    b += f'<rect x="4" y="4" width="5" height="110" fill="{O}"/>'
    b += t(22, 34, 10, "Nombre Apellido", V, 700)
    b += t(22, 46, 6, "CARGO / ÁREA", PI, 600, ls=1)
    for i, s in enumerate(["[teléfono]", "[correo electrónico]", "Gavilán 5125, San Justo", "[sitio web]"]):
        b += t(22, 70 + i * 10, 6, s, G, 500, fam="Inter")
    b += img("Isotipo", 132, 64, 34)
    return wrap("0 0 178 118", b)


def carpeta():
    b = SHADOW.format(cx=110, cy=286, rx=96, ry=4)
    b += f'<rect x="12" y="8" width="196" height="272" rx="2" fill="{V}"/>'
    b += f'<polygon points="120,8 208,8 208,280 -40,280" fill="{VM}" opacity=".55"/>'
    b += f'<polygon points="176,190 190,190 140,280 126,280" fill="{O}"/>'
    b += f'<polygon points="196,190 204,190 154,280 146,280" fill="{O}" opacity=".5"/>'
    b += img("Logo_Principal_Negativo", 30, 34, 92)
    b += t(30, 240, 8, "PROPUESTA INSTITUCIONAL", B, 700, ls=1.4)
    b += t(30, 252, 6, "[Destinatario]", PI, 500, fam="Inter")
    return wrap("0 0 220 292", b)


def sobre():
    b = f'<rect x="4" y="4" width="252" height="126" fill="#fff" stroke="#DDDBD3"/>'
    b += img("Logo_Horizontal_Sin_Claim", 18, 16, 80)
    b += t(18, 118, 5, "Gavilán 5125 · San Justo · La Matanza", PI, 500, fam="Inter")
    b += f'<rect x="4" y="124" width="252" height="6" fill="{V}"/><rect x="4" y="124" width="40" height="6" fill="{O}"/>'
    b += f'<rect x="140" y="70" width="96" height="3" fill="#D9D7CF"/><rect x="140" y="80" width="80" height="3" fill="#D9D7CF"/><rect x="140" y="90" width="88" height="3" fill="#D9D7CF"/>'
    return wrap("0 0 260 134", b)


def credencial():
    b = SHADOW.format(cx=70, cy=226, rx=56, ry=4)
    b += f'<rect x="56" y="0" width="28" height="18" rx="3" fill="none" stroke="#9EA3A3" stroke-width="3"/>'
    b += f'<rect x="10" y="12" width="120" height="208" rx="6" fill="#fff" stroke="#DDDBD3"/>'
    b += f'<path d="M10,18 Q10,12 16,12 L124,12 Q130,12 130,18 L130,66 L10,66 Z" fill="{V}"/>'
    b += f'<rect x="64" y="17" width="12" height="3" rx="1.5" fill="#E8E6DE"/>'
    b += img("Logo_Horizontal_Negativo_Sin_Claim", 22, 32, 96)
    b += f'<rect x="45" y="78" width="50" height="58" fill="#E3E0D5"/>'
    b += t(70, 112, 6, "FOTO", PI, 700, "middle", 1)
    b += t(70, 154, 9.5, "Nombre Apellido", V, 700, "middle")
    b += t(70, 166, 6, "ASOCIADO/A", O, 700, "middle", 1.2)
    b += t(70, 182, 5.5, "N.º de asociado/a: [—]", G, 500, "middle", fam="Inter")
    b += f'<rect x="10" y="204" width="120" height="16" fill="{O}"/>'
    b += t(70, 215, 5.4, "MATRÍCULA INAES 66345", V, 700, "middle", 1)
    return wrap("0 0 140 232", b)


def slide():
    b = f'<rect width="320" height="180" fill="{V}"/>'
    b += f'<polygon points="210,0 320,0 320,180 106,180" fill="{VM}" opacity=".6"/>'
    b += f'<polygon points="262,0 280,0 176,180 158,180" fill="{O}"/>'
    b += img("Logo_Horizontal_Negativo_Sin_Claim", 20, 18, 82)
    b += t(20, 98, 17, "PROPUESTA DE", B, 800)
    b += t(20, 118, 17, "SERVICIOS", O, 800)
    b += t(20, 134, 6.4, "Para: [Organismo / Empresa] · [fecha]", PI, 500, fam="Inter")
    b += f'<rect x="20" y="160" width="20" height="2.5" fill="{O}"/>'
    return wrap("0 0 320 180", b)


def slide_contenido():
    b = f'<rect width="320" height="180" fill="{B}"/>'
    b += t(20, 30, 5.6, "02 · ÁREAS DE TRABAJO", O, 700, ls=1.2)
    b += t(20, 48, 13, "Soluciones integrales", V, 800)
    names = [("construccion", "Construcción"), ("vial", "Infraestructura"), ("espacios-verdes", "Espacios verdes"), ("capacitacion", "Capacitación")]
    for i, (ic, n) in enumerate(names):
        x = 20 + i * 72
        b += f'<rect x="{x}" y="70" width="64" height="82" fill="#fff" stroke="{AR}"/>'
        b += icon(ic, x + 8, 80, 16, "verde")
        b += t(x + 8, 116, 6.4, n, V, 700)
        b += f'<rect x="{x+8}" y="124" width="44" height="2" fill="#D9D7CF"/><rect x="{x+8}" y="130" width="36" height="2" fill="#D9D7CF"/>'
    b += img("Logo_Reducido", 286, 160, 18)
    return wrap("0 0 320 180", b)


# ------------------------------------------------------------------ redes
def post_servicio():
    b = f'<rect width="200" height="200" fill="{V}"/>'
    b += f'<polygon points="150,0 200,0 200,200 50,200" fill="{VM}" opacity=".55"/>'
    b += icon("espacios-verdes", 18, 22, 22)
    b += t(18, 112, 7, "LÍNEA DE TRABAJO", O, 700, ls=1.4)
    b += t(18, 134, 18, "ESPACIOS", B, 800)
    b += t(18, 154, 18, "VERDES", O, 800)
    b += f'<rect x="18" y="168" width="16" height="2.4" fill="{O}"/>'
    b += img("Logo_Reducido_Negativo", 162, 176, 22)
    return wrap("0 0 200 200", b)


def post_foto():
    b = f'<rect width="200" height="200" fill="#22403A"/>'
    b += f'<rect width="200" height="200" fill="url(#st)"/>'
    b += '<defs><pattern id="st" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(-60)"><rect width="1.2" height="14" fill="#D6A642" opacity=".12"/></pattern></defs>'
    b += t(100, 80, 7, "FOTOGRAFÍA PROPIA", PI, 700, "middle", 1.2)
    b += t(100, 92, 6, "(reemplazar por registro real)", PI, 500, "middle", fam="Inter")
    b += f'<rect x="0" y="140" width="200" height="60" fill="{V}"/><rect x="0" y="140" width="40" height="3" fill="{O}"/>'
    b += t(14, 164, 10, "Avance de obra", B, 800)
    b += t(14, 178, 6.4, "[Lugar] · [fecha] · [servicio]", PI, 500, fam="Inter")
    b += img("Logo_Reducido_Negativo", 164, 172, 22)
    return wrap("0 0 200 200", b)


def post_mensaje():
    b = f'<rect width="200" height="200" fill="{B}"/>'
    b += f'<rect x="0" y="0" width="6" height="200" fill="{O}"/>'
    b += t(22, 40, 7, "MODELO COOPERATIVO", O, 700, ls=1.4)
    b += t(22, 72, 13, "El trabajo", V, 800)
    b += t(22, 90, 13, "asociado también", V, 800)
    b += t(22, 108, 13, "construye", V, 800)
    b += t(22, 126, 13, "comunidad.", O, 800)
    b += img("Logo_Horizontal_Sin_Claim", 22, 164, 64)
    return wrap("0 0 200 200", b)


def story():
    b = f'<rect width="112" height="200" fill="{V}"/>'
    b += f'<polygon points="70,0 112,0 112,200 0,200 0,170" fill="{VM}" opacity=".55"/>'
    b += img("Logo_Horizontal_Negativo_Sin_Claim", 12, 16, 50)
    b += t(12, 88, 10, "TRABAJO", B, 800)
    b += t(12, 100, 10, "QUE", B, 800)
    b += t(12, 112, 10, "TRANSFORMA.", O, 800)
    b += f'<rect x="12" y="150" width="88" height="18" rx="9" fill="{O}"/>'
    b += t(56, 162, 5.6, "SOLICITÁ UNA PROPUESTA", V, 700, "middle", .5)
    return wrap("0 0 112 200", b)


def portada_redes():
    b = f'<rect width="600" height="200" fill="{V}"/>'
    b += f'<polygon points="380,0 600,0 600,200 265,200" fill="{VM}" opacity=".6"/>'
    b += f'<polygon points="470,0 494,0 379,200 355,200" fill="{O}"/>'
    b += f'<polygon points="510,0 522,0 407,200 395,200" fill="{O}" opacity=".5"/>'
    b += img("Logo_Horizontal_Negativo", 150, 66, 220)
    return wrap("0 0 600 200", b)
