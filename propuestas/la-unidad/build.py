"""Arma propuesta.html y los SVG de marca. Después: node exportar.js"""
import pathlib
A = pathlib.Path(__file__).parent
AZ, PA, TI, AM = '#2230C4', '#FFFFFF', '#0E1440', '#75AADB'
L = 'M12 18H40V58a10 10 0 0 0 10 10V96A38 38 0 0 1 12 58Z'
R = 'M60 4H88V58A38 38 0 0 1 50 96V68a10 10 0 0 0 10-10Z'
def sim(a, b, cls=''):
    return f'<svg class="{cls}" viewBox="10 2 80 96" aria-hidden="true"><path d="{L}" fill="{a}"/><path d="{R}" fill="{b}"/></svg>'
def logo(a, b, t, cls=''):
    return f'<div class="logo {cls}" style="color:{t}">{sim(a, b)}<b>LA<br>UNIDAD<br><i>STREAM</i></b></div>'
for n, a, b, f in [('simbolo-azul', AZ, AM, None), ('simbolo-sobre-azul', PA, AM, None), ('simbolo-una-tinta', TI, TI, None), ('avatar', PA, AM, AZ)]:
    if f: s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200"><rect width="200" height="200" fill="{f}"/><g transform="translate(50 50)"><path d="{L}" fill="{a}"/><path d="{R}" fill="{b}"/></g></svg>'
    else: s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 2 80 96"><path d="{L}" fill="{a}"/><path d="{R}" fill="{b}"/></svg>'
    (A/'marca'/f'{n}.svg').write_text(s)

CSS = '''
@font-face{font-family:Archivo;src:url(fonts/archivo.woff2);font-weight:100 900;font-stretch:62% 125%}
@font-face{font-family:"Chivo Mono";src:url(fonts/chivo-mono.woff2);font-weight:100 900}
@page{size:794px 1123px;margin:0}
:root{--az:#2230C4;--pa:#FFFFFF;--ti:#0E1440;--am:#75AADB;--gr:#525B78;--li:#C8D5E4}
*{box-sizing:border-box}body{margin:0;font:400 15px/1.5 Archivo,Arial,sans-serif;color:var(--ti);-webkit-print-color-adjust:exact}
.p{width:794px;height:1123px;position:relative;overflow:hidden;break-after:page;padding:64px 64px 84px;background:var(--pa)}
.p:last-child{break-after:auto}.az{background:var(--az);color:var(--pa)}.am{background:var(--am)}
.pie{position:absolute;left:64px;right:64px;bottom:34px;display:flex;justify-content:space-between;align-items:center;font-size:12px;color:var(--gr)}
.pie svg{height:20px;vertical-align:-5px;margin-right:8px}.az .pie{color:#D5D8F5}
h1,h2,.af{font-weight:900;font-stretch:62%;text-transform:uppercase;letter-spacing:-.005em;word-spacing:.09em;margin:0;text-wrap:balance}
h2{font-size:66px;line-height:.92;margin-bottom:20px}
h3{font-size:19px;line-height:1.25;font-weight:750;margin:0 0 6px}
p{margin:0 0 12px}.lead{font-size:20px;line-height:1.42;max-width:600px;margin-bottom:26px;text-wrap:pretty}
.g2{display:grid;grid-template-columns:1fr 1fr;gap:28px}.g3{display:grid;grid-template-columns:repeat(3,1fr);gap:24px}
table{width:100%;border-collapse:collapse;font-size:14.5px;line-height:1.4}th{text-align:left;font-weight:600;font-size:13px;color:var(--gr);padding:0 14px 7px 0;border-bottom:2px solid var(--ti)}
td{padding:11px 14px 11px 0;border-bottom:1px solid var(--li);vertical-align:top}td:first-child{font-weight:700}
.logo{display:flex;align-items:center;gap:.16em;font-size:46px}.logo svg{height:1.62em}.logo b{font-weight:900;font-stretch:62%;line-height:.84;letter-spacing:-.01em}
.logo i{font-style:normal;font-weight:500;font-size:.52em;letter-spacing:.09em}.cable{font-family:"Chivo Mono",monospace;font-size:13px;line-height:1.6;background:#E7F0F9;color:var(--ti);padding:22px 24px;border-top:7px solid var(--az)}
.cable b{font-weight:700}.cable .c{display:flex;justify-content:space-between;border-bottom:1px dashed #999;padding-bottom:8px;margin-bottom:10px}
ul,ol{margin:0;padding-left:20px}li{margin-bottom:7px}
.big{word-spacing:.08em;font-weight:900;font-stretch:62%;font-size:46px;line-height:1}
.nota{font-size:13px;color:var(--gr)}
'''
n = 0
def pag(body, cls='', pie=True):
    global n; n += 1
    az = 'az' in cls.split()
    s = sim(PA if az else AZ, AM if cls != 'am' else AZ)
    foot = f'<div class="pie"><span>{s}La Unidad Stream · Una idea de Fabricio Ortega</span><span>{n}</span></div>' if pie else ''
    return f'<section class="p {cls}">{body}{foot}</section>'

