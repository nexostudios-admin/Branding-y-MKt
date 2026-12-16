#!/usr/bin/env python3
"""Música original para los reels de las semanas 02-16.

Uso:  python plantillas/sonido/temporada.py semana-NN [filtro] [--procesos N]

La receta de cada reel (estilo, tempo, tonalidad, progresión) sale de su campo «musica»,
que escribe el redactor («piano íntimo», «beat lo-fi 80 bpm», «cuerdas que crecen»…).
Lo que el texto no dice se elige de forma estable a partir del id del reel, así cada pista
es distinta pero se puede volver a generar idéntica. Mismo motor, mezcla y loudness que
componer.py (semana 01): -14 LUFS sin voz en off, -18 con voz.
Escribe PROYECTO/<MARCA>/<MES>/SEMANA_NN/REELS/<ID>_MUSICA.mp3 y el campo «audio» del reel.
"""
import hashlib
import json
import os
import re
import sys
from concurrent.futures import ProcessPoolExecutor

sys.path.insert(0, os.path.dirname(__file__))
from componer import RAIZ, NOTAS, ETIQUETAS, componer_reel, master  # noqa: E402

MESES = ['ENERO', 'FEBRERO', 'MARZO', 'ABRIL', 'MAYO', 'JUNIO', 'JULIO', 'AGOSTO', 'SEPTIEMBRE', 'OCTUBRE', 'NOVIEMBRE', 'DICIEMBRE']
LICENCIA = 'Composición original generada para el proyecto (sin samples ni obras de terceros). Uso libre en todas las cuentas de la marca.'

# (palabras clave, estilo, bpm por defecto, opciones)
REGLAS = [
    (r'jazz', 'jazz', 70, {}),
    (r'glock|caja de m[uú]sica|cuna|campanit', 'glock_cuna', 72, {}),
    (r'pizzicato|marimba|l[uú]dic|jugueton|humor|divertid', 'juguetona', 112, {}),
    (r'suspenso|tensi[oó]n|ir[oó]nic', 'suspenso', 100, {}),
    (r'lo-?fi', 'lofi', 78, {}),
    (r'percusi[oó]n|tambor|palmas', 'percusion_crece', 96, {}),
    (r'beat|hip ?hop|boom ?bap|trap|electr[oó]nic[oa] con pulso|bater[ií]a', 'beat', 92, {}),
    (r'guitarra el[eé]ctrica', 'guitarra', 92, {'tipo': 'electrica', 'eco': 0.25}),
    (r'guitarra|criolla|folk', 'guitarra', 88, {'tipo': 'acustica', 'eco': 0.25}),
    (r'cuerdas|viol[ií]n|chelo|cello|orquest', 'cuerdas_piano', 68, {'violines': True}),
    (r'ambient|sintetizador|synth|pad|atm[oó]sfera|drone', 'ambient', 84, {}),
    (r'minimal|una nota|pocas notas', 'piano_minimal', 66, {}),
    (r'piano.*(pulso|[eé]pic|cinem|crece|inspir)|(pulso|[eé]pic|cinem|crece|inspir).*piano', 'piano_cine', 86, {'final_abierto': True}),
    (r'piano', 'piano_sala', 70, {'final_abierto': True}),
]
POR_DEFECTO = {'FABBENOK': ['piano_cine', 'ambient', 'beat', 'guitarra', 'lofi'],
               'HUELGA_AFECTIVA': ['piano_sala', 'piano_minimal', 'cuerdas_piano', 'guitarra', 'ambient']}
BPM = {'piano_cine': 86, 'ambient': 84, 'beat': 92, 'guitarra': 88, 'lofi': 78, 'piano_sala': 70, 'piano_minimal': 66, 'cuerdas_piano': 68}
PROG = {'mayor': [[1, 5, 6, 4], [6, 4, 1, 5], [1, 4, 6, 5], [1, 6, 4, 5], [4, 1, 5, 6]],
        'menor': [[1, 6, 3, 7], [1, 4, 6, 5], [6, 7, 1, 1], [1, 7, 6, 7]]}


