"""Arreglo de 'Noche de paz' (Gruber, 1818, dominio público) sintetizado: celesta + glockenspiel en la melodía,
arpa en arpegios, pad de cuerdas, bajo, cascabeles y campanas tubulares en el clímax, reverb de sala grande.
Mezcla la locución con la música bajando debajo de la voz. Salida: mezcla.wav (48 kHz, estéreo)."""
import numpy as np, sys, json
from scipy.signal import fftconvolve, butter, sosfilt
from scipy.io import wavfile

SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 33.5
N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)

def f(n):  # nombre -> Hz
    notas = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}
    s = 0; i = 1
    if len(n) > 2 and n[1] in "#b": s = 1 if n[1] == "#" else -1; i = 2
    oct_ = int(n[i:]); m = 12 * (oct_ + 1) + notas[n[0]] + s
    return 440 * 2 ** ((m - 69) / 12)

def poner(sig, t, pan=0.0, g=1.0):
    i = int(t * SR)
    if i >= N: return
    sig = sig[: N - i] * g
    l = np.cos((pan + 1) * np.pi / 4); r = np.sin((pan + 1) * np.pi / 4)
    L[i:i + len(sig)] += sig * l; R[i:i + len(sig)] += sig * r

def env(n, a, d):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / d)
    return e

def celesta(fr, dur=2.6):
    n = int(SR * dur); t = np.arange(n) / SR
    mod = np.sin(2 * np.pi * fr * 3.5 * t) * 1.4 * np.exp(-t * 5)
    s = np.sin(2 * np.pi * fr * t + mod) * env(n, 0.002, 0.9)
    s += 0.25 * np.sin(2 * np.pi * fr * 4 * t) * env(n, 0.001, 0.25)
    return s * 0.5

def glock(fr, dur=2.2):
    n = int(SR * dur); t = np.arange(n) / SR
    s = (np.sin(2 * np.pi * fr * t) + 0.35 * np.sin(2 * np.pi * fr * 2.76 * t) * np.exp(-t * 3) + 0.15 * np.sin(2 * np.pi * fr * 5.4 * t) * np.exp(-t * 6))
    return s * env(n, 0.001, 0.7) * 0.32

def arpa(fr, dur=3.0):  # Karplus-Strong
    n = int(SR * dur); p = int(SR / fr)
    buf = rng.uniform(-1, 1, p); out = np.zeros(n)
    for i in range(n):
        v = buf[i % p]; out[i] = v
        buf[i % p] = 0.4985 * (v + buf[(i + 1) % p])
    sos = butter(2, 4500, "low", fs=SR, output="sos")
    return sosfilt(sos, out) * env(n, 0.003, 1.4) * 0.45

def pad(frs, dur):
    n = int(SR * dur); t = np.arange(n) / SR; s = np.zeros(n)
    for fr in frs:
        for det in (-0.12, 0.0, 0.11):
            ph = rng.uniform(0, 2 * np.pi)
            saw = 2 * ((fr * (1 + det / 100) * t + ph / (2 * np.pi)) % 1) - 1
            s += saw
    sos = butter(2, 1400, "low", fs=SR, output="sos"); s = sosfilt(sos, s)
    a = min(1.2, dur / 3); e = np.minimum(1, t / a) * np.minimum(1, (dur - t) / a)
    vib = 1 + 0.04 * np.sin(2 * np.pi * 0.25 * t)
    return s * e * vib * 0.03

def bajo(fr, dur):
    n = int(SR * dur); t = np.arange(n) / SR
    s = np.sin(2 * np.pi * fr * t) + 0.2 * np.sin(2 * np.pi * fr * 2 * t)
    return s * np.minimum(1, t / 0.03) * np.exp(-t / 2.2) * np.minimum(1, (dur - t) / 0.3) * 0.22

