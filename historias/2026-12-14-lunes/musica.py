"""Música original para las historias (síntesis pura con numpy: sin samples, sin copyright).
Uso: python3 musica.py <grilla|crearte|mecanica> <salida.wav>
Cortina estilo TV a 120 BPM, con golpes sincronizados con la animación de historia.html.
"""
import sys, wave
import numpy as np

SR = 48000
BEAT = 0.5  # 120 BPM
R = np.random.default_rng(7)

def T(d): return np.arange(int(d * SR)) / SR
def midi(n): return 440.0 * 2 ** ((n - 69) / 12)

class Track:
    def __init__(s, dur): s.L = np.zeros(int(dur * SR) + SR); s.R = s.L.copy(); s.dur = dur
    def add(s, x, t0, gain=1.0, pan=0.0):
        i = int(t0 * SR)
        if i < 0: x = x[-i:]; i = 0
        n = min(len(x), len(s.L) - i)
        if n <= 0: return
        gl, gr = gain * np.sqrt((1 - pan) / 2) * 1.414, gain * np.sqrt((1 + pan) / 2) * 1.414
        s.L[i:i + n] += x[:n] * gl; s.R[i:i + n] += x[:n] * gr

def lp_fast(x, fc, passes=2):
    # versión vectorizada aproximada (fc constante) vía FFT
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    H = 1 / (1 + (f / fc) ** (2 * passes)) ** .5
    return np.fft.irfft(X * H, len(x))

def hp_fast(x, fc):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR)
    H = 1 - 1 / (1 + (f / fc) ** 4) ** .5
    return np.fft.irfft(X * H, len(x))

def bp_fast(x, lo, hi): return hp_fast(lp_fast(x, hi), lo)

def saw(f, t, ph=0.0):
    p = np.cumsum(np.broadcast_to(f, t.shape)) / SR + ph
    return 2 * (p % 1) - 1

def env(t, a, d, s=0.0, rel=None):
    e = np.minimum(t / max(a, 1e-4), 1) * (s + (1 - s) * np.exp(-np.maximum(t - a, 0) / d))
    if rel is not None:
        e *= np.clip((t[-1] - t) / rel, 0, 1)
    return e

# ---------------- instrumentos ----------------
def kick(gain=1.0):
    t = T(.45); f = 45 + 110 * np.exp(-t * 28)
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7)
    x += .3 * R.standard_normal(len(t)) * np.exp(-t * 300)
    return np.tanh(x * 1.6) * gain

def snare():
    t = T(.35); n = bp_fast(R.standard_normal(len(t)), 900, 9000) * np.exp(-t * 16)
    tone = np.sin(2 * np.pi * 190 * t) * np.exp(-t * 25)
    return .8 * n + .5 * tone

def clap():
    t = T(.3); n = bp_fast(R.standard_normal(len(t)), 1000, 6000)
    e = sum(np.exp(-np.maximum(t - d, 0) * 60) * (t >= d) for d in (0, .011, .022)) + .6 * np.exp(-t * 14)
    return n * e * .7

def hat(open_=False):
    t = T(.25 if open_ else .06); n = hp_fast(R.standard_normal(len(t)), 7000)
    return n * np.exp(-t * (14 if open_ else 70)) * .45

def impact(boom=1.0):
    t = T(2.5)
    f = 38 + 60 * np.exp(-t * 6)
    b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.2) * boom
    n = lp_fast(R.standard_normal(len(t)), 3000) * np.exp(-t * 5) * .6
    c = hp_fast(R.standard_normal(len(t)), 5000) * np.exp(-t * 3) * .25
    return np.tanh((b + n + c) * 1.3)

def riser(d, f0=200, f1=4000):
    t = T(d); x = t / d
    n = R.standard_normal(len(t) + 4096); out = np.zeros(len(t)); B = 1024
    for i in range(0, len(t), B):
        fc = f0 * (f1 / f0) ** x[i]
        out[i:i + B] = bp_fast(n[i:i + B * 2], fc * .5, fc * 1.6)[:len(out[i:i + B])]
    tone = lp_fast(saw(300 * 4 ** x, t), 3000) * .15
    return (out * .9 + tone) * (x ** 2.2)

def reverse_cymbal(d=1.0):
    c = hp_fast(R.standard_normal(int(d * SR)), 4000) * np.exp(-T(d) * 4)
    return c[::-1] * .6

