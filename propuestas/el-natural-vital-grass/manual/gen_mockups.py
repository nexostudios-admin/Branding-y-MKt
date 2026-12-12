import numpy as np, cv2, sys
from PIL import Image
SP = '/tmp/claude-0/s/006567560541/scratchpad/'
N = '/home/user/Branding-y-MKt/propuestas/el-natural-vital-grass/manual/img/n/'
OUT = '/home/user/Branding-y-MKt/propuestas/el-natural-vital-grass/manual/img/mock/'
import os; os.makedirs(OUT, exist_ok=True)

def load(k):
    return np.array(Image.open(SP + f'ref/up_{k}.png').convert('RGB'))

def zone_mask(img, x0, y0, x1, y1, fn, circle=None):
    m = np.zeros(img.shape[:2], bool)
    sub = img[y0:y1, x0:x1].astype(int)
    R, G, B = sub[..., 0], sub[..., 1], sub[..., 2]
    m[y0:y1, x0:x1] = fn(R, G, B)
    if circle:
        cx, cy, r = circle
        yy, xx = np.mgrid[0:img.shape[0], 0:img.shape[1]]
        m &= (xx - cx) ** 2 + (yy - cy) ** 2 < r * r
    return m

def clean(img, mask, dil=5, rad=9, noise=2.5):
    m = cv2.dilate(mask.astype('uint8') * 255, np.ones((3, 3), np.uint8), iterations=dil)
    out = cv2.inpaint(img, m, rad, cv2.INPAINT_TELEA)
    # smooth inpainted area slightly and add grain to match surface
    bl = cv2.GaussianBlur(out, (0, 0), 3)
    mm = (cv2.GaussianBlur(m, (0, 0), 2) / 255.0)[..., None]
    out = (out * (1 - mm) + bl * mm)
    g = np.random.default_rng(1).normal(0, noise, out.shape[:2])[..., None]
    out = np.clip(out + g * mm, 0, 255).astype('uint8')
    return out

def asset(name, width=None, height=None, angle=0, sx=1.0):
    im = Image.open(N + name + '.png').convert('RGBA') if not name.startswith('ico/') else Image.open(SP + name + '.png').convert('RGBA')
    im = im.crop(im.getbbox())
    # logo definitivo: isotipo vertical y bajada más alta → conservar la huella visual de la maqueta
    if width and name.startswith('isotipo'): width = round(width * 0.86)
    if width and name.startswith('vital-grass-bajada'): width = round(width * 0.86)
    if width: h = round(im.height * width / im.width); im = im.resize((width, h), Image.LANCZOS)
    elif height: w = round(im.width * height / im.height); im = im.resize((w, height), Image.LANCZOS)
    if sx != 1: im = im.resize((round(im.width * sx), im.height), Image.LANCZOS)
    if angle: im = im.rotate(angle, Image.BICUBIC, expand=True)
    return im

