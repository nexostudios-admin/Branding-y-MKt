"""Recetas de estilo: cada función compone una pista completa sobre una Mezcla.

C (contexto) trae: dur, bpm, beat, compas, ton, modo, segs [(t0, t1, grado)], op (opciones), cortes.
Los acordes cambian en los cortes del storyboard (ajustados al pulso) para que la música
acompañe la edición.
"""
import numpy as np
from motor import *  # noqa: F401,F403
import motor as mt


class Ctx:
    def __init__(self, dur, bpm, ton, modo, prog, cortes, op, ext=3, compases=2):
        self.dur, self.bpm, self.ton, self.modo, self.op = dur, bpm, ton, modo, op
        self.beat = 60 / bpm
        self.compas = 4 * self.beat
        self.ext = ext
        self.cortes = cortes
        self.segs = segmentar(dur, self.beat, cortes, compases, prog)

    def acorde(self, g, centro=62, ext=None):
        return voicing(acorde(self.ton, self.modo, g, ext or self.ext), centro)

    def raiz(self, g, octava=-2):
        return grado_a_midi(self.ton, self.modo, g) + 12 * octava + (12 if grado_a_midi(self.ton, self.modo, g) - self.ton > 6 else 0) * 0

    def pulsos(self, t0, t1, paso):
        k = np.ceil(t0 / paso - 1e-6) * paso
        while k < t1 - 1e-6:
            yield k
            k += paso


def segmentar(dur, beat, cortes, compases, prog):
    compas = 4 * beat
    marcas = [0.0]
    for c in sorted(cortes):
        c = round(c / beat) * beat
        if c - marcas[-1] >= compas * 0.99 and dur - c >= compas * 0.99:
            marcas.append(c)
    fin = []
    for a, b in zip(marcas, marcas[1:] + [dur]):
        fin.append(a)
        largo = compases * compas
        k = a + largo
        while b - k >= compas * 0.99:
            fin.append(k)
            k += largo
    segs = []
    for i, a in enumerate(fin):
        b = fin[i + 1] if i + 1 < len(fin) else dur
        segs.append((a, b, prog[i % len(prog)]))
    return segs


def melodia(C, centro, ritmo, rng, salto=4, prev=None, solo_acorde=False):
    """Devuelve [(t, dur, midi)] siguiendo los acordes: notas del acorde en tiempos fuertes."""
    notas = []
    prev = prev or centro
    for (a, b, g) in C.segs:
        ac = [m % 12 for m in acorde(C.ton, C.modo, g, 4)]
        t = a
        i = 0
        while t < b - 1e-6:
            off, d = ritmo[i % len(ritmo)]
            i += 1
            if off is None:  # silencio
                t += d * C.beat
                continue
            cand = escala_cerca(C.ton, C.modo, prev, salto)
            fuerte = abs((t / C.beat) % 2) < 1e-6 or solo_acorde
            if fuerte:
                cand = [m for m in cand if m % 12 in ac] or cand
            cand = [m for m in cand if abs(m - centro) <= 9] or [centro]
            pesos = np.array([1 / (1 + abs(m - prev)) for m in cand]) ** 1.2
            m = int(rng.choice(cand, p=pesos / pesos.sum()))
            notas.append((t, d * C.beat, m))
            prev = m
            t += d * C.beat
    return notas


