"""Fotos reales tomadas en el local (las manda Guido) → fotos de producto con el branding de Masherr.

1. Guardar las fotos originales en planilla/fotos_reales/ (JPG del celular, tal cual).
2. Agregar el producto en fotos_reales.json:
     "<nombre del producto como está en la planilla>": {"slug": "<nombre-corto>", "fotos": [["archivo.jpg", [x0, y0, x1, y1], giro], ...]}
   El recorte [x0, y0, x1, y1] y el giro (grados, antihorario) son opcionales (en píxeles de la foto original) y sirve para sacar mesa o fondo de más.
3. python3 planilla/fotos_reales.py  → genera las imágenes y actualiza fotos_oficiales.json.
   La próxima publicación de la web ya muestra las fotos nuevas:
   - producto con placa: las fotos reales la reemplazan;
   - producto que ya tiene foto (oficial): poner "agregar_a": ["<nombre exacto del producto>"] y se suman como fotos extra.

Diseño: la foto va en una tarjeta con borde blanco y sombra sobre el fondo gris de marca (ráfaga del logo),
con el logo de Masherr abajo a la izquierda y la franja azul, igual que el resto del catálogo.
"""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps

AQUI = Path(__file__).parent
WEB = AQUI.parent
SITIO = WEB / 'sitio'
sys.path.insert(0, str(WEB)); sys.path.insert(0, str(AQUI))
from marco import _fondo, T  # noqa: E402
from planilla import norm  # noqa: E402

LOGO = Image.open(SITIO / 'assets/img/masher-logo-azul.webp').convert('RGBA')

def redondear(im, r):
    m = Image.new('L', im.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], r, fill=255)
    out = im.convert('RGBA'); out.putalpha(m)
    return out

def componer(foto):
    lienzo = _fondo(LOGO)
    caja_w, caja_h, cy = 900, 760, 478
    f = foto.copy()
    esc = min(caja_w / f.width, caja_h / f.height)
    f = f.resize((round(f.width * esc), round(f.height * esc)), Image.LANCZOS)
    borde = 12
    tarjeta = Image.new('RGB', (f.width + 2 * borde, f.height + 2 * borde), (255, 255, 255))
    tarjeta.paste(f, (borde, borde))
    tarjeta = redondear(tarjeta, 22)
    x, y = (T - tarjeta.width) // 2, cy - tarjeta.height // 2
    sh = Image.new('RGBA', (tarjeta.width + 80, tarjeta.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([40, 40, tarjeta.width + 40, tarjeta.height + 40], 22, fill=(8, 9, 11, 70))
    sh = sh.filter(ImageFilter.GaussianBlur(20))
    lienzo.paste(sh, (x - 40 + 6, y - 40 + 22), sh)
    lienzo.paste(tarjeta, (x, y), tarjeta)
    return lienzo

def main():
    cfg = json.loads((AQUI / 'fotos_reales.json').read_text(encoding='utf-8'))
    ofi_path = AQUI / 'fotos_oficiales.json'
    ofi = json.loads(ofi_path.read_text(encoding='utf-8'))
    for nombre, d in cfg.items():
        bases = []
        for i, item in enumerate(d['fotos']):
            archivo, caja, giro = (list(item) + [None, 0])[:3] if isinstance(item, list) else (item, None, 0)
            foto = ImageOps.exif_transpose(Image.open(AQUI / 'fotos_reales' / archivo)).convert('RGB')
            if caja:
                x0, y0, x1, y1 = caja
                # fotos muy apaisadas se ven chicas en el cuadrado: se amplía el recorte en alto hasta 4:3 (sin salir de la foto)
                falta = round((x1 - x0) / 1.34) - (y1 - y0)
                if falta > 0:
                    y0 = max(0, y0 - falta // 2); y1 = min(foto.height, y0 + round((x1 - x0) / 1.34)); y0 = max(0, y1 - round((x1 - x0) / 1.34))
                foto = foto.crop((x0, y0, x1, y1))
            if giro: foto = foto.rotate(giro, expand=True)  # grados, antihorario
            base = f"real-{d['slug']}-{i}"
            # original recortado (para el og y por si se rehace el marco) y versión con marca ya lista
            orig = SITIO / 'img/productos' / base
            sq = ImageOps.pad(foto, (T, T), color=(255, 255, 255))
            sq.save(f'{orig}-1024-1024.webp', quality=86, method=5)
            sq.resize((480, 480), Image.LANCZOS).save(f'{orig}-480-0.webp', quality=84, method=5)
            out = componer(foto)
            marca = SITIO / 'img/marca' / base
            out.save(f'{marca}-1024-1024.webp', quality=86, method=5)
            out.resize((480, 480), Image.LANCZOS).save(f'{marca}-480-0.webp', quality=84, method=5)
            bases.append(f'img/productos/{base}')
        ofi[norm(nombre)] = bases
        print(f'{nombre}: {len(bases)} foto(s)')
    ofi_path.write_text(json.dumps(ofi, ensure_ascii=False, indent=0), encoding='utf-8')

if __name__ == '__main__':
    main()
