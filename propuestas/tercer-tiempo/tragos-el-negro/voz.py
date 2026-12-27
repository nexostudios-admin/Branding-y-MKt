"""Locución de guía (voz sintética Kokoro em_alex, español latino con «y/ll» porteña), tono alegre.
Uso: python3 -I voz.py <dir_modelos>  -> audio/voz_<pieza>.wav y audio/tiempos.json"""
import sys, json, os, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
M = sys.argv[1]; k = Kokoro(os.path.join(M, 'kokoro-v1.0.onnx'), os.path.join(M, 'voices-v1.0.bin'))
D = os.path.dirname(os.path.abspath(__file__))
GUION = json.load(open(os.path.join(D, 'guion.json')))
out = {}
for pieza, frases in GUION.items():
    partes, tiempos, t = [], [], 0.0
    for fr in frases:
        ph = k.tokenizer.phonemize(fr['dice'], 'es-419').replace('ʝ', 'ʃ').replace('ʎ', 'ʃ')
        a, sr = k.create(ph, voice='em_alex', speed=1.1, is_phonemes=True)
        partes.append(a); d = len(a) / sr; tiempos.append([round(t, 2), round(t + d, 2), fr['texto']])
        pausa = np.zeros(int(sr * fr.get('pausa', 0.25))); partes.append(pausa); t += d + len(pausa) / sr
    v = np.concatenate(partes); v = v / np.max(np.abs(v)) * 0.9
    sf.write(os.path.join(D, 'audio', f'voz_{pieza}.wav'), v, sr); out[pieza] = {'dur': round(t, 2), 'frases': tiempos}
    print(pieza, round(t, 2))
json.dump(out, open(os.path.join(D, 'audio', 'tiempos.json'), 'w'), ensure_ascii=False, indent=1)
