#!/usr/bin/env python3
"""Compone la música original de los reels de una semana y la deja junto a cada reel.

Uso:  python plantillas/sonido/componer.py semana-01 [filtro]

- Lee semana-NN/datos/{fab,ha}_reels.json (duración, storyboard, indicación musical).
- Cada reel tiene una receta en RECETAS (estilo, tempo, tonalidad, progresión, opciones),
  elegida a partir de su campo «musica». Los acordes cambian en los cortes del storyboard.
- Escribe PROYECTO/<MARCA>/<MES>/SEMANA_NN/REELS/<ID>_MUSICA.mp3 normalizado a LUFS de Instagram
  (-14 sin voz en off; -18 si hay voz, para dejarle lugar; -20 cuando el guion pide «muy bajo»).
- Compone también las bandas sonoras sincronizadas de los dos reels animados y las mezcla en sus MP4.
- Agrega a cada reel del JSON el campo «audio» con archivo, estilo, tempo, tonalidad y licencia.
"""
import json
import os
import re
import subprocess
import sys
import tempfile

import numpy as np
from scipy.io import wavfile

sys.path.insert(0, os.path.dirname(__file__))
import motor as mt  # noqa: E402
from motor import *  # noqa: E402,F401,F403
from estilos import ESTILOS, Ctx  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
NOTAS = {55: 'Sol', 57: 'La', 58: 'Si♭', 60: 'Do', 62: 'Re', 64: 'Mi', 65: 'Fa'}