P = []
CL = '#E7F0F9'
def glifo(k):
    """Un dibujo por eje, con las formas del símbolo."""
    g = {
    'eco': f'<circle cx="100" cy="100" r="92" fill="{AM}"/><path d="M100 8A92 92 0 0 0 100 192Z" fill="{PA}"/><circle cx="100" cy="100" r="34" fill="{AZ}"/>',
    'pop': ''.join(f'<g transform="translate({x} {y}) scale(.92)"><path d="{L}" fill="{a}"/><path d="{R}" fill="{b}"/></g>' for x, y, a, b in [(0, 8, PA, AM), (100, 8, AM, PA), (0, 106, AM, PA), (100, 106, PA, AM)]),
    'sal': f'<path d="M66 8H100V192H66V134H8V66H66Z" fill="{PA}"/><path d="M100 8H134V66H192V134H134V192H100Z" fill="{AM}"/>',
    'ind': f'<path d="M8 192V92L69 48V92L130 48V92L192 48V192Z" fill="{AM}"/><path d="M8 192V92L69 48V192Z" fill="{PA}"/><rect x="150" y="6" width="24" height="70" fill="{PA}"/><path d="M92 192v-46h50v46Z" fill="{AZ}"/>'}[k]
    return f'<svg viewBox="0 0 200 200" aria-hidden="true">{g}</svg>'

P.append(pag(f"""
<div style="position:absolute;right:-60px;top:-40px;width:640px">{sim(PA, AM)}</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:{TI};padding:42px 64px 44px">
<h1 style="font-size:142px;line-height:.84;color:{PA}">La Unidad <span style="color:{AM}">Stream</span></h1>
<p style="font-size:23px;line-height:1.35;margin:22px 0 28px;max-width:600px">La Argentina que queremos, discutida en el bar y transmitida en vivo.</p>
<div style="display:flex;justify-content:space-between;align-items:flex-end;font-size:15px;line-height:1.45"><span><b>Una idea de Fabricio Ortega</b><br>Producción: Nexo Studios, San Martín</span><span style="text-align:right;color:#C9D6EE">Propuesta institucional<br>Temporada 2027</span></div></div>""", 'az', False))

P.append(pag(f"""
<h2>Un stream que sale del estudio y va al bar</h2>
<p class="lead">La Unidad Stream es un programa semanal que se hace en Nexo Studios y recorre bares, primero del conurbano, con foros abiertos sobre la Argentina que queremos.</p>
<div style="display:grid;grid-template-columns:1fr 1fr;margin:0 -64px 32px">
<div style="background:var(--az);color:var(--pa);padding:32px 30px 34px 64px"><div class="af" style="font-size:52px;line-height:.92;margin-bottom:12px">En el estudio</div><p style="margin:0">Los jueves de 20 a 22, en vivo. La mesa estudia un problema, invita a quien sabe y a quien piensa distinto, y ordena la discusión.</p></div>
<div style="background:var(--am);padding:32px 64px 34px 30px"><div class="af" style="font-size:52px;line-height:.92;margin-bottom:12px">En el bar</div><p style="margin:0">Foros con entrada libre. El barrio cuenta lo que vive, discute en mesas y escribe lo que propone. Uno de cada dos sale en vivo.</p></div></div>
<p style="font-size:17px">Tiene identidad peronista y justicialista, y la mesa abierta a quien quiera discutir una Argentina de todos. Busca que la juventud tome la palabra junto a quienes tienen años de militancia, oficio o gestión: el transvasamiento generacional, puesto en práctica.</p>
<div style="border-top:2px solid var(--ti);margin-top:28px;padding-top:24px"><div class="af" style="font-size:47px;line-height:.95;color:var(--az)">Unidad de concepción para la unidad de acción</div>
<p style="margin-top:14px;font-size:17px">Esa es la premisa y también el método. Primero, ponernos de acuerdo en qué país queremos. Después, escribir qué hay que hacer, quién lo hace y cuándo.</p></div>
<div style="border-top:1px solid var(--li);margin-top:22px;padding-top:20px"><h3>Para quién</h3>Jóvenes que se interesan por lo público y no encuentran dónde discutirlo, y organizaciones que quieren escucharlos: sindicatos, asociaciones civiles y fundaciones.</div>"""))

