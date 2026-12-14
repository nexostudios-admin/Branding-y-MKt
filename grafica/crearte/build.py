# Arma la gráfica de Crearte a partir de fuente.html, con imágenes y tipografía adentro:
#  - grafica-artifact.html: para publicar online (la plataforma agrega el esqueleto del documento)
#  - Crearte_grafica.html: documento completo para abrir en la compu de vMix, sin depender de internet
import base64, os, re
aqui = os.path.dirname(os.path.abspath(__file__))
A = lambda *p: os.path.join(aqui, "assets", *p)
def b64(ruta): return base64.b64encode(open(ruta, "rb").read()).decode()
src = open(os.path.join(aqui, "fuente.html")).read()
fuentes = open(A("fuentes", "fuentes.css")).read()
fuentes = re.sub(r"\{\{FONT:([^}]+)\}\}", lambda m: "data:font/woff2;base64," + b64(A("fuentes", m.group(1))), fuentes)
src = src.replace("/*{{FUENTES}}*/", fuentes)
src = re.sub(r"\{\{IMG:([^}]+)\}\}", lambda m: "data:image/png;base64," + b64(A(m.group(1))), src)
open(os.path.join(aqui, "grafica-artifact.html"), "w").write(src)
head = '<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
e = src.index("</style>") + len("</style>")
open(os.path.join(aqui, "Crearte_grafica.html"), "w").write(head + src[:e] + "\n</head>\n<body>\n" + src[e:] + "\n</body>\n</html>\n")
