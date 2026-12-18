"""Campañas BBM STORE con la estructura de la guía: 3 placas (gancho → demostración → cierre),
en vertical (1080x1920, historias/reels) y cuadrado (1080x1080, carrusel de feed). Sin precios."""
import sys, os, json
import importlib.util
_spec = importlib.util.spec_from_file_location('generar', os.path.join(os.path.dirname(__file__), 'piezas-redes.py'))
_g = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_g)
F, fondo, cabecera, envolver, tarjeta_foto, sombra, cta = _g.F, _g.fondo, _g.cabecera, _g.envolver, _g.tarjeta_foto, _g.sombra, _g.cta
ISO, APP, CELESTE, SITIO, LIMPIAS = _g.ISO, _g.APP, _g.CELESTE, _g.SITIO, _g.LIMPIAS
from PIL import Image, ImageDraw

P = {p['slug']: p for p in json.load(open(f'{APP}/catalogo/productos.json'))}
def foto(slug, n=1):
    if os.path.isdir(f'{LIMPIAS}/{slug}'): return f'{LIMPIAS}/{slug}/{n:02d}.png'
    return f'{APP}/public{P[slug]["fotos"][n - 1]["url"]}'

CAMPANAS = {
 'bicicletas': dict(
   gancho=('Este verano,\nsalí a rodar.', 'Bicicletas para chicos y grandes: mountain bike, urbanas, plegables e infantiles.',
           [foto('bicicleta-olmo-safari-240', 1)]),
   demo=('Una para cada uno', [
       (foto('bicicleta-olmo-cosmo-20-xcr'), 'Infantiles', 'Rodado 16, 20 y 24'),
       (foto('bicicleta-olmo-flash-29'), 'Mountain bike', 'Rodado 29 · Shimano'),
       (foto('bicicleta-olmo-camino-28'), 'Urbanas', 'Rodado 28 · cuadro bajo'),
       (foto('bicicleta-olmo-pleggo-20'), 'Plegable', 'Se guarda en cualquier lado')]),
   cierre=('Elegí la tuya.', 'Te asesoramos con el rodado y el talle justo para vos. 19 modelos Olmo, Fischer y Fire Bird.')),
 'verano': dict(
   gancho=('Armá tu kit\nde verano.', 'Conservadoras, bidones y termos para la pileta, el camping y la playa.',
           [foto('conservadora-termica-atom')]),
   demo=('Todo frío, todo el día', [
       (foto('conservadora-20-l-atom-extreme-cool'), 'Conservadoras', 'De 8 a 45 litros'),
       (foto('bidon-termico-atom-aconcagua-3-2-l'), 'Bidones térmicos', 'Para el agua y el tereré'),
       (foto('termo-atom-extreme-1-l'), 'Termos', 'Frío y calor por horas'),
       (foto('vaso-termico-tumbler-900-ml-hudson'), 'Vasos térmicos', 'Con tapa y sorbete')]),
   cierre=('Que no te falte\nnada este verano.', 'Atom, Hudson y más marcas. Consultá modelos y colores disponibles.')),
 'cocina': dict(
   gancho=('Tu cocina,\nrenovada.', 'Baterías y combos antiadherentes para cocinar todos los días.',
           [foto('combo-linea-granito-hudson')]),
   demo=('Elegí tu línea', [
       (foto('combo-linea-harmony-hudson'), 'Línea Harmony', 'Tonos crema y madera'),
       (foto('combo-linea-granito-hudson'), 'Línea Granito', 'Símil piedra'),
       (foto('combo-bateria-wok-linea-olive-hudson'), 'Línea Olive', 'Verde oliva'),
       (foto('combo-linea-daily-hudson'), 'Línea Daily', 'Negra, para el día a día')]),
   cierre=('Cociná con\nlo que te gusta.', 'Ollas, sartenes, bifes, woks y accesorios. Más de 300 productos de bazar.')),
}

def contador(d, W, n, y, sufijo):
    for i in range(3):
        x = W / 2 + (i - 1) * 34
        d.ellipse((x - 8, y - 8, x + 8, y + 8), fill='white' if i == n else (255, 255, 255, 90))
    if sufijo: d.text((W / 2, y + 40), sufijo, font=F('SemiBold', 24), fill=CELESTE, anchor='mm')

def titulo(d, texto, x, y, tam, ancho, color='white'):
    f = F('Black', tam)
    for parrafo in texto.split('\n'):
        for l in envolver(d, parrafo, f, ancho, 3):
            d.text((x, y), l, font=f, fill=color); y += int(tam * 1.08)
    return y

def tarjeta(ruta, w, h, r):
    return tarjeta_foto(ruta, w, h, r)

def gancho(c, formato):
    t, sub, fotos = c['gancho']
    if formato == 'v':
        W, H, M = 1080, 1920, 115
        b = fondo(W, H); d = ImageDraw.Draw(b); cabecera(b, M, 120, 84)
        y = titulo(d, t, M, 300, 118, W - 2 * M)
        y += 28
        for l in envolver(d, sub, F('Medium', 36), W - 2 * M, 3): d.text((M, y), l, font=F('Medium', 36), fill=CELESTE); y += 48
        y += 40; h = H - 300 - y
        sombra(b, (M, y, W - M, y + h), 48); b.alpha_composite(tarjeta(fotos[0], W - 2 * M, h, 48), (M, y))
        contador(d, W, 0, H - 205, 'Tocá para ver más →')
    else:
        W = H = 1080; M = 60
        b = fondo(W, H); d = ImageDraw.Draw(b); cabecera(b, M, 52, 66)
        y = titulo(d, t.replace('\n', ' '), M, 160, 74, W - 2 * M) + 6
        for l in envolver(d, sub, F('Medium', 30), W - 2 * M, 2): d.text((M, y), l, font=F('Medium', 30), fill=CELESTE); y += 40
        y += 26; h = 935 - y
        sombra(b, (M, y, W - M, y + h), 40); b.alpha_composite(tarjeta(fotos[0], W - 2 * M, h, 40), (M, y))
        contador(d, W, 0, 980, 'Deslizá →')
    return b