ejes = [
 ('eco', 'Economía', '¿Cómo hacemos para que el trabajo alcance para vivir?', '¿Qué cambiarías mañana para llegar a fin de mes?',
  [('Trabajo y salario', '¿Qué hacemos con la informalidad y las aplicaciones? ¿Qué derechos necesita quien trabaja por su cuenta?'),
   ('Precios, crédito y alquiler', '¿Cómo se accede a un crédito para una casa o un taller? ¿Quién forma los precios de lo que comemos?'),
   ('Impuestos y deuda', '¿Quién paga y cuánto? ¿Cómo se crece sin que la deuda decida por nosotros?')],
  'Trabajadoras registradas e informales, comerciantes, cooperativas, sindicatos y economistas.',
  'El Pacto Social de 1973, el acuerdo entre la CGT, la CGE y el Estado.',
  'Una agenda corta de trabajo, precios y crédito, con medidas para el municipio, la provincia y la Nación.'),
 ('pop', 'Protagonismo popular en políticas públicas', '¿Cómo hacemos para que el pueblo decida, además de votar?', '¿Qué decisión de tu barrio se tomó sin preguntarte?',
  [('Decidir el presupuesto', '¿Qué parte del gasto municipal puede definir la comunidad? ¿Cómo se controla que se cumpla?'),
   ('Hacer política pública', '¿Cómo entran clubes, sindicatos, parroquias y centros de estudiantes en el diseño de un programa, y no solo en su reparto?'),
   ('Una generación con lugar', '¿Qué traba a la juventud para participar? ¿Qué tiene que ceder y qué tiene que enseñar la dirigencia?')],
  'Clubes, sociedades de fomento, movimientos sociales, centros de estudiantes, concejos y equipos municipales.',
  'La comunidad organizada, la conferencia de Perón de 1949 en Mendoza.',
  'Un modelo de ordenanza de participación, con presupuesto, plazos y control vecinal.'),
 ('sal', 'Salud', '¿Cómo hacemos para que curarse no dependa de dónde vivís?', '¿Cuánto esperaste tu último turno?',
  [('La salita y el hospital', '¿Qué tiene que resolverse cerca de casa? ¿Cómo se coordinan municipio, provincia y Nación?'),
   ('Salud mental y consumos', '¿Dónde pide ayuda una piba o un pibe hoy? ¿Qué pueden hacer la escuela y el club?'),
   ('Remedios y obras sociales', '¿Cómo se garantiza el acceso a los medicamentos? ¿Qué lugar ocupan la producción pública y las obras sociales sindicales?')],
  'Enfermería, promotoras de salud, residentes, obras sociales, farmacias, pacientes y familias.',
  'Ramón Carrillo, primer ministro de Salud de la Nación.',
  'Un mapa de demoras y faltantes contado por el barrio, con prioridades para la atención primaria.'),
 ('ind', 'Desarrollo industrial', '¿Cómo hacemos para volver a fabricar futuro en el conurbano?', '¿Qué se fabricaba en tu barrio y ya no se fabrica?',
  [('Pymes y compre local', '¿Qué necesita un taller para tomar gente? ¿Cómo compra el Estado para que produzca el barrio?'),
   ('Oficios y tecnología', '¿Cómo se conectan la escuela técnica, la universidad y la fábrica? ¿Qué trabajos trae la automatización?'),
   ('Energía y recursos', '¿Cómo se transforman el gas, el litio y el agro en trabajo industrial argentino?')],
  'Delegadas y delegados de fábrica, pymes, parques industriales, escuelas técnicas, universidades y científicos.',
  'El Primer Plan Quinquenal, de 1947 a 1951.',
  'Un plan productivo por distrito: qué se puede fabricar, qué falta y quién puede empezar.')]

