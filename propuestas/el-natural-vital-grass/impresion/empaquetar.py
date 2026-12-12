# Arma "marca/13 Diseños de impresión y packaging": PDF RGB + CMYK (Ghostscript), PNG 300 dpi y SVG de una tinta.
# Orden: python3 vectorizar.py · python3 gen_impresion.py · node render.js · python3 gen_fichas.py · node render_guia.js · python3 empaquetar.py
import json, shutil, subprocess, re
from pathlib import Path

R = Path(__file__).resolve().parent
OUT = R / 'build' / 'out'
DEST = R.parent / 'marca' / '13 Diseños de impresión y packaging'
docs = json.load(open(R / 'build' / 'docs.json'))

if DEST.exists():
    shutil.rmtree(DEST)
DEST.mkdir(parents=True)


def cmyk(src, dst):
    subprocess.run(['gs', '-q', '-dNOPAUSE', '-dBATCH', '-sDEVICE=pdfwrite', '-sColorConversionStrategy=CMYK',
                    '-sProcessColorModel=DeviceCMYK', '-dCompatibilityLevel=1.6', f'-sOutputFile={dst}', str(src)], check=True)


def svg(nombre, color, w_mm, dst):
    s = (R / 'vec' / f'{nombre}.svg').read_text()
    vb = [float(x) for x in re.search(r'viewBox="([^"]+)"', s).group(1).split()]
    h_mm = w_mm * vb[3] / vb[2]
    s = s.replace('<svg ', f'<svg width="{w_mm:.2f}mm" height="{h_mm:.2f}mm" ', 1).replace('currentColor', color)
    dst.write_text('<?xml version="1.0" encoding="UTF-8"?>\n<!-- El Natural · Nexo Social Media · vector de una tinta, tamaño real -->\n' + s)


SUB = {'03 Gorras': lambda n: 'Gorra verde · bordado arena' if 'prenda-verde' in n else 'Gorra arena · bordado verde',
       '04 Remeras': lambda n: 'Remera verde · estampa arena' if 'prenda-verde' in n else 'Remera arena · estampa verde',
       '05 Delantales': lambda n: 'Delantal verde · estampa arena' if 'prenda-verde' in n else 'Delantal arena · estampa verde',
       '07 Logos vectoriales': lambda n: n.split('_')[0]}

for d in docs:
    carpeta = DEST / d['carpeta']
    if d['carpeta'] in SUB:
        carpeta = carpeta / SUB[d['carpeta']](d['nombre'])
    carpeta.mkdir(parents=True, exist_ok=True)
    src = OUT / d['carpeta']
    n = d['nombre']
    if d['transparente']:
        shutil.copy(src / f'{n}.pdf', carpeta / f'{n}.pdf')
        if d['carpeta'] != '07 Logos vectoriales':
            shutil.copy(src / f'{n}.png', carpeta / f'{n}_300dpi.png')
        if d.get('svg'):
            svg(*d['svg'], carpeta / f'{n}.svg')
    else:
        shutil.copy(src / f'{n}.pdf', carpeta / f'{n}_RGB.pdf')
        cmyk(src / f'{n}.pdf', carpeta / f'{n}_CMYK_imprenta.pdf')
        for p in sorted(src.glob(f'{n}*.png')):
            shutil.copy(p, carpeta / p.name.replace('.png', '_300dpi.png'))

g = DEST / '00 Guía de impresión'
g.mkdir(exist_ok=True)
shutil.copy(OUT / 'Guia_de_impresion_El_Natural.pdf', g / 'Guia_de_impresion_El_Natural.pdf')
(g / 'LEEME.txt').write_text('''EL NATURAL · VITAL GRASS — DISEÑOS DE IMPRESIÓN Y PACKAGING
Nexo Social Media · diciembre 2026

Empezá por "Guia_de_impresion_El_Natural.pdf": fichas técnicas con medidas, ubicación, colores y técnica sugerida.

01 Etiquetas y packaging · 02 Tarjetas personales
  *_CMYK_imprenta.pdf  → el que se manda a imprenta (sangrado 3 mm, marcas de corte; troquel en la última página, en magenta, no se imprime)
  *_RGB.pdf            → para impresión digital o revisión
  *_300dpi.png         → vista al corte, 300 dpi
  Medidas de etiquetas y faja: de referencia, ajustar al envase y la caja finales.
  Dorso de la etiqueta: completar RNE, RNPA, contenido neto, lote, vencimiento, elaborador e información nutricional antes de imprimir.
  Tarjeta personal: plantilla; se completa con los datos de cada persona.

03 Gorras · 04 Remeras · 05 Delantales · 06 Tote bag
  Artes de una tinta a tamaño real, fondo transparente: PDF vectorial, SVG (donde es solo logo) y PNG 300 dpi.
  Combinaciones: prenda verde con estampa arena, y prenda arena o cruda con estampa verde.

07 Logos vectoriales
  Isotipo, logo apilado, logo con bajada (el-natural), palabra EL NATURAL y Vital Grass en bosque, hoja, arena, marfil, negro y blanco (SVG y PDF).

Colores (CMYK de referencia; Pantone a definir con prueba de color):
  Verde bosque #123F2B · C91 M50 Y81 K56
  Verde hoja   #397D3A · C80 M24 Y92 K28
  Verde brote  #88C34A · C53 M0 Y87 K0
  Arena        #EBD091 · C6 M16 Y50 K0
  Marfil       #F4EFDF · C3 M5 Y14 K0 (referencia)
  Tierra       #6C4A28 · C20 M61 Y86 K45
''')
print(sum(1 for _ in DEST.rglob('*') if _.is_file()), 'archivos')