# ------------------------------------------------------------------ recetas
def piano_cine(M, C, rng):
    o = C.op
    pulso = o.get('pulso_desde', C.dur * 0.35)
    for i, (a, b, g) in enumerate(C.segs):
        ac = C.acorde(g, 67)
        M.add(piano(ac[0] - 24, b - a + 0.5, 0.55), a, 0.9, -0.1, 0.35)
        M.add(piano(ac[0] - 12, b - a + 0.5, 0.45), a, 0.7, -0.1, 0.35)
        M.add(pad(C.acorde(g, 60), b - a, 1100, 1.5, 1.8, vol=1.0 if a >= pulso else 0.7), a, 0.9, 0, 0.5)
        arp = ac + [ac[0] + 12]
        paso = C.beat / 2 if a >= pulso - 1e-6 or o.get('arpegio_ya') else C.beat
        for k, t in enumerate(C.pulsos(a, b, paso)):
            v = 0.42 + (0.12 if k % 4 == 0 else 0) + rng.uniform(-0.04, 0.04)
            M.add(piano(arp[[0, 1, 2, 3, 2, 1][k % 6]], paso * 1.6, v), t, 0.9, 0.15, 0.35)
        if o.get('cuerdas') and a >= C.dur * 0.4:
            for k, m in enumerate(C.acorde(g, 72)):
                M.add(cuerdas(m, b - a, 0.5), a, 0.8, -0.4 + 0.4 * k, 0.45)
        if a >= pulso - 1e-6:
            for k, t in enumerate(C.pulsos(a, b, C.beat / 2)):
                M.add(bajo(ac[0] - 24, C.beat * 0.4, 0.6 if k % 2 == 0 else 0.4), t, 0.9, 0, 0)
            for t in C.pulsos(a, b, C.beat):
                if round(t / C.beat) % 2 == 0:
                    M.add(bombo(0.55), t, 0.8, 0, 0.05)
                M.add(platillo(0.25), t + C.beat / 2, 0.6, 0.3, 0.1)
    if 1.5 < pulso < C.dur - 1:
        M.add(subida(min(2.0, pulso), 0.5), pulso - min(2.0, pulso), 0.7, 0, 0.3)
        M.add(impacto(0.45), pulso, 0.7, 0, 0.4)
    _final_abierto(M, C, o)


def _final_abierto(M, C, o):
    if not o.get('final_abierto'):
        return
    a, b, g = C.segs[-1]
    gf = 1 if o.get('resolver') else g
    modo = 'mayor' if o.get('resolver') else C.modo
    ac = voicing(acorde(C.ton, modo, gf, 3), 67)
    for m in ac + [ac[0] + 12]:
        M.add(piano(m, 4, 0.45), a, 0.8, 0.1, 0.5)
    M.add(campana(ac[-1] + 12, 3, 0.35, 'glock'), a, 0.6, 0.3, 0.6)


def piano_sala(M, C, rng):
    o = C.op
    densidad = o.get('densidad', 0.45)
    motivo = None
    for i, (a, b, g) in enumerate(C.segs):
        if o.get('entra_en', 0) > a + 1e-6:
            continue
        ac = C.acorde(g, 64)
        M.add(piano(ac[0] - 24, b - a + 1, 0.35), a, 0.85, -0.15, 0.55)
        if rng.random() < 0.6 or o.get('acordes'):
            for k, m in enumerate(ac):
                M.add(piano(m - 12, b - a + 1, 0.28), a + 0.03 * k, 0.6, -0.05, 0.55)
        prog = (a - C.segs[0][0]) / max(1, C.dur)
        dens = densidad * (0.3 + 1.4 * prog) if o.get('acumula') else densidad
        if o.get('motivo'):
            if motivo is None:
                motivo = [(0, 2), (2, 1), (3, 1), (4, 3)]
            ac2 = C.acorde(g, 72)
            for (off, d), m in zip(motivo, [ac2[-1], ac2[1], ac2[0], ac2[1]]):
                t = a + off * C.beat
                if t < b:
                    M.add(piano(m, d * C.beat * 1.5, 0.33), t, 0.9, 0.2, 0.6)
                    if o.get('caja'):
                        M.add(campana(m + 12, 1.5, 0.25, 'caja'), t, 0.6, 0.35, 0.5)
        else:
            for t in C.pulsos(a, b, C.beat):
                if rng.random() < dens:
                    cand = escala_cerca(C.ton, C.modo, 74, 7)
                    fuertes = [m for m in cand if m % 12 in [x % 12 for x in ac]]
                    m = int(rng.choice(fuertes if rng.random() < 0.7 else cand))
                    M.add(piano(m, C.beat * 2.5, rng.uniform(0.25, 0.4)), t + rng.uniform(0, 0.03), 0.9, 0.2, 0.6)
                    if o.get('caja') and rng.random() < 0.5:
                        M.add(campana(m + 12, 1.5, 0.22, 'caja'), t, 0.6, 0.4, 0.5)
        if o.get('cuerdas_resp'):
            M.add(pad(C.acorde(g, 55), b - a, 700, 2.0, 2.0, vol=0.5), a, 0.7, 0, 0.5)
    if o.get('lluvia'):
        M.add(lluvia(C.dur), 0, 0.9, 0, 0.1)
    _final_abierto(M, C, o)