P.append(pag("""
<h2>Cuatro ejes para una Argentina de todos</h2>
<p class="lead">Cada eje parte de una pregunta que cualquiera puede contestar desde su vida. Se trabaja un mes y termina en una propuesta escrita.</p>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:4px;margin:0 -64px">""" + ''.join(f'<div style="background:var(--az);color:var(--pa);height:338px;padding:28px {"28px 28px 64px" if i%2==0 else "64px 28px 28px"};display:flex;flex-direction:column;justify-content:space-between"><div style="width:104px">{glifo(e[0])}</div><div><div class="af" style="font-size:{43 if len(e[1]) < 30 else 36}px;line-height:.92;margin-bottom:10px">{e[1]}</div><div style="font-size:17px;line-height:1.35">{e[2]}</div></div></div>' for i, e in enumerate(ejes)) + '</div>'))

for k, t, q, bar, lin, mesa, ant, sale in ejes:
    P.append(pag(f"""
<div style="margin:-64px -64px 30px;background:var(--az);color:var(--pa);height:418px;padding:58px 64px;position:relative;overflow:hidden">
<div style="position:absolute;right:52px;bottom:44px;width:206px">{glifo(k)}</div>
<h2 style="font-size:{76 if len(t) < 12 else 68 if len(t) < 30 else 60}px;max-width:560px">{t}</h2><p style="font-size:27px;line-height:1.25;font-weight:600;max-width:385px;position:absolute;left:64px;bottom:38px;margin:0">{q}</p></div>
<h3 style="font-size:23px;margin-bottom:4px">Las líneas de discusión</h3>
""" + ''.join(f'<div style="display:grid;grid-template-columns:190px 1fr;gap:22px;padding:14px 0;border-bottom:1px solid var(--li)"><b style="font-size:16px;line-height:1.3">{a}</b><span>{b}</span></div>' for a, b in lin) + f"""
<div style="background:var(--am);margin:24px -64px;padding:20px 64px"><b>La pregunta del bar</b><div class="af" style="font-size:37px;line-height:.98;margin-top:5px">{bar}</div></div>
<div class="g3"><div><h3>Quiénes se sientan</h3>{mesa}</div><div><h3>De dónde venimos</h3>{ant}</div><div><h3>Qué sale</h3>{sale}</div></div>"""))

def rutina(rows):
    return ''.join(f'<div style="display:grid;grid-template-columns:60px 1fr 54px;gap:14px;align-items:center;padding:0 16px;height:{50+m*.85:.0f}px;margin-bottom:3px;background:{c}"><b style="font-size:17px">{h}</b><span style="font-size:14px;line-height:1.35"><b style="font-size:16.5px">{b}</b><br>{t}</span><span style="text-align:right;font-size:13px">{m} min</span></div>' for h, b, t, m, c in rows)
BL, CE = 'var(--az);color:var(--pa)', 'var(--am)'
P.append(pag("""
<h2>Jueves de 20 a 22,<br>desde Nexo</h2>
<p class="lead">El programa toma un tema del eje del mes y lo trabaja en seis bloques.</p>
<div style="margin-bottom:28px">""" + rutina([('20:00', 'Apertura', 'El tema del día, presentado por alguien que lo vive.', 10, CL), ('20:10', 'El bar pregunta', 'Voces e informes de los foros, el barrio y los lugares de trabajo.', 20, CL), ('20:30', 'Unidad de Concepción', 'El debate de fondo, con historia, datos y doctrina.', 35, BL), ('21:05', 'La otra campana', 'Alguien que piensa distinto discute la idea, con tiempo para responder.', 20, CL), ('21:25', 'Unidad de Acción', 'La mesa y el chat escriben la propuesta en vivo.', 25, CE), ('21:50', 'Cierre', 'Quién toma la tarea, cuándo la cuenta y en qué bar seguimos.', 10, CL)]) + f"""</div>
<div class="g2" style="margin-bottom:26px"><div><h3>La mesa</h3><p>Dos conductores, una persona joven y otra con trayectoria, y hasta cuatro invitados. En cada tema hay alguien de menos de 35 y alguien con años de militancia, oficio o gestión.</p></div>
<div><h3>El estudio</h3><p>El sector de conducción recibe hasta seis personas al aire. El de entrevistas, con sillones, sirve para las charlas a solas. Todo se graba y se corta en la misma casa.</p></div></div>
<div style="background:var(--ti);color:var(--pa);margin:0 -64px;padding:26px 64px"><h3 style="font-size:21px;margin-bottom:12px">Una grabación, cuatro salidas</h3><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:20px;font-size:14px"><div><b>El vivo</b><br>YouTube y chat</div><div><b>El episodio</b><br>Completo, por eje</div><div><b>Los clips</b><br>Verticales para redes y WhatsApp</div><div><b>El podcast</b><br>Para el viaje</div></div></div>"""))

