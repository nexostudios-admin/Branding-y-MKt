#!/usr/bin/env python3
"""Suma el material nuevo de Fabricio (diciembre 2026) a las semanas 02–16.

- Fotos nuevas: una de cada tres apariciones de las fotos más repetidas pasa a fabricio_corbata o
  fabricio_espejo (FABBenok) y a fabricio_ventana (Huelga Afectiva), en el plan y en la pieza.
- Videos: la primera escena de foto de uno de cada tres reels (FABBenok) y uno de cada cuatro
  (Huelga) pasa a ser una escena «clip» con un tramo de video real (assets/video/clips.js).
  La escena conserva su foto como respaldo.
Edita el texto de los JSON en el lugar (no los reformatea) y es idempotente.
Escribe los ids cambiados en plan/material_nuevo_cambios.txt para volver a renderizar solo esas piezas.
"""
import glob, hashlib, json, os, re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
REPETIDAS = {'book_muro_torre', 'book_reja', 'book_pared_calle_2', 'fabricio_palmera', 'book_anden_subte', 'book_parada_colectivo'}
NUEVAS = {'fab': ['fabricio_corbata', 'fabricio_espejo'], 'ha': ['fabricio_ventana']}
CLIPS = {'fab': ['fabricio_traje_a', 'fabricio_golf', 'fabricio_auto_a', 'fabricio_traje_b'], 'ha': ['fabricio_auto_b', 'fabricio_auto_a']}
CADA = {'fab': 3, 'ha': 4}
h = lambda s: int(hashlib.md5(s.encode()).hexdigest(), 16)


def tramo(txt, id_):
    """Inicio y fin del objeto con ese id dentro del texto (hasta el próximo "id")."""
    m = re.search(r'"id"\s*:\s*"%s"' % re.escape(id_), txt)
    sig = re.search(r'"id"\s*:\s*"', txt[m.end():])
    return m.start(), (m.end() + sig.start()) if sig else len(txt)


def editar(txt, id_, patron, nuevo, count=0):
    a, b = tramo(txt, id_)
    parte, n = re.subn(patron, nuevo, txt[a:b], count=count)
    return txt[:a] + parte + txt[b:], n


cambios = set()
cont = {'fab': 0, 'ha': 0}
for n in range(2, 17):
    sem = f'semana-{n:02d}'
    pplan = os.path.join(RAIZ, 'plan', 'semanas', f'{sem}.json')
    tplan = open(pplan).read()
    slots = {s['id']: s for s in json.loads(tplan)['slots']}
    for f in sorted(glob.glob(os.path.join(RAIZ, sem, 'datos', '*.json'))):
        marca = 'fab' if os.path.basename(f).startswith('fab') else 'ha'
        txt = open(f).read()
        for it in json.loads(txt):
            vieja = it.get('foto')
            if vieja in REPETIDAS and it.get('plano') != 'FB-09':     # el collage usa recortes propios
                cont[marca] += 1
                if cont[marca] % 3 == 0:
                    nueva = NUEVAS[marca][h(it['id']) % len(NUEVAS[marca])]
                    txt, k = editar(txt, it['id'], r'("foto"\s*:\s*)"%s"' % vieja, r'\g<1>"%s"' % nueva)
                    assert k, it['id']
                    if slots.get(it['id'], {}).get('foto') == vieja:
                        tplan, k = editar(tplan, it['id'], r'("foto"\s*:\s*)"%s"' % vieja, r'\g<1>"%s"' % nueva, 1)
                        assert k == 1, it['id']
                    cambios.add(it['id'])
            sb = it.get('storyboard') or []
            if it.get('formato') == 'reel' and h('clip' + it['id']) % CADA[marca] == 0 \
                    and not any(e.get('motion') == 'clip' for e in sb) and any(e.get('motion') == 'foto' for e in sb):
                clip = CLIPS[marca][h(it['id']) % len(CLIPS[marca])]
                txt, k = editar(txt, it['id'], r'"motion"(\s*):(\s*)"foto"', r'"motion"\1:\2"clip", "clip"\1:\2"%s"' % clip, 1)
                assert k == 1, it['id']
                cambios.add(it['id'])
        json.loads(txt)
        if txt != open(f).read(): open(f, 'w').write(txt)
    json.loads(tplan)
    if tplan != open(pplan).read(): open(pplan, 'w').write(tplan)
out = os.path.join(RAIZ, 'plan', 'material_nuevo_cambios.txt')
previos = set(open(out).read().split()) if os.path.exists(out) else set()
open(out, 'w').write('\n'.join(sorted(cambios | previos)) + '\n')
print(len(cambios), 'piezas cambiadas')
