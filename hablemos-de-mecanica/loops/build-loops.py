# Arma Hablemos_de_Mecanica_loops.html (un solo archivo, con el logo y los eventos del motor adentro).
# Se abre con #previa o #volvemos al final del link.
import base64, json, os
aqui = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(aqui, "fuente-loops.html")).read()
logo = "data:image/png;base64," + base64.b64encode(open(os.path.join(aqui, "..", "assets", "logo-loop.png"), "rb").read()).decode()
ev = json.load(open(os.path.join(aqui, "eventos.json"))); ev.pop("_nota", None)
src = src.replace("{{IMG:logo-loop.png}}", logo).replace("{{EVENTOS}}", json.dumps(ev))
open(os.path.join(aqui, "Hablemos_de_Mecanica_loops.html"), "w").write(src)