def cuerdas_piano(M, C, rng):
    o = C.op
    silencio = o.get('silencio_en')
    for i, (a, b, g) in enumerate(C.segs):
        if silencio and a < silencio < b + 1e-6:
            b2 = silencio - 0.9
        else:
            b2 = b
        if b2 <= a:
            continue
        cres = (0.45 + 0.55 * (a / C.dur)) if o.get('crescendo') else 0.75
        gg, modo = g, C.modo
        if o.get('resolver') and i == len(C.segs) - 1:
            gg, modo = 1, 'mayor'
        ac = voicing(acorde(C.ton, modo, gg, 3), 64)
        M.add(cuerdas(ac[0] - 24, b2 - a, cres, oscuro=True, at=0.6), a, 1.0, -0.3, 0.45)
        if o.get('cello_melodia'):
            pass
        for k, m in enumerate(ac):
            M.add(cuerdas(m, b2 - a, cres * 0.8, at=0.8), a, 0.8, -0.5 + 0.5 * k, 0.5)
        if a > C.dur * 0.5 or o.get('violines'):
            M.add(cuerdas(ac[-1] + 12, b2 - a, cres * 0.55, at=1.0), a, 0.6, 0.4, 0.55)
        for k, t in enumerate(C.pulsos(a, b2, C.beat)):
            if k % 2 == 0 or rng.random() < 0.3:
                m = (ac + [ac[0] + 12])[k % 4] + (0 if k % 4 else 12)
                M.add(piano(m, C.beat * 2, 0.3 + 0.15 * cres), t, 0.8, 0.2, 0.5)
        if o.get('ostinato'):
            pat = [ac[0], ac[1], ac[2], ac[1]]
            for k, t in enumerate(C.pulsos(a, b2, C.beat / 2)):
                M.add(cuerdas(pat[k % 4], 0.15, 0.55, staccato=True), t, 0.9, 0.2, 0.3)
        if o.get('reloj'):
            for k, t in enumerate(C.pulsos(a, b2, C.beat)):
                M.add(tic(k % 2 == 0, 0.35), t, 0.8, 0.5, 0.05)
    if silencio:
        ac = voicing(acorde(C.ton, 'mayor' if o.get('resolver') else C.modo, 1, 3), 64)
        for k, m in enumerate([ac[0] - 24] + ac + [ac[0] + 12, ac[1] + 12]):
            M.add(cuerdas(m, C.dur - silencio, 0.8, at=0.4), silencio, 0.8, -0.4 + 0.15 * k, 0.5)
            M.add(piano(m, 4, 0.4), silencio, 0.6, 0.1, 0.5)