def whoosh(d=.6, up=True):
    t = T(d); x = t / d
    n = R.standard_normal(len(t)); outs = []
    B = 1024; out = np.zeros_like(n)
    for i in range(0, len(n), B):
        fc = (500 + 5000 * x[i]) if up else (5500 - 5000 * x[i])
        out[i:i + B] = bp_fast(n[i:i + B * 2], fc * .6, fc * 1.6)[:len(out[i:i + B])]
    return out * np.sin(np.pi * x) ** 2

def supersaw(freqs, d, a=.01, dec=.25, sus=.0, cutoff=3500, voices=5):
    t = T(d); x = np.zeros(len(t))
    for f in freqs:
        for v in range(voices):
            det = 1 + (v - voices // 2) * .006
            x += saw(f * det, t, R.random())
    x = lp_fast(x / (len(freqs) * voices) * 2.2, cutoff)
    return x * env(t, a, dec, sus, rel=.05)

def pluck(f, d=.5, bright=6000):
    t = T(d)
    x = (np.sin(2 * np.pi * f * t) + .5 * np.sin(4 * np.pi * f * t) + .25 * saw(f, t)) * np.exp(-t * 9)
    return lp_fast(x, bright) * .6

def bell(f, d=2.0):
    t = T(d)
    m = np.sin(2 * np.pi * f * 3.5 * t) * 2.2 * np.exp(-t * 3)
    return np.sin(2 * np.pi * f * t + m) * np.exp(-t * 2.2) * .5

def bass(f, d, cutoff=900, drive=1.5):
    t = T(d)
    x = saw(f, t) + .6 * np.sin(2 * np.pi * f / 2 * t)
    x = lp_fast(x, cutoff) * env(t, .004, d * .6, .3, rel=.03)
    return np.tanh(x * drive) * .6

def power_chord(root, d):
    t = T(d); x = np.zeros(len(t))
    for semis in (0, 7, 12):
        for v in (-1, 1):
            x += saw(midi(root + semis) * (1 + v * .004), t, R.random())
    x = np.tanh(x * 2.8)
    x = lp_fast(x, 4200) * env(t, .005, d * .8, .5, rel=.05)
    return x * .35

# ---------------- mezcla y salida ----------------
def reverb(x, seconds=1.8, seed=0):
    r = np.random.default_rng(seed); n = int(seconds * SR); t = np.arange(n) / SR
    ir = r.standard_normal(n) * np.exp(-t * 6.9 / seconds); ir = lp_fast(ir, 6000); ir[:int(.012 * SR)] = 0
    N = 1 << int(np.ceil(np.log2(len(x) + n)))
    y = np.fft.irfft(np.fft.rfft(x, N) * np.fft.rfft(ir, N), N)[:len(x)]
    return y / (np.abs(ir).sum() ** .5)

def render(tr_dry, tr_wet, dur, path, sidechain=None):
    L = tr_dry.L + reverb(tr_wet.L, seed=1) * .9 + tr_wet.L
    Rr = tr_dry.R + reverb(tr_wet.R, seed=2) * .9 + tr_wet.R
    n = int(dur * SR); L, Rr = L[:n], Rr[:n]
    # fade de salida igual al video
    t = np.arange(n) / SR; fo = np.clip((dur - t) / .35, 0, 1); L *= fo; Rr *= fo
    fi = np.clip(t / .01, 0, 1); L *= fi; Rr *= fi
    m = max(np.abs(L).max(), np.abs(Rr).max())
    L, Rr = np.tanh(L / m * 1.25) / np.tanh(1.25), np.tanh(Rr / m * 1.25) / np.tanh(1.25)
    L *= .84; Rr *= .84  # ≈ -1.5 dBFS (margen para true peak)
    st = (np.stack([L, Rr], 1) * 32767).astype('<i2')
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())

def duck_env(dur, kicks):
    t = np.arange(int(dur * SR) + SR) / SR; e = np.ones_like(t)
    for k in kicks:
        m = t >= k; e[m] = np.minimum(e[m], 1 - .55 * np.exp(-(t[m] - k) * 9))
    return e

