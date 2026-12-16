# "Una más y nos vamos" — logo + palabras animados, SIN FONDO
# uso: python3 render3.py <vertical|horizontal> <salida.mov> [t1,t2,... preview]
import sys, subprocess, math
from collections import deque
import numpy as np
from PIL import Image, ImageFilter

DIR = sys.path[0]
MODO, OUT = sys.argv[1], sys.argv[2]
PREVIEW = [float(t) for t in sys.argv[3].split(',')] if len(sys.argv) > 3 else None
FPS, DUR = 60, 5.5
VERT = MODO == 'vertical'
W, H = (1080, 1920) if VERT else (1920, 1080)
S_FIN = (1000 if VERT else 1480) / 1672

def cl(x): return min(1.0, max(0.0, x))
def seg(t, a, b): return cl((t - a) / (b - a))
def oc(x): return 1 - (1 - x) ** 3
def ob(x, s=1.7): x -= 1; return 1 + x * x * ((s + 1) * x + s)
def _box(x, r, ax):
    r = max(1, int(r)); n = x.shape[ax]
    c = np.cumsum(np.pad(x, [(r + 1, r) if i == ax else (0, 0) for i in range(x.ndim)]), axis=ax, dtype=np.float64)
    return ((np.take(c, np.arange(2 * r + 1, 2 * r + 1 + n), axis=ax) - np.take(c, np.arange(0, n), axis=ax)) / (2 * r + 1)).astype(np.float32)
def blur(a, sigma):
    r = int(round((np.sqrt(4 * sigma * sigma + 1) - 1) / 2))
    if r < 1: return a
    for _ in range(3): a = _box(_box(a, r, 0), r, 1)
    return a
def pil(m): return Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8))
def npf(im): return np.asarray(im).astype(np.float32) / 255

# ---------- separar rockola / cartel / letras ----------
src = npf(Image.open(DIR + '/logo-una-mas-neon.png').convert('RGBA'))
SH, SW = src.shape[:2]
al, lum = src[..., 3], src[..., :3].max(-1)
pts = [(0, 700), (84, 700), (90, 640), (100, 652), (150, 682), (200, 702), (250, 724), (300, 736), (330, 745), (941, 745)]
bnd = np.interp(np.arange(SH), [p[0] for p in pts], [p[1] for p in pts])
soft = np.clip((bnd[:, None] - np.arange(SW)[None]) / 2 + .5, 0, 1).astype(np.float32)
solid = pil(al > .5)
inner = npf(solid.filter(ImageFilter.MinFilter(61))) > 0
inner2 = npf(solid.filter(ImageFilter.MinFilter(37))) > 0
cand = (lum > .30) & inner
cand[:, :752] = False; cand[:134] = False; cand[878:] = False
acc = np.zeros_like(cand); acc[104:140, 1380:1436] = True
cand |= acc & (lum > .30) & (al > .9)
# componentes conexas -> línea por centroide
lab = np.zeros(cand.shape, np.int32); n = 0; lines = {1: [], 2: [], 3: []}
ys, xs = np.nonzero(cand)
for y0, x0 in zip(ys, xs):
    if lab[y0, x0]: continue
    n += 1; q = deque([(y0, x0)]); lab[y0, x0] = n; pix = []; pxs = []
    while q:
        y, x = q.popleft(); pix.append(y); pxs.append(x)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            yy, xx = y + dy, x + dx
            if 0 <= yy < SH and 0 <= xx < SW and cand[yy, xx] and not lab[yy, xx]:
                lab[yy, xx] = n; q.append((yy, xx))
    cy = np.mean(pix)
    bb = (max(pix) - min(pix) + 1) * (max(pxs) - min(pxs) + 1)
    if not (1375 <= x0 <= 1440 and y0 < 140) and (len(pix) < 120 or len(pix) / bb < .12):
        print('descarto', len(pix), round(len(pix) / bb, 3), (min(pxs), min(pix)), file=sys.stderr); continue
    lines[1 if cy < 360 else 2 if cy < 565 else 3].append(n)
pre = src.copy(); pre[..., :3] *= pre[..., 3:4]
LMASK = []
for k in (1, 2, 3):
    c = np.isin(lab, lines[k])
    big = npf(pil(c).filter(ImageFilter.MaxFilter(23))) > 0
    ring_ok = (lum < .30) | c                          # el anillo suma solo contornos oscuros
    big &= ((inner & ring_ok) | c | (acc & (big))); big[:, :748] = False
    if k == 2: big[:, 1302:] = False
    LMASK.append(npf(pil(big).filter(ImageFilter.GaussianBlur(2.5))))
MALL = np.clip(sum(LMASK), 0, 1)
dark = ((lum < .22) & (al > .9) & (MALL < .01)).astype(np.float32)
fill = blur(pre[..., :3] * dark[..., None], 70) / np.maximum(blur(dark[..., None], 70), 1e-4)
PANEL0 = pre.copy(); PANEL0[..., :3] = pre[..., :3] * (1 - MALL[..., None]) + fill * MALL[..., None]