def cascabel(dur=0.35):
    n = int(SR * dur); s = rng.normal(0, 1, n)
    sos = butter(4, [6500, 12000], "band", fs=SR, output="sos"); s = sosfilt(sos, s)
    t = np.arange(n) / SR
    trem = 0.6 + 0.4 * np.sin(2 * np.pi * 28 * t)
    return s * np.exp(-t / 0.07) * trem * 0.10

def campana(fr, dur=6):
    n = int(SR * dur); t = np.arange(n) / SR; s = np.zeros(n)
    for k, (m, a, d) in enumerate([(0.5, .5, 4), (1, 1, 3.2), (1.183, .5, 2.6), (1.506, .35, 2.2), (2, .3, 1.6), (2.74, .2, 1.1), (3.76, .12, .7)]):
        s += a * np.sin(2 * np.pi * fr * m * t + k) * np.exp(-t / d)
    return s * np.minimum(1, t / 0.002) * 0.16

def brillo(dur):  # 'whoosh' de purpurina para el clímax
    n = int(SR * dur); s = rng.normal(0, 1, n); t = np.arange(n) / SR
    sos = butter(2, [3000, 14000], "band", fs=SR, output="sos"); s = sosfilt(sos, s)
    e = np.sin(np.pi * np.clip(t / dur, 0, 1)) ** 2
    return s * e * 0.05

# ---------- partitura ----------
BEAT = 0.625; T0 = 1.0
mel = [("G4", 1.5), ("A4", .5), ("G4", 1), ("E4", 3), ("G4", 1.5), ("A4", .5), ("G4", 1), ("E4", 3),
       ("D5", 2), ("D5", 1), ("B4", 3), ("C5", 2), ("C5", 1), ("G4", 3),
       ("D5", 2), ("D5", 1), ("F5", 1.5), ("D5", .5), ("B4", 1), ("C5", 3), ("E5", 3),
       ("C5", 1.5), ("G4", .5), ("E4", 1), ("G4", 1.5), ("F4", .5), ("D4", 1), ("C4", 6)]
acordes = ["C", "C", "C", "C", "G", "G7", "C", "C", "G", "G7", "C", "C", "C", "G7", "C", "C"]  # uno por compás de 3/4
VOZ = {"C": ["C3", "E3", "G3", "C4"], "G": ["G2", "D3", "G3", "B3"], "G7": ["G2", "F3", "B3", "D4"]}
ARP = {"C": ["C3", "G3", "C4", "E4", "G4", "E4"], "G": ["G2", "D3", "G3", "B3", "D4", "B3"], "G7": ["G2", "D3", "F3", "B3", "D4", "B3"]}

t = T0
for nota, b in mel:
    poner(celesta(f(nota), max(2.4, b * BEAT + 1.2)), t, pan=-0.15, g=1.0)
    poner(glock(f(nota) * 2), t + 0.004, pan=0.2, g=0.55)
    t += b * BEAT
fin_mel = t

for k, ac in enumerate(acordes):
    tc = T0 + k * 3 * BEAT
    ultimo = k == len(acordes) - 1
    d = 3 * BEAT + (4.5 if ultimo else 0.5)
    poner(pad([f(n) for n in VOZ[ac]], d), tc, pan=0, g=1.0)
    poner(bajo(f(VOZ[ac][0]) / 2 if VOZ[ac][0][-1] != "2" else f(VOZ[ac][0]), d), tc, g=1.0)
    if not ultimo:
        for j, n in enumerate(ARP[ac]):
            poner(arpa(f(n)), tc + j * BEAT / 2, pan=0.35 - j * 0.12, g=0.7)
    else:
        for j, n in enumerate(["C3", "G3", "C4", "E4", "G4", "C5", "E5", "G5"]):
            poner(arpa(f(n), 4), tc + j * 0.09, pan=-0.4 + j * 0.1, g=0.6)

# intro: pad + cascabeles suaves
poner(pad([f("C3"), f("G3"), f("E4")], T0 + 0.8), 0, g=0.7)
# cascabeles en los compases 5 a 12 (la parte del medio)
for k in range(4, 12):
    for j in range(6):
        tt = T0 + k * 3 * BEAT + j * BEAT / 2
        poner(cascabel(), tt, pan=0.5 if j % 2 else 0.3, g=0.5 if j % 2 else 0.8)
