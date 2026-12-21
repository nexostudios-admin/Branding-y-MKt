# Arma el editor de zócalos fijos con imágenes, tipografía y JSZip adentro:
#  - Crearte_zocalos_editables.html: archivo completo, funciona sin internet (para la compu de vMix)
import base64, os, re
aqui = os.path.dirname(os.path.abspath(__file__)); raiz = os.path.dirname(aqui)
def b64(r): return base64.b64encode(open(r, "rb").read()).decode()
src = open(os.path.join(aqui, "fuente.html")).read()
fuentes = open(os.path.join(raiz, "assets", "fuentes", "fuentes.css")).read()
fuentes = re.sub(r"\{\{FONT:([^}]+)\}\}", lambda m: "data:font/woff2;base64," + b64(os.path.join(raiz, "assets", "fuentes", m.group(1))), fuentes)
src = src.replace("/*{{FUENTES}}*/", fuentes)
src = re.sub(r"\{\{IMG:([^}]+)\}\}", lambda m: "data:image/png;base64," + b64(os.path.join(raiz, "assets", m.group(1))), src)
src = re.sub(r"\{\{ORIG:([^}]+)\}\}", lambda m: "data:image/png;base64," + b64(os.path.join(raiz, m.group(1))), src)
src = src.replace("/*{{JSZIP}}*/", open(os.path.join(aqui, "jszip.min.js")).read())
head = '<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
e = src.index("</style>") + len("</style>")
open(os.path.join(raiz, "Crearte_zocalos_editables.html"), "w").write(head + src[:e] + "\n</head>\n<body>\n" + src[e:] + "\n</body>\n</html>\n")
