# Arma el editor de zócalos fijos de Crearte a partir de fuente.html (mismo esquema que la consola de Nexo):
#  - ../Crearte_zocalos_editables.html: un solo archivo con todo adentro, sin contraseña, para abrir en la compu (respaldo)
#  - web/: la versión online (GitHub Pages, carpeta crearte/)
#      index.html  ingreso con usuario y contraseña: el editor va cifrado adentro (AES-GCM, llave PBKDF2)
#      aire.html   la salida para vMix (Web Browser input): no pide clave, recibe lo que manda el editor por la sala
#      img/        logos e imágenes
# Uso: python3 build.py   (usuario y contraseña: CREARTE_USUARIO / CREARTE_CLAVE, por defecto Mago / Mago23)
import base64, hashlib, os, re, shutil
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
aqui = os.path.dirname(os.path.abspath(__file__)); raiz = os.path.dirname(aqui)
USUARIO = os.environ.get("CREARTE_USUARIO", "Mago"); CLAVE = os.environ.get("CREARTE_CLAVE", "Mago23")
def b64(r): return base64.b64encode(open(r, "rb").read()).decode()
src = open(os.path.join(aqui, "fuente.html")).read()
src = re.sub(r"\{\{JS:([^}]+)\}\}", lambda m: open(os.path.join(aqui, m.group(1))).read(), src)
fuentes = open(os.path.join(raiz, "assets", "fuentes", "fuentes.css")).read()
fuentes = re.sub(r"\{\{FONT:([^}]+)\}\}", lambda m: "data:font/woff2;base64," + b64(os.path.join(raiz, "assets", "fuentes", m.group(1))), fuentes)
src = src.replace("/*{{FUENTES}}*/", fuentes).replace("/*{{JSZIP}}*/", open(os.path.join(aqui, "jszip.min.js")).read())
HEAD = '<!DOCTYPE html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
def documento(s, extra=""):
    e = s.index("</style>") + len("</style>")
    return HEAD + extra + s[:e] + "\n</head>\n<body>\n" + s[e:] + "\n</body>\n</html>\n"
# 1) archivo único
uno = re.sub(r"\{\{IMG:([^}]+)\}\}", lambda m: "data:image/png;base64," + b64(os.path.join(raiz, "assets", m.group(1))), src)
uno = re.sub(r"\{\{ORIG:([^}]+)\}\}", lambda m: "data:image/png;base64," + b64(os.path.join(raiz, m.group(1))), uno)
open(os.path.join(raiz, "Crearte_zocalos_editables.html"), "w").write(documento(uno))
# 2) web
web = os.path.join(aqui, "web"); shutil.rmtree(web, ignore_errors=True); os.makedirs(os.path.join(web, "img", "originales"))
for n in set(re.findall(r"\{\{IMG:([^}]+)\}\}", src)) | {"logo-negro.png"}: shutil.copy(os.path.join(raiz, "assets", n), os.path.join(web, "img", n))
for n in set(re.findall(r"\{\{ORIG:([^}]+)\}\}", src)): shutil.copy(os.path.join(raiz, n), os.path.join(web, "img", "originales", os.path.basename(n)))
online = re.sub(r"\{\{IMG:([^}]+)\}\}", lambda m: "img/" + m.group(1), src)
online = re.sub(r"\{\{ORIG:([^}]+)\}\}", lambda m: "img/originales/" + os.path.basename(m.group(1)), online)
open(os.path.join(web, "aire.html"), "w").write(documento(online, "<script>window.SOLO_AIRE = true;</script>\n"))
sal, iv = os.urandom(16), os.urandom(12)
llave = hashlib.pbkdf2_hmac("sha256", (USUARIO.strip().lower() + ":" + CLAVE).encode(), sal, 200000, 32)
cif = base64.b64encode(sal + iv + AESGCM(llave).encrypt(iv, documento(online).encode(), None)).decode()
open(os.path.join(web, "index.html"), "w").write(open(os.path.join(aqui, "login.html")).read().replace("{{CIF}}", cif))
print("listo: archivo único %.2f MB · web: index %.0f KB, aire %.0f KB" % (os.path.getsize(os.path.join(raiz, "Crearte_zocalos_editables.html")) / 1e6, os.path.getsize(os.path.join(web, "index.html")) / 1e3, os.path.getsize(os.path.join(web, "aire.html")) / 1e3))
