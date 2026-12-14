# Sintetiza un V8 (ralentí con lope, aceleradas y petardeos) sin samples, para que el audio sea propio y libre de derechos.
# Uso: python3 motor.py previa salida.wav   (lee eventos.json; el resultado empalma sin corte al repetirse)
import json, os, sys
import numpy as np
from scipy.signal import butter, sosfilt, lfilter
from scipy.io import wavfile

FS = 48000
aqui = os.path.dirname(os.path.abspath(__file__))
cual, salida = sys.argv[1], sys.argv[2]
ev = json.load(open(os.path.join(aqui, "eventos.json")))[cual]
DUR, CRUCE = float(ev["dur"]), 2.0
n = int((DUR + CRUCE) * FS)
t = np.arange(n) / FS
rng = np.random.default_rng(ev.get("semilla", 7))

def lento(x, hz):  # ruido suave para que nada suene perfecto
    k = max(1, int(FS / hz)); pts = rng.standard_normal(n // k + 3)
    return np.interp(np.arange(n) / k, np.arange(len(pts)), pts)

RAL = float(ev.get("ral", 820))
rpm = RAL + 18 * lento(None, 2.2)
acel = np.zeros(n)
for ini, tope, baja in ev["revs"]:
    for desp in (0.0, DUR):  # repetido una vuelta después, para el empalme
        s = ini + desp; sube = 0.16 + 0.04 * (tope / 5000)
        a = np.clip((t - s) / sube, 0, 1); a = a * a * (3 - 2 * a)
        d = np.where(t > s + sube, np.exp(-(t - s - sube) / (baja / 2.6)), 1.0)
        rpm = np.maximum(rpm, RAL + (tope - RAL) * a * d)
        acel = np.maximum(acel, ((t >= s - 0.02) & (t < s + sube + 0.08)).astype(float))
acel = sosfilt(butter(1, 18, fs=FS, output="sos"), acel)

# Encendidos: 4 por vuelta en un V8, con amplitud desigual por cilindro (el "lope")
fase = np.cumsum(rpm / 60 * 4) / FS
cil = np.floor(fase).astype(int) % 8
amp = np.array([1.0, .72, .95, .58, 1.0, .82, .88, .63])[cil]
fr = fase % 1
pulso = np.exp(-fr * 7) * (1 - np.exp(-fr * 90)) * amp
carga = np.clip((rpm - RAL) / 4500, 0, 1)
ruido = rng.standard_normal(n)
x = pulso * (0.9 + 0.5 * acel) + 0.22 * np.sin(2 * np.pi * fase / 4) + 0.16 * np.sin(2 * np.pi * fase / 8 + 1.3)
x += ruido * pulso * (0.10 + 0.35 * acel + 0.15 * carga)

# Escape: oscuro en ralentí, más brillante al acelerar
oscuro = sosfilt(butter(2, 650, fs=FS, output="sos"), x)
brillo = sosfilt(butter(2, 3800, fs=FS, output="sos"), x)
mezcla = np.clip(0.15 + 0.55 * acel + 0.35 * carga, 0, 1)
y = oscuro * (1 - mezcla) + brillo * mezcla
# Cuerpo grave (realce cerca de 95 Hz)
w0 = 2 * np.pi * 95 / FS; al = np.sin(w0) / (2 * 1.2); A = 10 ** (6 / 40)
b = [1 + al * A, -2 * np.cos(w0), 1 - al * A]; a_ = [1 + al / A, -2 * np.cos(w0), 1 - al / A]
y = lfilter(b, a_, y)
y = np.tanh(y * (1.6 + 1.2 * carga)) * (0.75 + 0.35 * carga)

# Petardeos al soltar el acelerador (deterministas)
caida = np.clip(-np.gradient(rpm) * FS / 9000, 0, 1) * (rpm > 1400)
pops = np.zeros(n)
cuando = np.where(rng.random(n) < caida * 14 / FS)[0]
for c in cuando:
    L = int(FS * rng.uniform(.004, .012)); fin = min(n, c + L)
    pops[c:fin] += rng.standard_normal(fin - c) * np.exp(-np.arange(fin - c) / (L / 4)) * rng.uniform(.5, 1.2)
y += sosfilt(butter(2, 900, "highpass", fs=FS, output="sos"), pops) * 0.8

# Taller: reverb corta, y estéreo con un poco de ancho
ir = rng.standard_normal(int(FS * .7)) * np.exp(-np.arange(int(FS * .7)) / (FS * .16))
ir = sosfilt(butter(2, [200, 5000], "bandpass", fs=FS, output="sos"), ir); ir /= np.abs(ir).sum() / 6
sala = np.convolve(y, ir)[:n]
izq = y + 0.16 * sala
der = np.roll(y, int(FS * .00045)) + 0.16 * np.roll(sala, int(FS * .011))
st = np.stack([izq, der], 1)
st = sosfilt(butter(2, 28, "highpass", fs=FS, output="sos"), st, axis=0)

# Empalme: los últimos 2 s se funden con el comienzo
m = int(DUR * FS); k = int(CRUCE * FS)
out = st[:m].copy(); w = np.linspace(0, 1, k)[:, None]
out[:k] = st[:k] * w + st[m:m + k] * (1 - w)
out *= 10 ** (-1 / 20) / np.abs(out).max()
wavfile.write(salida, FS, (out * 32767).astype(np.int16))
print("audio", cual, f"{DUR:.0f} s ->", salida)
