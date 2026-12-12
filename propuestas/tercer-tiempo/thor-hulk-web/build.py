"""Genera index.html a partir de plantilla.html + el banco de preguntas (json con clave "lista")."""
import base64, json, math, sys, pathlib
aqui = pathlib.Path(__file__).parent
lista = json.load(open(sys.argv[1], encoding='utf-8'))['lista']
data = base64.b64encode(json.dumps(lista, ensure_ascii=False).encode('utf-8')).decode()
pts = []
for k in range(24):
    r = 50 if k % 2 == 0 else 36
    a = math.pi * 2 * k / 24
    pts.append(f"{50 + r*math.cos(a):.1f}% {50 + r*math.sin(a):.1f}%")
star = 'polygon(' + ','.join(pts) + ')'
html = (aqui / 'plantilla.html').read_text(encoding='utf-8').replace('__DATA__', data).replace('__STAR__', star)
(aqui / 'index.html').write_text(html, encoding='utf-8')
print('ok', len(lista), 'preguntas')
