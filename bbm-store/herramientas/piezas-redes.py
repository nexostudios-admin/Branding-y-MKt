"""Piezas para redes de BBM STORE: una vertical (1080x1920, historias) y una cuadrada (1080x1080, feed)
por producto, con la marca BBM, sin precio y con especificaciones. Uso: python3 generar.py SALIDA [slug...]"""
import json, os, re, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFont, ImageFilter

APP = '/home/user/Branding-y-MKt/bbm-store'
FUENTES = '/usr/share/fonts/opentype/inter/'
def F(peso, tam): return ImageFont.truetype(FUENTES + f'Inter-{peso}.otf', tam)

AZUL_OSC, AZUL, AZUL_MED = (8, 22, 92), (21, 52, 200), (58, 85, 234)
CELESTE = (195, 207, 254)
VERDE = (37, 211, 102)
SITIO = 'bbm-store-six.vercel.app'

CATS = dict(l.rstrip('\n').split('\t') for l in open('/tmp/claude-0/s/482607124701/scratchpad/cats.tsv') if '\t' in l)
ISO = Image.open(f'{APP}/public/marca/isotipo-blanco.png').convert('RGBA')

def fondo(w, h):
    """Degradé azul de la marca con el isotipo grande y tenue."""
    g = Image.new('RGB', (1, 256))
    for y in range(256):
        t = y / 255
        g.putpixel((0, y), tuple(int(AZUL_MED[i] * (1 - t) + AZUL_OSC[i] * t) for i in range(3)))
    base = g.resize((w, h)).convert('RGBA')
    iso = ISO.copy(); iso.thumbnail((int(w * .9), int(w * .9 * 1.2)))
    a = iso.getchannel('A').point(lambda v: v * 0.07); iso.putalpha(a)
    base.alpha_composite(iso, (w - int(iso.width * .62), h - int(iso.height * .78)))
    return base

def cabecera(base, x, y, tam):
    iso = ISO.copy(); iso.thumbnail((tam, int(tam * 1.21)))
    base.alpha_composite(iso, (x, y))
    d = ImageDraw.Draw(base)
    f = F('Black', int(tam * .42))
    d.text((x + iso.width + int(tam * .22), y + iso.height / 2 - tam * .02), 'BBM', font=f, fill='white', anchor='ls')
    d.text((x + iso.width + int(tam * .22), y + iso.height / 2 + tam * .40), 'STORE', font=f, fill='white', anchor='ls')

def envolver(d, texto, fuente, ancho, max_lineas):
    palabras, lineas, actual = texto.split(), [], ''
    for p in palabras:
        prueba = (actual + ' ' + p).strip()
        if d.textlength(prueba, font=fuente) <= ancho: actual = prueba
        else:
            if actual: lineas.append(actual)
            actual = p
    if actual: lineas.append(actual)
    if len(lineas) > max_lineas:
        lineas = lineas[:max_lineas]
        u = lineas[-1]
        while d.textlength(u + '…', font=fuente) > ancho and ' ' in u: u = u.rsplit(' ', 1)[0]
        lineas[-1] = u.rstrip(',.;:') + '…'
    return lineas

def especificaciones(p):
    """Ficha técnica si la hay; si no, frases de la descripción que agregan datos + opciones (colores, medidas…)."""
    desc = p['descripcion']
    items = []
    if 'Ficha técnica:' in desc:
        for l in desc.split('Ficha técnica:')[1].split('\n'):
            l = l.strip()
            if l.startswith('•'): items.append(l[1:].strip())
    else:
        corta = p['corta'].strip().rstrip('.')
        for s in re.split(r'(?<=[.!?])\s+(?=[A-ZÁÉÍÓÚÑ0-9])', desc.replace('\n', ' ')):
            s = s.strip().rstrip('.')
            if s and s != corta and not corta.startswith(s) and len(s) > 3: items.append(s)
    for o in p['opciones']:
        items.append(f"{o['name']}: {', '.join(o['values'])}")
    if p.get('marca') and not any('Marca' in i for i in items): items.insert(0, f"Marca: {p['marca']}")
    return items

LIMPIAS = '/tmp/claude-0/s/482607124701/scratchpad/bicis/limpias'
def fotos_de(p):
    if os.path.isdir(f'{LIMPIAS}/{p["slug"]}'):
        return sorted(f'{LIMPIAS}/{p["slug"]}/{f}' for f in os.listdir(f'{LIMPIAS}/{p["slug"]}'))
    return [f'{APP}/public{f["url"]}' for f in p['fotos']]

