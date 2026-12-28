# Ambiente de boxes para la tanda, sintetizado (sin samples: es propio y libre de derechos).
# Dos autos en ralentí con alguna acelerada (loops/motor.py), pistola neumática, criquet, herramientas que caen,
# soplidos de aire comprimido y el zumbido del compresor, en un taller con reverb.
# Todo se arma "en círculo": lo que se pasa del final vuelve al principio, así el audio empalma sin corte en loop.
# Uso: python3 tanda/boxes.py DURACION salida.wav   (antes: python3 loops/motor.py boxes1/boxes2 tanda/audio/_motorN.wav)
import os, sys
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile

FS = 48000
aqui = os.path.dirname(os.path.abspath(__file__))
DUR = float(sys.argv[1]); salida = sys.argv[2]
N = int(round(DUR * FS))
rng = np.random.default_rng(2026)
L = np.zeros(N); R = np.zeros(N)

def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "bandpass", fs=FS, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "highpass", fs=FS, output="sos"), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, "lowpass", fs=FS, output="sos"), x)
def poner(x, t, pan=0.0, g=1.0):
    """Suma x en el segundo t (dando la vuelta si se pasa del final), con paneo -1..1."""
    i = int(t * FS) % N; idx = (i + np.arange(len(x))) % N
    np.add.at(L, idx, x * g * np.sqrt((1 - pan) / 2)); np.add.at(R, idx, x * g * np.sqrt((1 + pan) / 2))
def modos(frecs, decs, dur, amps=None):
    t = np.arange(int(dur * FS)) / FS; y = np.zeros_like(t)
    for k, (f, d) in enumerate(zip(frecs, decs)):
        y += (amps[k] if amps else 1 / (k + 1) ** .5) * np.sin(2 * np.pi * f * t + rng.uniform(0, 6)) * np.exp(-t / d)
    return y

def golpe_metal(dur=.04):  # un impacto metálico corto (martillo de la pistola, diente del criquet)
    n = int(dur * FS); r = rng.standard_normal(n) * np.exp(-np.arange(n) / (n / 6))
    return hp(r, 1800) * .6 + modos([1750 * rng.uniform(.97, 1.03), 2950, 4380, 6100], [.012, .009, .006, .004], dur)

def pistola(t, pan):
    """Pistola de impacto: el motor de aire silba y el martillo golpea ~25 veces por segundo, en 2 o 3 ráfagas."""
    pos = t
    for _ in range(rng.integers(2, 4)):
        d = rng.uniform(.45, 1.3); n = int(d * FS); tt = np.arange(n) / FS
        env = np.minimum(1, tt / .03) * np.minimum(1, (d - tt) / .06)
        f0 = 380 + 260 * np.minimum(1, tt / .25) + 15 * np.sin(2 * np.pi * 7 * tt)
        fase = 2 * np.pi * np.cumsum(f0) / FS
        silbido = sum(np.sin(k * fase) / k for k in range(1, 7)) * .25 + bp(rng.standard_normal(n), 900, 5000) * .35
        y = silbido * env
        tasa = rng.uniform(21, 28); k = 0.0
        while k < d - .02:
            g = golpe_metal(); i = int(k * FS); j = min(n, i + len(g)); y[i:j] += g[:j - i] * 1.1 * env[i]
            k += 1 / tasa * rng.uniform(.93, 1.07)
        poner(y, pos, pan, .22); pos += d + rng.uniform(.12, .35)

def criquet(t, pan):
    k = 0.0
    for _ in range(rng.integers(8, 16)):
        c = golpe_metal(.025) * .35; poner(c, t + k, pan, .5)
        k += rng.uniform(.07, .11) if rng.random() > .2 else rng.uniform(.25, .45)  # vaivén de la mano

def herramienta_cae(t, pan):
    f = rng.uniform(430, 700); fr = [f, f * 2.63, f * 4.9, f * 7.4, f * 10.2]
    y = modos(fr, [rng.uniform(.25, .6), .2, .12, .07, .04], .9)
    poner(y, t, pan, .4); poner(y * .35, t + rng.uniform(.12, .2), pan, .4); poner(y * .12, t + .32, pan, .4)  # rebotes

def aire(t, pan):
    d = rng.uniform(.5, 1.4); n = int(d * FS); tt = np.arange(n) / FS
    env = np.minimum(1, tt / .05) * np.exp(-np.maximum(0, tt - .1) / (d / 2.5))
    poner(bp(rng.standard_normal(n), 1400, 7000) * env, t, pan, .12)

# Zumbido de compresor de fondo + rumor del taller (constantes, ya en loop)
tt = np.arange(N) / FS
hum = sum(np.sin(2 * np.pi * 50 * k * tt) / k ** 1.4 for k in range(1, 9)) * (1 + .3 * np.sin(2 * np.pi * tt * 3 / DUR * 7))
rumor = lp(rng.standard_normal(N), 380) * 1.6
fondo = hum * .02 + rumor * .05
L += fondo; R += np.roll(fondo, 400)

# Eventos repartidos en el tiempo (deterministas)
t = 1.0
while t < DUR:
    q = rng.random(); pan = rng.uniform(-.8, .8)
    if q < .30: pistola(t, pan); t += rng.uniform(4.5, 8)
    elif q < .52: criquet(t, pan); t += rng.uniform(2.5, 5)
    elif q < .74: herramienta_cae(t, pan); t += rng.uniform(2, 4.5)
    else: aire(t, pan); t += rng.uniform(2, 4)

# Los dos autos en ralentí: uno a cada lado, algo lejos (sin tanto grave)
for nombre, pan, g in (("_motor1.wav", -.45, 1.1), ("_motor2.wav", .5, .9)):
    fs, m = wavfile.read(os.path.join(aqui, "audio", nombre)); m = m.astype(float) / 32768
    m = m.mean(1) if m.ndim > 1 else m
    m = np.resize(m, N)  # ya viene en loop con el mismo largo
    m = lp(hp(m, 70), 6000)
    L += m * g * np.sqrt((1 - pan) / 2); R += m * g * np.sqrt((1 + pan) / 2)

# Reverb de taller (circular, así no corta al dar la vuelta)
ir_n = int(FS * 1.2); ir = rng.standard_normal(ir_n) * np.exp(-np.arange(ir_n) / (FS * .28)); ir = bp(ir, 250, 6000); ir /= np.abs(ir).sum() / 4
def circ(x, h): H = np.fft.rfft(np.pad(h, (0, N - len(h)))); return np.fft.irfft(np.fft.rfft(x) * H, N)
L2 = L + .35 * circ(L, ir); R2 = R + .35 * circ(R, np.roll(ir, 300))
st = np.stack([L2, R2], 1); st = hp(st.T, 30).T
st *= 10 ** (-3 / 20) / np.abs(st).max()
wavfile.write(salida, FS, (st * 32767).astype(np.int16))
print("boxes", f"{DUR:.1f} s ->", salida)
