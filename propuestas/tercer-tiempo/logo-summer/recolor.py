# Versión summer del logo Tercer Tiempo: el verde pasa a un degradé de atardecer y las salpicaduras a turquesa.
import numpy as np, colorsys, sys
from PIL import Image
src, out = sys.argv[1], sys.argv[2]
im = Image.open(src).convert("RGBA"); a = np.asarray(im).astype(np.float32) / 255
rgb, al = a[..., :3], a[..., 3]
mx, mn = rgb.max(-1), rgb.min(-1); v = mx; s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-6), 0)
r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
verde = (g >= r) & (g >= b) & (s > 0.18)
H, W = al.shape; yy, xx = np.mgrid[0:H, 0:W]
# centro y radio del anillo del logo (en proporción a la imagen de 760x458)
cx, cy, rr = W * 0.50, H * 0.33, H * 0.31
d = np.hypot(xx - cx, yy - cy)
t = np.clip((yy / H - 0.05) / 0.9, 0, 1)
# degradé vertical: amarillo sol -> naranja -> coral
stops = np.array([[255, 214, 70], [255, 154, 47], [255, 80, 110]]) / 255
seg = np.where(t < .5, 0, 1); f = np.where(t < .5, t / .5, (t - .5) / .5)[..., None]
grad = np.where(seg[..., None] == 0, stops[0] * (1 - f) + stops[1] * f, stops[1] * (1 - f) + stops[2] * f)
turq = np.array([47, 212, 224]) / 255
salp = (d > rr * 1.12) & (yy < H * 0.52)          # salpicaduras alrededor del círculo
objetivo = np.where(salp[..., None], turq, grad)
# conservar luz y brillo del original: la luminosidad manda, la saturación decide cuánto color entra
lum = (0.2 * r + 0.7 * g + 0.1 * b)[..., None] / 0.85
color = np.clip(objetivo * np.clip(lum * 1.15, 0, 1.25), 0, 1)
blanco = 1 - s[..., None]
nuevo = color * (s[..., None]) + np.clip(lum, 0, 1) * blanco * np.array([1, .97, .9])
out_rgb = np.where(verde[..., None], nuevo, rgb)
o = np.dstack([out_rgb, al]); Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)).save(out)