P.append(pag("""
<h2>El foro: dos horas en un bar</h2>
<p class="lead">Mesas de seis, un tema y una hoja para escribir. Nadie viene solo a escuchar.</p>
<div style="margin-bottom:28px">""" + rutina([('20:00', 'Tres historias', 'Tres personas del barrio cuentan el problema en primera persona.', 20, CL), ('20:20', 'La pregunta', 'La conducción abre el tema con datos y una sola pregunta.', 15, CL), ('20:35', 'Unidad de Concepción', 'Cada mesa discute: en qué coincidimos y en qué no.', 30, BL), ('21:05', 'Unidad de Acción', 'Cada mesa escribe una propuesta: qué, quién, cuánto y cuándo.', 25, CE), ('21:30', 'Puesta en común', 'Las mesas presentan y la sala vota qué lleva al estudio.', 20, CL), ('21:50', 'Compromiso', 'Queda un grupo local, un contacto y una fecha para volver.', 10, CL)]) + """</div>
<div class="g2" style="margin-bottom:28px"><div><h3>Qué bar buscamos</h3><ul><li>De barrio, con 60 a 80 lugares</li><li>Cerca del tren o del colectivo</li><li>Con conexión estable para el vivo</li><li>Accesible y con entrada libre</li></ul></div>
<div><h3>Reglas de la mesa</h3><ul><li>Se habla de a uno y por tiempo.</li><li>Se discuten ideas, no personas.</li><li>Nadie sale en cámara sin su permiso.</li><li>El desacuerdo también se anota.</li></ul></div></div>
<div style="border-top:2px solid var(--ti);padding-top:22px"><div class="af" style="font-size:46px;line-height:.95;color:var(--az)">Traé un problema. Llevate una tarea.</div></div>"""))

rec = [('Abril', 'Economía', 'San Martín', 'Lomas de Zamora', '15 de abril'), ('Mayo', 'Protagonismo popular', 'Moreno', 'Quilmes', '13 de mayo'), ('Junio', 'Salud', 'Florencio Varela', 'La Matanza', '10 de junio'), ('Julio', 'Desarrollo industrial', 'Tres de Febrero', 'Avellaneda', '8 de julio')]
P.append(pag("""
<h2>Primero, el conurbano</h2>
<p class="lead">Ocho bares en cuatro meses. Cada eje tiene un foro de escucha, que se graba, y uno que sale en vivo como programa del jueves.</p>
<div style="margin:0 -64px 30px">""" + ''.join(f'<div style="background:{c};padding:21px 64px;margin-bottom:4px"><div style="display:flex;justify-content:space-between;font-size:14px;margin-bottom:6px"><b>{e}</b><span>Vivo: {f}</span></div><div class="af" style="font-size:45px;line-height:.95">{a} <span style="opacity:.62">y</span> {b}</div></div>' for (m, e, a, b, f), c in zip(rec, [BL, CE, BL, CE])) + """</div>
<p>Es un recorrido sugerido, para combinar norte, sur y oeste. Se cierra según los bares disponibles y las organizaciones de cada distrito.</p>
<div style="border-top:2px solid var(--ti);padding-top:20px;margin-top:26px" class="g2"><div><h3>Cómo se elige cada bar</h3><p>Una organización del distrito abre la puerta y convoca. Nexo hace la visita técnica, la grabación o el vivo.</p></div><div><h3>Después, el país</h3><p>Con el formato probado, el circuito sigue en La Plata, Rosario, Córdoba, Tucumán y otras ciudades.</p></div></div>"""))

