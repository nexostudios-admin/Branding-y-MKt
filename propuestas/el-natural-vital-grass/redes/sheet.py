# Hoja de contacto por carrusel (para revisar y presentar)
import json, glob
from PIL import Image
for c in json.load(open('carruseles.json')):
    fs = sorted(glob.glob(f'png/{c["key"]}/*.png'))
    w, h, g = 360, 450, 16
    cols = 4
    rows = -(-len(fs) // cols)
    S = Image.new('RGB', (cols * w + (cols + 1) * g, rows * h + (rows + 1) * g), '#d8d2c0')
    for i, f in enumerate(fs):
        im = Image.open(f).convert('RGB').resize((w, h), Image.LANCZOS)
        S.paste(im, (g + (i % cols) * (w + g), g + (i // cols) * (h + g)))
    S.save(f'png/{c["key"]}.jpg', quality=88)
