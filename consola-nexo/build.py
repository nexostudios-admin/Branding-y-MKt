# Arma la consola a partir de fuente.html:
#  - Nexo_consola_zocalos.html: un solo archivo con todo adentro, para abrir con Chrome en la compu de vMix (respaldo sin web)
#  - web/: la consola online (GitHub Pages, carpeta consola-nexo/)
#      index.html  login (usuario y contraseña): la consola va cifrada adentro y solo se abre con la clave
#      aire.html   la salida para vMix (Web Browser input): no pide clave, no tiene panel, recibe lo que manda la consola
#      img/        las imágenes de los programas
# Uso: python3 build.py            (usuario y contraseña: los de USUARIO y CLAVE, o las variables CONSOLA_USUARIO / CONSOLA_CLAVE)
import base64, hashlib, os, re, shutil
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

aqui = os.path.dirname(os.path.abspath(__file__))
USUARIO = os.environ.get("CONSOLA_USUARIO", "Mago")
CLAVE = os.environ.get("CONSOLA_CLAVE", "Mago23")
fuente = open(os.path.join(aqui, "fuente.html")).read()
fuente = re.sub(r"\{\{JS:([^}]+)\}\}", lambda m: open(os.path.join(aqui, m.group(1))).read(), fuente)
HEAD = '<!doctype html>\n<html lang="es">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'

def documento(src, extra_head=""):
    e = src.index("</style>") + len("</style>")
    return HEAD + extra_head + src[:e] + "\n</head>\n<body>\n" + src[e:] + "\n</body>\n</html>\n"

# 1) Archivo único con las imágenes adentro
def dato(m):
    nombre = m.group(1)
    tipo = "image/png" if nombre.endswith(".png") else "image/jpeg"
    return "data:%s;base64,%s" % (tipo, base64.b64encode(open(os.path.join(aqui, "assets", nombre), "rb").read()).decode())
open(os.path.join(aqui, "Nexo_consola_zocalos.html"), "w").write(documento(re.sub(r"\{\{IMG:([^}]+)\}\}", dato, fuente)))

# 2) Web
web = os.path.join(aqui, "web")
shutil.rmtree(web, ignore_errors=True); os.makedirs(os.path.join(web, "img"))
usadas = set(re.findall(r"\{\{IMG:([^}]+)\}\}", fuente)) | {"nexo.png"}
for n in usadas:
    os.makedirs(os.path.dirname(os.path.join(web, "img", n)), exist_ok=True)
    shutil.copy(os.path.join(aqui, "assets", n), os.path.join(web, "img", n))
online = re.sub(r"\{\{IMG:([^}]+)\}\}", lambda m: "img/" + m.group(1), fuente)
open(os.path.join(web, "aire.html"), "w").write(documento(online, "<script>window.SOLO_AIRE = true;</script>\n"))

consola = documento(online).encode()
sal, iv = os.urandom(16), os.urandom(12)
llave = hashlib.pbkdf2_hmac("sha256", (USUARIO.strip().lower() + ":" + CLAVE).encode(), sal, 200000, 32)
cif = base64.b64encode(sal + iv + AESGCM(llave).encrypt(iv, consola, None)).decode()
login = open(os.path.join(aqui, "login.html")).read().replace("{{CIF}}", cif)
open(os.path.join(web, "index.html"), "w").write(login)
print("listo: archivo único %.2f MB · web: index %.0f KB, aire %.0f KB" % (
    os.path.getsize(os.path.join(aqui, "Nexo_consola_zocalos.html")) / 1e6,
    os.path.getsize(os.path.join(web, "index.html")) / 1e3, os.path.getsize(os.path.join(web, "aire.html")) / 1e3))
