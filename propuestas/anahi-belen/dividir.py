# Arma los 4 PDFs por bloque a partir de plan.html (fuente única).
import re, subprocess, os
src = open('plan.html', encoding='utf-8').read()
head, body = src.split('<body>', 1)
body = body.split('</body>')[0]
parts = re.split(r'\n(?=<!-- \d+ )', body.strip())
secs = {int(re.match(r'<!-- (\d+)', p).group(1)): p for p in parts}

# referencias cruzadas entre PDFs
R = {
 'la pág. 06': 'la pág. "Punto de partida" del PDF 01 Corporativo',
 '(pág. 06)': '(PDF 01 Corporativo, "Punto de partida")',
 'en la pág. 06': 'en la página "Dónde estamos hoy"',
 '(pág. 20)': '(PDF 04, "Perfil optimizado")',
 '(pág. 23)': '(PDF 04, "Escalera de monetización")',
 '(pág. 14)': '(PDF 03, "Cinco pilares")',
 'la tabla de la pág. 22': 'el tablero semanal de la página siguiente',
 'Págs. 03–06': 'PDF 01', 'Págs. 07–11': 'PDF 02', 'Págs. 12–19': 'PDF 03', 'Págs. 20–24': 'PDF 04',
 'Cuatro bloques que van': 'Cuatro PDFs que van',
 'Cómo usar<br>este <em>manual</em>': 'Cómo usar<br>este <em>sistema</em>',
}
def fix(s):
    for a, b in R.items(): s = s.replace(a, b)
    return s

docs = [
 ('01_Corporativo', '01 · Corporativo', 'Punto<br>de<br><span style="color:var(--fram)">partida.</span>', 118,
  'Benchmark de referencias, lectura de datos y punto de partida de', [2,3,4,5,6], False),
 ('02_Manual_de_marca', '02 · Manual de marca', 'Manual<br>de<br><span style="color:var(--fram)">marca.</span>', 118,
  'Concepto, voz, firma, color, tipografía y dirección de arte de', [7,8,9,10,11], False),
 ('03_Planificacion', '03 · Planificación', 'Mapa<br>viral y<br><span style="color:var(--fram)">plan.</span>', 118,
  'Mapa viral, pilares, formatos, hooks, serie insignia y plan de 90 días de', [12,13,14,15,16,17,18,19], False),
 ('04_Diseno_y_ejecucion', '04 · Diseño y ejecución', 'Paso<br>a<br><span style="color:var(--fram)">paso.</span>', 118,
  'Perfil, producción semanal, checklist, métricas y monetización de', [20,21,22,23], True),
]
cover_tpl = secs[1]
for fname, label, title, size, sub, ids, closing in docs:
    cov = cover_tpl.replace('Manual de marca · Plan de contenido', 'Anahí Belén · ' + label)
    cov = re.sub(r'font-size:118pt;(.*?)">Fuerte<br>por<br><span style="color:var\(--fram\)">dentro\.</span>',
                 lambda m: f'font-size:{size}pt;{m.group(1)}">{title}', cov)
    cov = re.sub(r'Construcción de marca, mapa viral y planificación de social media para', sub, cov)
    pages = [cov]
    for n, i in enumerate(ids, start=2):
        s = fix(secs[i])
        s = re.sub(r'<span class="num"([^>]*)>\d+</span>', lambda m: f'<span class="num"{m.group(1)}>{n:02d}</span>', s, count=1)
        pages.append(s)
    if closing: pages.append(secs[24])
    html = head.replace('<title>Anahí Belén · Marca y plan de contenido</title>',
                        f'<title>Anahí Belén · {label}</title>') + '<body>\n' + '\n\n'.join(pages) + '\n</body>\n</html>\n'
    h = f'pdf/{fname}.html'
    open(h, 'w', encoding='utf-8').write(html.replace('href="fonts/', 'href="../fonts/'))
    subprocess.run(['node', '../../pilotos/render.js', os.path.abspath(h), os.path.abspath(f'pdf/Anahi_Belen_{fname}.pdf')], check=True)
    print(fname, len(pages), 'págs')