def ambient(M, C, rng):
    o = C.op
    inicio = o.get('inicio', 0.0)
    for i, (a, b, g) in enumerate(C.segs):
        if b <= inicio:
            continue
        a2 = max(a, inicio)
        cres = (0.5 + 0.5 * a2 / C.dur) if o.get('crescendo') else 0.8
        if o.get('apagar'):
            cres *= max(0.05, 1 - a2 / C.dur) ** 0.8
        M.add(pad(C.acorde(g, 60, 4), b - a2, o.get('brillo', 1000) * (0.7 + 0.5 * cres), 2.0, 2.2, vol=cres), a2, 1.0, 0, 0.6)
        r = C.acorde(g, 64)[0] - 24
        if o.get('pulso', True) and a2 >= o.get('pulso_desde', 0):
            for k, t in enumerate(C.pulsos(a2, b, C.beat / 2)):
                v = cres * (0.55 if k % 2 == 0 else 0.35)
                s = bajo(r, C.beat * 0.45, v)
                if o.get('grave_lejano'):
                    s = lp(s, 160)
                M.add(s, t, 0.9, 0, 0.25 if o.get('grave_lejano') else 0.05)
            if o.get('bombo'):
                for t in C.pulsos(a2, b, C.beat):
                    M.add(lp(bombo(0.45), 900), t, 0.8 * cres, 0, 0.15)
        if o.get('campanas', True):
            for t in C.pulsos(a2, b, C.beat):
                if rng.random() < 0.28:
                    m = int(rng.choice(C.acorde(g, 79)))
                    M.add(campana(m, 2, 0.3, 'vibra'), t, 0.6, rng.uniform(-0.6, 0.6), 0.6, eco=0.5)
        if o.get('guitarra_e'):
            for t in C.pulsos(a2, b, C.beat):
                if rng.random() < 0.45:
                    m = int(rng.choice(C.acorde(g, 67)))
                    M.add(pulsada(m, 1.5, 0.45, brillo=0.6, t60=2.5), t, 0.8, 0.35, 0.6, eco=0.7)
        if o.get('piano'):
            for t in C.pulsos(a2, b, C.beat * 2):
                if rng.random() < 0.55:
                    m = int(rng.choice(C.acorde(g, 72)))
                    M.add(piano(m, 3, 0.32), t, 0.8, -0.2, 0.6)
    if inicio > 0:
        M.add(sala(inicio + 1, 1.0), 0, 0.9, 0, 0.0)
        M.add(soplido(1.0, 0.4), inicio - 0.8, 0.8, 0, 0.3)
    _final_abierto(M, C, o)


def lofi(M, C, rng):
    o = C.op
    sw = C.beat / 2 * 0.16
    for i, (a, b, g) in enumerate(C.segs):
        ac = C.acorde(g, 62, 4)
        for t in C.pulsos(a, b, C.compas):
            M.add(epiano_acorde(ac, C.beat * 1.8, 0.5), t, 0.9, -0.1, 0.35)
            if t + 2.5 * C.beat < b:
                M.add(epiano_acorde(ac, C.beat * 1.2, 0.38), t + 2.5 * C.beat + sw, 0.8, -0.1, 0.35)
            r = ac[0] - 24
            M.add(bajo(r, C.beat * 1.4, 0.6), t, 0.9, 0, 0)
            M.add(bajo(r, C.beat * 0.7, 0.45), t + 2.5 * C.beat + sw, 0.9, 0, 0)
        for k, t in enumerate(C.pulsos(a, b, C.beat / 2)):
            tt = t + (sw if k % 2 else 0)
            pos = round(t / (C.beat / 2)) % 8
            if pos in (0, 5):
                M.add(lp(bombo(0.6 if not o.get('suave') else 0.45), 1800), tt, 0.9, 0, 0.05)
            if pos in (2, 6) and not o.get('suave'):
                M.add(lp(caja(0.45, suave=True), 3500), tt, 0.8, 0.05, 0.25)
            if pos in (2, 6) and o.get('suave'):
                M.add(lp(palmas(0.3), 3000), tt, 0.6, 0.1, 0.3)
            M.add(platillo(0.18 if k % 2 else 0.26), tt, 0.7, 0.35, 0.05)
        if i % 2 == 1:
            for (t, d, m) in melodia(Ctx_seg(C, a, b, g), 74, [(0, 1), (None, 1), (0, 0.5), (0, 1.5)], rng):
                M.add(epiano(m, d, 0.32), t, 0.6, 0.25, 0.4, eco=0.3)
    M.add(vinilo(C.dur), 0, 1.0, 0, 0)