def relabel(img, x0, y0, x1, y1, thr=470, k=61, close=41, erode=3):
    # limpia una etiqueta clara: detecta su forma y la rellena con su propio papel, sin tocar bordes ni fondo
    lab = zone_mask(img, x0, y0, x1, y1, lambda R, G, B: (R + G + B > thr) & (abs(R - B) < 60) & (G - R < 15))
    lab = cv2.morphologyEx(lab.astype('uint8') * 255, cv2.MORPH_CLOSE, np.ones((close, close), np.uint8))
    cs, _ = cv2.findContours(lab, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    lab = np.zeros_like(lab); cv2.drawContours(lab, [c for c in cs if cv2.contourArea(c) > 4000], -1, 255, -1)
    lab = cv2.erode(lab, np.ones((3, 3), np.uint8), iterations=erode) > 0
    sm = cv2.GaussianBlur(cv2.medianBlur(img, k), (0, 0), 6)
    ok = lab & (sm.astype(int).sum(-1) > thr - 20)
    fm = cv2.GaussianBlur(ok.astype('float32'), (0, 0), 2)[..., None]
    g = np.random.default_rng(3).normal(0, 2, img.shape[:2])[..., None]
    return np.clip(img * (1 - fm) + (sm + g) * fm, 0, 255).astype('uint8')

def smooth_fill(img, x0, y0, x1, y1, k=91, feather=14, circle=None):
    bm = np.zeros(img.shape[:2], 'float32')
    if circle: cv2.circle(bm, circle[:2], circle[2], 1, -1)
    else: bm[y0:y1, x0:x1] = 1
    bm = cv2.GaussianBlur(bm, (0, 0), feather)[..., None]
    sm = cv2.GaussianBlur(cv2.medianBlur(img, k), (0, 0), 10).astype(float)
    g = np.random.default_rng(7).normal(0, 2.2, img.shape[:2])[..., None]
    return np.clip(img * (1 - bm) + (sm + g) * bm, 0, 255).astype('uint8')

def stack(items, gap):
    W = max(i.width for i in items); H = sum(i.height for i in items) + gap * (len(items) - 1)
    c = Image.new('RGBA', (W, H)); y = 0
    for i in items: c.alpha_composite(i, ((W - i.width) // 2, y)); y += i.height + gap
    return c

def row(items, gap):
    W = sum(i.width for i in items) + gap * (len(items) - 1); H = max(i.height for i in items)
    c = Image.new('RGBA', (W, H)); x = 0
    for i in items: c.alpha_composite(i, (x, (H - i.height) // 2)); x += i.width + gap
    return c

def place(img, a, cx, cy, mode='normal', light=True, op=1.0, soft=0.0):
    if isinstance(a, Image.Image): a = np.array(a)
    h, w = a.shape[:2]; x0, y0 = int(cx - w / 2), int(cy - h / 2)
    base = img[y0:y0 + h, x0:x0 + w].astype(float)
    rgb = cv2.GaussianBlur(a[..., :3].astype('float32'), (0, 0), 0.45).astype(float); al = cv2.GaussianBlur(a[..., 3].astype('float32'), (0, 0), 0.45)[..., None].astype(float) / 255 * op
    if soft: al = cv2.GaussianBlur(al[..., 0], (0, 0), soft)[..., None]
    if light:
        L = cv2.GaussianBlur(cv2.cvtColor(img, cv2.COLOR_RGB2GRAY).astype(float), (0, 0), 30)
        f = L[y0:y0 + h, x0:x0 + w] / max(L[y0:y0 + h, x0:x0 + w].mean(), 1)
        rgb = rgb * np.clip(f, 0.75, 1.2)[..., None]
    if mode == 'multiply':
        top = base * rgb / 255
    else:
        top = rgb
    out = base * (1 - al) + np.clip(top, 0, 255) * al
    img[y0:y0 + h, x0:x0 + w] = out.astype('uint8')
    return img

def grade(img):
    # revelado común a todas las escenas: tono cálido, curva suave, verdes de marca, nitidez, viñeta y grano fino
    f = img.astype('float32') / 255
    f = f * np.array([1.025, 1.0, 0.955], 'float32')
    f = np.clip(f, 0, 1); f = f + 0.10 * (f - f * f) * (2 * f - 1) * -1 + 0.06 * np.sin(np.pi * (f - .5)) * .5
    hsv = cv2.cvtColor(np.clip(f * 255, 0, 255).astype('uint8'), cv2.COLOR_RGB2HSV).astype('float32')
    g = (hsv[..., 0] > 30) & (hsv[..., 0] < 75)
    hsv[..., 1] = np.where(g, hsv[..., 1] * 0.92, hsv[..., 1] * 0.97)
    out = cv2.cvtColor(np.clip(hsv, 0, 255).astype('uint8'), cv2.COLOR_HSV2RGB).astype('float32')
    bl = cv2.GaussianBlur(out, (0, 0), 1.6); out = out + 0.55 * (out - bl)
    h, w = out.shape[:2]; yy, xx = np.mgrid[0:h, 0:w]
    v = 1 - 0.16 * (((xx - w / 2) / (w / 1.4)) ** 2 + ((yy - h / 2) / (h / 1.4)) ** 2)
    out = out * v[..., None]
    out = out + np.random.default_rng(11).normal(0, 3.2, (h, w))[..., None]
    return np.clip(out, 0, 255).astype('uint8')

def save(img, k, crop=None):
    im = Image.fromarray(grade(img))
    if crop: im = im.crop(crop)
    r = {'cartel': 44}.get(k, 8)  # quita bordes planos que trae la escena de referencia
    im = im.crop((8, 8, im.width - r, im.height - 8))
    im = im.resize((im.width // 2 * 2 // 2 if False else im.width, im.height))
    im.save(OUT + k + '.jpg', quality=90)
    sm = im.resize((im.width // 2, im.height // 2), Image.LANCZOS); sm.save(SP + 'mk_' + k + '.jpg', quality=85)

dark = lambda R, G, B: (R + G + B < 600) | ((G - R > 22) & (R + G + B < 690))
done = sys.argv[1:] or ['pouch', 'caja', 'botella', 'tag', 'tarjetas', 'tote', 'gorra', 'local']

if 'pouch' in done:
    im = load('pouch')
    m = zone_mask(im, 170, 300, 790, 875, lambda R, G, B: R > 82)
    m |= zone_mask(im, 210, 875, 740, 1150, lambda R, G, B: (R > 100) & (R > 0.72 * G))
    im = clean(im, m)
    place(im, asset('isotipo-crema', width=165), 470, 385)
    place(im, asset('el-natural-crema', width=520), 472, 562)
    place(im, asset('vital-grass-bajada-crema', width=440), 470, 722)
    ic = row([asset(f'ico/{k}_blanco', width=92) for k in ['100-natural', 'organico', 'prensado-en-frio', 'sin-aditivos']], 40)
    place(im, ic, 470, 955, op=.92)
    save(im, 'pouch')

if 'caja' in done:
    im = load('caja')
    im = relabel(im, 100, 190, 620, 880, thr=540)
    m = zone_mask(im, 640, 215, 778, 990, lambda R, G, B: R > 95)
    m |= zone_mask(im, 235, 1070, 440, 1130, lambda R, G, B: (R + G + B > 540) & (abs(R - B) < 60))
    im = clean(im, m)
    place(im, asset('isotipo', width=150), 340, 302, mode='multiply')
    place(im, asset('el-natural', width=420), 352, 470, mode='multiply')
    place(im, asset('vital-grass-bajada', width=360), 348, 612, mode='multiply')
    ic = row([asset(f'ico/{k}_bosque', width=68) for k in ['100-natural', 'organico', 'prensado-en-frio', 'sin-aditivos']], 38)
    place(im, ic, 348, 785, mode='multiply')
    place(im, asset('isotipo-crema', width=96), 708, 285)
    place(im, asset('el-natural-palabra-crema', width=560, angle=90), 708, 640)
    save(im, 'caja')

if 'botella' in done:
    im = load('botella')[50:]
    im = relabel(im, 320, 330, 720, 760, thr=520)
    place(im, asset('isotipo', width=132), 515, 420, mode='multiply')
    place(im, asset('el-natural', width=330, sx=.97), 516, 555, mode='multiply')
    place(im, asset('vital-grass-bajada', width=292), 514, 672, mode='multiply')
    save(im, 'botella')

if 'tag' in done:
    im = load('tag')
    im = relabel(im, 230, 110, 770, 600, thr=520)
    place(im, asset('isotipo', width=122), 495, 226, mode='multiply')
    place(im, asset('el-natural', width=400), 495, 357, mode='multiply')
    place(im, asset('vital-grass-bajada', width=310), 495, 450, mode='multiply')
    save(im, 'tag')

if 'tarjetas' in done:
    im = load('tarjetas')
    m = zone_mask(im, 200, 180, 560, 460, dark)
    m |= zone_mask(im, 690, 180, 920, 410, lambda R, G, B: (R > 85) | (G > 110), circle=(806, 292, 108))
    im = clean(im, m)
    im = smooth_fill(im, 215, 195, 545, 445, feather=18)
    im = smooth_fill(im, 0, 0, 0, 0, k=61, feather=10, circle=(806, 292, 100))
    g = stack([asset('isotipo', width=80), asset('el-natural', width=300), asset('vital-grass-bajada', width=215)], 12)
    place(im, g.rotate(15, Image.BICUBIC, expand=True), 372, 318, mode='multiply')
    place(im, asset('isotipo-crema', width=190, angle=-18), 806, 293)
    save(im, 'tarjetas')

if 'tote' in done:
    im = load('tote')
    m = zone_mask(im, 780, 200, 1265, 550, lambda R, G, B: (R + G + B < 590) | ((G - R > 18) & (R + G + B < 700)))
    im = clean(im, m, noise=4)
    place(im, asset('isotipo', width=108), 1025, 262, mode='multiply', op=.95)
    place(im, asset('el-natural', width=470), 1020, 380, mode='multiply', op=.95)
    place(im, asset('vital-grass-bajada', width=400), 1012, 488, mode='multiply', op=.95)
    save(im, 'tote')

if 'gorra' in done:
    im = load('gorra')
    m = zone_mask(im, 340, 200, 520, 395, lambda R, G, B: (R > 80) | (G > 115), circle=(430, 300, 86))
    im = clean(im, m)
    place(im, asset('isotipo-crema', width=170, sx=.9), 432, 300)
    save(im, 'gorra')

if 'local' in done:
    im = load('local')
    m = zone_mask(im, 505, 40, 1410, 410, lambda R, G, B: (R > 95) | (R + G + B > 330))
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    md = cv2.medianBlur(im, 61).astype(int)
    fas = cv2.dilate(((md[..., 1] - md[..., 0] > 7) & (md[..., 1] > md[..., 2] + 8) & (md.sum(-1) < 260)).astype('uint8'), np.ones((3, 3), np.uint8), iterations=6) > 0
    m &= fas | (yy > (178 - (xx - 230) * 0.094))
    m |= zone_mask(im, 585, 388, 650, 425, lambda R, G, B: R > 90)
    m |= zone_mask(im, 1310, 545, 1535, 770, lambda R, G, B: (R > 105) | (G > 125), circle=(1422, 657, 102))
    im = clean(im, m, rad=12)
    g = row([asset('isotipo-crema', width=200), stack([asset('el-natural-crema', width=600), asset('vital-grass-crema', width=330)], 14)], 46)
    place(im, g.rotate(4, Image.BICUBIC, expand=True), 958, 232)
    place(im, asset('isotipo-crema', width=200), 1422, 657)
    save(im, 'local')
print('ok', done)

if 'cartel' in done:
    im = load('cartel')
    m = zone_mask(im, 330, 140, 840, 680, lambda R, G, B: (R + G + B < 560) | ((G - R > 20) & (R + G + B < 650)))
    yy, xx = np.mgrid[0:im.shape[0], 0:im.shape[1]]
    m &= ((xx - 585) / 250.0) ** 2 + ((yy - 425) / 282.0) ** 2 < 1
    m |= zone_mask(im, 372, 560, 470, 668, lambda R, G, B: (R + G + B < 560) | ((G - R > 20) & (R + G + B < 650)))
    im = clean(im, m)
    place(im, asset('isotipo', width=170, sx=.9), 572, 262, mode='multiply')
    place(im, asset('el-natural', width=410, sx=.9), 578, 418, mode='multiply')
    place(im, asset('vital-grass-bajada', width=340, sx=.9), 574, 560, mode='multiply')
    save(im, 'cartel')

if 'kit' in done:
    im = load('kit')
    m = zone_mask(im, 615, 855, 1005, 1025, lambda R, G, B: R > 110)
    lab = zone_mask(im, 400, 560, 1010, 870, lambda R, G, B: (R + G + B > 470) & (abs(R - B) < 60) & (G - R < 15))
    lab = cv2.morphologyEx(lab.astype('uint8') * 255, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
    cs, _ = cv2.findContours(lab, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    lab = np.zeros_like(lab); cv2.drawContours(lab, [c for c in cs if cv2.contourArea(c) > 4000], -1, 255, -1)
    lab = cv2.erode(lab, np.ones((3, 3), np.uint8), iterations=3) > 0
    med = cv2.medianBlur(im, 61); sm = cv2.GaussianBlur(med, (0, 0), 6)
    ok = lab & (sm.astype(int).sum(-1) > 450)
    fm = cv2.GaussianBlur(ok.astype(float), (0, 0), 2)[..., None]
    gr = np.random.default_rng(3).normal(0, 2, im.shape[:2])[..., None]
    im = np.clip(im * (1 - fm) + (sm + gr) * fm, 0, 255).astype('uint8')
    m |= zone_mask(im, 400, 560, 1010, 870, lambda R, G, B: (R + G + B < 520) | ((G - R > 25) & (R + G + B < 580))) & lab & (cv2.GaussianBlur(med, (0, 0), 6).astype(int).sum(-1) > 380)
    m |= zone_mask(im, 762, 645, 815, 715, lambda R, G, B: R + G + B < 560)  # restos de letras de la escena
    m |= zone_mask(im, 428, 748, 466, 795, lambda R, G, B: R + G + B < 560)
    im = clean(im, m, dil=3)
    place(im, asset('el-natural-palabra-crema', width=360, angle=13), 812, 942)
    bm = np.zeros(im.shape[:2], 'float32'); bm[110:340, 250:700] = 1
    bm = cv2.GaussianBlur(bm, (0, 0), 14)[..., None]
    sm2 = cv2.GaussianBlur(cv2.medianBlur(im, 91), (0, 0), 10).astype(float)
    g2 = np.random.default_rng(5).normal(0, 2.2, im.shape[:2])[..., None]
    im = np.clip(im * (1 - bm) + (sm2 + g2) * bm, 0, 255).astype('uint8')
    place(im, asset('isotipo-crema', width=76), 512, 300)
    place(im, asset('bajada-el-natural-crema', width=380, angle=4), 490, 205)
    for cx, cy, ang in [(522, 742, 15), (862, 658, 19)]:
        en = asset('el-natural', width=150); pad = round(150 * 77 / 2400)  # mismo armado que con tilde, sin ella
        e2 = Image.new('RGBA', (en.width, en.height + pad), (0, 0, 0, 0)); e2.alpha_composite(en, (0, pad))
        g = stack([asset('isotipo', width=50), e2], 6)
        place(im, g.rotate(ang, Image.BICUBIC, expand=True), cx, cy, mode='multiply')
    save(im, 'kit')