# sufijo del id: (estilo, bpm, tónica, modo, progresión, ext, opciones)
RECETAS = {
    'FABBENOK': {
        '15_REEL_01': ('piano_cine', 84, 62, 'mayor', [6, 4, 1, 5], 3, {'pulso_desde': 6, 'cuerdas': True, 'final_abierto': True}),
        '15_REEL_02': ('ambient', 100, 57, 'menor', [1, 6, 3, 7], 4, {'inicio': 9, 'bombo': True, 'campanas': False, 'brillo': 800}),
        '15_REEL_03': ('ambiente_sfx', 120, 60, 'mayor', [1], 3, {'sfx': ['tictac', 'ladrillo']}),
        '16_REEL_01': ('juguetona', 116, 65, 'mayor', [1, 4, 5, 1], 3, {'papel': True}),
        '16_REEL_02': ('ambient', 80, 62, 'mayor', [1, 5, 6, 4], 4, {'piano': False}),
        '16_REEL_03': ('suspenso', 100, 64, 'menor', [1, 1, 6, 5], 3, {}),
        '17_REEL_01': ('piano_sala', 76, 60, 'mayor', [1, 5, 6, 4], 3, {'entra_en': 'corte1', 'densidad': 0.55, 'acordes': True, 'final_abierto': True}),
        '17_REEL_02': ('guitarra', 88, 55, 'mayor', [1, 5, 6, 4], 3, {'tipo': 'acustica', 'eco': 0.3}),
        '17_REEL_03': ('beat', 92, 57, 'menor', [1, 6, 3, 7], 3, {}),
        '18_REEL_01': ('percusion_crece', 96, 62, 'mayor', [1, 4, 6, 5], 3, {}),
        '18_REEL_02': ('piano_sala', 72, 64, 'mayor', [1, 6, 4, 5], 3, {'acumula': True, 'densidad': 0.6, 'final_abierto': True}),
        '18_REEL_03': ('lofi', 78, 65, 'mayor', [2, 5, 1, 6], 4, {'nivel': -20}),
        '19_REEL_01': ('juguetona', 120, 60, 'mayor', [1, 6, 2, 5], 3, {'vientos': True, 'nota_final': True}),
        '19_REEL_02': ('beat', 118, 62, 'menor', [1, 6, 3, 7], 3, {'estilo': 'electro'}),
        '19_REEL_03': ('ambient', 74, 64, 'mayor', [6, 4, 1, 5], 4, {'guitarra_e': True, 'campanas': False, 'pulso': False}),
        '20_REEL_01': ('ambiente_sfx', 100, 60, 'mayor', [1], 3, {'sfx': ['sillas']}),
        '20_REEL_02': ('guitarra', 96, 57, 'mayor', [1, 5, 6, 4], 3, {'tipo': 'electrica', 'eco': 0.25, 'pulso_crece': True}),
        '20_REEL_03': ('guitarra', 92, 62, 'mayor', [1, 4, 6, 5], 3, {'tipo': 'acustica', 'nivel': -20}),
        '21_REEL_01': ('cuerdas_piano', 70, 62, 'mayor', [1, 5, 6, 4], 3, {'crescendo': True, 'violines': True}),
        '21_REEL_02': ('piano_cine', 90, 64, 'mayor', [1, 5, 6, 4], 3, {'pulso_desde': 'corte1', 'final_abierto': True}),
        '21_REEL_03': ('ambiente_sfx', 100, 60, 'mayor', [1], 3, {'sfx': ['lapiz'], 'piano_final': True}),
    },
    'HUELGA_AFECTIVA': {
        '15_REEL_01': ('piano_sala', 66, 57, 'menor', [1, 6, 3, 7], 3, {'densidad': 0.3}),
        '15_REEL_02': ('cuerdas_piano', 60, 62, 'menor', [1, 6, 3, 7], 3, {}),
        '15_REEL_03': ('glock_cuna', 72, 65, 'mayor', [1, 4, 1, 5], 3, {}),
        '16_REEL_01': ('ambient', 84, 57, 'menor', [1, 6, 3, 7], 4, {'grave_lejano': True}),
        '16_REEL_02': ('guitarra', 76, 64, 'menor', [1, 6, 3, 7], 3, {'tipo': 'electrica', 'lejana': True, 'eco': 0.5, 'ambiente': 'tren'}),
        '16_REEL_03': ('piano_sala', 64, 57, 'menor', [1, 4, 6, 5], 3, {'cuerdas_resp': True, 'densidad': 0.3, 'nivel': -21}),
        '17_REEL_01': ('cuerdas_piano', 92, 62, 'menor', [1, 6, 3, 7], 3, {'ostinato': True, 'reloj': True}),
        '17_REEL_02': ('piano_minimal', 120, 57, 'menor', [1, 6, 3, 7], 3, {}),
        '17_REEL_03': ('guitarra', 70, 64, 'menor', [1, 4, 7, 3], 3, {'tipo': 'criolla'}),
        '18_REEL_01': ('piano_sala', 68, 62, 'menor', [1, 6, 3, 7], 3, {'motivo': True, 'lluvia': True}),
        '18_REEL_02': ('guitarra', 84, 55, 'mayor', [1, 6, 4, 5], 3, {'tipo': 'acustica'}),
        '18_REEL_03': ('ambiente_sfx', 80, 65, 'mayor', [1], 3, {'sfx': ['barrio'], 'nota': True}),
        '19_REEL_01': ('ambient', 64, 60, 'mayor', [4, 1, 6, 5], 4, {'apagar': True, 'piano': True, 'pulso': False, 'campanas': False}),
        '19_REEL_02': ('jazz', 64, 65, 'mayor', [2, 5, 1, 6], 4, {}),
        '19_REEL_03': ('lofi', 72, 58, 'mayor', [4, 3, 2, 1], 4, {'suave': True}),
        '20_REEL_01': ('cuerdas_piano', 62, 57, 'menor', [1, 6, 3, 7], 3, {'crescendo': True, 'resolver': True}),
        '20_REEL_02': ('guitarra', 70, 62, 'menor', [1, 6, 3, 7], 3, {'tipo': 'electrica', 'tremolo': True, 'eco': 0.3, 'ambiente': 'calle'}),
        '20_REEL_03': ('piano_sala', 70, 65, 'mayor', [1, 5, 6, 4], 3, {'caja': True, 'densidad': 0.4}),
        '21_REEL_01': ('ambient', 82, 60, 'mayor', [4, 1, 5, 6], 4, {'crescendo': True, 'piano': True, 'brillo': 1600}),
        '21_REEL_02': ('cuerdas_piano', 66, 62, 'mayor', [6, 4, 1, 5], 3, {'crescendo': True, 'silencio_en': 'yo mismo', 'resolver': True}),
        '21_REEL_03': ('piano_sala', 76, 64, 'mayor', [1, 5, 6, 4], 3, {'densidad': 0.5, 'acordes': True, 'final_abierto': True}),
    },
}

