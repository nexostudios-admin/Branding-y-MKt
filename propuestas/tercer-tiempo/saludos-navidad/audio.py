"""Banda sonora futbolera navideña + locución. Todo sintetizado (sin samples de terceros); «Jingle Bells» es de dominio público.
Uso: python3 -I audio.py <pieza>  -> audio/mezcla_<pieza>.wav  (intro 2 s, voz, cierre 3,5 s)"""
import sys, json, os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
D = os.path.dirname(os.path.abspath(__file__)); P = sys.argv[1]
T = json.load(open(os.path.join(D, 'audio', 'tiempos.json')))[P]
SR = 44100; INI = 2.0; DUR = round(INI + T['dur'] + 3.6, 1); N = int(SR * DUR)
rng = np.random.default_rng(24 if P == 'nochebuena' else 25)
L = np.zeros(N); R = np.zeros(N)
filt = lambda x, kind, fc, o=2: sosfilt(butter(o, fc, kind, fs=SR, output='sos'), x)
tt = lambda d: np.arange(int(d * SR)) / SR
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(s, t, g=1.0, pan=0.0):
    i = int(t * SR); j = min(N, i + len(s))
    if i >= N or j <= i: return
    s = s[:j - i] * g; L[i:j] += s * np.sqrt((1 - pan) / 2) * 1.41; R[i:j] += s * np.sqrt((1 + pan) / 2) * 1.41
def campana(m, d=1.1):
    t = tt(d); fr = f(m)
    return (np.sin(2*np.pi*fr*t) + .45*np.sin(2*np.pi*fr*2.76*t)*np.exp(-t*9) + .25*np.sin(2*np.pi*fr*5.4*t)*np.exp(-t*16)) * np.exp(-t*3.2) * (1-np.exp(-t*800))
def cascabel(d=0.16):
    t = tt(d); x = filt(rng.standard_normal(len(t)), 'highpass', 6000, 4)
    return x * np.exp(-t*28) * (1 + .6*np.sin(2*np.pi*48*t))
def bombo():
    t = tt(0.45); return np.sin(2*np.pi*(52 + 90*np.exp(-t*30))*t) * np.exp(-t*7)
def redo(d=0.12):
    t = tt(d); return (filt(rng.standard_normal(len(t)), 'bandpass', [1500, 6000]) * .8 + np.sin(2*np.pi*190*t)*.4) * np.exp(-t*30)
def bajo(m, d=0.4):
    t = tt(d); return (np.sin(2*np.pi*f(m)*t) + .3*np.sin(4*np.pi*f(m)*t)) * np.exp(-t*4) * (1-np.exp(-t*300))
def acorde(ms, d):
    t = tt(d); env = np.minimum(1, t/.08) * np.minimum(1, (d-t)/.3)
    return sum(np.sin(2*np.pi*f(m)*t + np.sin(2*np.pi*.4*t)) for m in ms) / len(ms) * env
def silbato(d, t0):
    t = tt(d); fr = 2950 + 60*np.sin(2*np.pi*31*t)
    x = np.sin(2*np.pi*np.cumsum(fr)/SR) * (0.65 + .35*np.sign(np.sin(2*np.pi*31*t)))
    x += filt(rng.standard_normal(len(t)), 'bandpass', [2600, 3400]) * .25
    env = np.minimum(1, t/.015) * np.minimum(1, (d-t)/.04); add(x*env, t0, .16)
# --- hinchada de fondo: murmullo constante y ovación al cierre ---
amb = filt(filt(rng.standard_normal(N), 'bandpass', [250, 2200]), 'lowpass', 1800)
amb *= (0.75 + .25*np.sin(2*np.pi*np.arange(N)/SR*.23 + 1)) * (0.8 + .2*np.sin(2*np.pi*np.arange(N)/SR*.61))
ov = np.zeros(N); a = int((DUR-3.6)*SR); tt_ = np.arange(N-a)/SR; ov[a:] = np.minimum(1, tt_/0.7) * np.exp(-np.maximum(0, tt_-1.2)*0.9)
L += amb*(.05 + .22*ov); R += np.roll(amb, 997)*(.05 + .22*ov)
# --- pitazos: inicio (dos cortos) y final (tres, el último largo) ---
silbato(.22, .05); silbato(.55, .38)
fin = DUR - 3.3; silbato(.25, fin); silbato(.25, fin+.4); silbato(1.0, fin+.8)
# --- Jingle Bells (estribillo, Do mayor, 140 bpm) en campanitas ---
B = 60/140
MEL = [(64,1),(64,1),(64,2),(64,1),(64,1),(64,2),(64,1),(67,1),(60,1.5),(62,.5),(64,4),
       (65,1),(65,1),(65,1.5),(65,.5),(65,1),(64,1),(64,1),(64,.5),(64,.5),(64,1),(62,1),(62,1),(64,1),(62,2),(67,2)]
ACO = [[48,52,55],[48,52,55],[48,52,55],[48,52,55],[53,57,60],[48,52,55],[50,55,59],[55,59,62]]
t0 = 0.95; ciclo = sum(d for _, d in MEL)*B
while t0 < DUR - 1.2:
    t = t0
    for m, d in MEL:
        if t < DUR - 1.0: add(campana(m+12, max(.5, d*B*1.4)), t, .19, -.2)
        t += d*B
    for i, ch in enumerate(ACO):
        tc = t0 + i*4*B
        if tc < DUR - 1: add(acorde(ch, 4*B), tc, .07, .2)
        for k in range(4):
            tb = tc + k*B
            if tb < DUR - 1.2: add(bajo(ch[0]-12 if k % 2 == 0 else ch[0]-5), tb, .22)
    t0 += ciclo
# --- percusión de cancha: bombo en 1 y 3 con repique, redoblante en 2 y 4, cascabeles en corcheas ---
k = 0; t = 0.95
while t < DUR - 1.3:
    if k % 4 in (0, 2): add(bombo(), t, .42)
    if k % 4 == 3: add(bombo(), t + B/2, .3)
    if k % 2 == 1: add(redo(), t, .16, .15)
    if k % 8 == 7: add(redo(.08), t + B/2, .1, .15); add(redo(.08), t + 3*B/4, .12, .15)
    add(cascabel(), t, .05, .5); add(cascabel(.1), t + B/2, .03, .5)
    t += B; k += 1
# --- golpe final con el logo ---
add(bombo(), fin+.8, .6); add(acorde([48, 52, 55, 60, 64], 2.6), fin+.8, .14); add(campana(84, 2.4), fin+.8, .22)
# --- voz encima, con la música más baja mientras habla ---
v, vsr = sf.read(os.path.join(D, 'audio', f'voz_{P}.wav')); v = resample_poly(v, 147, 80)
v = filt(v, 'highpass', 90) * 1.0
duck = np.ones(N); a, b = int(INI*SR), int((INI + T['dur'])*SR)
ramp = int(.25*SR); duck[a-ramp:a] = np.linspace(1, .27, ramp); duck[a:b] = .27; duck[b:b+ramp] = np.linspace(.27, 1, ramp)
L *= duck; R *= duck; add(v, INI, .95)
m = np.stack([L, R], 1); m = np.tanh(m*1.1) / np.tanh(1.1); m = m / np.max(np.abs(m)) * 0.89
fade = int(.6*SR); m[-fade:] *= np.linspace(1, 0, fade)[:, None]
sf.write(os.path.join(D, 'audio', f'mezcla_{P}.wav'), m, SR); print(P, DUR)
