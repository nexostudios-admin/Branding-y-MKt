# Arma ctr-biblia-y-plan-movil.html con el estilo y el paginador de la campaña 2027.
import re, pathlib
d = pathlib.Path(__file__).parent
base = (d / 'ctr-lanzamiento-2027-movil.html').read_text()
head = base[:base.index('<div id="src">')]
script = base[base.index('<script>'):]
head = re.sub(r'<title>.*?</title>', '<title>Con Todo Respeto · Biblia y plan</title>', head)
script = script.replace("'<span>Con Todo Respeto · 2027</span>", "'<span>Con Todo Respeto · Biblia</span>")
body = (d / 'biblia-cuerpo.html').read_text()
(d / 'ctr-biblia-y-plan-movil.html').write_text(head + '<div id="src">\n' + body + '\n</div>\n\n' + script)
