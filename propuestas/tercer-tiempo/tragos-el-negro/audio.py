"""Banda sonora tropical original + locución. Todo sintetizado (sin samples ni melodías de terceros).
Steel drum, marimba, bajo de cumbia, güiro, congas y maracas a 104 bpm en Fa mayor.
Uso: python3 -I audio.py [pieza]  -> audio/mezcla_<pieza>.wav  (intro 2 s, voz, cierre 3,6 s)"""
import sys, json, os, numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, resample_poly
D = os.path.dirname(os.path.abspath(__file__)); P = sys.argv[1] if len(sys.argv) > 1 else 'tragos'
T = json.load(open(os.path.join(D, 'audio', 'tiempos.json')))[P]
SR = 44100; INI = 2.0; DUR = round(INI + T['dur'] + 3.6, 1); N = int(SR * DUR)
rng = np.random.default_rng(27)
L = np.zeros(N); R = np.zeros(N)
filt = lambda x, kind, fc, o=2: sosfilt(butter(o, fc, kind, fs=SR, output='sos'), x)
tt = lambda d: np.arange(int(d * SR)) / SR
f = lambda m: 440 * 2 ** ((m - 69) / 12)
def add(s, t, g=1.0, pan=0.0):
    i = int(t * SR); j = min(N, i + len(s))
    if i >= N or j <= i: return
    s = s[:j - i] * g; L[i:j] += s * np.sqrt((1 - pan) / 2) * 1.41; R[i:j] += s * np.sqrt((1 + pan) / 2) * 1.41
def steel(m, d=0.7):
    t = tt(d); fr = f(m) * (1 + .002 * np.sin(2*np.pi*5.5*t))
    x = np.sin(2*np.pi*fr*t) + .55*np.sin(2*np.pi*2*fr*t)*np.exp(-t*5) + .3*np.sin(2*np.pi*3.01*fr*t)*np.exp(-t*9) + .15*np.sin(2*np.pi*4.2*fr*t)*np.exp(-t*14)
    return x * np.exp(-t*3.6) * (1 - np.exp(-t*900))
def marimba(m, d=0.35):
    t = tt(d); return (np.sin(2*np.pi*f(m)*t) + .25*np.sin(2*np.pi*4*f(m)*t)*np.exp(-t*30)) * np.exp(-t*11) * (1 - np.exp(-t*1200))
def bajo(m, d=0.42):
    t = tt(d); x = np.sin(2*np.pi*f(m)*t) + .35*np.sin(4*np.pi*f(m)*t) + .12*np.sin(6*np.pi*f(m)*t)
    return x * np.minimum(1, (d - t)/.05) * np.exp(-t*2.5) * (1 - np.exp(-t*400))
def guiro(d):
    t = tt(d); x = filt(rng.standard_normal(len(t)), 'bandpass', [2500, 7000])
    return x * (0.6 + .4*np.sign(np.sin(2*np.pi*95*t))) * np.minimum(1, t/.01) * np.minimum(1, (d - t)/.02)
def conga(fr, d=0.3, slap=False):
    t = tt(d); x = np.sin(2*np.pi*(fr + 40*np.exp(-t*40))*t) * np.exp(-t*(22 if slap else 12))
    if slap: x += filt(rng.standard_normal(len(t)), 'bandpass', [800, 3500]) * np.exp(-t*45) * .7
    return x
def maraca(d=0.07):
    t = tt(d); return filt(rng.standard_normal(len(t)), 'highpass', 5000, 4) * np.exp(-t*50)
def bombo():
    t = tt(0.35); return np.sin(2*np.pi*(48 + 70*np.exp(-t*35))*t) * np.exp(-t*9)
def choque(d=1.6):  # brindis: copas que chocan
    t = tt(d); return sum(np.sin(2*np.pi*fr*t)*np.exp(-t*k) for fr, k in [(2637, 3), (3520, 4), (4690, 6), (6020, 8)]) * (1 - np.exp(-t*3000)) / 3