def demo(c, formato):
    t, items = c['demo']
    if formato == 'v':
        W, H, M = 1080, 1920, 115
        b = fondo(W, H); d = ImageDraw.Draw(b); cabecera(b, M, 120, 84)
        y = titulo(d, t, M, 290, 76, W - 2 * M) + 30
        gap = 30; tw = (W - 2 * M - gap) // 2; th = (H - 330 - y - gap) // 2
        foto_h = th - 150
    else:
        W = H = 1080; M = 60
        b = fondo(W, H); d = ImageDraw.Draw(b); cabecera(b, M, 52, 66)
        y = titulo(d, t, 370, 70, 48, W - 370 - M) + 0
        y = 165; gap = 24; tw = (W - 2 * M - gap) // 2; th = (900 - y - gap) // 2; foto_h = th - 100
    for i, (ruta, nombre, linea) in enumerate(items):
        x0 = M + (i % 2) * (tw + gap); y0 = y + (i // 2) * (th + gap)
        sombra(b, (x0, y0, x0 + tw, y0 + th), 34, 10, 20, 100)
        card = Image.new('RGBA', (tw, th), (0, 0, 0, 0))
        ImageDraw.Draw(card).rounded_rectangle((0, 0, tw - 1, th - 1), radius=34, fill='white')
        card.alpha_composite(tarjeta(ruta, tw - 24, foto_h, 24), (12, 12))
        dc = ImageDraw.Draw(card)
        tam = 40 if formato == 'v' else 30
        dc.text((26, foto_h + 32), nombre, font=F('ExtraBold', tam), fill=(8, 22, 92))
        dc.text((26, foto_h + 32 + tam * 1.3), linea, font=F('Medium', int(tam * .7)), fill=(70, 85, 140))
        b.alpha_composite(card, (x0, y0))
    if formato == 'v': contador(d, W, 1, H - 205, 'Tocá para ver más →')
    else: contador(d, W, 1, 980, 'Deslizá →')
    return b

def cierre(c, formato):
    t, sub = c['cierre']
    if formato == 'v':
        W, H, M = 1080, 1920, 115
        b = fondo(W, H); d = ImageDraw.Draw(b)
        iso = ISO.copy(); iso.thumbnail((300, 363)); b.alpha_composite(iso, ((W - iso.width) // 2, 330))
        d.text((W / 2, 760), 'BBM STORE', font=F('Black', 72), fill='white', anchor='mm')
        y = 900
        for parrafo in t.split('\n'):
            d.text((W / 2, y), parrafo, font=F('Black', 96), fill='white', anchor='mm'); y += 106
        y += 30
        for l in envolver(d, sub, F('Medium', 36), W - 2 * M, 4): d.text((W / 2, y), l, font=F('Medium', 36), fill=CELESTE, anchor='mm'); y += 50
        cta(b, M, 1460, W - 2 * M, 104, 34)
        d.text((W / 2, 1610), SITIO, font=F('Bold', 36), fill='white', anchor='mm')
        d.text((W / 2, 1665), 'Envíos a todo el país · Te asesoramos por WhatsApp', font=F('Medium', 28), fill=CELESTE, anchor='mm')
        contador(d, W, 2, H - 205, None)
    else:
        W = H = 1080; M = 60
        b = fondo(W, H); d = ImageDraw.Draw(b)
        iso = ISO.copy(); iso.thumbnail((170, 206)); b.alpha_composite(iso, ((W - iso.width) // 2, 90))
        d.text((W / 2, 345), 'BBM STORE', font=F('Black', 50), fill='white', anchor='mm')
        y = 450
        for parrafo in t.split('\n'):
            d.text((W / 2, y), parrafo, font=F('Black', 76), fill='white', anchor='mm'); y += 84
        y += 10
        for l in envolver(d, sub, F('Medium', 29), W - 2 * M - 80, 3): d.text((W / 2, y), l, font=F('Medium', 29), fill=CELESTE, anchor='mm'); y += 40
        cta(b, M + 60, 805, W - 2 * M - 120, 88, 30)
        d.text((W / 2, 935), SITIO + '  ·  Envíos a todo el país', font=F('SemiBold', 27), fill='white', anchor='mm')
        contador(d, W, 2, 1010, None)
    return b

if __name__ == '__main__':
    out = sys.argv[1]
    for nombre, c in CAMPANAS.items():
        for formato, carpeta in (('v', 'vertical'), ('c', 'cuadrado')):
            os.makedirs(f'{out}/{nombre}/{carpeta}', exist_ok=True)
            for n, fn in enumerate((gancho, demo, cierre), 1):
                fn(c, formato).convert('RGB').save(f'{out}/{nombre}/{carpeta}/{n}-{fn.__name__}.jpg', 'JPEG', quality=88, optimize=True)
    print('ok')