P.append(pag("""
<h2>Cada eje, cuatro jueves</h2>
<p class="lead">El mismo recorrido para los cuatro temas: entender, escuchar, discutir y escribir.</p>
<div style="display:grid;grid-template-columns:150px repeat(4,1fr);gap:4px;font-size:14px;line-height:1.35">
<div></div>""" + ''.join(f'<div style="background:{c};padding:14px 12px;height:112px"><b style="font-size:16px">{a}</b><br>{b}</div>' for a, b, c in [('El problema', 'Qué pasa, con datos y casos. En Nexo.', CL), ('Las miradas', 'Voces que no coinciden. En Nexo.', CL), ('El foro', 'En vivo, desde un bar.', CE), ('La propuesta', 'Se escribe y se firma. En Nexo.', BL)]) + ''.join(f'<div style="padding:15px 0;font-weight:700;font-size:15px">{n}</div>' + ''.join(f'<div style="padding:15px 12px;border-bottom:1px solid var(--li);font-size:15px;{"background:"+CE+";font-weight:700" if i==2 else ""}">{x}</div>' for i, x in enumerate(ds)) for n, ds in [('Economía', ['1 de abril', '8 de abril', '15 de abril', '22 de abril']), ('Protagonismo popular', ['29 de abril', '6 de mayo', '13 de mayo', '20 de mayo']), ('Salud', ['27 de mayo', '3 de junio', '10 de junio', '17 de junio']), ('Desarrollo industrial', ['24 de junio', '1 de julio', '8 de julio', '15 de julio'])]) + """</div>
<h3 style="font-size:23px;margin:26px 0 4px">Antes: tres jueves de apertura</h3>
""" + ''.join(f'<div style="display:grid;grid-template-columns:130px 1fr;gap:20px;padding:10px 0;border-bottom:1px solid var(--li)"><b>{a}</b><span><b>{b}</b> {c}</span></div>' for a, b, c in [('11 de marzo', 'La Argentina que queremos.', 'Presentación del ciclo, a 54 años de la elección de 1973.'), ('18 de marzo', 'Cuatro preguntas para empezar.', 'Una voz joven y una con trayectoria por cada eje.'), ('25 de marzo', 'Rompa el aislamiento.', 'Especial a 50 años de la desaparición de Rodolfo Walsh. Es Jueves Santo: se graba antes.')]) + """
<div style="margin:24px -64px 0;background:var(--az);color:var(--pa);padding:22px 64px"><b>22 de julio</b><div class="af" style="font-size:52px;line-height:.93;margin:6px 0 10px">El documento de La Unidad</div>Cierre del ciclo con las cuatro propuestas reunidas, presentadas por quienes las escribieron.</div>"""))

P.append(pag(f"""
<h2>De la charla a la propuesta</h2>
<p class="lead">Cada eje tiene una mesa de trabajo de diez personas. Ahí se forman los cuadros: haciendo.</p>
<div class="g2" style="margin-bottom:30px"><div><h3>Quiénes la integran</h3><p>Cinco jóvenes de hasta 35 años y cinco personas con experiencia en el tema, con paridad. Se suman desde las organizaciones y desde los foros.</p></div><div><h3>Qué aprenden</h3><p>A leer un presupuesto, verificar un dato, escribir un proyecto, coordinar un foro y defender una idea frente a una cámara.</p></div></div>
<div style="background:{CL};padding:26px 28px;margin-bottom:30px"><h3 style="font-size:21px;margin-bottom:12px">Toda propuesta contesta seis preguntas</h3><div class="g3" style="gap:14px 24px"><span><b>Qué</b> problema resuelve</span><span><b>A quién</b> le cambia la vida</span><span><b>Quién</b> tiene que hacerlo</span><span><b>Cuánto</b> cuesta y de dónde sale</span><span><b>Cuándo</b> se ven resultados</span><span><b>Cómo</b> lo controla la comunidad</span></div></div>
<p>Se publica con la firma de quienes la escribieron, los desacuerdos que quedaron y las fuentes. Después vuelve al bar donde empezó.</p>
<div style="position:absolute;left:0;right:0;bottom:0;height:396px;background:var(--az);color:var(--pa);padding:36px 64px"><div class="af" style="font-size:46px;line-height:.92;margin-bottom:16px">Las candidaturas van por fuera</div>
<p style="font-size:17px;max-width:610px">La Unidad Stream es un espacio de difusión institucional. No elige, no lanza ni promociona candidatos: eso ocurre en los partidos.</p>
<div class="g2" style="margin-top:20px;gap:16px 34px"><div>En el programa y en los foros no se pide el voto ni se presentan listas.</div><div>Quien se postula deja la conducción y las mesas mientras dure la campaña.</div><div>El nombre, la imagen y los clips no se usan en piezas de campaña.</div><div>Las propuestas son públicas. Cualquier fuerza puede tomarlas, sin aval del programa.</div></div></div>"""))
P[-1] = P[-1].replace('<div class="pie"><span>' + sim(AZ, AM), '<div class="pie" style="color:#D5D8F5"><span>' + sim(PA, AM))