def tarjeta_foto(ruta, w, h, radio):
    if ruta.startswith(LIMPIAS) and ruta.endswith('.png'):
        return tarjeta_recorte(ruta, w, h, radio)
    """Foto del producto dentro de una tarjeta blanca redondeada (sin recortar el producto)."""
    t = Image.new('RGBA', (w, h), (255, 255, 255, 255))
    im = Image.open(ruta).convert('RGB')
    # fondo: la misma foto ampliada y desenfocada, para que no queden franjas vacías
    r = max(w / im.width, h / im.height)
    bg = im.resize((int(im.width * r) + 2, int(im.height * r) + 2)).crop((0, 0, w, h)).filter(ImageFilter.GaussianBlur(28))
    bg = Image.blend(bg, Image.new('RGB', (w, h), 'white'), .55)
    t.paste(bg)
    r = min(w / im.width, h / im.height)
    im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    t.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=radio, fill=255)
    t.putalpha(m)
    return t

def tarjeta_recorte(ruta, w, h, radio):
    # producto recortado sobre blanco: entero, centrado y con aire alrededor
    t = Image.new('RGBA', (w, h), (255, 255, 255, 255))
    im = Image.open(ruta).convert('RGB')
    pad = int(min(w, h) * .07)
    r = min((w - 2 * pad) / im.width, (h - 2 * pad) / im.height)
    im = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    t.paste(im, ((w - im.width) // 2, (h - im.height) // 2))
    m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), radius=radio, fill=255)
    t.putalpha(m)
    return t

def sombra(base, caja, radio, desp=14, blur=26, alfa=110):
    s = Image.new('RGBA', base.size, (0, 0, 0, 0))
    x0, y0, x1, y1 = caja
    ImageDraw.Draw(s).rounded_rectangle((x0, y0 + desp, x1, y1 + desp), radius=radio, fill=(0, 0, 30, alfa))
    base.alpha_composite(s.filter(ImageFilter.GaussianBlur(blur)))

