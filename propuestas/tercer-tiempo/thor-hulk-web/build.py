"""Genera index.html a partir de plantilla.html + el banco de preguntas (json con clave "lista").
Las preguntas quedan cifradas (AES-GCM, clave PBKDF2 del usuario y contraseña del operador).
Uso: THHC_USUARIO=... THHC_CLAVE=... python3 build.py banco.json"""
import base64, json, math, os, sys, pathlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
aqui = pathlib.Path(__file__).parent
lista = json.load(open(sys.argv[1], encoding='utf-8'))['lista']
usuario, clave = os.environ['THHC_USUARIO'], os.environ['THHC_CLAVE']
salt, iv = os.urandom(16), os.urandom(12)
llave = PBKDF2HMAC(hashes.SHA256(), 32, salt, 200000).derive((usuario.strip().lower() + ':' + clave).encode())
ct = AESGCM(llave).encrypt(iv, json.dumps(lista, ensure_ascii=False).encode('utf-8'), None)
cifrado = base64.b64encode(salt + iv + ct).decode()
pts = []
for k in range(24):
    r = 50 if k % 2 == 0 else 36
    a = math.pi * 2 * k / 24
    pts.append(f"{50 + r*math.cos(a):.1f}% {50 + r*math.sin(a):.1f}%")
star = 'polygon(' + ','.join(pts) + ')'
html = (aqui / 'plantilla.html').read_text(encoding='utf-8').replace('__CIFRADO__', cifrado).replace('__STAR__', star)
(aqui / 'index.html').write_text(html, encoding='utf-8')
print('ok', len(lista), 'preguntas cifradas')
