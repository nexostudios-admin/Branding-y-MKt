"""Banda sonora instrumental (summer pop, 120 bpm, La mayor) + ambiente de playa para el tráiler.
Uso: python3 build_audio.py <salida.wav>   (38 s, 44.1 kHz, estéreo). Todo sintetizado: sin samples de terceros."""
import sys, numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

SR, DUR = 44100, 38.0
N = int(SR * DUR)
rng = np.random.default_rng(2027)
L = np.zeros(N); R = np.zeros(N)
f = lambda m: 440 * 2 ** ((m - 69) / 12)
filt = lambda x, kind, fc, o=2: sosfilt(butter(o, fc, kind, fs=SR, output='sos'), x)

def add(sig, t, gain=1.0, pan=0.0):
    i = int(t * SR); j = min(N, i + len(sig))
    if i >= N: return
    s = sig[:j - i] * gain
    L[i:j] += s * np.sqrt((1 - pan) / 2) * 1.41; R[i:j] += s * np.sqrt((1 + pan) / 2) * 1.41

def tt(d): return np.arange(int(d * SR)) / SR

def pluck(m, d=0.9):
    t = tt(d); fr = f(m)
    s = sum(np.sin(2 * np.pi * k * fr * t) * np.exp(-t * (4 + k * 2.2)) / k for k in range(1, 9))
    return s * np.minimum(1, t / 0.004)

def pad(ms, d):
    t = tt(d); s = np.zeros_like(t)
    for m in ms:
        for det in (-0.08, 0, 0.08):
            fr = f(m + det)
            s += sum(np.sin(2 * np.pi * k * fr * t + k) / k for k in range(1, 7))
    env = np.minimum(1, t / 0.35) * np.minimum(1, (d - t) / 0.3)
    return filt(s * env, 'lowpass', 2200) / (len(ms) * 3)

def bajo(m, d=0.22):
    t = tt(d); fr = f(m)
    return (np.sin(2 * np.pi * fr * t) + 0.35 * np.sin(4 * np.pi * fr * t)) * np.exp(-t * 6) * np.minimum(1, t / 0.005)

def bombo():
    t = tt(0.4); fr = 45 + 90 * np.exp(-t * 30)
    return np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * 9)

def palmas():
    t = tt(0.25); n = rng.standard_normal(len(t))
    env = sum(np.exp(-np.maximum(0, t - o) * 60) * (t >= o) for o in (0, 0.011, 0.022)) * np.exp(-t * 14)
    return filt(n * env, 'bandpass', [900, 2600]) * 1.6

def hat(d=0.05):
    t = tt(d); return filt(rng.standard_normal(len(t)), 'highpass', 7000) * np.exp(-t * (90 if d < .1 else 18))

def crash(d=2.5):
    t = tt(d); return filt(rng.standard_normal(len(t)), 'highpass', 4500) * np.exp(-t * 2.2)

def subida(d):
    t = tt(d); n = filt(rng.standard_normal(len(t)), 'bandpass', [600, 9000])
    return n * (t / d) ** 2.2

def whoosh(d=0.45):
    t = tt(d); n = filt(rng.standard_normal(len(t)), 'bandpass', [400, 5000])
    return n * np.sin(np.pi * t / d) ** 2

def impacto():
    t = tt(1.4); return np.sin(2 * np.pi * (38 + 60 * np.exp(-t * 12)) * t) * np.exp(-t * 3.5)

# --- armonía: compases de 2 s que arrancan en t = 1 + 2k (el corte de 7 s cae en tiempo 1) ---
ACORDES = [((57, 61, 64), 45), ((56, 59, 64), 40), ((57, 61, 66), 42), ((57, 62, 66), 38)]
B = 0.5
def seccion(t, full, drums):
    k = int((t - 1) // 2) % 4; voces, raiz = ACORDES[k]
    return voces, raiz

# ambiente de playa (todo el tema)
for ch, X in ((0, L), (1, R)):
    n = filt(np.cumsum(rng.standard_normal(N)) * 0.02, 'highpass', 60)
    n = filt(n, 'lowpass', 900)
    t = np.arange(N) / SR
    lfo = 0.35 + 0.65 * np.clip(np.sin(2 * np.pi * t / 6.5 + ch * 0.8), 0, 1) ** 2
    lvl = np.interp(t, [0, 6, 7.5, 30, 31.5, 36, 38], [1.6, 1.6, 0.35, 0.35, 0.5, 0.7, 0])
    X += n / (np.abs(n).max() + 1e-9) * lfo * lvl * 0.32

for bar in range(19):
    t0 = 1 + 2 * bar - 2  # compás que empieza en -1 también, para el colchón inicial
    if t0 >= DUR: break
    voces, raiz = ACORDES[bar % 4]
    if t0 >= 0:
        g = 0.42 if t0 < 7 else 0.16
        add(pad(voces, 2.05), t0, g * (0.6 if t0 < 3 else 1))
    for e in range(8):
        tb = t0 + e * B / 2 * 1  # corcheas
        tb = t0 + e * 0.25
        if tb < 2.4 or tb >= 36.5: continue
        nota = (list(voces) + [v + 12 for v in voces])[[0, 1, 2, 3, 4, 3, 2, 1][e]] + 12
        add(pluck(nota), tb, 0.2 if tb < 7 else 0.12, pan=0.35 if e % 2 else -0.35)
        drums = (7 <= tb < 26.5) or (31 <= tb < 36.5)
        if drums or (26.5 <= tb < 30.9):
            add(bajo(raiz if e % 2 == 0 else raiz + 12), tb, 0.45 if drums else 0.3)
        if drums:
            if e % 2 == 0: add(bombo(), tb, 0.9)
            if e in (2, 6): add(palmas(), tb, 0.32)
            add(hat(0.05 if e % 2 == 0 else 0.18), tb, 0.12 if e % 2 else 0.06, pan=0.25)
        elif 26.5 <= tb < 30.9 and e in (0, 4):
            add(bombo(), tb, 0.7)

# melodía en el cierre (pentatónica de La)
MEL = [(31, 76), (31.5, 78), (32, 81), (32.75, 78), (33, 76), (33.5, 73), (34, 76), (35, 78), (35.25, 76), (35.5, 73), (36, 69)]
for tm, m in MEL: add(pluck(m, 1.2), tm, 0.16)
# acorde final sostenido
add(pad((57, 61, 64, 69), 2.2), 36.5, 0.2); add(bajo(33, 1.5), 36.5, 0.5); add(crash(3), 36.5, 0.15)

# transiciones
add(subida(1.6), 5.4, 0.18); add(impacto(), 7.0, 0.8); add(crash(), 7.0, 0.22)
for c in [13 + 1.5 * i for i in range(9)]: add(whoosh(), c - 0.22, 0.10, pan=(-0.5 if int(c * 2) % 2 else 0.5))
add(subida(2.2), 28.7, 0.2)
for i in range(16):  # redoble
    add(palmas(), 29.9 + i * 0.0625, 0.08 + 0.12 * i / 16)
add(impacto(), 30.9, 0.9); add(crash(), 30.9, 0.25)

M = np.stack([L, R], 1)
M = np.tanh(M / (np.abs(M).max() + 1e-9) * 1.6) / np.tanh(1.6)
t = np.arange(N) / SR
M *= np.interp(t, [0, 0.4, 37.2, 38], [0, 1, 1, 0])[:, None] * 0.89
wavfile.write(sys.argv[1], SR, (M * 32767).astype(np.int16))
print('ok', sys.argv[1])