def pildora(d, x, y, texto, fuente, relleno, color, alto, pad):
    w = d.textlength(texto, font=fuente)
    d.rounded_rectangle((x, y, x + w + 2 * pad, y + alto), radius=alto // 2, fill=relleno)
    d.text((x + pad, y + alto / 2), texto, font=fuente, fill=color, anchor='lm')
    return x + w + 2 * pad

def icono_wa(d, cx, cy, r, color):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=color, width=max(3, r // 6))
    d.polygon([(cx - r * .75, cy + r * .55), (cx - r * 1.05, cy + r * 1.05), (cx - r * .25, cy + r * .85)], fill=color)

def cta(base, x, y, w, alto, tam):
    d = ImageDraw.Draw(base)
    d.rounded_rectangle((x, y, x + w, y + alto), radius=alto // 2, fill=VERDE)
    icono_wa(d, x + alto * .58, y + alto / 2, int(alto * .22), 'white')
    d.text((x + alto * .58 + alto * .45, y + alto / 2), 'Consultá precio y stock por WhatsApp', font=F('ExtraBold', tam), fill='white', anchor='lm')

def lista(d, items, x, y, ancho, fuente, interlinea, max_y, color=(230, 236, 255), max_l=3):
    """Viñetas con sangría; corta si no entra (agrega '+ info en la web')."""
    for i, it in enumerate(items):
        lineas = envolver(d, it, fuente, ancho - 34, max_l)
        alto = len(lineas) * interlinea
        resto = interlinea if i < len(items) - 1 else 0
        if y + alto + resto > max_y:
            if i: d.text((x + 34, y), '+ más detalles en la web', font=fuente, fill=CELESTE)
            break
        d.ellipse((x + 4, y + interlinea * .5 - 7, x + 18, y + interlinea * .5 + 7), fill=CELESTE)
        k, _, v = it.partition(': ')
        for n, l in enumerate(lineas):
            yy = y + n * interlinea
            if n == 0 and v and len(k) < 40 and l.startswith(k + ':'):
                d.text((x + 34, yy), k + ':', font=F('Bold', fuente.size), fill='white')
                d.text((x + 34 + d.textlength(k + ': ', font=F('Bold', fuente.size)), yy), l[len(k) + 2:], font=fuente, fill=color)
            else:
                d.text((x + 34, yy), l, font=fuente, fill=color)
        y += alto + interlinea * .35
    return y

def vertical(p, salida):
    W, H = 1080, 1920
    M = 115  # zona segura: en celulares de pantalla alta las historias recortan los costados
    b = fondo(W, H); d = ImageDraw.Draw(b)
    cabecera(b, M, 120, 84)
    cat = CATS.get(p['categoria'], '').upper()
    fc = F('Bold', 22); tw = d.textlength(cat, font=fc)
    d.rounded_rectangle((W - M - tw - 44, 138, W - M, 186), radius=27, outline=(255, 255, 255, 150), width=2)
    d.text((W - M - tw - 22, 162), cat, font=fc, fill='white', anchor='lm')
    fotos = fotos_de(p)
    extra = fotos[1:4]
    y0, alto_foto = 250, 700 if extra else 840
    sombra(b, (M, y0, W - M, y0 + alto_foto), 44)
    b.alpha_composite(tarjeta_foto(fotos[0], W - 2 * M, alto_foto, 44), (M, y0))
    y = y0 + alto_foto + 26
    if extra:
        n = len(extra); gap = 22; tw_ = (W - 2 * M - gap * (3 - 1)) // 3
        for i, f in enumerate(extra):
            sombra(b, (M + i * (tw_ + gap), y, M + i * (tw_ + gap) + tw_, y + 150), 26, 8, 16, 90)
            b.alpha_composite(tarjeta_foto(f, tw_, 150, 26), (M + i * (tw_ + gap), y))
        y += 150 + 20
    y += 20
    ft = F('ExtraBold', 52)
    for l in envolver(d, p['nombre'], ft, W - 2 * M, 3):
        d.text((M, y), l, font=ft, fill='white'); y += 63
    y += 10
    fd = F('Medium', 29)
    for l in envolver(d, p['corta'], fd, W - 2 * M, 2):
        d.text((M, y), l, font=fd, fill=CELESTE); y += 42
    y += 22
    lista(d, especificaciones(p), M, y, W - 2 * M, F('Medium', 27), 37, H - 275, max_l=4)
    cta(b, M, H - 250, W - 2 * M, 96, 32)
    d.text((W / 2, H - 105), SITIO, font=F('SemiBold', 30), fill=CELESTE, anchor='mm')
    b.convert('RGB').save(salida, 'JPEG', quality=86, optimize=True, progressive=True)

def cuadrado(p, salida):
    W = H = 1080
    b = fondo(W, H); d = ImageDraw.Draw(b)
    cabecera(b, 56, 50, 70)
    cat = CATS.get(p['categoria'], '').upper()
    fc = F('Bold', 22); tw = d.textlength(cat, font=fc)
    d.rounded_rectangle((W - 56 - tw - 40, 62, W - 56, 108), radius=23, outline=(255, 255, 255, 150), width=2)
    d.text((W - 56 - tw - 20, 85), cat, font=fc, fill='white', anchor='lm')
    fx, fy, fw, fh = 56, 170, 500, 720
    sombra(b, (fx, fy, fx + fw, fy + fh), 36)
    b.alpha_composite(tarjeta_foto(fotos_de(p)[0], fw, fh, 36), (fx, fy))
    x = fx + fw + 44; ancho = W - x - 56; y = fy
    ft = F('ExtraBold', 44)
    for l in envolver(d, p['nombre'], ft, ancho, 4):
        d.text((x, y), l, font=ft, fill='white'); y += 54
    y += 14
    fd = F('Medium', 25)
    for l in envolver(d, p['corta'], fd, ancho, 3):
        d.text((x, y), l, font=fd, fill=CELESTE); y += 34
    y += 18
    lista(d, especificaciones(p), x, y, ancho, F('Medium', 23), 32, fy + fh)
    cta(b, 56, H - 150, W - 112, 84, 30)
    d.text((W / 2, H - 36), SITIO, font=F('SemiBold', 24), fill=CELESTE, anchor='mm')
    b.convert('RGB').save(salida, 'JPEG', quality=86, optimize=True, progressive=True)

def trabajo(args):
    p, out = args
    raiz = CATS.get(p['categoria'], p['categoria']).split(' · ')[0]
    carpeta = re.sub(r'[^a-z0-9]+', '-', raiz.lower().translate(str.maketrans('áéíóúñ', 'aeioun'))).strip('-')
    for formato, fn in (('vertical', vertical), ('cuadrado', cuadrado)):
        os.makedirs(f'{out}/{carpeta}/{formato}', exist_ok=True)
        fn(p, f'{out}/{carpeta}/{formato}/{p["slug"]}.jpg')
    return p['slug']

if __name__ == '__main__':
    out = sys.argv[1]
    prods = json.load(open(f'{APP}/catalogo/productos.json'))
    if len(sys.argv) > 2: prods = [p for p in prods if p['slug'] in sys.argv[2:]]
    with Pool(4) as pool:
        for n, s in enumerate(pool.imap_unordered(trabajo, [(p, out) for p in prods]), 1):
            if n % 50 == 0: print(n, flush=True)
    print('listo', len(prods))