def drums(D, W, start, end, style='tv'):
    kicks = []
    b = start
    while b < end - 1e-6:
        i = round((b - start) / BEAT)
        D.add(kick(), b, .95); kicks.append(b)
        if i % 2 == 1: D.add(clap() if style != 'rock' else snare(), b, .55); W.add(clap() if style != 'rock' else snare(), b, .18)
        if style == 'rock' and i % 4 == 3: D.add(kick(.8), b + .25, .8); kicks.append(b + .25)
        for h in range(2 if style != 'tv' else 4):
            step = BEAT / (2 if style != 'tv' else 4)
            hg = (.2 if h % 2 else .32) if style == 'tv' else (.35 if h % 2 else .5)
            D.add(hat(open_=(h == 1 and style != 'tv')), b + h * step, hg, pan=.3)
        b += BEAT
    return kicks

def sting(D, W, t0, chord, top, dur_left):
    D.add(impact(1.1), t0, 1.0)
    W.add(supersaw([midi(n) for n in chord], min(3.2, dur_left), a=.005, dec=1.2, sus=.25, cutoff=5000), t0, .55)
    D.add(supersaw([midi(n) for n in chord], min(3.2, dur_left), a=.005, dec=1.2, sus=.25, cutoff=5000), t0, .35)
    for k, n in enumerate([top, top + 7, top + 12, top + 16]):
        W.add(bell(midi(n), 2.2), t0 + .45 + k * .125, .28, pan=(-.4 + k * .27))
    D.add(bass(midi(chord[0] - 12), min(2.5, dur_left), cutoff=500), t0, .8)