P.append(pag("""
<h2>Quiénes la hacen</h2>
<div style="border-top:2px solid var(--ti);margin-bottom:30px">""" + ''.join(f'<div style="display:grid;grid-template-columns:200px 1fr;gap:20px;padding:14px 0;border-bottom:1px solid var(--li)"><b>{a}</b><span>{b}</span></div>' for a, b in [('Fabricio Ortega', 'Idea original.'), ('Nexo Studios', 'Estudio, producción, realización, gráfica en vivo y edición.'), ('Organizaciones', 'Sindicatos, asociaciones civiles y fundaciones que sostienen el espacio, proponen temas y abren sus territorios.'), ('Consejo editorial', 'Idea original, producción y representantes de las organizaciones. Define temas e invitados.'), ('Bares', 'Anfitriones de los foros.')]) + """</div>
<h3 style="font-size:23px;margin-bottom:12px">Formas de sumarse</h3>
""" + ''.join(f'<div style="background:{c};padding:{p}px 26px;display:grid;grid-template-columns:180px 1fr 1fr;gap:24px;margin-bottom:4px"><div class="big" style="font-size:36px">{n}</div><div><b>Aporta</b><br>{a}</div><div><b>Recibe</b><br>{r}</div></div>' for n, a, r, c, p in [('Fundadora', 'Un monto mensual y dos personas para las mesas de trabajo', 'Lugar en el consejo editorial y presencia en todo el ciclo', BL, 22), ('De un eje', 'El sostén de un mes de trabajo', 'Presencia en los cuatro jueves y en el foro de ese eje', CE, 19), ('Anfitriona', 'Un bar o una sede, y la convocatoria', 'Un foro en su distrito y sus piezas para redes', CL, 17)]) + """
<div style="margin-top:26px;border-top:2px solid var(--ti);padding-top:18px"><div class="af" style="font-size:38px;line-height:.95;margin-bottom:12px">Cuentas claras</div><p>Los aportes financian estudio, producción, foros y difusión. No pagan actos, piezas ni gastos de ningún candidato o partido, y se publica quiénes aportan. Antes de recibir fondos, un dictamen legal confirma el encuadre de cada organización, en especial el de los sindicatos.</p></div>"""))

mic = lambda x: f'<path d="M{x} 262v-44l14-16" fill="none" stroke="{TI}" stroke-width="5"/><rect x="{x+6}" y="184" width="26" height="22" rx="10" fill="{TI}"/>'
P.append(pag(f"""
<h2>La marca</h2>
<div style="display:grid;grid-template-columns:1fr 1fr 1fr;height:150px;margin:0 -64px 14px"><div style="background:{AZ};display:grid;place-items:center">{logo(PA, AM, PA)}</div><div style="border:1px solid var(--li);border-width:1px 0;display:grid;place-items:center">{logo(AZ, AM, TI)}</div><div style="background:{AM};display:grid;place-items:center">{logo(PA, AZ, TI)}</div></div>
<p style="margin-bottom:14px">Dos trazos, concepción y acción, sobre una misma base. En azul, celeste y blanco.</p>
<div style="display:grid;grid-template-columns:300px minmax(0,1fr);gap:20px;margin-bottom:18px">
<div style="background:{AM};height:346px;padding:22px;position:relative;overflow:hidden"><div style="position:absolute;right:20px;bottom:20px;width:58px">{sim(PA, AZ)}</div><div class="af" style="font-size:23px">Foro en el bar</div><div class="af" style="font-size:88px;line-height:.82;margin:8px 0 14px">San<br>Martín</div><b style="font-size:17px;line-height:1.3;display:block;max-width:210px">¿Qué cambiarías mañana para llegar a fin de mes?</b><span style="position:absolute;left:22px;bottom:20px;font-size:13px;line-height:1.35;font-weight:600">Economía<br>Entrada libre</span></div>
<div style="background:{AZ};color:{PA};padding:24px;position:relative;overflow:hidden"><div style="position:absolute;right:20px;bottom:-1px;width:140px">{glifo('ind')}</div><div style="display:flex;justify-content:space-between;font-size:13px"><span>Desarrollo industrial</span><span>1 de julio, 20 h</span></div><div class="af" style="font-size:62px;line-height:.88;margin-top:22px">Hecho en el conurbano</div><p style="margin-top:14px;max-width:180px">Pymes, oficios y trabajo.</p></div></div>
<svg viewBox="0 0 666 300" style="width:100%;display:block"><rect width="666" height="300" fill="{AZ}"/><svg x="0" y="0" width="666" height="236"><g transform="translate(350 -50) scale(3.7)"><path d="{L}" fill="#3341DA"/><path d="{R}" fill="#4351E8"/></g></svg><rect y="236" width="666" height="64" fill="#141C7C"/><path d="M96 262H570L590 300H76Z" fill="{PA}"/>{mic(180)}{mic(318)}{mic(456)}<rect x="28" y="236" width="376" height="48" fill="{AM}"/><text x="42" y="258" font-size="20" font-weight="900" style="font-stretch:62%" word-spacing="2" fill="{TI}">UNIDAD DE CONCEPCIÓN</text><text x="42" y="275" font-size="13" font-weight="500" fill="{TI}">Salud: ¿cuánto esperaste tu último turno?</text><rect x="28" y="24" width="66" height="25" fill="{PA}"/><text x="61" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="{TI}">En vivo</text></svg>
<p class="nota" style="margin-top:9px">Afiche de foro, placa de programa y gráfica en vivo. Piezas de muestra.</p>"""))

