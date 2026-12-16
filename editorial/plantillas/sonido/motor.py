"""Motor de síntesis de audio original (sin samples ni grabaciones de terceros).

Todo sonido sale de osciladores, ruido y modelos físicos simples escritos acá:
piano aditivo, piano eléctrico FM, cuerdas, pads, cuerda pulsada (Karplus-Strong),
campanas, vientos, bajos, percusión y efectos de ambiente. Por eso la música
resultante es obra original del proyecto y no tiene derechos de terceros.
"""
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve, resample_poly

SR = 44100
RNG = np.random.default_rng(0)


def semilla(s):
    global RNG
    RNG = np.random.default_rng(s)


def mtof(m):
    return 440.0 * 2 ** ((m - 69) / 12)


def tiempo(seg):
    return np.arange(max(1, int(seg * SR))) / SR


def _sos(tipo, fc, orden=2):
    if isinstance(fc, (list, tuple)):
        fc = [min(max(f, 20), SR / 2 - 200) for f in fc]
    else:
        fc = min(max(fc, 20), SR / 2 - 200)
    return butter(orden, fc, tipo, fs=SR, output='sos')


def lp(x, fc, orden=2):
    return sosfilt(_sos('low', fc, orden), x, axis=-1)


def hp(x, fc, orden=2):
    return sosfilt(_sos('high', fc, orden), x, axis=-1)


def bp(x, f1, f2, orden=2):
    return sosfilt(_sos('band', [f1, f2], orden), x, axis=-1)


def liberar(t, fin, rel):
    """Envolvente de liberación: 1 hasta `fin`, luego cae en `rel` segundos."""
    e = np.ones_like(t)
    m = t > fin
    e[m] = np.exp(-(t[m] - fin) / max(rel, 1e-3) * 4.6)
    return e


def ataque(t, a):
    return np.clip(t / max(a, 1e-4), 0, 1) ** 1.5 if a > 0.01 else 1 - np.exp(-t / max(a, 1e-4))


def ruido(n):
    return RNG.standard_normal(n)


def ruido_marron(n):
    x = np.cumsum(RNG.standard_normal(n))
    x = hp(x, 20, 1)
    return x / (np.abs(x).max() + 1e-9)


# ---------------------------------------------------------------- instrumentos
def piano(m, dur, vel=0.6, brillo=1.0):
    f = mtof(m)
    cola = float(np.clip(1.4 + 3.4 * (261.6 / f) ** 0.6, 0.8, 7.0))
    fin = min(dur, cola)
    t = tiempo(fin + 0.4)
    tau = float(np.clip(2.6 * (261.6 / f) ** 0.55, 0.45, 7.0))
    B = 0.00011 * (f / 261.6)
    out = np.zeros_like(t)
    techo = min(SR / 2 - 3000, 7000 * brillo * (0.55 + vel))
    for k in range(1, 15):
        fk = k * f * np.sqrt(1 + B * k * k)
        if fk > techo:
            break
        a = k ** -1.45 * vel ** (0.28 * (k - 1))
        tk = tau / (1 + 0.33 * (k - 1))
        env = 0.62 * np.exp(-t / (tk * 0.17)) + 0.38 * np.exp(-t / tk)
        ph = RNG.random(2) * 2 * np.pi
        out += a * env * (np.sin(2 * np.pi * fk * t + ph[0]) + 0.55 * np.sin(2 * np.pi * fk * 1.0008 * t + ph[1]))
    out *= 1 - np.exp(-t / 0.0015)
    mart = lp(ruido(len(t)) * np.exp(-t / 0.004), 2500) * 0.05
    out = (out + mart) * liberar(t, fin, 0.22)
    return out * vel * 0.22


def epiano(m, dur, vel=0.6):
    f = mtof(m)
    t = tiempo(min(dur, 4.0) + 0.35)
    idx = 1.6 * vel * np.exp(-t / 0.28)
    car = np.sin(2 * np.pi * f * t + idx * np.sin(2 * np.pi * f * t))
    env = 0.7 * np.exp(-t / 1.9) + 0.3 * np.exp(-t / 0.35)
    tine = np.sin(2 * np.pi * f * 7.02 * t) * np.exp(-t / 0.015) * 0.06
    out = (car * env + tine) * (1 - np.exp(-t / 0.002)) * liberar(t, min(dur, 4.0), 0.18)
    return out * vel * 0.3


def _sierra(f, t, ph=0.0):
    return 2 * ((f * t + ph) % 1.0) - 1


