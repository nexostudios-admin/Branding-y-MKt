# Sonidos originales "mágicos" para el juego (composición propia, sin material con derechos)
import numpy as np, scipy.signal as sg, wave, sys, os
SR = 44100
rng = np.random.default_rng(7)
OUT = sys.argv[1]

def hz(n):  # nota MIDI -> Hz
    return 440 * 2 ** ((n - 69) / 12)

def env(n, a, d):
    t = np.arange(n) / SR
    e = np.exp(-t / d)
    na = max(1, int(a * SR)); e[:na] *= np.linspace(0, 1, na)
    return e

def celesta(f, dur, v=1.0):
    n = int((dur + 2.5) * SR); t = np.arange(n) / SR
    # parciales tipo placa metálica de celesta/caja de música
    parts = [(1, 1.0, 1.6), (2.0, .35, .7), (3.01, .12, .35), (4.16, .10, .2), (5.43, .05, .12), (8.9, .03, .05)]
    s = sum(a * np.sin(2 * np.pi * f * r * t + rng.random() * 6) * env(n, .002, d) for r, a, d in parts)
    s += .25 * np.sin(2 * np.pi * f * 7.1 * t) * env(n, .0005, .012)  # golpe del martillo
    return v * s

def campana(f, dur, v=1.0):
    n = int((dur + 4) * SR); t = np.arange(n) / SR
    parts = [(.5, .5, 3), (1, 1, 2.5), (1.19, .4, 1.6), (1.5, .3, 1.2), (2, .45, 1), (2.74, .2, .6), (3.0, .15, .5), (4.07, .1, .3)]
    return v * sum(a * np.sin(2 * np.pi * f * r * t) * env(n, .001, d) for r, a, d in parts)

def cuerdas(fs, dur, v=1.0, ata=.6):
    n = int((dur + 1.5) * SR); t = np.arange(n) / SR; s = np.zeros(n)
    for f in fs:
        for det in (-.12, 0, .11):  # ensamble desafinado
            ff = f * 2 ** (det / 12) * (1 + .003 * np.sin(2 * np.pi * 5.2 * t + rng.random() * 6))
            ph = 2 * np.pi * np.cumsum(ff) / SR
            saw = sum(np.sin(k * ph) / k for k in range(1, 14))
            s += saw
    b, a = sg.butter(2, 2200 / (SR / 2)); s = sg.lfilter(b, a, s)
    e = np.ones(n); na = int(ata * SR); e[:na] = np.linspace(0, 1, na) ** 1.5
    nr = int(1.2 * SR); fin = int(dur * SR); e[fin:fin + nr] *= np.linspace(1, 0, nr); e[fin + nr:] = 0
    return v * s * e / (len(fs) * 3)

def timbal(f, v=1.0, dur=2.5):
    n = int(dur * SR); t = np.arange(n) / SR
    fr = f * (1 + .15 * np.exp(-t / .03))
    s = np.sin(2 * np.pi * np.cumsum(fr) / SR) * env(n, .001, .7) + .5 * np.sin(2 * np.pi * np.cumsum(fr * 1.5) / SR) * env(n, .001, .35)
    nz = rng.normal(0, 1, n) * env(n, .0005, .04); b, a = sg.butter(2, 900 / (SR / 2)); s += .5 * sg.lfilter(b, a, nz)
    return v * s

def brillo(dur, v=1.0, dens=40, fmin=2500, fmax=7000):  # chispas
    n = int((dur + 1) * SR); s = np.zeros(n)
    for _ in range(int(dens * dur)):
        st = int(rng.random() * dur * SR); f = rng.uniform(fmin, fmax); m = int(.25 * SR)
        tt = np.arange(m) / SR; g = np.sin(2 * np.pi * f * tt) * np.exp(-tt / .05) * rng.uniform(.2, 1)
        s[st:st + m] += g[:max(0, min(m, n - st))]
    return v * s

def mezclar(buf, x, t0):
    i = int(t0 * SR); m = min(len(x), len(buf) - i)
    if m > 0: buf[i:i + m] += x[:m]

def reverb(x, seg=2.6, mezcla=.32):
    n = int(seg * SR); t = np.arange(n) / SR
    ir = rng.normal(0, 1, (2, n)) * np.exp(-t / (seg / 6.9))
    b, a = sg.butter(1, 6000 / (SR / 2)); ir = sg.lfilter(b, a, ir)
    ir[:, :int(.012 * SR)] = 0
    L = sg.fftconvolve(x, ir[0])[:len(x)]; R = sg.fftconvolve(x, ir[1])[:len(x)]
    w = np.stack([L, R]); w /= np.abs(w).max() + 1e-9
    seco = np.stack([x, x]) / (np.abs(x).max() + 1e-9)
    return (1 - mezcla) * seco + mezcla * w