def epiano_acorde(ac, dur, vel):
    n = max(len(epiano(m, dur, vel)) for m in ac)
    s = np.zeros(n)
    for m in ac:
        x = epiano(m, dur, vel)
        s[: len(x)] += x
    return s * 0.6


class Ctx_seg:
    """Vista de un contexto restringida a un segmento (para melodías locales)."""
    def __init__(self, C, a, b, g):
        self.__dict__.update(C.__dict__)
        self.segs = [(a, b, g)]


def beat(M, C, rng):
    o = C.op
    drop = o.get('drop', C.compas if C.dur > 8 else 0)
    electro = o.get('estilo') == 'electro'
    for i, (a, b, g) in enumerate(C.segs):
        ac = C.acorde(g, 64)
        r = ac[0] - 24
        lleno = a >= drop - 1e-6
        for t in C.pulsos(a, b, C.compas):
            M.add(piano_acorde(ac, C.beat * 1.2, 0.5 if lleno else 0.35), t, 0.8, -0.15, 0.3)
            if not electro:
                M.add(piano_acorde(ac, C.beat * 0.6, 0.4), t + 1.5 * C.beat, 0.6, -0.15, 0.3)
        if not lleno:
            continue
        for k, t in enumerate(C.pulsos(a, b, C.beat / 2)):
            pos = round(t / (C.beat / 2)) % 8
            if electro:
                if pos % 2 == 0:
                    M.add(bombo(0.8, duro=True), t, 1.0, 0, 0.03)
                if pos in (2, 6):
                    M.add(palmas(0.5), t, 0.8, 0.05, 0.25)
                M.add(platillo(0.3, abierto=pos % 2 == 1), t, 0.6, 0.3, 0.05)
                if pos % 2 == 1:
                    M.add(bajo(r, C.beat * 0.4, 0.6), t, 0.9, 0, 0)
            else:
                if pos in (0, 3, 5):
                    M.add(bombo(0.85, duro=True), t, 1.0, 0, 0.03)
                if pos in (2, 6):
                    M.add(caja(0.6), t, 0.8, 0.05, 0.2)
                M.add(platillo(0.28), t, 0.6, 0.3, 0.05)
                if rng.random() < 0.15:
                    M.add(platillo(0.2), t + C.beat / 4, 0.5, 0.3, 0.05)
        if not electro:
            M.add(bajo(r, b - a, 0.7, '808'), a, 0.9, 0, 0)
    if drop > 1:
        M.add(subida(min(drop, 1.6), 0.5), drop - min(drop, 1.6), 0.8, 0, 0.3)
        M.add(impacto(0.5), drop, 0.7, 0, 0.3)


def piano_acorde(ac, dur, vel):
    xs = [piano(m, dur, vel) for m in ac]
    s = np.zeros(max(len(x) for x in xs))
    for x in xs:
        s[: len(x)] += x
    return s * 0.7


PATRONES = {
    'travis': [0, 2, 1, 3, 0, 2, 1, 3],
    'arpegio': [0, 1, 2, 3, 2, 1, 2, 3],
    'criolla': [0, 3, 2, 1, 2, 3, 2, 1],
}