ETIQUETAS = {
    'piano_cine': 'Piano cinematográfico con pulso', 'piano_sala': 'Piano de sala, íntimo', 'cuerdas_piano': 'Cuerdas y piano',
    'ambient': 'Ambient electrónico cálido', 'lofi': 'Lo-fi', 'beat': 'Beat instrumental', 'guitarra': 'Guitarra',
    'juguetona': 'Pizzicato y marimba', 'suspenso': 'Suspenso irónico', 'glock_cuna': 'Glockenspiel de cuna',
    'ambiente_sfx': 'Sonido ambiente (sin música)', 'jazz': 'Jazz lento', 'percusion_crece': 'Percusión que crece',
    'piano_minimal': 'Piano minimalista',
}


def cortes(reel):
    out = []
    for s in reel.get('storyboard', []):
        m = re.match(r'\s*(\d+(?:[.,]\d+)?)', s.get('tiempo', ''))
        if m:
            out.append(float(m.group(1).replace(',', '.')))
    return [c for c in out if c > 0]


def resolver_op(op, reel, cs):
    op = dict(op)
    for k, v in list(op.items()):
        if v == 'corte1':
            op[k] = cs[0] if cs else 3.0
        if k == 'silencio_en' and isinstance(v, str):
            t = None
            for s in reel['storyboard']:
                txt = (s.get('vo') or '') + ' ' + (s.get('texto_pantalla') or '')
                if v in txt.lower():
                    m = re.match(r'\s*(\d+)', s['tiempo'])
                    t = float(m.group(1)) if m else None
            op[k] = t
    return op