def guardar(nombre, x, seg_rev=2.6, mez=.32):
    y = reverb(x, seg_rev, mez)
    # recorte de silencio final
    a = np.abs(y).max(0); idx = np.where(a > 1e-3 * a.max())[0]; y = y[:, :idx[-1] + int(.05 * SR)]
    fo = int(.03 * SR); y[:, -fo:] *= np.linspace(1, 0, fo)
    y = y / np.abs(y).max() * .89
    p = os.path.join(OUT, nombre + '.wav')
    with wave.open(p, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((y.T * 32767).astype('<i2').tobytes())
    print(p, round(y.shape[1] / SR, 2), 's')

# ---------- 1. Cortina: vals en mi menor, melodía original ----------
bpm = 150; neg = 60 / bpm  # negra
# melodía (nota MIDI, duración en negras). Compás de 3/4.
mel = [(None, 2), (71, 1),
       (76, 1.5), (79, .5), (78, 1), (76, 2), (83, 1),
       (81, 3), (78, 3),
       (76, 1.5), (79, .5), (78, 1), (74, 2), (77, 1),
       (71, 3), (None, 2), (71, 1),
       (76, 1.5), (79, .5), (78, 1), (76, 2), (83, 1),
       (86, 2), (85, 1), (84, 2), (80, 1),
       (84, 1.5), (83, .5), (82, 1), (71, 2), (79, 1),
       (76, 3), (None, 3)]
Em=(40,[52,55,59]);Am=(45,[57,60,64]);B7=(47,[51,57,59]);G7=(43,[53,55,59]);B=(47,[51,54,59]);Bm=(47,[50,54,59]);Ca=(48,[52,56,60])
acordes=[None,Em,Em,Am,B7,Em,G7,B,B7,Em,Em,Bm,Ca,Am,B7,Em,Em]
tot = sum(d for _, d in mel) * neg + 4
buf = np.zeros(int(tot * SR))
t = 0
for n, d in mel:
    if n is not None:
        mezclar(buf, celesta(hz(n), d * neg, .9), t)
        mezclar(buf, celesta(hz(n + 12), d * neg, .22), t + .004)
    t += d * neg
for c, ac in enumerate(acordes):
    if ac is None: continue
    t0 = 3 * neg * c
    if c < 16:
        mezclar(buf, celesta(hz(ac[0] + 12), 1, .45), t0)
        for bt in (1, 2):
            for k in ac[1]: mezclar(buf, celesta(hz(k + 12), .8, .13), t0 + bt * neg)
    if c >= 9:
        mezclar(buf, cuerdas([hz(ac[0])] + [hz(k) for k in ac[1]], 3 * neg if c < 16 else 2.5, .5, ata=1.0 if c == 9 else .35), t0)
mezclar(buf, timbal(hz(28), .5, 4), 3 * neg * 15)
mezclar(buf, campana(hz(64), 3, .35), 3 * neg * 15)
mezclar(buf, brillo(2.5, .18), 0)
guardar('cortina', buf, 3.2, .36)

# ---------- 2. Correcta: arpegio ascendente brillante ----------
buf = np.zeros(int(4 * SR))
for i, n in enumerate([76, 80, 83, 88, 92, 95]):
    mezclar(buf, celesta(hz(n), .6, .8 - i * .05), i * .07)
mezclar(buf, campana(hz(88), 1.5, .35), .42)
mezclar(buf, brillo(1.2, .25, 60, 4000, 9000), .1)
mezclar(buf, cuerdas([hz(64), hz(68), hz(71), hz(76)], .9, .35, .15), .35)
guardar('correcta', buf, 2.2, .3)

# ---------- 3. Incorrecta: dos notas graves que caen ----------
buf = np.zeros(int(3.5 * SR))
mezclar(buf, celesta(hz(58), .5, .9) + celesta(hz(46), .5, .5), 0)
mezclar(buf, celesta(hz(52), 1.2, .9) + celesta(hz(40), 1.2, .6), .32)
mezclar(buf, cuerdas([hz(40), hz(46), hz(52)], 1.0, .6, .05), .32)
mezclar(buf, timbal(hz(31), .6, 2), .32)
guardar('incorrecta', buf, 2.0, .3)

# ---------- 4. Ganador: redoble + fanfarria de cuerdas y campanas ----------
buf = np.zeros(int(9 * SR))
for k in range(36):  # redoble que crece
    tk = k * .055; mezclar(buf, timbal(hz(33), .15 + .55 * k / 36, .8), tk)
t0 = 36 * .055
mezclar(buf, timbal(hz(33), 1.1, 3), t0)
for i, n in enumerate([64, 68, 71, 76]):
    mezclar(buf, celesta(hz(n + 12), .5, .75), t0 + i * .1)
mezclar(buf, cuerdas([hz(52), hz(59), hz(64), hz(68), hz(71), hz(76)], 3.6, 1.0, .08), t0)
mezclar(buf, campana(hz(76), 3, .5), t0)
mezclar(buf, campana(hz(88), 3, .3), t0 + .4)
mezclar(buf, brillo(3, .3, 50), t0)
for i, n in enumerate([88, 92, 95, 100, 95, 100]):
    mezclar(buf, celesta(hz(n), .4, .45), t0 + .7 + i * .12)
guardar('ganador', buf, 3.0, .34)

# ---------- 5. Revelar respuesta: chispazo de varita ----------
buf = np.zeros(int(3 * SR))
sw = brillo(.9, .35, 90, 3000, 9000); env_up = np.linspace(0, 1, len(sw)) ** 2; mezclar(buf, sw * env_up, 0)
for i, n in enumerate([83, 88, 91, 95]):
    mezclar(buf, celesta(hz(n), .5, .7), .55 + i * .045)
mezclar(buf, campana(hz(83), 1.2, .3), .7)
guardar('revelar', buf, 2.2, .34)