def guitarra(M, C, rng):
    o = C.op
    tipo = o.get('tipo', 'acustica')
    pat = PATRONES[o.get('patron', 'travis' if tipo == 'acustica' else 'arpegio' if tipo == 'electrica' else 'criolla')]
    brillo = {'acustica': 0.6, 'criolla': 0.25, 'electrica': 0.75}[tipo]
    cuerpo = {'acustica': 5200, 'criolla': 3000, 'electrica': 4200}[tipo]
    lejos = o.get('lejana')
    for i, (a, b, g) in enumerate(C.segs):
        ac = C.acorde(g, 60)
        cuerdas_ = [ac[0] - 12] + ac
        prog = a / max(C.dur, 1)
        for k, t in enumerate(C.pulsos(a, b, C.beat / 2)):
            idx = pat[k % len(pat)]
            if idx == 0 and k % 4:
                idx = 0
            m = cuerdas_[min(idx, len(cuerdas_) - 1)] + (12 if (idx == 3 and tipo != 'criolla') else 0)
            v = (0.55 if idx == 0 else 0.4) + rng.uniform(-0.05, 0.05)
            s = pulsada(m, C.beat * 3, v, brillo=brillo, cuerpo=cuerpo)
            if o.get('tremolo'):
                tt = np.arange(len(s)) / SR
                s = s * (0.65 + 0.35 * np.sin(2 * np.pi * 5.5 * tt))
            if lejos:
                s = lp(s, 2200)
            M.add(s, t + rng.uniform(0, 0.012), 0.55 if lejos else 0.9, -0.25 + 0.5 * (idx / 3), 0.55 if lejos else 0.3, eco=o.get('eco', 0.0))
        if o.get('pulso_crece') and prog > 0.25:
            vol = min(1, (prog - 0.25) * 2)
            for t in C.pulsos(a, b, C.beat):
                M.add(lp(bombo(0.5), 1200), t, 0.8 * vol, 0, 0.1)
                M.add(shaker(0.4), t + C.beat / 2, 0.7 * vol, 0.4, 0.1)
            M.add(bajo(ac[0] - 24, b - a, 0.5 * vol), a, 0.9, 0, 0)
        if o.get('pad'):
            M.add(pad(C.acorde(g, 60), b - a, 800, 2, 2, vol=0.6), a, 0.7, 0, 0.5)
    amb = o.get('ambiente')
    if amb == 'tren':
        M.add(tren(C.dur), 0, 0.9, 0, 0.05)
    elif amb == 'calle':
        M.add(calle_noche(C.dur), 0, 1.0, 0, 0.05)


def juguetona(M, C, rng):
    o = C.op
    fin = C.segs[-1][0] if o.get('nota_final') else C.dur
    for i, (a, b, g) in enumerate(C.segs):
        if a >= fin - 1e-6:
            break
        ac = C.acorde(g, 60)
        for k, t in enumerate(C.pulsos(a, b, C.beat)):
            m = ac[0] - 12 if k % 2 == 0 else ac[2] - 12
            M.add(pulsada(m, 0.18, 0.6, brillo=0.35, cuerpo=2500), t, 0.9, -0.2, 0.2)
            M.add(shaker(0.35), t + C.beat / 2, 0.6, 0.4, 0.1)
        for (t, d, m) in melodia(Ctx_seg(C, a, b, g), 76, [(0, 0.5), (0, 0.5), (None, 0.5), (0, 0.5), (0, 1), (None, 1)], rng, salto=5):
            inst = viento(m - 12, d * 0.8, 0.6) if o.get('vientos') and i % 2 else campana(m, 0.5, 0.5, 'marimba')
            M.add(inst, t, 0.9, 0.25, 0.25)
        if o.get('papel'):
            M.add(papel(0.5, 0.6), a, 0.8, rng.uniform(-0.4, 0.4), 0.1)
    if o.get('nota_final'):
        a = fin
        ac = C.acorde(1, 67)
        for m in ac:
            M.add(piano(m, 4, 0.35), a + 0.2, 0.8, 0, 0.6)
        if o.get('vientos'):
            M.add(viento(ac[0] - 12, 2.5, 0.5, 'fagot'), a + 0.2, 0.8, -0.2, 0.5)


def suspenso(M, C, rng):
    o = C.op
    for i, (a, b, g) in enumerate(C.segs):
        ac = C.acorde(g, 52)
        pat = [ac[0], ac[0], ac[1], ac[0], ac[2], ac[0], ac[1], ac[0]]
        for k, t in enumerate(C.pulsos(a, b, C.beat / 2)):
            M.add(cuerdas(pat[k % 8], 0.15, 0.6, oscuro=True, staccato=True), t, 1.0, -0.2, 0.25)
            if k % 4 == 2:
                M.add(pulsada(pat[k % 8] + 12, 0.15, 0.4, brillo=0.3), t, 0.7, 0.3, 0.3)
        M.add(cuerdas(ac[0] - 12, b - a, 0.45, oscuro=True, at=0.8), a, 0.8, 0, 0.4)
        if i % 2:
            M.add(viento(ac[2], C.beat * 0.4, 0.5, 'fagot'), a + C.beat * 3.5, 0.9, 0.3, 0.3)
    for c in C.cortes if o.get('golpes', True) else []:
        if 0.3 < c < C.dur - 0.3:
            M.add(tambor(40, 0.9), c, 1.0, 0, 0.35)