def build(story):
    dur = {'grilla': 14, 'crearte': 12, 'mecanica': 12}[story]
    out = {'grilla': 10, 'crearte': 8, 'mecanica': 8}[story]
    D, W = Track(dur), Track(dur)
    music = Track(dur)  # capa que se "duckea" con el bombo
    wipe = out - .45

    if story == 'grilla':
        # Re mayor, estilo cortina de noticiero: D - Bm - G - A
        prog = [(50, [62, 66, 69]), (47, [62, 66, 71]), (43, [62, 67, 71]), (45, [61, 64, 69])]
        D.add(impact(), .05, .9)
        W.add(supersaw([midi(n) for n in (62, 66, 69, 74)], 1.6, dec=.6, sus=.2, cutoff=4500), .05, .5)
        kicks = drums(D, W, 1.0, wipe - .25, 'tv')
        for bar in range(5):
            t0 = 1.0 + bar * 2
            if t0 >= wipe - .3: break
            root, ch = prog[bar % 4]
            for e in range(16):  # bajo en corcheas... en semicorcheas pulsantes
                tt = t0 + e * .125
                if tt >= wipe - .25: break
                music.add(bass(midi(root - 12 + (12 if e % 4 == 2 else 0)), .12, cutoff=1100), tt, .55)
            for k in range(4):  # stabs en contratiempo
                tt = t0 + k * .5 + .25
                if tt < wipe - .3: music.add(supersaw([midi(n) for n in ch], .22, dec=.08, cutoff=3800), tt, .35, pan=(.25 if k % 2 else -.25))
        for th in (3.0, 4.0):  # golpes de las tarjetas
            D.add(impact(.6), th, .55); W.add(supersaw([midi(n) for n in (62, 66, 69, 74)], .9, dec=.35, cutoff=5000), th, .45)
            D.add(whoosh(.35), th - .35, .35, pan=(-.6 if th == 3 else .6))
        W.add(riser(1.6), wipe - 1.55, .55)
        D.add(whoosh(.5), wipe - .05, .6)
        sting(D, W, out + .6, [50, 57, 62, 66, 69, 74], 74, dur - out - .6)
        D.add(reverse_cymbal(.8), out + .6 - .8, .6)

    elif story == 'crearte':
        # Do mayor luminoso: C - G - Am - F con arpegios de pluck
        prog = [(48, [60, 64, 67, 72]), (43, [59, 62, 67, 71]), (45, [60, 64, 69, 72]), (41, [60, 65, 69, 72])]
        for t0, pan in ((.1, -.5), (.25, .5), (.4, -.2)):
            D.add(whoosh(.5), t0 - .05, .5, pan=pan)
        for k, n in enumerate([72, 76, 79, 84, 88]):
            W.add(bell(midi(n), 1.5), .1 + k * .18, .22, pan=-.5 + k * .25)
        W.add(riser(1.0, 400, 6000), 1.0, .4)
        D.add(impact(.9), 2.0, .85); D.add(reverse_cymbal(.7), 1.3, .6)
        W.add(supersaw([midi(n) for n in (48, 60, 64, 67, 72)], 1.5, dec=.6, sus=.2, cutoff=5000), 2.0, .55)
        kicks = drums(D, W, 2.0, wipe - .25, 'pop')
        for bar in range(4):
            t0 = 2.0 + bar * 2
            root, ch = prog[bar % 4]
            for e in range(16):
                tt = t0 + e * .125
                if tt >= wipe - .25: break
                music.add(pluck(midi(ch[e % 4] + (12 if (e // 4) % 2 else 0)), .4), tt, .45, pan=(-.35 if e % 2 else .35))
                if e % 2 == 0: music.add(bass(midi(root - 12), .2, cutoff=700), tt, .5)
            if t0 < wipe - .3: music.add(supersaw([midi(n) for n in ch], min(2, wipe - .25 - t0), a=.08, dec=1.5, sus=.5, cutoff=2500), t0, .22)
        D.add(supersaw([midi(n) for n in (72, 76, 79)], .4, dec=.15, cutoff=6000), 3.0, .35)  # "18 HS"
        W.add(bell(midi(84), 1.2), 3.0, .3)
        W.add(riser(1.4, 300, 7000), wipe - 1.35, .5)
        D.add(whoosh(.5), wipe - .05, .6)
        sting(D, W, out + .6, [48, 55, 60, 64, 67, 72], 72, dur - out - .6)
        D.add(reverse_cymbal(.8), out + .6 - .8, .6)

    else:  # mecanica
        # Mi menor, guitarras sintéticas distorsionadas + motor
        # motor que sigue la aguja del tacómetro (0 → 1.9 s)
        t = T(2.1)
        v = np.where(t < .9, (lambda x: np.where(x < .5, 4 * x**3, 1 - (-2 * x + 2)**3 / 2))(np.clip(t / .9, 0, 1)) * .55,
             np.where(t < 1.1, .55 - .13 * (1 - (1 - np.clip((t - .9) / .2, 0, 1))**3), .42 + .58 * np.clip((t - 1.1) / .8, 0, 1)**3))
        f = 28 + v * 150
        eng = saw(f, t) + .7 * saw(f * 2.01, t) + .4 * np.sin(2 * np.pi * np.cumsum(f * .5) / SR)
        eng *= 1 + .5 * np.sin(2 * np.pi * np.cumsum(f * .5) / SR)  # combustión
        eng = np.tanh(eng * 2.5) + .25 * hp_fast(R.standard_normal(len(t)), 2000) * v
        eng = lp_fast(eng, 2500) * np.clip(t / .05, 0, 1) * np.clip((2.05 - t) / .15, 0, 1)
        D.add(eng, 0, .6); W.add(eng, 0, .12)
        D.add(reverse_cymbal(1.0), 1.0, .7)
        D.add(impact(1.3), 2.0, 1.0); W.add(power_chord(40, 1.6), 2.0, .5); D.add(power_chord(40, 1.6), 2.0, .55)
        kicks = drums(D, W, 2.0, wipe - .25, 'rock')
        riff = [40, 40, 43, 40, 45, 40, 43, 38]  # E E G E A E G D
        for bar in range(4):
            t0 = 2.0 + bar * 2
            for e in range(8):
                tt = t0 + e * .25
                if tt >= wipe - .25 or (bar == 0 and e < 4): continue
                n = riff[e]
                music.add(power_chord(n, .23), tt, .5, pan=(-.4 if e % 2 else .4))
                music.add(bass(midi(n - 12), .22, cutoff=600, drive=2.5), tt, .55)
        D.add(impact(.7), 3.5, .6); D.add(power_chord(47, .6), 3.5, .5)
        W.add(riser(1.4, 200, 5000), wipe - 1.35, .55)
        D.add(whoosh(.5), wipe - .05, .6)
        sting(D, W, out + .6, [40, 47, 52, 55, 59, 64], 76, dur - out - .6)
        D.add(reverse_cymbal(.8), out + .6 - .8, .6)

    de = duck_env(dur, kicks)
    n = len(music.L)
    D.L += music.L * de[:n]; D.R += music.R * de[:n]
    W.L += music.L * de[:n] * .35; W.R += music.R * de[:n] * .35
    return D, W, dur

if __name__ == '__main__':
    story, path = sys.argv[1], sys.argv[2]
    D, W, dur = build(story)
    render(D, W, dur, path)
    print('ok', story, path)