def master(audio, ruta, lufs):
    """Escribe MP3 (192 kbps) normalizado en loudness (dos pasadas de loudnorm)."""
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'a.wav')
        wavfile.write(wav, SR, audio.T.astype(np.float32))
        filtro = f'loudnorm=I={lufs}:TP=-1.5:LRA=11'
        r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', wav, '-af', filtro + ':print_format=json', '-f', 'null', '-'],
                           capture_output=True, text=True)
        js = json.loads(r.stderr[r.stderr.rfind('{'):])
        f2 = (f"{filtro}:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}"
              f":measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
        destino = ruta if ruta.endswith('.mp3') else os.path.join(tmp, 'b.wav')
        args = ['ffmpeg', '-y', '-loglevel', 'error', '-i', wav, '-af', f2, '-ar', str(SR)]
        args += ['-c:a', 'libmp3lame', '-b:a', '192k', destino] if destino.endswith('.mp3') else [destino]
        subprocess.run(args, check=True)
        if not ruta.endswith('.mp3'):
            os.replace(destino, ruta)


def componer_reel(marca, reel, receta, semilla):
    estilo, bpm, ton, modo, prog, ext, op = receta
    dur = float(reel['duracion_s'])
    cs = cortes(reel)
    op = resolver_op(op, reel, cs)
    mt.semilla(semilla)
    C = Ctx(dur, bpm, ton, modo, prog, cs, op, ext)
    M = Mezcla(dur)
    ESTILOS[estilo](M, C, np.random.default_rng(semilla + 1))
    largo = {'piano_sala': 3.6, 'cuerdas_piano': 3.0, 'ambient': 3.4, 'glock_cuna': 3.0}.get(estilo, 2.2)
    audio = M.render(t60=largo, lp_master=6500 if estilo == 'lofi' else None, eco_t=C.beat * 0.75)
    hay_voz = bool((reel.get('voz_en_off') or '').strip())
    lufs = op.get('nivel', -18 if hay_voz else -14)
    if estilo == 'ambiente_sfx':
        lufs = min(lufs, -20)
    return audio, lufs, {'estilo': ETIQUETAS[estilo], 'bpm': bpm, 'tonalidad': f"{NOTAS[ton]} {modo}" if estilo != 'ambiente_sfx' else None,
                         'lufs': lufs, 'pensada_para_voz': hay_voz}


# ------------------------------------------------------------------ reels animados
def motion_fab():
    """13 s. Sincronía con plantillas/motion.html (#fab)."""
    mt.semilla(11)
    M = Mezcla(13.0)
    D, beat = 62, 60 / 120
    # 0,0–5,4 «OCUPADO»: agenda llena — reloj apurado y pulso nervioso en Si menor
    M.add(pad([59, 62, 66], 5.4, 700, 0.3, 0.4, vol=0.8), 0, 0.9, 0, 0.4)
    for k in range(int(5.4 / (beat / 2))):
        t = k * beat / 2
        M.add(tic(k % 2 == 0, 0.5), t, 0.8, 0.4, 0.05)
        if t >= 0.6:
            M.add(lp(bajo(47, beat * 0.3, 0.55), 300 + 260 * t), t, 0.9, 0, 0)
    M.add(impacto(0.7), 0.6, 0.9, 0, 0.35)
    M.add(soplido(0.4, 0.8), 2.05, 1.0, 0.2, 0.2)          # raya amarilla tacha la palabra
    M.add(subida(2.5, 0.45), 2.9, 0.8, 0, 0.3)
    M.add(soplido(0.35, 0.5, sube=False), 5.3, 0.8, 0, 0.3)  # se va todo; 0,6 s de aire
    # 6,0–7,1 «CONSTRUYENDO» letra por letra: una nota por letra, escala ascendente
    escala = [62, 64, 66, 67, 69, 71, 73, 74, 76, 78, 79, 81]
    for i, m in enumerate(escala):
        M.add(pulsada(m, 0.6, 0.55, brillo=0.65), 6.0 + i * 0.09, 0.9, -0.4 + i * 0.07, 0.35)
    M.add(pad([62, 66, 69, 74], 3.0, 1200, 0.6, 1.0, vol=0.9), 7.1, 0.8, 0, 0.5)
    # 9,1 la frase: piano luminoso + pulso inspirador
    prog = [(9.1, [62, 66, 69]), (10.1, [59, 62, 66])]
    for t0, ac in prog:
        for k, m in enumerate(ac):
            M.add(piano(m, 1.6, 0.5), t0 + 0.02 * k, 0.9, 0.1, 0.4)
        M.add(piano(ac[0] - 24, 1.6, 0.55), t0, 0.9, -0.1, 0.4)
    for k, t in enumerate(np.arange(9.1, 10.6, beat / 2)):
        M.add(piano([74, 78, 81, 78][k % 4], 0.5, 0.4), t, 0.7, 0.25, 0.35)
        if k % 2 == 0:
            M.add(bombo(0.5), t, 0.7, 0, 0.05)
    # 10,6 cierre en negro con la firma: golpe grave y acorde abierto que respira
    M.add(impacto(0.55), 10.6, 0.9, 0, 0.45)
    for m in [38, 50, 62, 66, 69, 74, 78]:
        M.add(piano(m, 2.4, 0.45), 10.6, 0.7, 0.1, 0.55)
    M.add(campana(86, 2, 0.3, 'glock'), 10.65, 0.6, 0.3, 0.6)
    return M.render(t60=2.6, fade=0.9, eco_t=0.375)


def motion_ha():
    """12 s. Sincronía con plantillas/motion.html (#ha): palabras desde 0,8 s, destacado 3,67–4,87 s,
    pincel 5,47 y 6,17 s, firma 9,6 s, lema 10,2 s."""
    mt.semilla(12)
    M = Mezcla(12.0)
    M.add(sala(12, 0.6), 0, 1.0, 0, 0)
    # frase: piano de sala muy espaciado en La menor
    for t, m in [(0.8, 69), (2.0, 72), (2.55, 71), (3.03, 67)]:
        M.add(piano(m, 2.5, 0.32), t, 0.9, 0.2, 0.6)
    M.add(piano(45, 4, 0.35), 0.8, 0.9, -0.2, 0.6)
    M.add(piano(41, 3, 0.33), 2.55, 0.9, -0.2, 0.6)
    # destacado «todo lo que necesitabas entender»: una nota que sube por palabra
    for t, m in zip([3.67, 3.97, 4.27, 4.57, 4.87], [64, 67, 69, 72, 76]):
        M.add(piano(m, 2.5, 0.36), t, 0.9, 0.25, 0.65)
    M.add(piano(48, 4.5, 0.36), 3.67, 0.9, -0.2, 0.6)
    # pincel amarillo: dos pasadas y un acorde que se abre (Fa mayor 7)
    M.add(pincelada(0.8, 0.8), 5.42, 1.0, -0.2, 0.2)
    M.add(pincelada(0.8, 0.7), 6.12, 1.0, 0.2, 0.2)
    M.add(pad([53, 57, 60, 64], 4.0, 900, 1.2, 2.0, vol=0.8), 5.47, 0.8, 0, 0.6)
    for k, m in enumerate([41, 57, 64, 69]):
        M.add(piano(m, 4, 0.33), 5.47 + 0.05 * k, 0.8, 0.0, 0.6)
    # firma: resolución luminosa en Do mayor; lema: una nota alta que queda
    for k, m in enumerate([36, 55, 64, 67, 72]):
        M.add(piano(m, 3, 0.34), 9.6 + 0.04 * k, 0.9, 0.05, 0.65)
    M.add(piano(79, 2.4, 0.3), 10.2, 0.8, 0.3, 0.7)
    M.add(campana(91, 2, 0.18, 'caja'), 10.25, 0.6, 0.35, 0.6)
    return M.render(t60=3.8, fade=1.0, eco_t=0.5)


def mezclar_en_video(video, audio, lufs):
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, 'm.wav')
        master(audio, wav, lufs)
        salida = os.path.join(tmp, 'v.mp4')
        subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', video, '-i', wav, '-map', '0:v:0', '-map', '1:a:0',
                        '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-shortest', '-movflags', '+faststart', salida], check=True)
        os.replace(salida, video)
        mp3 = video.replace('.mp4', '_MUSICA.mp3')
        master(audio, mp3, lufs)
        return mp3


