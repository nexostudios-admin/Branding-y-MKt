import json, os, re, sys, glob
sys.path.insert(0, '/tmp/claude-0/s/482607124701/scratchpad/piezas')
from generar import CATS, especificaciones, APP
import unicodedata
def tag(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    return '#' + re.sub(r'[^A-Za-z0-9]', '', s.title())
from PIL import Image
R = '/home/user/Branding-y-MKt/piezas-redes'
PUB = f'{APP}/public/vendedores'
def guardar(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    if not os.path.exists(dst) or os.path.getmtime(dst) < os.path.getmtime(src):
        Image.open(src).convert('RGB').save(dst, 'JPEG', quality=80, optimize=True, progressive=True)
prods = []
for p in json.load(open(f'{APP}/catalogo/productos.json')):
    ruta = CATS.get(p['categoria'], ''); partes = ruta.split(' · ')
    raiz = next(r for r in os.listdir(R) if os.path.isfile(f"{R}/{r}/vertical/{p['slug']}.jpg"))
    for f in ('vertical', 'cuadrado'): guardar(f"{R}/{raiz}/{f}/{p['slug']}.jpg", f"{PUB}/{f}/{p['slug']}.jpg")
    specs = [s for s in especificaciones(p) if not s.startswith('Marca:')][:4]
    tags = ['#BBMStore'] + [tag(x) for x in partes] + ([tag(p['marca'])] if p.get('marca') else []) + ['#TodoParaTuCasa']
    t = [f"🛒 {p['nombre']}", '', p['corta'], ''] + [f'✔️ {s}' for s in specs]
    t += ['', '💬 Consultá precio y stock por WhatsApp', '🌐 bbm-store-six.vercel.app', '📦 Envíos a todo el país', '', ' '.join(dict.fromkeys(tags))]
    prods.append({'slug': p['slug'], 'nombre': p['nombre'], 'categoria': partes[0], 'sub': partes[1] if len(partes) > 1 else '', 'foto': p['fotos'][0]['url'], 'texto': re.sub(r'\n{3,}', '\n\n', '\n'.join(t))})
NOMBRES = {'bicicletas': 'Bicicletas', 'verano': 'Kit de verano', 'cocina': 'Cocina'}
plan = open(f'{R}/campanas/PLAN-DE-CONTENIDO.txt').read()
def texto_campana(clave):
    m = re.search(r'\) ' + {'bicicletas': 'BICICLETAS', 'verano': 'KIT DE VERANO', 'cocina': 'COCINA'}[clave] + r'.*?Texto para publicar:\n(.*?)\n\n', plan, re.S)
    return '\n'.join(l.strip() for l in m.group(1).splitlines())
camps = []
for c, n in NOMBRES.items():
    piezas = {}
    for f in ('vertical', 'cuadrado'):
        piezas[f] = []
        for x in sorted(glob.glob(f'{R}/campanas/{c}/{f}/*.jpg')):
            guardar(x, f'{PUB}/campanas/{c}/{f}-{os.path.basename(x)}')
            piezas[f].append(f'/vendedores/campanas/{c}/{f}-{os.path.basename(x)}')
    camps.append({'clave': c, 'nombre': n, 'texto': texto_campana(c), **piezas})
os.makedirs(f'{APP}/src/app/vendedores', exist_ok=True)
json.dump({'productos': prods, 'campanas': camps, 'plan': plan}, open(f'{APP}/src/app/vendedores/datos.json', 'w'), ensure_ascii=False)
print(len(prods), 'productos')