def h(s, n):
    return int(hashlib.sha1(s.encode()).hexdigest(), 16) % n


def receta(marca, reel):
    txt = (reel.get('musica') or '').lower()
    rid = reel['id']
    estilo, bpm, op = None, None, {}
    for pat, e, b, o in REGLAS:
        if re.search(pat, txt):
            estilo, bpm, op = e, b, dict(o)
            break
    if not estilo:
        lista = POR_DEFECTO[marca]
        estilo = lista[h(rid, len(lista))]
        bpm, op = BPM[estilo], ({'tipo': 'acustica', 'eco': 0.25} if estilo == 'guitarra' else {})
    m = re.search(r'(\d{2,3})\s*bpm', txt)
    if m and 55 <= int(m.group(1)) <= 140:
        bpm = int(m.group(1))
    else:
        bpm += h(rid + 'b', 9) - 4
    if re.search(r'menor|melanc|nostalg|trist|oscur|duelo|grave', txt):
        modo = 'menor'
    elif re.search(r'mayor|luminos|esperanz|alegr|c[aá]lid|celebr', txt):
        modo = 'mayor'
    else:
        modo = 'mayor' if (marca == 'FABBENOK' or h(rid + 'm', 2)) else 'menor'
    if re.search(r'muy bajo|casi inaudible|de fondo|susurr', txt):
        op['nivel'] = -20
    if re.search(r'crece|crescendo|sube', txt):
        op['crescendo'] = True
    ton = [55, 57, 58, 60, 62, 64, 65][h(rid + 't', 7)]
    prog = PROG[modo][h(rid + 'p', len(PROG[modo]))]
    return (estilo, bpm, ton, modo, prog, 3, op)


def trabajo(args):
    marca, carpeta, num, reel, semilla = args
    r = receta(marca, reel)
    audio, lufs, info = componer_reel(marca, reel, r, semilla)
    mes = MESES[int(reel['fecha'][5:7]) - 1]
    d = os.path.join(RAIZ, 'PROYECTO', carpeta, mes, f'SEMANA_{num}', 'REELS')
    os.makedirs(d, exist_ok=True)
    nombre = reel['id'] + '_MUSICA.mp3'
    master(audio, os.path.join(d, nombre), lufs)
    return reel['id'], {'archivo': nombre, **{k: v for k, v in info.items() if v is not None}, 'licencia': LICENCIA}


def main():
    args = sys.argv[1:]
    procesos = 3
    if '--procesos' in args:
        i = args.index('--procesos'); procesos = int(args[i + 1]); del args[i:i + 2]
    semana = args[0]
    filtro = args[1] if len(args) > 1 else ''
    num = semana.split('-')[1].zfill(2)
    for arch, marca, carpeta in (('fab_reels', 'FABBENOK', 'FABBenok'), ('ha_reels', 'HUELGA_AFECTIVA', 'HUELGA_AFECTIVA')):
        ruta = os.path.join(RAIZ, semana, 'datos', arch + '.json')
        if not os.path.exists(ruta):
            continue
        reels = json.load(open(ruta))
        tareas = [(marca, carpeta, num, r, 2000 + h(r['id'], 100000)) for r in reels if not filtro or filtro in r['id']]
        with ProcessPoolExecutor(procesos) as ex:
            res = dict(ex.map(trabajo, tareas))
        for r in reels:
            if r['id'] in res:
                r['audio'] = res[r['id']]
                print(f"{r['id']}: {r['audio']['estilo']} · {r['audio']['bpm']} bpm · {r['audio'].get('tonalidad')}")
        with open(ruta, 'w') as f:
            json.dump(reels, f, ensure_ascii=False, indent=2)
            f.write('\n')


if __name__ == '__main__':
    main()
