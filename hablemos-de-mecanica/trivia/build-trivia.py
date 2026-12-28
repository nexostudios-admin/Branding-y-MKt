# Arma Hablemos_de_Mecanica_trivia.html (un solo archivo, con el logo adentro).
import base64, os
aqui = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(aqui, "fuente-trivia.html")).read()
logo = "data:image/png;base64," + base64.b64encode(open(os.path.join(aqui, "..", "assets", "logo.png"), "rb").read()).decode()
open(os.path.join(aqui, "Hablemos_de_Mecanica_trivia.html"), "w").write(src.replace("{{IMG:logo.png}}", logo).replace("{{JS:sala.js}}", open(os.path.join(aqui, "..", "sala.js")).read()))