def main():
    semana = sys.argv[1] if len(sys.argv) > 1 else 'semana-01'
    filtro = sys.argv[2] if len(sys.argv) > 2 else ''
    num = semana.split('-')[1]
    hechos = 0
    for arch, marca, carpeta in (('fab_reels', 'FABBENOK', 'FABBenok'), ('ha_reels', 'HUELGA_AFECTIVA', 'HUELGA_AFECTIVA')):
        ruta_json = os.path.join(RAIZ, semana, 'datos', arch + '.json')
        reels = json.load(open(ruta_json))
        for i, reel in enumerate(reels):
            suf = re.search(r'\d{4}-\d{2}-(\d{2}_REEL_\d+)', reel['id']).group(1)  # «15_REEL_01»
            if filtro and filtro not in reel['id']:
                continue
            receta = RECETAS[marca][suf]
            audio, lufs, info = componer_reel(marca, reel, receta, 1000 + i + (500 if marca == 'HUELGA_AFECTIVA' else 0))
            mes = 'DICIEMBRE'
            dest_dir = os.path.join(RAIZ, 'PROYECTO', carpeta, mes, f'SEMANA_{num}', 'REELS')
            os.makedirs(dest_dir, exist_ok=True)
            nombre = reel['id'] + '_MUSICA.mp3'
            master(audio, os.path.join(dest_dir, nombre), lufs)
            reel['audio'] = {'archivo': nombre, **{k: v for k, v in info.items() if v is not None},
                             'licencia': 'Composición original generada para el proyecto (sin samples ni obras de terceros). Uso libre en todas las cuentas de la marca.'}
            hechos += 1
            print(f"{reel['id']}: {info['estilo']} · {receta[1]} bpm · {lufs} LUFS")
        with open(ruta_json, 'w') as f:
            json.dump(reels, f, ensure_ascii=False, indent=2)
            f.write('\n')
    if not filtro or filtro == 'motion':
        base = os.path.join(RAIZ, 'PROYECTO')
        v1 = os.path.join(base, 'FABBenok/DICIEMBRE/SEMANA_01/REELS/FABBENOK_2026-12-15_REEL_MOTION_PROTOTIPO.mp4')
        v2 = os.path.join(base, 'HUELGA_AFECTIVA/DICIEMBRE/SEMANA_01/REELS/HUELGA_AFECTIVA_2026-12-15_REEL_01_MOTION.mp4')
        print('motion:', mezclar_en_video(v1, motion_fab(), -14))
        print('motion:', mezclar_en_video(v2, motion_ha(), -14))
    print(f'{hechos} pistas')


if __name__ == '__main__':
    main()
