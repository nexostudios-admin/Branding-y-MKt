# Logo animado "Una más y nos vamos" — v2 (referencia: moneda, mecanismo, encendido, plano abierto)
# uso: python3 render2.py <modo> <salida> [t1,t2,... preview]
#   modos: vertical | horizontal (con fondo, MP4) · alfa_vertical | alfa_horizontal (sin fondo, ProRes 4444)
import sys, subprocess, math
import numpy as np
from PIL import Image, ImageDraw

DIR = sys.path[0]
MODO, OUT = sys.argv[1], sys.argv[2]
PREVIEW = [float(t) for t in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
FPS, DUR = 60, 7.5
VERT = MODO.endswith('vertical')
FONDO = not MODO.startswith('alfa')
W, H = (1080, 1920) if VERT else (1920, 1080)
S_FIN = (1000 if VERT else 1480) / 1672          # escala final del logo
S_ZOOM = 2.0 if VERT else 2.25                   # primer plano
CY = 0.47 if VERT else 0.5

# ---------- utilidades ----------
def cl(x): return min(1.0, max(0.0, x))
def seg(t, a, b): return cl((t - a) / (b - a))
def oc(x): return 1 - (1 - x) ** 3
def ioc(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def ob(x, s=1.7): x -= 1; return 1 + x * x * ((s + 1) * x + s)

def _box(x, r, ax):
    r = max(1, int(r)); n = x.shape[ax]
    c = np.cumsum(np.pad(x, [(r + 1, r) if i == ax else (0, 0) for i in range(x.ndim)]), axis=ax, dtype=np.float64)
    hi = np.take(c, np.arange(2 * r + 1, 2 * r + 1 + n), axis=ax); lo = np.take(c, np.arange(0, n), axis=ax)
    return ((hi - lo) / (2 * r + 1)).astype(np.float32)
def blur(a, sigma):
    r = int(round((np.sqrt(4 * sigma * sigma + 1) - 1) / 2))
    if r < 1: return a
    for _ in range(3): a = _box(_box(a, r, 0), r, 1)
    return a

# ---------- capas (resolución original) ----------
src = np.asarray(Image.open(DIR + '/logo-una-mas-neon.png').convert('RGBA')).astype(np.float32) / 255
SH, SW = src.shape[:2]
pts = [(0, 700), (84, 700), (90, 640), (100, 652), (150, 682), (200, 702), (250, 724), (300, 736), (330, 745), (941, 745)]
bnd = np.interp(np.arange(SH), [p[0] for p in pts], [p[1] for p in pts])
soft = np.clip((bnd[:, None] - np.arange(SW)[None]) / 2 + .5, 0, 1).astype(np.float32)
PAD = 220
def pad(a):
    o = np.zeros((SH + 2 * PAD, SW + 2 * PAD) + a.shape[2:], np.float32); o[PAD:-PAD, PAD:-PAD] = a; return o
def capa(m):
    o = src.copy(); o[..., 3] *= m; o[..., :3] *= o[..., 3:4]; return pad(o)
JUKE, PANEL = capa(soft), capa(1 - soft)
CLIP = pad(1 - soft)
LH, LW = JUKE.shape[:2]
def neon(a):
    al = np.maximum(a[..., 3], 1e-4); rgb = a[..., :3] / al[..., None]
    mx, mn = rgb.max(-1), rgb.min(-1)
    return np.clip((mx - .5) * 3, 0, 1) * np.clip((mx - mn - .3) * 3, 0, 1) * a[..., 3]
NJ, NP_ = neon(JUKE), neon(PANEL)
def glow(a, m):
    g = a * m[..., None]; return np.clip(blur(g, 17) + blur(g, 55) * 1.5, 0, 3)
GJ, GP = glow(JUKE, NJ), glow(PANEL, NP_)
# rockola apagada: tubos de neón oscuros y algo desaturados
lum = JUKE[..., :3].mean(-1, keepdims=True)
JOFF = JUKE.copy()
JOFF[..., :3] = JUKE[..., :3] * (1 - NJ[..., None] * .8) + lum * NJ[..., None] * .12
JOFF[..., :3] *= .62
al = np.maximum(PANEL[..., 3], 1e-4)
LET = np.clip((PANEL[..., :3].min(-1) / al - .62) * 4, 0, 1) * PANEL[..., 3]
yy, xx = np.mgrid[0:LH, 0:LW].astype(np.float32)
DIAG = (xx + yy * .45) / (LW + LH * .45)
# orden de encendido: de abajo hacia arriba
DEL = 1 - np.clip((yy - PAD) / SH, 0, 1)
P = lambda x, y: (x + PAD, y + PAD)             # coordenadas del logo original -> capa
LAMP = np.exp(-(((xx - P(450, 0)[0]) / 210) ** 2 + ((yy - P(0, 560)[1]) / 240) ** 2)).astype(np.float32)
LAMP_RGB = np.array([1.0, .86, .66], np.float32)

# moneda
def moneda(d=66):
    S = d * 4
    im = Image.new('RGBA', (S, S), (0, 0, 0, 0)); dr = ImageDraw.Draw(im)
    for i in range(S // 2, 0, -1):
        k = i / (S / 2); v = int(150 + 90 * (1 - k) ** .6)
        dr.ellipse([S / 2 - i, S / 2 - i, S / 2 + i, S / 2 + i], fill=(v, v, min(255, v + 8), 255))
    dr.ellipse([S * .07, S * .07, S * .93, S * .93], outline=(120, 122, 130, 255), width=int(S * .045))
    dr.ellipse([S * .14, S * .14, S * .86, S * .86], outline=(235, 236, 240, 255), width=int(S * .02))
    dr.ellipse([S * .24, S * .16, S * .5, S * .34], fill=(255, 255, 255, 170))
    im = im.resize((d, d), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255; a[..., :3] *= a[..., 3:4]; return a
COIN = moneda(120)

def pegar(dst, spr, cx, cy, ymax=None):
    h, w = spr.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    s = spr
    if ymax is not None:
        cut = int(ymax - y0)
        if cut <= 0: return
        s = s[:cut]; h = s.shape[0]
    reg = dst[y0:y0 + h, x0:x0 + w]
    reg[:] = s + reg * (1 - s[..., 3:4])

# ---------- fondo ----------
rng = np.random.default_rng(7)
if FONDO:
    gy, gx = np.mgrid[0:H, 0:W].astype(np.float32)
    cx0, cy0 = W / 2, H * CY
    r = np.sqrt(((gx - cx0) / W) ** 2 + ((gy - cy0) / W) ** 2)
    BASE = np.stack([.043 + .06 * np.exp(-r * 3.2), .047 + .07 * np.exp(-r * 3.2), .07 + .16 * np.exp(-r * 3)], -1).astype(np.float32)
    def mancha(px, py, rad, col):
        return (np.exp(-((gx - px) ** 2 + (gy - py) ** 2) / rad ** 2)[..., None] * np.array(col, np.float32))
    LW0, LH0 = 1672 * S_FIN, 941 * S_FIN
    LUZ = mancha(cx0 - LW0 * .3, cy0 + LH0 * .3, W * .42, (.55, .05, .03)) + mancha(cx0 + LW0 * .32, cy0 - LH0 * .35, W * .45, (.05, .2, .65))
    NPT = 46
    PT = dict(x=rng.uniform(0, W, NPT), y=rng.uniform(0, H, NPT), r=rng.uniform(2, 9, NPT), v=rng.uniform(12, 45, NPT),
              c=rng.integers(0, 3, NPT), f=rng.uniform(0, 6.28, NPT))
    PCOL = [(1, .23, .18), (.24, .55, 1), (1, 1, 1)]
NEXO = Image.open('/home/user/Branding-y-MKt/pilotos/una-mas-y-nos-vamos/img/nexo-blanco.png')
nw = int(W * (.24 if VERT else .12)); NEXO = NEXO.resize((nw, round(NEXO.height * nw / NEXO.width)), Image.LANCZOS)
NX = np.asarray(NEXO).astype(np.float32) / 255; NX[..., :3] *= NX[..., 3:4]

def fondo(t):
    img = BASE.copy()
    img += LUZ * (.55 * oc(seg(t, 1.4, 3.2)) + .06 * math.sin(t * 2.2) * seg(t, 3.2, 4))
    vis = oc(seg(t, 2.6, 4.2)) * .55
    if vis > 0:
        for i in range(NPT):
            px = PT['x'][i] + 14 * math.sin(t * .8 + PT['f'][i]); py = (PT['y'][i] - PT['v'][i] * t) % H
            rr = PT['r'][i]; x0, x1 = int(max(0, px - rr * 3)), int(min(W, px + rr * 3)); y0, y1 = int(max(0, py - rr * 3)), int(min(H, py + rr * 3))
            if x1 <= x0 or y1 <= y0: continue
            d = ((gx[y0:y1, x0:x1] - px) ** 2 + (gy[y0:y1, x0:x1] - py) ** 2) / rr ** 2
            img[y0:y1, x0:x1] += np.exp(-d)[..., None] * np.array(PCOL[PT['c'][i]]) * vis * (.6 + .4 * math.sin(t * 3 + PT['f'][i] * 3)) * .5
    img += rng.standard_normal((H // 2, W // 2, 1)).astype(np.float32).repeat(2, 0).repeat(2, 1) * .012
    return img

# ---------- cámara ----------
F_SLOT = np.array(P(460, 400), np.float32)      # primer plano: ranura + parrilla
F_JUKE = np.array(P(432, 500), np.float32)      # rockola centrada
F_LOGO = np.array([LW / 2, LH / 2], np.float32)
def camara(t):
    pb = ioc(seg(t, 2.2, 3.25))                  # alejamiento
    s = math.exp(math.log(S_ZOOM * (1 + .035 * seg(t, 0, 2.2))) * (1 - pb) + math.log(S_FIN) * pb)
    f = F_SLOT * (1 - pb) + F_JUKE * pb
    pe = oc(seg(t, 3.1, 3.85))                   # se abre al cartel
    f = f * (1 - pe) + F_LOGO * pe
    sh = math.exp(-((t - 1.0) / .07) ** 2) if t > .95 else 0   # golpe del mecanismo
    f = f + np.array([math.sin(t * 90) * 5, math.cos(t * 77) * 7], np.float32) * sh
    imp = math.exp(-((t - 3.78) / .07) ** 2)
    s *= 1 + .03 * imp
    s *= 1 + .01 * math.sin((t - 4) * 1.3) * seg(t, 4, 5)
    vel = abs(math.log(S_ZOOM / S_FIN)) * (ioc(seg(t + 1 / 60, 2.2, 3.25)) - pb) * 60
    return s, f, vel

def parpadeo(t, t0):
    k = t - t0
    if k < 0: return 0.0
    v = 0.0
    for tt, vv in [(0, .9), (.05, .05), (.10, .7), (.13, 0), (.21, 1), (.25, .25), (.29, 1)]:
        if k >= tt: v = vv
    return v

# ---------- cuadro ----------
def capa_logo(t):
    # rockola: apagada -> encendido en cascada
    pn = (t - 1.35) / 1.0
    on = np.clip((pn - DEL * .6) / .4, 0, 1)
    if 0 < pn < 1.1:
        on = on * (1 - .55 * (rng.random() < .35) * ((on > 0) & (on < 1)))
    resp = .88 + .12 * math.sin((t - 4) * 2.6) if t > 4 else 1.0
    juke = JOFF + (JUKE - JOFF) * on[..., None]
    expo = .72 + .28 * seg(t, 1.05, 1.6)
    juke = juke.copy(); juke[..., :3] *= expo
    lamp = (.55 * math.exp(-((t - 1.08) / .12) ** 2) + .32 * seg(t, 1.0, 1.25)) * (1 + .15 * math.sin(t * 7))
    juke[..., :3] += LAMP[..., None] * LAMP_RGB * lamp * .55 * juke[..., 3:4] * (1 - NJ[..., None])
    # moneda
    if .4 < t < 1.0:
        k = seg(t, .42, .95) ** 2
        cy = P(0, 150)[1] + (P(0, 400)[1] - P(0, 150)[1]) * k
        ang = t * 14
        sx = max(.08, abs(math.cos(ang)))
        c = np.asarray(Image.fromarray((COIN[..., 3] * 255).astype(np.uint8)).size)
        coin = np.stack([np.asarray(Image.fromarray(COIN[..., i]).resize((max(2, int(COIN.shape[1] * sx)), COIN.shape[0]), Image.BILINEAR)) for i in range(4)], -1)
        pegar(juke, coin, P(500, 0)[0], cy, ymax=P(0, 342)[1])
    if pn <= 0: onb = np.zeros_like(on)
    elif pn > 1.2: onb = np.ones_like(on)
    else:
        sm = blur(on[::8, ::8].copy(), 7)
        onb = np.asarray(Image.fromarray(sm).resize((LW, LH), Image.BILINEAR))
    g = GJ * (onb * resp)[..., None]
    glint = math.exp(-((t - .97) / .05) ** 2)
    # cartel
    pp = seg(t, 3.05, 3.75)
    panel = np.zeros_like(PANEL); gp = np.zeros_like(GP)
    if pp > 0:
        shift = int(round((1 - ob(pp)) * -LW * .36))
        if shift < 0: panel[:, :LW + shift] = PANEL[:, -shift:]; gp[:, :LW + shift] = GP[:, -shift:]
        else: panel, gp = PANEL.copy(), GP.copy()
        panel *= CLIP[..., None]
        for a, b, w_, k in [(4.3, 5.1, .045, .85), (6.4, 7.1, .035, .55)]:
            sh = seg(t, a, b)
            if 0 < sh < 1:
                band = np.exp(-((DIAG - (-.15 + 1.3 * sh)) / w_) ** 2) * LET * k
                panel[..., :3] += band[..., None] * panel[..., 3:4]
        g = g + gp * (parpadeo(t, 3.62) * resp * .9)
    L = over(panel, juke)
    flash = math.exp(-((t - 1.75) / .12) ** 2) * .35
    g = g + blur(JUKE, 40) * flash if flash > .01 else g
    return L, g, glint

def over(d, s): return s + d * (1 - s[..., 3:4])

def proyectar(arr, s, f):
    # región visible de la capa -> pantalla
    ox, oy = W / 2 - f[0] * s, H * CY - f[1] * s
    u0, v0 = max(0, -ox / s), max(0, -oy / s)
    u1, v1 = min(LW, (W - ox) / s), min(LH, (H - oy) / s)
    if u1 <= u0 or v1 <= v0: return None
    X0, Y0 = int(math.floor(ox + u0 * s)), int(math.floor(oy + v0 * s))
    X1, Y1 = int(math.ceil(ox + u1 * s)), int(math.ceil(oy + v1 * s))
    X0, Y0, X1, Y1 = max(0, X0), max(0, Y0), min(W, X1), min(H, Y1)
    box = (max(0., (X0 - ox) / s), max(0., (Y0 - oy) / s), min(float(LW), (X1 - ox) / s), min(float(LH), (Y1 - oy) / s))
    rs = Image.BICUBIC if s > 1 else Image.LANCZOS
    sub = np.stack([np.asarray(Image.fromarray(arr[..., c]).resize((X1 - X0, Y1 - Y0), rs, box=box)) for c in range(arr.shape[-1])], -1)
    return Y0, Y1, X0, X1, np.clip(sub, 0, 4)

def render(t):
    s, f, vel = camara(t)
    L, G, glint = capa_logo(t)
    l = proyectar(L, s, f); g = proyectar(G, s, f)
    mb = vel * 9
    if mb > .8:
        l = l[:4] + (blur(l[4], mb),); g = g[:4] + (blur(g[4], mb),)
    fade = oc(seg(t, 0, .45))
    if FONDO:
        img = fondo(t)
        Y0, Y1, X0, X1, gg = g; img[Y0:Y1, X0:X1] += gg[..., :3] * .55
        Y0, Y1, X0, X1, ll = l; img[Y0:Y1, X0:X1] = ll[..., :3] + img[Y0:Y1, X0:X1] * (1 - ll[..., 3:4])
        Y0, Y1, X0, X1, gg = g; img[Y0:Y1, X0:X1] += gg[..., :3] * .22
    else:
        img = np.zeros((H, W, 4), np.float32)
        Y0, Y1, X0, X1, gg = g; gg = gg[..., :3] * .6
        img[Y0:Y1, X0:X1, :3] += gg; img[Y0:Y1, X0:X1, 3:4] = np.clip(gg.max(-1, keepdims=True), 0, 1)
        Y0, Y1, X0, X1, ll = l; img[Y0:Y1, X0:X1] = ll + img[Y0:Y1, X0:X1] * (1 - ll[..., 3:4])
    # destello de la moneda en la ranura
    if glint > .02:
        px, py = W / 2 + (P(500, 0)[0] - f[0]) * s, H * CY + (P(0, 340)[1] - f[1]) * s
        R = 140 * s
        x0, x1, y0, y1 = int(max(0, px - R)), int(min(W, px + R)), int(max(0, py - R)), int(min(H, py + R))
        gy_, gx_ = np.mgrid[y0:y1, x0:x1].astype(np.float32)
        dx, dy = (gx_ - px) / R, (gy_ - py) / R
        star = (np.exp(-(dx / .9) ** 2 - (dy / .035) ** 2) + np.exp(-(dx / .035) ** 2 - (dy / .5) ** 2) + np.exp(-(dx * dx + dy * dy) / .02)) * glint
        img[y0:y1, x0:x1, :3] += star[..., None] * np.array([1, .95, .85], np.float32)
        if not FONDO: img[y0:y1, x0:x1, 3] = np.clip(img[y0:y1, x0:x1, 3] + star, 0, 1)
    # firma Nexo
    k = oc(seg(t, 4.8, 5.6))
    if k > 0:
        h, w = NX.shape[:2]; x0 = (W - w) // 2; y0 = int(H * (.9 if VERT else .88)) + int((1 - k) * 18)
        sp = NX * k * .85
        reg = img[y0:y0 + h, x0:x0 + w]
        img[y0:y0 + h, x0:x0 + w] = (sp[..., :3] if FONDO else sp) + reg * (1 - sp[..., 3:4])
    if FONDO:
        out = np.clip(img * fade, 0, 1)
        return (out * 255 + .5).astype(np.uint8)
    img *= fade
    a = np.clip(img[..., 3:4], 0, 1); rgb = np.clip(img[..., :3] / np.maximum(a, 1e-5), 0, 1)
    return (np.concatenate([rgb, a], -1) * 255 + .5).astype(np.uint8)

if PREVIEW:
    for t in PREVIEW: Image.fromarray(render(t)).save(f'{OUT}_{t:05.2f}.png')
    sys.exit()

N = int(FPS * DUR)
if FONDO:
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-profile:v', 'high', '-pix_fmt', 'yuv420p',
           '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', OUT]
else:
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
           '-c:v', 'prores_ks', '-profile:v', '4444', '-pix_fmt', 'yuva444p10le', '-alpha_bits', '16', '-vendor', 'apl0', OUT]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for i in range(N):
    p.stdin.write(render(i / FPS).tobytes())
    if i % 60 == 0: print(MODO, i, '/', N, flush=True)
p.stdin.close(); p.wait()
print('ok', OUT)