def pad(notas, dur, brillo=1400, at=1.2, rel=1.6, det=0.009, vol=1.0):
    """Pad estéreo: sierras desafinadas filtradas. Devuelve (2, n)."""
    t = tiempo(dur + rel)
    lados = []
    for _ in range(2):
        s = np.zeros_like(t)
        for m in notas:
            f = mtof(m)
            for v in (-1, 0, 1):
                s += _sierra(f * (1 + det * v), t, RNG.random())
        lados.append(lp(s, brillo, 2))
    env = np.clip(t / at, 0, 1) ** 2 * liberar(t, dur, rel)
    return np.stack(lados) * env * 0.05 * vol / max(1, len(notas)) ** 0.5


def cuerdas(m, dur, vel=0.6, oscuro=False, at=0.35, rel=0.6, staccato=False):
    f = mtof(m)
    if staccato:
        at, rel, dur = 0.012, 0.08, min(dur, 0.16)
    t = tiempo(dur + rel)
    vib = 1 + 0.0035 * np.sin(2 * np.pi * 5.2 * t) * np.clip((t - 0.25) / 0.4, 0, 1)
    s = np.zeros_like(t)
    for d in (-0.004, 0.0, 0.0045):
        fase = np.cumsum(f * (1 + d) * vib) / SR + RNG.random()
        s += 2 * (fase % 1.0) - 1
    s = lp(s, (1300 if oscuro else 2600) * (0.6 + 0.5 * vel), 2)
    s = s + lp(ruido(len(t)), 3000) * 0.015
    env = (np.clip(t / at, 0, 1) ** 1.6) * liberar(t, dur, rel)
    return s * env * vel * 0.07


def pulsada(m, dur, vel=0.6, brillo=0.5, t60=None, cuerpo=4500):
    """Cuerda pulsada (Karplus-Strong vectorizado por período)."""
    f = mtof(m)
    over = 4 if f > 330 else 2
    sr = SR * over
    L = int(round(sr / f - 0.5))  # el promedio de dos muestras suma medio sample al período
    t60 = t60 or float(np.clip(3.2 * (196 / f) ** 0.5, 0.5, 5.0))
    largo = min(t60, dur + 0.12)
    n = int(largo * sr)
    y = np.zeros(n + L + 2)
    exc = RNG.uniform(-1, 1, L)
    exc = lp(exc, (700 + brillo * 5000) / over, 2)  # lp() asume SR: se escala al sobremuestreo
    exc = exc - np.roll(exc, max(1, int(L * 0.13)))
    y[1:L + 1] = exc
    d = 10 ** (-3 / (f * t60))
    i = L + 1
    while i < n + 1:
        j = min(i + L, n + 1)
        y[i:j] = d * 0.5 * (y[i - L:j - L] + y[i - L - 1:j - L - 1])
        i = j
    y = resample_poly(y[1:n + 1], 1, over)
    t = np.arange(len(y)) / SR
    y = lp(y, cuerpo, 2) * liberar(t, dur, 0.06)
    return y * vel * 0.55


CAMPANAS = {
    'glock': [(1, 1, 1.3), (2.76, 0.35, 0.45), (5.40, 0.18, 0.16), (8.93, 0.08, 0.07)],
    'caja': [(1, 1, 1.0), (3.9, 0.35, 0.22), (9.2, 0.12, 0.05)],
    'marimba': [(1, 1, 0.45), (3.93, 0.22, 0.08), (9.2, 0.05, 0.02)],
    'vibra': [(1, 1, 2.2), (4.0, 0.12, 0.3)],
}


def campana(m, dur, vel=0.6, tipo='glock'):
    f = mtof(m)
    largo = max(p[2] for p in CAMPANAS[tipo]) * 4
    t = tiempo(min(largo, dur + 2.5))
    out = np.zeros_like(t)
    for r, a, tau in CAMPANAS[tipo]:
        if f * r < SR / 2 - 2000:
            out += a * np.exp(-t / tau) * np.sin(2 * np.pi * f * r * t)
    if tipo == 'vibra':
        out *= 1 + 0.25 * np.sin(2 * np.pi * 5.5 * t)
    out *= 1 - np.exp(-t / 0.001)
    return out * vel * 0.18


