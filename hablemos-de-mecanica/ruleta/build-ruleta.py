# Arma la ruleta en un solo archivo (logo y QR adentro). Uso: python3 ruleta/build-ruleta.py
import base64, os, re
aqui = os.path.dirname(os.path.abspath(__file__)); raiz = os.path.dirname(aqui)
s = open(os.path.join(aqui, "fuente-ruleta.html")).read()
s = re.sub(r"\{\{IMG:([^}]+)\}\}", lambda m: "data:image/png;base64," + base64.b64encode(open(os.path.join(raiz, "assets", m.group(1)), "rb").read()).decode(), s)
s = re.sub(r"\{\{JS:([^}]+)\}\}", lambda m: open(os.path.join(raiz, m.group(1))).read(), s)
open(os.path.join(aqui, "Hablemos_de_Mecanica_ruleta.html"), "w").write(s); print("ruleta lista", len(s) // 1024, "KB")
