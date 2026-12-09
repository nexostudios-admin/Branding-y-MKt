"""Foto de perfil de WhatsApp para Juan Pablo Cucci (secretario de 3T).

Cuadrado de 1080 × 1080 con todo el contenido dentro del círculo que recorta WhatsApp.
El texto se convierte en trazos para que el SVG no dependa de las fuentes instaladas.
Uso: python3 perfil_whatsapp.py  →  ../03_RECURSOS/Redes/Perfil_WhatsApp_Juan_Pablo_Cucci{,_Claro}.svg
"""
from logos import ROOT, VERDE, OCRE, BLANCO, GRAFITO, mark_3t, text_run, svg

OUT = ROOT / "03_RECURSOS/Redes"
S = 1080
C = S / 2

NOMBRE = ("JUAN PABLO", "CUCCI")
CARGO = "SECRETARIO"
ENTIDAD = "COOPERATIVA DE TRABAJO 3T"


def perfil(bg, plano, c3, cT, cnombre, capellido, cchico, aro):
    m = mark_3t(0, 0, 300)
    x0 = C - m["w"] / 2
    m = mark_3t(x0, 0, 300)
    m = mark_3t(x0, 455 - m["bottom"], 300)  # base óptica del 3T en y = 455

    n1, _ = text_run(NOMBRE[0], 800, 86, C, 618, tracking=0.02, anchor="middle")
    n2, _ = text_run(NOMBRE[1], 800, 86, C, 712, tracking=0.08, anchor="middle")
    cargo, wc = text_run(CARGO, 700, 30, C, 790, tracking=0.24, anchor="middle")
    ent, _ = text_run(ENTIDAD, 600, 24, C, 838, tracking=0.2, anchor="middle")

    hexa = ("M52 0l52 30v60L52 120 0 90V30zM52 120v60")
    body = f'''<defs>
  <pattern id="hex" width="104" height="180" patternUnits="userSpaceOnUse">
    <path d="{hexa}" fill="none" stroke="{OCRE}" stroke-opacity=".13" stroke-width="2.4"/>
  </pattern>
  <clipPath id="circ"><circle cx="{C}" cy="{C}" r="{C}"/></clipPath>
</defs>
<rect width="{S}" height="{S}" fill="{bg}"/>
<g clip-path="url(#circ)">
  <path d="M900 -40 L1300 -40 L1300 1120 L230 1120 Z" fill="{plano}" opacity=".55"/>
  <rect width="{S}" height="{S}" fill="url(#hex)"/>
</g>
<circle cx="{C}" cy="{C}" r="{C - 26}" fill="none" stroke="{aro}" stroke-width="14"/>
<rect x="{C - 60}" y="502" width="120" height="10" fill="{OCRE}"/>
<path fill="{c3}" d="{m["p3"]}"/>
<path fill="{cT}" d="{m["pT"]}"/>
<path fill="{cnombre}" d="{n1}"/>
<path fill="{capellido}" d="{n2}"/>
<path fill="{cchico}" d="{cargo}"/>
<path fill="{cchico}" d="{ent}"/>'''
    return svg(S, S, body, "Juan Pablo Cucci · Secretario · 3T Cooperativa de Trabajo")


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    versiones = {
        "Perfil_WhatsApp_Juan_Pablo_Cucci": perfil(VERDE, "#2A4640", BLANCO, OCRE, BLANCO, OCRE, "#B9BFBC", OCRE),
        "Perfil_WhatsApp_Juan_Pablo_Cucci_Claro": perfil(BLANCO, "#E3E0D5", VERDE, OCRE, VERDE, "#7A5A12", GRAFITO, VERDE),
    }
    for nombre, contenido in versiones.items():
        (OUT / f"{nombre}.svg").write_text(contenido, encoding="utf-8")
        print(nombre)