def viento(m, dur, vel=0.6, tipo='clarinete'):
    f = mtof(m)
    t = tiempo(dur + 0.08)
    vib = 1 + 0.004 * np.sin(2 * np.pi * 5 * t) * np.clip((t - 0.15) / 0.3, 0, 1)
    fase = np.cumsum(f * vib) / SR
    s = np.sign(np.sin(2 * np.pi * fase)) * 0.7 + np.sin(2 * np.pi * fase) * 0.3
    s = lp(s, 1700 if tipo == 'clarinete' else 800, 2)
    env = np.clip(t / 0.035, 0, 1) * liberar(t, dur, 0.06)
    return s * env * vel * 0.09


def bajo(m, dur, vel=0.7, tipo='sub'):
    f = mtof(m)
    if tipo == 'contrabajo':
        return lp(pulsada(m, dur, vel, brillo=0.15, t60=1.6, cuerpo=900), 700) * 1.6
    if tipo == '808':
        t = tiempo(dur + 0.2)
        fi = f * (1 + 0.6 * np.exp(-t / 0.03))
        s = np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(fi) / SR))
        env = np.exp(-t / 1.1) * liberar(t, dur, 0.08)
        return s * env * vel * 0.35
    t = tiempo(dur + 0.15)
    s = np.sin(2 * np.pi * f * t) + 0.18 * np.sin(4 * np.pi * f * t)
    env = np.clip(t / 0.01, 0, 1) * liberar(t, dur, 0.1)
    return s * env * vel * 0.3


# ---------------------------------------------------------------- percusión
def bombo(vel=0.8, duro=False):
    t = tiempo(0.6)
    f = 46 + (150 if duro else 95) * np.exp(-t / (0.03 if duro else 0.045))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / (0.22 if duro else 0.3))
    s += lp(ruido(len(t)) * np.exp(-t / 0.003), 4000) * (0.3 if duro else 0.1)
    return np.tanh(s * 1.4) * vel * 0.55


def caja(vel=0.6, suave=False):
    t = tiempo(0.35)
    tono = np.sin(2 * np.pi * 190 * t) * np.exp(-t / 0.05)
    r = bp(ruido(len(t)), 1500, 7000 if not suave else 3500) * np.exp(-t / (0.12 if not suave else 0.08))
    return (tono * 0.5 + r) * vel * 0.25


def palmas(vel=0.6):
    t = tiempo(0.3)
    env = np.zeros_like(t)
    for d in (0, 0.009, 0.018):
        env += np.exp(-np.clip(t - d, 0, None) / 0.006) * (t >= d)
    env += np.exp(-t / 0.09) * 0.6
    return bp(ruido(len(t)), 900, 3800) * env * vel * 0.22


def platillo(vel=0.4, abierto=False):
    t = tiempo(0.6 if abierto else 0.09)
    return hp(ruido(len(t)), 7000, 2) * np.exp(-t / (0.22 if abierto else 0.025)) * vel * 0.18


def shaker(vel=0.4):
    t = tiempo(0.12)
    env = np.clip(t / 0.02, 0, 1) * np.exp(-t / 0.035)
    return bp(ruido(len(t)), 4000, 11000) * env * vel * 0.2


def escobilla(vel=0.4, largo=0.35):
    t = tiempo(largo)
    env = np.sin(np.pi * np.clip(t / largo, 0, 1)) ** 2
    return bp(ruido(len(t)), 2500, 8000) * env * vel * 0.06


def tambor(m=45, vel=0.7):
    t = tiempo(0.9)
    f = mtof(m) * (1 + 0.5 * np.exp(-t / 0.04))
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.35)
    s += lp(ruido(len(t)), 900) * np.exp(-t / 0.08) * 0.4
    return np.tanh(s * 1.3) * vel * 0.5


# ---------------------------------------------------------------- efectos y ambiente
def tic(alto=True, vel=0.5):
    t = tiempo(0.04)
    f = 3200 if alto else 2300
    return bp(ruido(len(t)) * np.exp(-t / 0.003) + np.sin(2 * np.pi * f * t) * np.exp(-t / 0.006), f * 0.6, f * 1.6) * vel * 0.5


def golpe_seco(vel=0.8):
    t = tiempo(0.5)
    s = np.sin(2 * np.pi * (62 + 60 * np.exp(-t / 0.02)) * t) * np.exp(-t / 0.09)
    s += lp(ruido(len(t)), 1200) * np.exp(-t / 0.05) * 0.8
    return np.tanh(s * 1.8) * vel * 0.5


def papel(dur=0.6, vel=0.5):
    t = tiempo(dur)
    mod = np.abs(lp(ruido(len(t)), 30)) * 6
    return bp(ruido(len(t)), 1800, 9000) * np.clip(mod, 0, 1.5) * np.sin(np.pi * t / dur) * vel * 0.12