PAD = 200
def pad(a):
    o = np.zeros((SH + 2 * PAD, SW + 2 * PAD) + a.shape[2:], np.float32); o[PAD:-PAD, PAD:-PAD] = a; return o
JUKE = pad(pre * soft[..., None])
PANEL = pad(PANEL0 * (1 - soft)[..., None])
CLIP = pad(1 - soft)
LETRAS = [pad(pre * m[..., None]) for m in LMASK]
LH, LW = JUKE.shape[:2]
def neon(a):
    alp = np.maximum(a[..., 3], 1e-4); rgb = a[..., :3] / alp[..., None]
    mx, mn = rgb.max(-1), rgb.min(-1)
    return np.clip((mx - .5) * 3, 0, 1) * np.clip((mx - mn - .3) * 3, 0, 1) * a[..., 3]
def glow(a, m): g = a * m[..., None]; return np.clip(blur(g, 17) + blur(g, 55) * 1.5, 0, 3)
NJ = neon(JUKE)
GJ, GP = glow(JUKE, NJ), glow(PANEL, neon(PANEL))
lumj = JUKE[..., :3].mean(-1, keepdims=True)
JOFF = JUKE.copy(); JOFF[..., :3] = (JUKE[..., :3] * (1 - NJ[..., None] * .8) + lumj * NJ[..., None] * .12) * .7
yy_, xx_ = np.mgrid[0:LH, 0:LW].astype(np.float32)
DEL = 1 - np.clip((yy_ - PAD) / SH, 0, 1)
DIAG = (xx_ + yy_ * .45) / (LW + LH * .45)
LETW = [np.clip((L[..., :3].min(-1) / np.maximum(L[..., 3], 1e-4) - .62) * 4, 0, 1) * L[..., 3] for L in LETRAS]
# centro y caja de cada línea (para escalar sobre su centro)
CAJAS = []
for L in LETRAS:
    ys_, xs_ = np.nonzero(L[..., 3] > .02)
    y0, y1, x0, x1 = ys_.min() - 4, ys_.max() + 5, xs_.min() - 4, xs_.max() + 5
    CAJAS.append((y0, y1, x0, x1))
LAMP = np.exp(-(((xx_ - 450 - PAD) / 210) ** 2 + ((yy_ - 560 - PAD) / 240) ** 2)).astype(np.float32)

def over(d, s): return s + d * (1 - s[..., 3:4])
def parpadeo(t, t0):
    k = t - t0
    if k < 0: return 0.0
    v = 0.0
    for tt, vv in [(0, .9), (.05, .05), (.10, .7), (.13, 0), (.21, 1), (.25, .25), (.29, 1)]:
        if k >= tt: v = vv
    return v
rng = np.random.default_rng(3)

def escalar_en(dst, L, caja, s, alpha, dy, extra=None):
    y0, y1, x0, x1 = caja
    sub = L[y0:y1, x0:x1] * alpha
    if extra is not None: sub = sub.copy(); sub[..., :3] += extra[y0:y1, x0:x1, None] * sub[..., 3:4]
    h, w = sub.shape[:2]; nh, nw = max(2, round(h * s)), max(2, round(w * s))
    if (nh, nw) != (h, w):
        sub = np.stack([np.asarray(Image.fromarray(sub[..., c]).resize((nw, nh), Image.BICUBIC)) for c in range(4)], -1).clip(0, 4)
    cy, cx = (y0 + y1) / 2 + dy, (x0 + x1) / 2
    Y0, X0 = int(round(cy - nh / 2)), int(round(cx - nw / 2))
    sy0, sx0 = max(0, -Y0), max(0, -X0); Y0, X0 = max(0, Y0), max(0, X0)
    sub = sub[sy0:, sx0:]; hh, ww = min(sub.shape[0], LH - Y0), min(sub.shape[1], LW - X0)
    reg = dst[Y0:Y0 + hh, X0:X0 + ww]; reg[:] = over(reg, sub[:hh, :ww])

