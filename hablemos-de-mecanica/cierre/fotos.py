# Saca las fotos del video resumen (vertical, con franjas negras): una por corte, recortada, agrandada, y su fondo desenfocado.
# Uso: python3 cierre/fotos.py  -> cierre/fotos/NN.jpg, NN-fondo.jpg y fotos.js (con los tiempos de cada corte)
import subprocess, os, json, numpy as np
from PIL import Image, ImageFilter
aqui = os.path.dirname(os.path.abspath(__file__)); V = os.path.join(aqui, "originales", "resumen-2026.mp4"); F = os.path.join(aqui, "fotos")
W, H, FPS = 576, 1024, 24
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
g = a[:, ::4, ::4].mean(3)
cortes = [0] + [i for i in range(1, len(a)) if np.abs(g[i] - g[i - 1]).mean() > 18] + [len(a)]
lista = []
for n, (i, f) in enumerate(zip(cortes, cortes[1:])):
    im = a[i if n == 0 else (i + f) // 2]  # la primera, antes de que aparezca el título del video original
    y = im.mean(2) > 28
    r = np.where(y.mean(1) > .06)[0]; y0, y1 = int(r[0]), int(r[-1]) + 1
    y0 = min(y0, H - y1); y1 = H - y0  # las franjas son simétricas: una foto con un borde oscuro no se recorta de más
    if y0: y0 += 2; y1 -= 2
    foto = Image.fromarray(im[y0:y1]); k = min(1200 / foto.width, 940 / foto.height) * 1.06
    grande = foto.resize((round(foto.width * k), round(foto.height * k)), Image.LANCZOS).filter(ImageFilter.UnsharpMask(1.6, 60, 2))
    grande.save(os.path.join(F, "%02d.jpg" % n), quality=93)
    z = max(1920 / foto.width, 1080 / foto.height) / 4
    foto.resize((round(foto.width * z), round(foto.height * z)), Image.LANCZOS).filter(ImageFilter.GaussianBlur(9)).save(os.path.join(F, "%02d-fondo.jpg" % n), quality=88)
    lista.append({"t": round(i / FPS, 3), "p": round(foto.width / foto.height, 4)})
open(os.path.join(F, "fotos.js"), "w").write("window.FOTOS = " + json.dumps(lista) + "; window.FIN = " + str(round(len(a) / FPS, 3)) + ";\n")
print(len(lista), "fotos;", set(x["p"] for x in lista))
