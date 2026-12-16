"""Hoja de contacto por marca: una fila por día con posts, portada de cada carrusel y portada de cada reel.
Uso: python3 plantillas/hoja_contacto.py semana-01"""
import sys, glob, os
from PIL import Image, ImageDraw, ImageFont
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sem = sys.argv[1] if len(sys.argv) > 1 else 'semana-01'
n = sem.split('-')[-1].zfill(2)
F = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf', 22) if os.path.exists('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf') else ImageFont.load_default()
for marca in ['FABBenok', 'HUELGA_AFECTIVA']:
    base = os.path.join(raiz, 'PROYECTO', marca, 'DICIEMBRE', f'SEMANA_{n}')
    fechas = sorted({os.path.basename(f).split('_')[-3] if 'POST' in f else '' for f in glob.glob(base + '/POSTS/*.jpg')} - {''})
    W, H, g = 240, 300, 12
    hoja = Image.new('RGB', (130 + 9 * (W + g), len(fechas) * (H + 64 + g) + 20), '#5a5a5a')
    d = ImageDraw.Draw(hoja)
    for r, f in enumerate(fechas):
        y = 20 + r * (H + 64 + g)
        d.text((14, y + H // 2), f[5:], fill='white', font=F)
        fs = sorted(glob.glob(f'{base}/POSTS/*{f}_POST_*.jpg')) + sorted(glob.glob(f'{base}/CARRUSELES/*{f}_CARRUSEL_0?_01.jpg')) + sorted(glob.glob(f'{base}/REELS/*{f}_REEL_*.jpg'))
        for c, p in enumerate(fs):
            im = Image.open(p); im.thumbnail((W, H + 60))
            hoja.paste(im, (130 + c * (W + g), y))
    out = os.path.join(raiz, sem, f'hoja_contacto_{marca}.jpg')
    hoja.save(out, quality=85); print(out)