T_LIN = [1.42, 1.64, 1.86]
def capa(t):
    # rockola
    pn = (t - .25) / .7
    on = np.clip((pn - DEL * .6) / .4, 0, 1)
    if 0 < pn < 1.1: on = on * (1 - .5 * (rng.random() < .35) * ((on > 0) & (on < 1)))
    resp = .88 + .12 * math.sin((t - 2.6) * 2.6) if t > 2.6 else 1.0
    juke = JOFF + (JUKE - JOFF) * on[..., None]
    lamp = .3 * seg(t, .4, .7) + .4 * math.exp(-((t - .55) / .1) ** 2)
    juke[..., :3] += LAMP[..., None] * np.array([1, .86, .66], np.float32) * lamp * .5 * juke[..., 3:4] * (1 - NJ[..., None])
    if pn <= 0: onb = np.zeros_like(on)
    elif pn > 1.2: onb = np.ones_like(on)
    else: onb = np.asarray(Image.fromarray(blur(on[::8, ::8].copy(), 7)).resize((LW, LH), Image.BILINEAR))
    g = GJ * (onb * resp)[..., None]
    # cartel vacío que sale de atrás
    pp = seg(t, .85, 1.45)
    L = np.zeros_like(JUKE)
    if pp > 0:
        sh = int(round((1 - ob(pp)) * -LW * .36))
        panel = np.zeros_like(PANEL); gp = np.zeros_like(GP)
        if sh < 0: panel[:, :LW + sh] = PANEL[:, -sh:]; gp[:, :LW + sh] = GP[:, -sh:]
        else: panel, gp = PANEL.copy(), GP.copy()
        L = panel * CLIP[..., None]
        g = g + gp * parpadeo(t, 1.3) * resp * .9
    # palabras: golpe de sello, una línea por vez
    punch = 0.0
    for i, (Lt, caja) in enumerate(zip(LETRAS, CAJAS)):
        t0 = T_LIN[i]; k = seg(t, t0 - .2, t0)
        if k <= 0: continue
        s = 1 + .55 * (1 - oc(k)) if k < 1 else 1.0
        if t > t0: s = 1 - .045 * math.sin(min(1, (t - t0) / .22) * math.pi) * math.exp(-(t - t0) * 6)
        a = cl(k * 2.2)
        extra = None
        fl = math.exp(-((t - t0) / .06) ** 2) * .9
        sw = 0
        for a_, b_, w_, kk in [(2.35, 3.15, .045, .85), (4.35, 5.05, .035, .55)]:
            ss = seg(t, a_, b_)
            if 0 < ss < 1: sw += np.exp(-((DIAG - (-.15 + 1.3 * ss)) / w_) ** 2) * kk
        if fl > .01 or not isinstance(sw, int):
            extra = LETW[i] * (fl + sw) if not isinstance(sw, int) else LETW[i] * fl
        escalar_en(L, Lt, caja, s, a, 0, extra)
        punch += math.exp(-((t - t0) / .07) ** 2)
    L = over(L, juke)
    return L, g, punch

def proyectar(arr, s, f):
    ox, oy = W / 2 - f[0] * s, H / 2 - f[1] * s
    u0, v0 = max(0, -ox / s), max(0, -oy / s); u1, v1 = min(LW, (W - ox) / s), min(LH, (H - oy) / s)
    X0, Y0 = max(0, int(math.floor(ox + u0 * s))), max(0, int(math.floor(oy + v0 * s)))
    X1, Y1 = min(W, int(math.ceil(ox + u1 * s))), min(H, int(math.ceil(oy + v1 * s)))
    box = (max(0., (X0 - ox) / s), max(0., (Y0 - oy) / s), min(float(LW), (X1 - ox) / s), min(float(LH), (Y1 - oy) / s))
    sub = np.stack([np.asarray(Image.fromarray(arr[..., c]).resize((X1 - X0, Y1 - Y0), Image.LANCZOS, box=box)) for c in range(4)], -1)
    return Y0, Y1, X0, X1, np.clip(sub, 0, 4)

F_JUKE = np.array([432 + PAD, 470 + PAD], np.float32)
F_LOGO = np.array([LW / 2, LH / 2], np.float32)
def render(t):
    L, G, punch = capa(t)
    k = seg(t, 0, .55)
    s = S_FIN * (.55 + .45 * ob(k, 1.5)) * (1 + .018 * punch) * (1 + .008 * math.sin((t - 2.6) * 1.3) * seg(t, 2.6, 3.4))
    pe = oc(seg(t, .8, 1.5))
    f = F_JUKE * (1 - pe) + F_LOGO * pe
    img = np.zeros((H, W, 4), np.float32)
    # sin halo exterior: la transparencia sigue exactamente el contorno del logo;
    # el brillo de neón se suma solo dentro del logo
    Y0, Y1, X0, X1, ll = proyectar(L, s, f)
    gg = proyectar(G, s, f)[4][..., :3]
    ll = ll.copy(); ll[..., :3] += gg * .35 * ll[..., 3:4]
    img[Y0:Y1, X0:X1] = ll
    img *= cl(k * 4)
    a = np.clip(img[..., 3:4], 0, 1); rgb = np.clip(img[..., :3] / np.maximum(a, 1e-5), 0, 1)
    return (np.concatenate([rgb, a], -1) * 255 + .5).astype(np.uint8)

if PREVIEW:
    for t in PREVIEW: Image.fromarray(render(t)).save(f'{OUT}_{t:05.2f}.png')
    sys.exit()
cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
       '-c:v', 'png', '-pred', 'mixed', OUT]
p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
for i in range(int(FPS * DUR)):
    p.stdin.write(render(i / FPS).tobytes())
    if i % 60 == 0: print(MODO, i, flush=True)
p.stdin.close(); p.wait(); print('ok', OUT)