P.append(pag("""
<h2>De acá al 11 de marzo</h2>
<div style="border-top:2px solid var(--ti);margin-bottom:34px">""" + ''.join(f'<div style="display:grid;grid-template-columns:215px 1fr;gap:20px;padding:16px 0;border-bottom:1px solid var(--li);align-items:baseline"><div class="big" style="font-size:30px;color:var(--az)">{a}</div><span style="font-size:16px"><b>{b}</b><br>{c}</span></div>' for a, b, c in [('4 al 22 de enero', 'Acuerdos', 'Organizaciones fundadoras, entidad que administra los aportes, dictamen legal y registro del nombre.'), ('18 de enero al 12 de febrero', 'Equipo e identidad', 'Conducción, producción, gráfica en vivo y redes. Visita a los primeros bares.'), ('18 de febrero', 'Piloto en Nexo', 'Programa completo, grabado y sin publicar.'), ('25 de febrero', 'Foro cero en San Martín', 'Prueba del formato y de la transmisión desde un bar.'), ('11 de marzo', 'Primer vivo', 'La Argentina que queremos.')]) + """</div>
<div class="g2"><div><h3 style="font-size:22px">Metas del primer ciclo</h3><ul><li>20 jueves al aire, de marzo a julio</li><li>8 foros en bares del conurbano</li><li>60 personas promedio por foro</li><li>40 integrantes en las mesas de trabajo</li><li>4 propuestas publicadas, una por eje</li></ul></div>
<div><h3 style="font-size:22px">Para la primera reunión</h3><ol><li>Validar los cuatro ejes y sus preguntas</li><li>Elegir a la dupla de conducción</li><li>Confirmar organizaciones y aportes</li><li>Elegir el bar del foro cero</li><li>Definir el equipo técnico móvil</li></ol></div></div>"""))

P.append(pag(f"""<div style="position:absolute;left:-90px;bottom:-170px;width:540px">{sim('#1B27A6', AM)}</div>
<div class="af" style="position:relative;font-size:112px;line-height:.86">La Argentina que queremos se discute entre todos.</div>
<div style="position:absolute;right:64px;bottom:60px;text-align:right;font-size:15px;line-height:1.5"><b class="af" style="font-size:56px;line-height:.86;display:block;margin-bottom:16px">La Unidad<br>Stream</b>Una idea de Fabricio Ortega<br>Nexo Studios<br>Hipólito Yrigoyen 4716, San Martín<br>@nexo.studios.ar</div>""", 'az', False))
(A/'propuesta.html').write_text(f'<!doctype html><html lang="es"><meta charset="utf-8"><title>La Unidad Stream · Propuesta</title><style>{CSS}</style><body>{"".join(P)}</body></html>')
