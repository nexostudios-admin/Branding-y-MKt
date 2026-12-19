# Saca el fondo negro de las piezas que mandan los programas (JPG con neón sobre negro)
# y las deja en PNG transparente, recortadas y achicadas, listas para la consola.
#  - El negro conectado con el borde pasa a transparente.
#  - Cerca de ese fondo, el brillo del neón se convierte en transparencia ("unscreen"),
#    así el halo se funde sobre la cámara en vez de quedar como una mancha oscura.
# Uso: python3 recortar.py   (lee assets/originales/, escribe assets/piezas/)
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

aqui = os.path.dirname(os.path.abspath(__file__))
ORIG, DEST = os.path.join(aqui, "assets", "originales"), os.path.join(aqui, "assets", "piezas")
ANCHO_MAX = {"la-previa-tropical-logo": 440, "lpt-stream": 440}  # el resto: 1300


def recortar(ruta, ancho_max=1400, umbral=34, halo=26, techo=150):
    im = Image.open(ruta).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    lum = a.max(axis=2)
    h, w = lum.shape
    # 1) fondo = oscuro y conectado con el borde
    m = Image.fromarray(np.where(lum < umbral, 255, 0).astype(np.uint8))
    d = ImageDraw.Draw(m)
    for x in range(0, w, 7):
        for y in (0, h - 1):
            if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
    for y in range(0, h, 7):
        for x in (0, w - 1):
            if m.getpixel((x, y)) == 255: ImageDraw.floodfill(m, (x, y), 128)
    fondo = np.asarray(m) == 128
    # 2) zona de halo: el fondo agrandado unos píxeles
    z = Image.fromarray((fondo * 255).astype(np.uint8))
    for _ in range(max(1, halo // 4)): z = z.filter(ImageFilter.MaxFilter(9))
    zona = np.asarray(z) > 0
    # 3) en la zona, el brillo es la opacidad (y el color se des-oscurece); fuera de la zona, opaco
    alfa = np.ones_like(lum)
    al = np.clip(lum / techo, 0, 1)
    alfa[zona] = al[zona]
    alfa[fondo] = np.clip((lum[fondo] - 8) / techo, 0, 1)
    col = a.copy()
    k = np.maximum(alfa, 1e-3)[..., None]
    col = np.where(zona[..., None], np.clip(a / k, 0, 255), a)
    out = np.dstack([col, alfa * 255]).astype(np.uint8)
    img = Image.fromarray(out, "RGBA")
    caja = img.getchannel("A").point(lambda v: 255 if v > 10 else 0).getbbox()
    if caja:
        img = img.crop((max(0, caja[0] - 6), max(0, caja[1] - 6), min(w, caja[2] + 6), min(h, caja[3] + 6)))
    if img.width > ancho_max:
        img = img.resize((ancho_max, round(img.height * ancho_max / img.width)), Image.LANCZOS)
    return img


if __name__ == "__main__":
    os.makedirs(DEST, exist_ok=True)
    nombres = sys.argv[1:] or sorted(os.listdir(ORIG))
    for n in nombres:
        base = os.path.splitext(n)[0]
        img = recortar(os.path.join(ORIG, n), ANCHO_MAX.get(base, 1300))
        img.save(os.path.join(DEST, base + ".png"), optimize=True)
        print(base + ".png", img.size)