# campanas + brillo en el clímax ("¡Feliz Navidad!")
CLIMAX = float(sys.argv[2]) if len(sys.argv) > 2 else 20.4
poner(brillo(2.0), CLIMAX - 1.6, g=1.0)
for j, n in enumerate(["C5", "G5", "E5", "C6"]):
    poner(campana(f(n)), CLIMAX + j * 0.32, pan=-0.3 + j * 0.2, g=0.8)
# final: campana grave en el logo
poner(campana(f("C4"), 7), fin_mel - 0.05, g=0.7)

# ---------- reverb de sala ----------
def ir(dur=3.2, decay=1.6, seed=1):
    n = int(SR * dur); r = np.random.default_rng(seed).normal(0, 1, n)
    t = np.arange(n) / SR; r *= np.exp(-t * 6.9 / (decay * 2)); r[: int(0.02 * SR)] *= np.linspace(0, 1, int(0.02 * SR))
    sos = butter(1, 6000, "low", fs=SR, output="sos"); return sosfilt(sos, r) / np.sqrt(np.sum(r ** 2))
wetL = fftconvolve(L, ir(seed=1))[:N]; wetR = fftconvolve(R, ir(seed=2))[:N]
mL = L * 0.72 + wetL * 0.55; mR = R * 0.72 + wetR * 0.55
# fade de salida
fo = int(2.2 * SR); mL[-fo:] *= np.linspace(1, 0, fo) ** 1.5; mR[-fo:] *= np.linspace(1, 0, fo) ** 1.5
pk = max(np.abs(mL).max(), np.abs(mR).max()); mL /= pk; mR /= pk

# ---------- locución ----------
voces = json.load(open("voces.json"))  # [{"f": "v1.wav", "t": 1.6}, ...]
V = np.zeros(N)
for v in voces:
    sr, x = wavfile.read(v["f"]); x = x.astype(float) / 32768
    i = int(v["t"] * SR); x = x[: N - i]; V[i:i + len(x)] += x
# EQ suave de voz: quita graves, suma presencia
V = sosfilt(butter(2, 90, "high", fs=SR, output="sos"), V)
pres = sosfilt(butter(2, [2500, 5000], "band", fs=SR, output="sos"), V); V = V + 0.25 * pres
Vrev = fftconvolve(V, ir(1.2, 0.6, 3))[:N] * 0.10
V = V / (np.abs(V).max() + 1e-9) * 0.92
# ducking: la música baja ~9 dB debajo de la voz
from scipy.ndimage import maximum_filter1d
envv = np.convolve(np.abs(V), np.ones(int(0.1 * SR)) / int(0.1 * SR), mode="same")
envv = maximum_filter1d(envv, int(0.9 * SR))            # sostiene entre palabras
envv = np.concatenate([envv[int(0.4 * SR):], np.zeros(int(0.4 * SR))])  # anticipa 0,4 s
envv = np.maximum(envv, maximum_filter1d(envv, 1))
duck = 1 - 0.75 * np.clip(envv / (envv.max() * 0.25 + 1e-9), 0, 1)
duck = np.convolve(duck, np.ones(int(0.12 * SR)) / int(0.12 * SR), mode="same")
musL = mL * 0.55 * duck; musR = mR * 0.55 * duck
outL = musL + V + Vrev; outR = musR + V + Vrev
# limitador simple
pk = max(np.abs(outL).max(), np.abs(outR).max()); g = 0.95 / pk
out = np.stack([outL * g, outR * g], 1)
out = np.tanh(out * 1.1) / np.tanh(1.1)
wavfile.write("mezcla.wav", SR, (out * 32767).astype(np.int16))
wavfile.write("musica_sola.wav", SR, (np.stack([mL, mR], 1) * 0.9 * 32767).astype(np.int16))
print("listo", DUR, "fin melodía", round(fin_mel, 2))