def pad(ms, d):
    t = tt(d); env = np.minimum(1, t/.15) * np.minimum(1, (d - t)/.4)
    return sum(np.sin(2*np.pi*f(m)*t + .3*np.sin(2*np.pi*5*t)) for m in ms) / len(ms) * env
B = 60/104
# acordes por compás (4 tiempos): Fa, Rem, Sib, Do
ACO = [[53, 57, 60], [50, 53, 57], [46, 50, 53], [48, 52, 55]]
# riff original de steel drum (pentatónica de Fa), 2 compases que se repiten con variación
RIFF = [(72, 0), (69, .5), (72, 1), (74, 1.5), (77, 2.5), (74, 3), (72, 3.5),
        (70, 4), (69, 4.5), (67, 5), (65, 5.5), (67, 6.5), (69, 7), (72, 7.5)]
RIFF2 = [(77, 0), (76, .5), (74, 1), (72, 1.5), (69, 2.5), (72, 3), (74, 3.5),
         (77, 4), (79, 4.5), (77, 5), (74, 5.5), (72, 6.5), (74, 7), (77, 7.5)]
fin = DUR - 3.4; t0 = 0.0; comp = 0
while t0 < fin:
    ch = ACO[comp % 4]
    for k in range(4):
        tb = t0 + k*B
        if tb >= fin: break
        # bajo de cumbia: raíz en 1, quinta en 3, con pique antes del 3
        if k == 0: add(bajo(ch[0]-12), tb, .34)
        if k == 1: add(bajo(ch[0]-12, .2), tb + B/2, .22)
        if k == 2: add(bajo(ch[2]-24), tb, .3)
        if k in (0, 2): add(bombo(), tb, .38)
        # güiro: largo-corto-corto
        add(guiro(B*.45), tb, .05, .35); add(guiro(B*.18), tb + B/2, .045, .35); add(guiro(B*.18), tb + 3*B/4, .045, .35)
        add(maraca(), tb, .05, -.5); add(maraca(), tb + B/2, .07, -.5)
        # congas: tono en contratiempo, slap en el 4
        add(conga(210), tb + B/2, .18, -.25)
        if k == 3: add(conga(330, .2, True), tb, .2, -.25); add(conga(330, .2, True), tb + B/2, .12, -.25)
        # marimba a contratiempo
        for m in ch: add(marimba(m + 12), tb + B/2, .07, .3)
    add(pad([m + 12 for m in ch], 4*B), t0, .03, 0)
    if comp % 2 == 0:
        rf = RIFF if (comp // 2) % 2 == 0 else RIFF2
        for m, b in rf:
            tn = t0 + b*B
            if tn < fin: add(steel(m), tn, .2, -.15)
    t0 += 4*B; comp += 1
# brindis en el «¡Salud!» y golpe final
ts = INI + T['frases'][-1][0]
add(choque(), ts + .05, .22, .2); add(choque(), ts + .12, .16, -.2)
add(bombo(), fin, .6); add(pad([53, 57, 60, 65, 69], 3.0), fin, .16)
for m, dt in [(77, 0), (81, .12), (84, .24), (89, .36)]: add(steel(m, 1.6), fin + dt, .22)
# voz encima, música más baja mientras habla
v, vsr = sf.read(os.path.join(D, 'audio', f'voz_{P}.wav')); v = resample_poly(v, 147, 80); v = filt(v, 'highpass', 90)
duck = np.ones(N); a, b = int(INI*SR), int((INI + T['dur'])*SR); ramp = int(.25*SR)
duck[a-ramp:a] = np.linspace(1, .3, ramp); duck[a:b] = .3; duck[b:b+ramp] = np.linspace(.3, 1, ramp)
L *= duck; R *= duck; add(v, INI, .95)
m = np.stack([L, R], 1); m = np.tanh(m*1.1) / np.tanh(1.1); m = m / np.max(np.abs(m)) * 0.89
fade = int(.6*SR); m[-fade:] *= np.linspace(1, 0, fade)[:, None]
sf.write(os.path.join(D, 'audio', f'mezcla_{P}.wav'), m, SR); print(P, DUR)