def glock_cuna(M, C, rng):
    motivo = [(0, 1), (1, 1), (2, 2), (4, 1), (5, 1), (6, 2)]
    for i, (a, b, g) in enumerate(C.segs):
        ac = C.acorde(g, 76)
        M.add(pad(C.acorde(g, 60), b - a, 900, 1.5, 2, vol=0.7), a, 0.9, 0, 0.5)
        M.add(bajo(ac[0] - 36, b - a, 0.35), a, 0.8, 0, 0.1)
        orden = [ac[-1], ac[1], ac[0], ac[1], ac[2], ac[0]] if i % 2 == 0 else [ac[0], ac[1], ac[2], ac[1], ac[0], ac[1]]
        for (off, d), m in zip(motivo, orden):
            t = a + off * C.beat
            if t < b:
                M.add(campana(m, d * C.beat, 0.45, 'glock'), t, 0.9, 0.2, 0.5)


def ambiente_sfx(M, C, rng):
    o = C.op
    M.add(sala(C.dur, 1.0), 0, 1.0, 0, 0)
    sfx = o.get('sfx', [])
    if 'tictac' in sfx:
        for k, t in enumerate(C.pulsos(0, C.dur, 0.5)):
            M.add(tic(k % 2 == 0, 0.45), t, 1.0, 0.3, 0.15)
    if 'ladrillo' in sfx:
        for c in C.cortes:
            if 0.2 < c < C.dur - 0.2:
                M.add(golpe_seco(0.9), c, 1.0, 0, 0.3)
    if 'sillas' in sfx:
        for c in C.cortes:
            if c < C.dur - 0.5:
                M.add(silla(0.7), c + rng.uniform(0, 0.3), 0.9, rng.uniform(-0.5, 0.5), 0.35)
    if 'papel' in sfx:
        for c in [0.3] + list(C.cortes):
            M.add(papel(0.7, 0.6), c, 0.9, 0.2, 0.2)
    if 'lapiz' in sfx:
        k = 0.4
        while k < C.dur - 4.5:
            d = rng.uniform(0.8, 1.6)
            M.add(lapiz(d, 0.7), k, 1.0, 0.15, 0.15)
            k += d + rng.uniform(0.3, 0.8)
        M.add(papel(0.4, 0.5), C.dur - 4.4, 0.8, -0.2, 0.2)
    if 'barrio' in sfx:
        M.add(pajaros(C.dur, 0.6), 0, 1.0, 0.3, 0.3)
        M.add(persiana(1.5, 0.6), C.dur * 0.35, 0.7, -0.4, 0.3)
    if o.get('nota'):
        m = C.acorde(1, 64)
        M.add(pad(m, C.dur - 1, 700, 2.5, 1.5, vol=0.6), 0.5, 0.8, 0, 0.5)
    if o.get('piano_final'):
        t0 = C.dur - 4
        ac = C.acorde(1, 72)
        for k, m in enumerate([ac[0], ac[1], ac[2], ac[0] + 12]):
            M.add(piano(m, 2.5, 0.35), t0 + k * 0.55, 0.9, 0.2, 0.5)


