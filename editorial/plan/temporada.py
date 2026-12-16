#!/usr/bin/env python3
"""Arma el plan de la temporada (22 dic 2026 – 31 mar 2027): semanas 02 a 16.

Escribe:
- plan/temporada.json: días, semana, mes, tema del mes, fecha especial, subtema semanal por marca.
- plan/semanas/semana-NN.json: los lugares (slots) de la semana con id, hora, plano asignado,
  foto asignada (si el plano la usa) y, cuando corresponde, el texto aprobado de la biblioteca que
  va en ese lugar. Los redactores completan el resto sobre esta base.

Uso: python3 plan/temporada.py
"""
import datetime as dt
import json
import os
import random

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
INICIO = dt.date(2026, 12, 22)
FIN = dt.date(2027, 3, 31)
DIAS = ['Lun', 'Mar', 'Mié', 'Jue', 'Vie', 'Sáb', 'Dom']
MESES = {12: ('DICIEMBRE', 'Volver a creer'), 1: ('ENERO', 'Construir'), 2: ('FEBRERO', 'Sentir'), 3: ('MARZO', 'Transformarse')}

ESPECIALES = {
    '2026-12-24': 'Nochebuena', '2026-12-25': 'Navidad', '2026-12-31': 'Último día del año',
    '2027-01-01': 'Año nuevo', '2027-01-06': 'Día de Reyes', '2027-02-08': 'Carnaval',
    '2027-02-09': 'Carnaval', '2027-02-10': 'Miércoles de Ceniza (empieza la Cuaresma)',
    '2027-02-14': 'San Valentín', '2027-03-01': 'Vuelta a la rutina: «marzo es el verdadero enero»',
    '2027-03-08': 'Día Internacional de la Mujer', '2027-03-20': 'Equinoccio: empieza el otoño',
    '2027-03-21': 'Domingo de Ramos', '2027-03-25': 'Jueves Santo', '2027-03-26': 'Viernes Santo',
    '2027-03-27': 'Sábado Santo', '2027-03-28': 'Pascua de Resurrección',
}

# subtema de cada semana (la semana arranca el martes, como la semana 01)
SUBTEMAS = {
    2: ('Lo que vale celebrar (Navidad sin postal)', 'Mesas largas y sillas vacías'),
    3: ('Cerrar el año sin condenarlo', 'Lo que no me llevo al año que viene'),
    4: ('Empezar chico', 'Construir sin prisa: cuidar lo que crece'),
    5: ('La disciplina que nadie ve', 'Los vínculos como una casa que se habita'),
    6: ('El entorno y sus límites', 'Lo que se arregla y lo que se suelta'),
    7: ('Trabajo, fe y propósito', 'Volver a mirar: amistad y familia'),
    8: ('Sentir también es inteligencia', 'El cuerpo recuerda'),
    9: ('Amar lo que hacés', 'Amor sin contrato'),
    10: ('Vulnerabilidad sin espectáculo', 'Extrañar sin volver'),
    11: ('Escuchar y escucharse', 'Lo que duele y lo que enseña'),
    12: ('Marzo es el verdadero enero', 'Cambiar de piel'),
    13: ('Cambiar de opinión también es crecer', 'No te debo la versión de antes'),
    14: ('Soltar para avanzar', 'Otoño: lo que cae para que algo nazca'),
    15: ('Morir a lo viejo, volver a empezar (Semana Santa y Pascua)', 'La memoria de lo que nos formó'),
    16: ('Lo que construimos en estos meses', 'Volver a mí: cierre de temporada'),
}

FB_FRASES = {
    1: 'No confundas estar ocupado con estar construyendo algo que realmente te importa.',
    2: 'Hay ideas que parecen imposibles hasta que alguien decide tomarlas en serio.',
    3: 'No siempre necesitás más oportunidades. A veces necesitás dejar de abandonar las que ya tenés.',
    4: 'La fe no elimina las preguntas. Te da motivos para seguir caminando mientras buscás respuestas.',
    5: 'No naciste para encajar en todos los lugares. También podés construir uno propio.',
    6: 'El talento abre puertas. La constancia decide cuánto tiempo permanecés adentro.',
    7: 'Hay personas que necesitan verte cambiar para entender que nunca te conocieron del todo.',
    8: 'No todo pensamiento merece convertirse en una decisión.',
    9: 'El futuro no se adivina: se trabaja, se imagina y se construye.',
    10: 'La creatividad empieza cuando dejás de preguntarte qué se supone que deberías hacer.',
    11: 'No confundas humildad con esconder aquello que Dios puso en vos.',
    12: 'A veces el mayor acto de valentía es volver a empezar sin convertir el pasado en una condena.',
}
FB_COLECCION = [
    'NO TODO LO QUE PENSÁS ES LO QUE CREÉS.',
    'Tu entorno también puede convertirse en tu límite.',
    'No necesitás tener todo resuelto para empezar.',
    'La disciplina es seguir construyendo cuando nadie está mirando.',
    'La fe también consiste en moverse sin ver todavía el resultado.',
    'No confundas seguir a todos con encontrar tu camino.',
    'Las ideas no se terminan cuando alguien deja de creer en ellas.',
]
HA_COLECCION = [
    'NO TODO AMOR NECESITA UN LUGAR DONDE QUEDARSE.',
    'Aprender a soltar también es una forma de amar.',
    'A veces extrañar es aceptar que algo fue hermoso.',
    'No todo lo que termina deja de existir en nosotros.',
    'Entregar lo que sentís no obliga a nadie a devolverlo.',
    'Hay personas que llegan en el momento equivocado de una historia.',
    'Amar sin pertenecer.',
]