def lapiz(dur=1.2, vel=0.5):
    t = tiempo(dur)
    trazos = (np.sin(2 * np.pi * 3.2 * t) > -0.2).astype(float)
    trazos = lp(trazos, 25)
    return bp(ruido(len(t)), 2500, 7500) * trazos * (0.6 + 0.4 * np.abs(lp(ruido(len(t)), 8)) * 3) * vel * 0.08


def silla(vel=0.6):
    t = tiempo(0.7)
    golpe = lp(ruido(len(t)), 600) * np.exp(-t / 0.04) * 1.2
    cruj = bp(ruido(len(t)), 700, 1800) * np.clip(np.sin(np.pi * t / 0.7), 0, 1) * (np.sin(2 * np.pi * 34 * t) > 0.6) * 0.3
    return (golpe + cruj) * vel * 0.35


def persiana(dur=1.4, vel=0.5):
    t = tiempo(dur)
    out = np.zeros_like(t)
    k, paso = 0.0, 0.03
    while k < dur - 0.05:
        i = int(k * SR)
        c = tic(alto=False, vel=0.4)[: len(out) - i]
        out[i:i + len(c)] += c
        k += paso
        paso *= 1.035
    return bp(out, 600, 5000) * vel


def pajaros(dur, vel=0.4, densidad=0.8):
    out = np.zeros(int(dur * SR))
    k = RNG.random() * 0.5
    while k < dur - 0.4:
        n = RNG.integers(2, 5)
        f0 = RNG.uniform(3000, 5200)
        for _ in range(n):
            t = tiempo(0.08)
            f = f0 * (1.3 - 0.5 * t / 0.08)
            s = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.sin(np.pi * t / 0.08) ** 2
            i = int(k * SR)
            out[i:i + len(s)] += s[: len(out) - i] * RNG.uniform(0.5, 1)
            k += RNG.uniform(0.09, 0.16)
        k += RNG.exponential(1.2 / densidad)
    return out * vel * 0.05


def lluvia(dur, vel=0.5):
    n = int(dur * SR)
    base = lp(hp(ruido(n), 400), 6000) * 0.04
    gotas = (RNG.random(n) < 0.0009) * RNG.uniform(0.2, 1, n)
    gotas = bp(gotas, 1500, 7000) * 0.8
    return (base + gotas) * vel


def vinilo(dur, vel=0.5):
    n = int(dur * SR)
    hiss = hp(lp(ruido(n), 7000), 1500) * 0.006
    clics = (RNG.random(n) < 0.00035) * RNG.uniform(0.2, 1, n)
    clics = hp(clics, 1800) * 0.25
    return (hiss + clics) * vel


def sala(dur, vel=0.5):
    return lp(ruido_marron(int(dur * SR)), 260) * 0.08 * vel