def jazz(M, C, rng):
    sw = C.beat / 2 * 0.3
    for i, (a, b, g) in enumerate(C.segs):
        ac = C.acorde(g, 62, 4)
        sin_raiz = ac[1:] + [ac[0] + 14]
        for t in C.pulsos(a, b, C.compas):
            M.add(piano_acorde(sin_raiz, C.beat * 2.5, 0.35), t, 0.8, -0.1, 0.4)
            if rng.random() < 0.6 and t + 2.5 * C.beat < b:
                M.add(piano_acorde(sin_raiz, C.beat * 1, 0.27), t + 2.5 * C.beat + sw, 0.7, -0.1, 0.4)
        esc = escala_cerca(C.ton, C.modo, ac[0] - 24, 7)
        prev = ac[0] - 24
        for k, t in enumerate(C.pulsos(a, b, C.beat)):
            m = ac[0] - 24 if k % 4 == 0 else int(rng.choice([x for x in esc if 0 < abs(x - prev) <= 4] or [prev]))
            M.add(bajo(m, C.beat * 0.9, 0.6, 'contrabajo'), t, 1.0, 0.1, 0.15)
            prev = m
            M.add(escobilla(0.5, C.beat * 0.9), t, 0.8, -0.3, 0.15)
        if i % 2:
            for (t, d, m) in melodia(Ctx_seg(C, a, b, g), 76, [(0, 1.5), (0, 0.5), (None, 1), (0, 1)], rng):
                M.add(piano(m, d, 0.33), t + sw * 0.5, 0.8, 0.2, 0.4)


def percusion_crece(M, C, rng):
    n = len(C.segs)
    for i, (a, b, g) in enumerate(C.segs):
        if i == n - 1:
            break
        capa = i + 1
        for k, t in enumerate(C.pulsos(a, b, C.beat / 2)):
            pos = round(t / (C.beat / 2)) % 8
            M.add(shaker(0.4), t, 0.8, 0.4, 0.1)
            if capa >= 2 and pos in (0, 3, 6):
                M.add(tambor(45, 0.6), t, 0.8, -0.3, 0.2)
            if capa >= 3 and pos in (2, 6):
                M.add(palmas(0.5), t, 0.7, 0.1, 0.3)
            if capa >= 4 and pos in (0, 4):
                M.add(bombo(0.7), t, 0.9, 0, 0.05)
        if capa >= 3:
            M.add(bajo(C.acorde(g, 64)[0] - 24, b - a, 0.4), a, 0.8, 0, 0)
    a = C.segs[-1][0]
    ac = C.acorde(1, 64)
    M.add(pad(C.acorde(1, 60) + [ac[0] + 14], C.dur - a, 1600, 0.4, 2.0, vol=1.2), a, 1.0, 0, 0.6)
    for m in [ac[0] - 24] + ac + [ac[0] + 12]:
        M.add(piano(m, 4, 0.5), a, 0.8, 0.1, 0.5)
    M.add(impacto(0.4), a, 0.6, 0, 0.5)


def piano_minimal(M, C, rng):
    for i, (a, b, g) in enumerate(C.segs):
        ac = C.acorde(g, 67)
        pat = [ac[0], ac[1], ac[0], ac[2], ac[0], ac[1], ac[0], ac[2] + (12 if i % 2 else 0)]
        for k, t in enumerate(C.pulsos(a, b, C.beat / 2)):
            M.add(piano(pat[k % 8], C.beat * 0.6, 0.38 + (0.08 if k % 2 == 0 else 0)), t, 0.9, 0.15, 0.3)
        M.add(piano(ac[0] - 24, b - a, 0.4), a, 0.8, -0.2, 0.4)
        M.add(piano(ac[0] - 12, b - a, 0.3), a, 0.6, -0.2, 0.4)


ESTILOS = {
    'piano_cine': piano_cine, 'piano_sala': piano_sala, 'cuerdas_piano': cuerdas_piano, 'ambient': ambient,
    'lofi': lofi, 'beat': beat, 'guitarra': guitarra, 'juguetona': juguetona, 'suspenso': suspenso,
    'glock_cuna': glock_cuna, 'ambiente_sfx': ambiente_sfx, 'jazz': jazz, 'percusion_crece': percusion_crece,
    'piano_minimal': piano_minimal,
}