# planos posibles por formato (los nuevos de tendencia pesan más)
PLANOS = {
    ('fab', 'post'): ['FB-07', 'FB-08', 'FB-09', 'FB-10', 'FB-01', 'FB-05', 'FB-07', 'FB-08', 'FB-02', 'FB-06', 'FB-04', 'FB-01', 'FB-05', 'FB-09', 'FB-03'],
    ('fab', 'carrusel'): ['FB-07', 'FB-01', 'FB-08', 'FB-05', 'FB-07', 'FB-04', 'FB-02', 'FB-03', 'FB-08', 'FB-06'],
    ('fab', 'reel'): ['FB-02', 'FB-06', 'FB-09', 'FB-10', 'FB-01', 'FB-02', 'FB-08', 'FB-06'],
    ('ha', 'post'): ['HA-02', 'HA-07', 'HA-08', 'HA-09', 'HA-10', 'HA-01', 'HA-04', 'HA-02', 'HA-06', 'HA-03', 'HA-09', 'HA-08', 'HA-05', 'HA-07', 'HA-10'],
    ('ha', 'carrusel'): ['HA-06', 'HA-02', 'HA-08', 'HA-04', 'HA-01', 'HA-06', 'HA-10', 'HA-05', 'HA-02', 'HA-09'],
    ('ha', 'reel'): ['HA-03', 'HA-01', 'HA-06', 'HA-08', 'HA-02', 'HA-03', 'HA-09'],
}
CON_FOTO = {'FB-02', 'FB-06', 'FB-09', 'FB-10', 'HA-03'}
FOTOS = ['book_avenida', 'book_camara', 'book_cuclillas', 'book_estacion_anteojos', 'book_muro_torre', 'book_parada_colectivo',
         'book_pared_calle', 'book_pared_calle_2', 'book_reja', 'book_silla_blanca', 'fabricio_atardecer', 'fabricio_palmera',
         'book_anden_subte', 'book_avenida_2', 'fabricio_corbata', 'fabricio_espejo']
RECORTES = ['book_avenida', 'book_camara', 'book_estacion_anteojos', 'book_muro_torre', 'book_pared_calle', 'book_silla_blanca']
HA_FOTOS = ['ha_espera_bn', 'book_pared_calle_2', 'fabricio_palmera', 'book_reja', 'book_muro_torre', 'book_anden_subte', 'book_parada_colectivo', 'fabricio_ventana']
HORAS = {'fab': {'post': '09:00', 'carrusel': '14:00', 'reel': '21:00'}, 'ha': {'post': '10:00', 'carrusel': '16:00', 'reel': '22:00'}}
PREF = {'fab': 'FABBENOK', 'ha': 'HUELGA_AFECTIVA'}
FMT = {'post': 'POST', 'carrusel': 'CARRUSEL', 'reel': 'REEL'}


def poemas():
    d = json.load(open(os.path.join(RAIZ, 'semana-01/datos/ha_posts.json')))
    out = {}
    for x in d:
        if 'poema' in x['fuente']:
            n = int(x['fuente'].split('poema')[1])
            out[n] = {'titulo': x['titulo_poema'], 'texto': x['texto'], 'fuente': x['fuente']}
    return out