def tren(dur, vel=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    out = lp(ruido_marron(n), 180) * 0.25 + lp(ruido(n), 900) * 0.01
    k = 0.4
    while k < dur:
        for d in (0, 0.14):
            i = int((k + d) * SR)
            c = golpe_seco(0.35)
            out[i:i + len(c)] += lp(c, 1500)[: n - i]
        k += 1.1
    return out * vel * (0.8 + 0.2 * np.sin(2 * np.pi * 0.1 * t))


def calle_noche(dur, vel=0.5):
    n = int(dur * SR)
    t = np.arange(n) / SR
    base = lp(ruido_marron(n), 400) * 0.2
    pasa = lp(ruido(n), 1200) * 0.02 * (0.5 + 0.5 * np.sin(2 * np.pi * t / 7.0 + 1.0)) ** 3
    return (base + pasa) * vel


def soplido(dur=0.7, vel=0.5, sube=True):
    """Whoosh: ruido con banda que barre."""
    t = tiempo(dur)
    r = ruido(len(t))
    a, b = lp(r, 700), bp(r, 2500, 9000)
    x = t / dur if sube else 1 - t / dur
    env = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return (a * (1 - x) + b * x) * env * vel * 0.25


def subida(dur=2.0, vel=0.5):
    t = tiempo(dur)
    x = t / dur
    r = ruido(len(t))
    s = lp(r, 400) * (1 - x) + bp(r, 2000, 9000) * x
    tono = np.sin(2 * np.pi * np.cumsum(200 * 2 ** (2 * x)) / SR) * 0.15
    return (s * 0.5 + tono) * x ** 2.2 * vel * 0.3


def impacto(vel=0.7):
    t = tiempo(2.2)
    sub = np.sin(2 * np.pi * np.cumsum(38 + 60 * np.exp(-t / 0.05)) / SR) * np.exp(-t / 0.7)
    r = lp(ruido(len(t)), 3000) * np.exp(-t / 0.12) * 0.35
    return np.tanh((sub + r) * 1.5) * vel * 0.45


def pincelada(dur=0.7, vel=0.5):
    t = tiempo(dur)
    env = np.sin(np.pi * t / dur) ** 1.5
    return bp(ruido(len(t)), 1500, 6000) * env * (0.7 + 0.3 * np.sin(2 * np.pi * 9 * t)) * vel * 0.07


# ---------------------------------------------------------------- mezcla
class Mezcla:
    def __init__(self, dur):
        self.dur = dur
        self.n = int(dur * SR)
        self.seco = np.zeros((2, self.n))
        self.rev = np.zeros((2, self.n))
        self.eco = np.zeros((2, self.n))

    def add(self, sig, t0, gan=1.0, pan=0.0, rev=0.2, eco=0.0):
        i = int(round(t0 * SR))
        if i >= self.n or i < 0:
            return
        sig = np.asarray(sig)
        if sig.ndim == 1:
            a = (pan + 1) * np.pi / 4
            sig = np.stack([sig * np.cos(a), sig * np.sin(a)]) * 1.414
        sig = sig[:, : self.n - i] * gan
        k = sig.shape[1]
        self.seco[:, i:i + k] += sig
        if rev:
            self.rev[:, i:i + k] += sig * rev
        if eco:
            self.eco[:, i:i + k] += sig * eco

    def render(self, t60=2.4, brillo_rev=5000, eco_t=0.375, eco_fb=0.42, fade=0.6, lp_master=None):
        eco = np.zeros_like(self.eco)
        g, d = 1.0, int(eco_t * SR)
        for k in range(1, 8):
            g *= eco_fb
            if d * k >= self.n:
                break
            src = lp(self.eco, 3500 - 250 * k)
            c = k % 2
            eco[c, d * k:] += src[(c + k) % 2, : self.n - d * k] * g
            eco[1 - c, d * k:] += src[(c + k + 1) % 2, : self.n - d * k] * g * 0.35
        humedo = self.rev + eco * 0.35
        n = int(t60 * SR)
        tt = np.arange(n) / SR
        ir = RNG.standard_normal((2, n)) * np.exp(-6.9 * tt / t60)
        ir = lp(ir, brillo_rev, 1)
        ir[:, : int(0.018 * SR)] = 0
        ir /= np.sqrt((ir ** 2).sum(axis=1, keepdims=True))
        rev = np.stack([fftconvolve(humedo[c], ir[c])[: self.n] for c in range(2)])
        mix = self.seco + eco + rev * 0.9
        mix = hp(mix, 32, 2)
        if lp_master:
            mix = lp(mix, lp_master, 2)
        t = np.arange(self.n) / SR
        env = np.clip(t / 0.01, 0, 1)
        if fade:
            env *= np.clip((self.dur - t) / fade, 0, 1) ** 1.5
        mix *= env
        pico = np.abs(mix).max() + 1e-9
        mix = np.tanh(mix / pico * 1.2) / np.tanh(1.2) * 0.89
        return mix


# ---------------------------------------------------------------- armonía
ESCALAS = {'mayor': [0, 2, 4, 5, 7, 9, 11], 'menor': [0, 2, 3, 5, 7, 8, 10], 'dorico': [0, 2, 3, 5, 7, 9, 10]}


def grado_a_midi(tonica, modo, g, octava=0):
    esc = ESCALAS[modo]
    g0 = g - 1
    return tonica + esc[g0 % 7] + 12 * (g0 // 7) + 12 * octava


def acorde(tonica, modo, grado, ext=3):
    """Notas (midi, sin voicing) del acorde por terceras sobre el grado: ext=3 tríada, 4 séptima, 5 novena."""
    return [grado_a_midi(tonica, modo, grado + 2 * k) for k in range(ext)]


def voicing(notas, centro=64):
    """Lleva cada nota a la octava más cercana al centro y ordena."""
    out = []
    for m in notas:
        while m < centro - 6:
            m += 12
        while m > centro + 6:
            m -= 12
        out.append(m)
    return sorted(set(out))


def escala_cerca(tonica, modo, centro, rango=12):
    esc = ESCALAS[modo]
    return [m for m in range(centro - rango, centro + rango + 1) if (m - tonica) % 12 in esc]
