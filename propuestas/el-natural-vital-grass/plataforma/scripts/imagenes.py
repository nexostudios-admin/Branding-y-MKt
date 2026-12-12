"""Optimiza fotos para el sitio: genera WebP en 480, 640, 800 y 1280 px (o el ancho original si es menor).

Uso:  python3 scripts/imagenes.py ruta/a/foto.jpg [otra.jpg ...]
Salida: public/img/fotos/<nombre>-<ancho>.webp
Después, sumar la proporción de la foto en src/components/Foto.tsx (PROP) y usar <Foto nombre="<nombre>" alt="…" />.
"""
import sys
from pathlib import Path
from PIL import Image

DESTINO = Path(__file__).resolve().parent.parent / "public/img/fotos"

for ruta in sys.argv[1:]:
    im = Image.open(ruta).convert("RGB")
    nombre = Path(ruta).stem.lower().replace(" ", "-")
    for w in (480, 640, 800, 1280):
        ancho = min(w, im.width)
        r = im.resize((ancho, round(im.height * ancho / im.width)), Image.LANCZOS) if im.width > ancho else im
        r.save(DESTINO / f"{nombre}-{ancho}.webp", "WEBP", quality=80, method=6)
    print(f"{nombre}: {im.width}x{im.height} → proporción {im.width}/{im.height}")