def main():
    rng = random.Random(2027)
    poe = poemas()
    dias, semana = [], 2
    d = INICIO
    while d <= FIN:
        semana = 2 + (d - INICIO).days // 7
        mes, tema = MESES[d.month]
        dias.append({'fecha': d.isoformat(), 'dia': DIAS[d.weekday()], 'semana': semana, 'mes': mes, 'tema_mes': tema,
                     'especial': ESPECIALES.get(d.isoformat()), 'subtema_fab': SUBTEMAS[semana][0], 'subtema_ha': SUBTEMAS[semana][1]})
        d += dt.timedelta(days=1)
    os.makedirs(os.path.join(RAIZ, 'plan/semanas'), exist_ok=True)
    json.dump({'inicio': INICIO.isoformat(), 'fin': FIN.isoformat(), 'dias': dias}, open(os.path.join(RAIZ, 'plan/temporada.json'), 'w'), ensure_ascii=False, indent=1)

    colas = {k: [] for k in PLANOS}
    ifoto = {'fab': 0, 'rec': 0, 'ha': 0}

    def plano(marca, fmt, usados):
        cola = colas[(marca, fmt)]
        for _ in range(40):
            if not cola:
                cola.extend(rng.sample(PLANOS[(marca, fmt)], len(PLANOS[(marca, fmt)])))
            p = cola.pop(0)
            if p not in usados:
                return p
            cola.append(p)
        return p

    resumen = []
    for s in sorted({x['semana'] for x in dias}):
        ds = [x for x in dias if x['semana'] == s]
        slots = []
        for x in ds:
            for marca in ('fab', 'ha'):
                for fmt in ('post', 'carrusel', 'reel'):
                    usados = set()
                    for n in (1, 2, 3):
                        p = plano(marca, fmt, usados)
                        usados.add(p)
                        sl = {'id': f"{PREF[marca]}_{x['fecha']}_{FMT[fmt]}_{n:02d}", 'marca': 'FABBenok' if marca == 'fab' else 'Huelga Afectiva',
                              'fecha': x['fecha'], 'dia': x['dia'], 'hora': HORAS[marca][fmt], 'formato': fmt, 'numero': n, 'plano': p}
                        if p in CON_FOTO:
                            if p == 'FB-09':
                                sl['foto'] = RECORTES[ifoto['rec'] % len(RECORTES)]; ifoto['rec'] += 1
                            elif p == 'HA-03':
                                sl['foto'] = HA_FOTOS[ifoto['ha'] % len(HA_FOTOS)]; ifoto['ha'] += 1
                            else:
                                sl['foto'] = FOTOS[ifoto['fab'] % len(FOTOS)]; ifoto['fab'] += 1
                        slots.append(sl)
        # textos aprobados que se reutilizan esta semana (en un formato nuevo)
        def poner(cond, aprobado):
            for sl in slots:
                if cond(sl) and 'aprobado' not in sl:
                    sl['aprobado'] = aprobado
                    return
        k = s - 2
        poner(lambda sl: sl['marca'] == 'FABBenok' and sl['formato'] == 'post' and sl['numero'] == 1 and sl['fecha'] == ds[0]['fecha'],
              {'texto': FB_FRASES[(2 * k) % 12 + 1], 'fuente': f'Biblioteca FABBenok, frase {(2 * k) % 12 + 1:02d}', 'uso': 'texto de la pieza, literal'})
        poner(lambda sl: sl['marca'] == 'FABBenok' and sl['formato'] == 'post' and sl['numero'] == 2 and sl['fecha'] == ds[min(3, len(ds) - 1)]['fecha'],
              {'texto': FB_COLECCION[k % len(FB_COLECCION)], 'fuente': 'Biblioteca FABBenok, Colección 01 · Pensar diferente', 'uso': 'texto de la pieza, literal'})
        if len(ds) > 4:
            poner(lambda sl: sl['marca'] == 'FABBenok' and sl['formato'] == 'reel' and sl['numero'] == 1 and sl['fecha'] == ds[4]['fecha'],
                  {'texto': FB_FRASES[(2 * k + 1) % 12 + 1], 'fuente': f'Biblioteca FABBenok, frase {(2 * k + 1) % 12 + 1:02d}', 'uso': 'frase central del reel (texto en pantalla), literal'})
        poner(lambda sl: sl['marca'] == 'Huelga Afectiva' and sl['formato'] == 'post' and sl['numero'] == 1 and sl['fecha'] == ds[0]['fecha'],
              {'texto': HA_COLECCION[k % len(HA_COLECCION)], 'fuente': 'Biblioteca Huelga Afectiva, Colección 02 · Lo que sentimos', 'uso': 'texto de la pieza, literal'})
        p1 = poe[k % 6 + 1]
        poner(lambda sl: sl['marca'] == 'Huelga Afectiva' and sl['formato'] == 'carrusel' and sl['numero'] == 1 and sl['fecha'] == ds[min(2, len(ds) - 1)]['fecha'],
              {'texto': p1['texto'], 'titulo_poema': p1['titulo'], 'fuente': p1['fuente'], 'uso': 'poema completo repartido en las diapositivas, sin cambiar ni una palabra; la portada puede llevar solo el título'})
        if len(ds) > 4:
            p2 = poe[(k + 3) % 6 + 1]
            poner(lambda sl: sl['marca'] == 'Huelga Afectiva' and sl['formato'] == 'reel' and sl['numero'] == 1 and sl['fecha'] == ds[4]['fecha'],
                  {'texto': p2['texto'], 'titulo_poema': p2['titulo'], 'fuente': p2['fuente'], 'uso': 'poema completo como voz_en_off y texto en pantalla por versos, literal'})
        out = {'semana': s, 'dias': ds, 'slots': slots}
        json.dump(out, open(os.path.join(RAIZ, f'plan/semanas/semana-{s:02d}.json'), 'w'), ensure_ascii=False, indent=1)
        resumen.append((s, ds[0]['fecha'], ds[-1]['fecha'], len(slots)))
    for r in resumen:
        print('semana %02d  %s → %s  %d lugares' % r)
    print('total', sum(r[3] for r in resumen))


if __name__ == '__main__':
    main()
