#!/usr/bin/env python3
"""Valida los JSON de una semana contra el plan y el brief.

Uso: python3 plan/validar.py semana-NN [fab|ha]
Sale con código 1 si hay errores; imprime cada problema con el id de la pieza.
"""
import json
import os
import re
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
FOTOS = {'book_anden_subte', 'book_avenida', 'book_avenida_2', 'book_camara', 'book_cuclillas', 'book_estacion_anteojos',
         'book_muro_torre', 'book_parada_colectivo', 'book_pared_calle', 'book_pared_calle_2', 'book_reja', 'book_silla_blanca',
         'fabricio_atardecer', 'fabricio_palmera', 'ha_espera_bn',
         'fabricio_corbata', 'fabricio_espejo', 'fabricio_ventana'}
MOTION = {'fab': {'golpe', 'tachado', 'maquina', 'foto', 'clip', 'lista', 'contador', 'subrayado', 'firma'},
          'ha': {'palabra', 'pincel', 'carta', 'notas', 'ticket', 'afiche', 'foto', 'clip', 'borrado', 'firma'}}
PROHIBIDAS = ['zona de confort', 'mejor versión de vos', 'mejor version de vos', 'vibra alta', 'manifestar', 'todo pasa por algo',
              'el universo', 'sé tu propio jefe', 'potenciar', 'sinergia', 'desbloque', 'empoder', 'en un mundo donde',
              'cigarr', 'alcohol', 'cerveza', 'vino ', 'fernet']
COMUNES = ['id', 'marca', 'fecha', 'hora', 'formato', 'numero', 'plano', 'eje', 'estado', 'fuente', 'titulo', 'caption', 'hashtags']


def palabras(s):
    return re.findall(r"[\wáéíóúüñÁÉÍÓÚÜÑ]+", s.lower())


def en_orden(poema, fuente):
    """True si las palabras del poema aparecen en orden dentro de la fuente."""
    f = palabras(fuente)
    i = 0
    for w in palabras(poema):
        while i < len(f) and f[i] != w:
            i += 1
        if i == len(f):
            return False
        i += 1
    return True


def tiempos(tb):
    m = re.match(r'\s*(\d+(?:[.,]\d+)?)\s*[–-]\s*(\d+(?:[.,]\d+)?)', tb or '')
    return (float(m.group(1).replace(',', '.')), float(m.group(2).replace(',', '.'))) if m else None


def validar(semana, marca):
    plan = json.load(open(os.path.join(RAIZ, 'plan/semanas', semana + '.json')))
    slots = {s['id']: s for s in plan['slots'] if (s['marca'] == 'FABBenok') == (marca == 'fab')}
    errs, vistos, textos = [], set(), {}
    for fmt, arch in (('post', 'posts'), ('carrusel', 'carruseles'), ('reel', 'reels')):
        ruta = os.path.join(RAIZ, semana, 'datos', f'{marca}_{arch}.json')
        if not os.path.exists(ruta):
            errs.append(f'falta {ruta}')
            continue
        try:
            items = json.load(open(ruta))
        except Exception as e:  # noqa: BLE001
            errs.append(f'{ruta}: JSON inválido ({e})')
            continue
        for it in items:
            i = it.get('id', '?')
            E = lambda m: errs.append(f'{i}: {m}')  # noqa: E731
            sl = slots.get(i)
            if not sl:
                E('id que no está en el plan'); continue
            vistos.add(i)
            for k in COMUNES:
                if it.get(k) in (None, '', []):
                    E(f'falta {k}')
            for k in ('marca', 'fecha', 'hora', 'formato', 'numero', 'plano'):
                if it.get(k) != sl[k]:
                    E(f'{k} distinto del plan ({it.get(k)!r} ≠ {sl[k]!r})')
            if sl.get('foto') and it.get('foto') != sl['foto']:
                E(f'foto distinta del plan (debe ser {sl["foto"]})')
            ap = sl.get('aprobado')
            if ap:
                if it.get('estado') != 'aprobado':
                    E('lugar con texto aprobado: estado debe ser «aprobado»')
                todo = json.dumps(it, ensure_ascii=False)
                if fmt == 'post' and it.get('texto') != ap['texto']:
                    E('el texto aprobado no está literal en «texto»')
                elif fmt != 'post' and not en_orden(ap['texto'], todo):
                    E('el texto aprobado no aparece completo y en orden')
            elif it.get('estado') != 'borrador':
                E('estado debe ser «borrador»')
            tags = it.get('hashtags') or []
            if not 5 <= len(tags) <= 8 or any(not t.startswith('#') or t != t.lower() for t in tags):
                E('hashtags: 5 a 8, en minúscula, con #')
            if marca == 'ha' and 'Benjamín Ortega' not in (it.get('caption') or ''):
                E('caption de Huelga sin firma «Benjamín Ortega»')
            blob = json.dumps(it, ensure_ascii=False).lower()
            for p in PROHIBIDAS:
                if p in blob:
                    E(f'expresión prohibida: «{p}»')
            p = it.get('plano')
            if fmt == 'post':
                t = it.get('texto') or ''
                if not t:
                    E('falta texto')
                if it.get('destacado') and it['destacado'] not in t:
                    E('destacado no es literal de texto')
                if p == 'FB-08' and it.get('estado') != 'aprobado':   # un texto aprobado no se interviene
                    if not it.get('tachado') or it['tachado'] not in t or not it.get('correccion'):
                        E('FB-08 necesita tachado (literal de texto) y correccion')
                if p == 'FB-07' and not (it.get('volanta') and it.get('bajada')):
                    E('FB-07 necesita volanta y bajada')
                if p == 'HA-07':
                    tk = it.get('ticket') or {}
                    if not (tk.get('lineas') and tk.get('total')):
                        E('HA-07 necesita ticket.lineas y ticket.total')
                if p == 'HA-08' and not it.get('titulo_nota'):
                    E('HA-08 necesita titulo_nota')
                if p == 'HA-08' and it.get('tachado') and it['tachado'] not in t:
                    E('HA-08: tachado no es literal de texto')
                if p == 'HA-09' and (not it.get('fuente_borrado') or not en_orden(t, it['fuente_borrado'])):
                    E('HA-09: las palabras del poema no están en orden dentro de fuente_borrado')
                if p == 'HA-10' and not (it.get('termino') and it.get('acepciones')):
                    E('HA-10 necesita termino y acepciones')
                if p == 'HA-02' and not it.get('titulo_poema'):
                    E('HA-02 necesita titulo_poema')
                k = t.strip().lower()
                if k in textos:
                    E(f'texto repetido con {textos[k]}')
                textos[k] = i
            elif fmt == 'carrusel':
                sl_ = it.get('slides') or []
                if not 5 <= len(sl_) <= 8:
                    E('carrusel: 5 a 8 diapositivas')
                if sl_ and sl_[-1].get('rol') != 'firma':
                    E('la última diapositiva debe tener rol «firma»')
                for s in sl_:
                    if s.get('destacado') and s['destacado'] not in ((s.get('titular') or '') + ' ' + (s.get('texto') or '')):
                        E(f'diapositiva {s.get("n")}: destacado no es literal')
                    if s.get('tachado') and s['tachado'] not in ((s.get('titular') or '') + ' ' + (s.get('texto') or '')):
                        E(f'diapositiva {s.get("n")}: tachado no es literal')
                    if s.get('fuente_borrado') and not en_orden(s.get('texto') or s.get('titular') or '', s['fuente_borrado']):
                        E(f'diapositiva {s.get("n")}: poema borrado no está en orden')
            else:
                d = it.get('duracion_s')
                if not isinstance(d, (int, float)) or not 12 <= d <= 40:
                    E('duracion_s entre 15 y 32')
                sb = it.get('storyboard') or []
                if not 3 <= len(sb) <= 8:
                    E('storyboard: 4 a 7 escenas')
                fin = 0
                for k, e in enumerate(sb):
                    tt = tiempos(e.get('tiempo'))
                    if not tt:
                        E(f'escena {k+1}: tiempo ilegible «{e.get("tiempo")}»'); continue
                    if abs(tt[0] - fin) > 0.6:
                        E(f'escena {k+1}: empieza en {tt[0]} y la anterior terminó en {fin}')
                    fin = tt[1]
                    m = e.get('motion')
                    if m not in MOTION[marca]:
                        E(f'escena {k+1}: motion «{m}» no válido para la marca')
                    if m == 'foto' and e.get('foto') not in FOTOS:
                        E(f'escena {k+1}: foto inexistente «{e.get("foto")}»')
                    if e.get('foto') and e['foto'] not in FOTOS:
                        E(f'escena {k+1}: foto inexistente «{e["foto"]}»')
                    if m == 'tachado' and not (e.get('tachado') and e['tachado'] in (e.get('texto_pantalla') or '') and e.get('correccion')):
                        E(f'escena {k+1}: tachado necesita tachado literal y correccion')
                    if m == 'lista' and not e.get('lineas'):
                        E(f'escena {k+1}: lista necesita lineas')
                    if m == 'contador' and e.get('numero') in (None, ''):
                        E(f'escena {k+1}: contador necesita numero')
                    if m == 'notas' and not (e.get('borrado') and e['borrado'] in (e.get('texto_pantalla') or '')):
                        E(f'escena {k+1}: notas necesita borrado literal de texto_pantalla')
                    if m == 'ticket' and not e.get('lineas'):
                        E(f'escena {k+1}: ticket necesita lineas')
                    if m == 'borrado' and not (e.get('fuente_borrado') and en_orden(e.get('texto_pantalla') or '', e['fuente_borrado'])):
                        E(f'escena {k+1}: borrado necesita fuente_borrado con el texto en orden')
                    if e.get('destacado') and e['destacado'] not in (e.get('texto_pantalla') or ''):
                        E(f'escena {k+1}: destacado no es literal de texto_pantalla')
                if sb and isinstance(d, (int, float)) and abs(fin - d) > 1:
                    E(f'el storyboard termina en {fin} s y duracion_s es {d}')
                if sb and sb[-1].get('motion') != 'firma':
                    E('la última escena debe ser «firma»')
                if not (it.get('portada') or {}).get('texto'):
                    E('falta portada.texto')
                if sl.get('foto') and not any(e.get('foto') == sl['foto'] for e in sb):
                    E(f'la foto asignada {sl["foto"]} no aparece en ninguna escena')
    faltan = set(slots) - vistos
    if faltan:
        errs.append(f'faltan {len(faltan)} piezas del plan, p. ej. {sorted(faltan)[:3]}')
    ejes = {}
    for fmt, arch in (('post', 'posts'), ('carrusel', 'carruseles'), ('reel', 'reels')):
        ruta = os.path.join(RAIZ, semana, 'datos', f'{marca}_{arch}.json')
        if os.path.exists(ruta):
            try:
                for it in json.load(open(ruta)):
                    ejes.setdefault(it.get('fecha'), set()).add(it.get('eje'))
            except Exception:  # noqa: BLE001
                pass
    for f, e in ejes.items():
        if len(e) > 1:
            errs.append(f'{f}: más de un eje en el día ({e})')
    return errs


if __name__ == '__main__':
    semana = sys.argv[1]
    marcas = [sys.argv[2]] if len(sys.argv) > 2 else ['fab', 'ha']
    total = 0
    for m in marcas:
        errs = validar(semana, m)
        total += len(errs)
        for e in errs[:80]:
            print(f'[{m}] {e}')
        if len(errs) > 80:
            print(f'[{m}] … y {len(errs) - 80} más')
    print('OK' if not total else f'{total} problemas')
    sys.exit(1 if total else 0)
