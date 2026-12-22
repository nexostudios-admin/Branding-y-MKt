"""Arma propuesta.html y los SVG de marca. Después: node exportar.js"""
import pathlib
A = pathlib.Path(__file__).parent
AZ, PA, TI, AM = '#2230C4', '#FFFFFF', '#0E1440', '#75AADB'
L = 'M12 18H40V58a10 10 0 0 0 10 10V96A38 38 0 0 1 12 58Z'
R = 'M60 4H88V58A38 38 0 0 1 50 96V68a10 10 0 0 0 10-10Z'
def sim(a, b, cls=''):
    return f'<svg class="{cls}" viewBox="10 2 80 96" aria-hidden="true"><path d="{L}" fill="{a}"/><path d="{R}" fill="{b}"/></svg>'
def logo(a, b, t, cls=''):
    return f'<div class="logo {cls}" style="color:{t}">{sim(a, b)}<b>LA<br>UNIDAD</b></div>'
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
.cable{font-family:"Chivo Mono",monospace;font-size:13px;line-height:1.6;background:#E7F0F9;color:var(--ti);padding:22px 24px;border-top:7px solid var(--az)}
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
    foot = f'<div class="pie"><span>{s}La Unidad · Propuesta institucional</span><span>{n}</span></div>' if pie else ''
    return f'<section class="p {cls}">{body}{foot}</section>'

P = []
P.append(pag(f'''
<div style="position:absolute;right:-70px;top:-50px;width:760px">{sim(PA, AM)}</div>
<div style="position:absolute;left:0;right:0;bottom:0;background:{TI};padding:44px 64px 46px">
<h1 style="font-size:148px;line-height:.82;color:{PA}">La Unidad</h1>
<p style="font-size:22px;line-height:1.35;margin:22px 0 26px;max-width:560px">Una red de noticias del territorio, con un programa semanal de streaming.</p>
<div style="display:flex;justify-content:space-between;font-size:14px;color:#C9C7D3"><span>Propuesta institucional para sindicatos,<br>asociaciones civiles y fundaciones</span><span style="text-align:right">Diciembre de 2026<br>Al aire desde el 11 de marzo de 2027</span></div></div>''', 'az', False))

P.append(pag('''
<h2>Que el territorio marque la agenda</h2>
<p class="lead">La Unidad es un espacio de difusión institucional. Reúne a organizaciones del trabajo y la comunidad para contar lo que pasa en cada barrio, debatirlo en público y convertirlo en propuestas.</p>
<p style="max-width:600px">Tiene identidad peronista y justicialista, y la mesa abierta a quien quiera discutir una nueva Argentina: la de todos. Su premisa es la de siempre: <b>unidad de concepción para la unidad de acción</b>.</p>
<div style="margin:30px 0 34px;border-top:2px solid var(--ti)">
''' + ''.join(f'<div style="display:grid;grid-template-columns:150px 1fr;gap:20px;padding:17px 0;border-bottom:1px solid var(--li)"><h3 style="margin:0">{a}</h3><span>{b}</span></div>' for a, b in [
('Agenda', 'Que los problemas del territorio entren en la discusión pública, con datos y con quienes los viven.'),
('Cuadros', 'Que jóvenes con trabajo en su comunidad se formen junto a dirigentes con experiencia. Eso es el transvasamiento generacional.'),
('Propuestas', 'Que cada debate deje un documento público, escrito con la comunidad y disponible para cualquiera.')]) + '''</div>
<div style="margin:0 -64px;background:var(--am);padding:32px 64px;display:grid;grid-template-columns:repeat(4,1fr);gap:22px">
<div><div class="big">Jueves</div>de 20 a 22, en vivo</div><div><div class="big">11/3</div>primera emisión, 2027</div><div><div class="big">2 foros</div>por mes, desde abril</div><div><div class="big">40</div>lugares en la escuela</div></div>
<div style="margin-top:34px"><h3>Qué le pedimos a cada organización fundadora</h3>Un aporte mensual, una sede para foros y dos jóvenes que sean corresponsales y cursen la escuela.</div>'''))

P.append(pag('''
<h2>Una agencia de noticias con un programa adentro</h2>
<p class="lead">El programa es la vidriera. La red es el corazón: personas de cada organización que cuentan, con pruebas, lo que pasa donde trabajan y viven.</p>
<div class="g3" style="margin-bottom:30px">
<div><div class="big" style="color:var(--az)">El cable</div><p style="margin-top:8px">Un hecho verificado, en diez líneas: qué pasa, dónde, a quién afecta y con qué prueba.</p></div>
<div><div class="big" style="color:var(--az)">La tapa</div><p style="margin-top:8px">El cable más fuerte de la semana se vuelve tapa, afiche y tema del jueves.</p></div>
<div><div class="big" style="color:var(--az)">La cadena</div><p style="margin-top:8px">Cada pieza se piensa para reenviar. Quien la recibe también la difunde.</p></div></div>
<div class="cable" style="margin-bottom:32px"><div class="c"><b>LA UNIDAD / CABLE DE MUESTRA</b><span>MEMORIA</span></div>
<b>BUENOS AIRES, 25 DE MARZO DE 1977.</b> El escritor y periodista Rodolfo Walsh es emboscado por un grupo de tareas de la ESMA y permanece desaparecido.<br><br>
<b>CONTEXTO.</b> Un día antes había fechado su Carta Abierta a la Junta Militar.<br>
<b>POR QUÉ IMPORTA.</b> El 25 de marzo de 2027 se cumplen 50 años.<br>
<b>PASALO.</b></div>
<h3>De dónde viene la idea</h3>
<p>Walsh organizó en 1976 una red que reunía información, la escribía en partes breves y le pedía a cada lector que la hiciera circular. «Rompa el aislamiento», decía su Cadena Informativa. Tomamos ese rigor y esa confianza en el lector, en democracia y a cara descubierta.</p>
<p>También aprendemos de medios más cercanos: la síntesis de las tapas de Página/12, la mesa con humor de Gelatina, la conversación larga de Tomás Rebord, la cita fija de Cabaret Voltaire y los encuentros de Popurrí.</p>'''))

P.append(pag(f'''
<h2 style="color:{PA}">Dos trazos,<br>una misma base</h2>
<p class="lead">El símbolo es una U hecha de dos partes. Una es la concepción y la otra, la acción. Se apoyan en la misma base, y la acción llega más alto.</p>
<div style="display:grid;grid-template-columns:330px 1fr;gap:50px;align-items:center;margin:34px 0 46px">
<div>{sim(PA, AM)}</div>
<div style="font-size:17px"><p><b>Trazo blanco: concepción.</b><br>Pensar juntos, con historia, datos y doctrina.</p><p><b>Trazo celeste: acción.</b><br>Hacer juntos, con responsables y plazos.</p><p><b>La base: la comunidad.</b><br>Sedes, clubes, escuelas y lugares de trabajo.</p></div></div>
<div style="border-top:1px solid #7E88E6;padding-top:26px" class="g2"><div><h3>El nombre ordena todo</h3>
<p>Unidad de Concepción y Unidad de Acción son los dos bloques centrales. Unidad Móvil son los foros. Unidad Básica es la escuela.</p></div>
<div><h3>La bajada</h3><p style="font-size:24px;line-height:1.25;font-weight:700">Pensar juntos para hacer juntos.</p></div></div>''', 'az'))

def sw(c, t, nom, hx, uso, h):
    return f'<div style="background:{c};color:{t};padding:18px;height:{h}px;display:flex;flex-direction:column;justify-content:space-between"><b style="font-size:18px">{nom}</b><span style="font-size:13px">{hx}<br>{uso}</span></div>'
P.append(pag(f'''
<h2>Sistema visual</h2>
<div style="display:grid;grid-template-columns:2.2fr 1.3fr 1.1fr 1fr;margin:0 -64px 14px">
{sw(AZ, PA, 'Azul birome', AZ, 'Dominante', 190)}{sw(AM, TI, 'Celeste bandera', AM, 'Acento y acción', 190)}{sw('#fff', TI, 'Blanco', PA, 'Fondos de lectura', 190).replace('background:#fff', 'border:solid #C8D5E4;border-width:1px 0;background:#fff')}{sw(TI, PA, 'Azul tinta', TI, 'Texto', 190)}</div>
<p style="margin-bottom:28px">El azul es el de la birome de todos los días: con ella se escribe un acta, un volante o una ordenanza. El celeste y el blanco son los de la bandera: la Argentina de todos.</p>
<div class="g2" style="border-top:2px solid var(--ti);padding-top:22px;margin-bottom:26px"><div><div class="af" style="font-size:74px;line-height:.9">Archivo<br>Black</div><p style="margin-top:12px">Titulares, tapas y afiches. Condensada, en mayúsculas. De Omnibus-Type, fundición argentina.</p></div>
<div><div style="font-family:Chivo Mono;font-size:33px;line-height:1.15;font-weight:500;padding-top:8px">Chivo Mono<br>para el cable</div><p style="margin-top:17px">Solo para los cables, como en un teletipo. Los textos corridos van en Archivo Regular.</p></div></div>
<div style="display:grid;grid-template-columns:repeat(3,1fr);margin-bottom:28px;height:150px;font-size:0">
<div style="background:{AZ};display:grid;place-items:center">{logo(PA, AM, PA)}</div><div style="background:#fff;border:1px solid var(--li);display:grid;place-items:center">{logo(AZ, AM, TI)}</div><div style="background:{AM};display:grid;place-items:center">{logo(TI, TI, TI)}</div></div>
<div class="g2"><div><h3>Cómo habla</h3><ul><li>De vos, con frases cortas.</li><li>Con nombre, lugar y fuente.</li><li>La doctrina se explica desde un caso.</li></ul></div>
<div><h3>Qué evita</h3><ul><li>Agravios personales y consignas vacías.</li><li>Fotos de dirigentes como tapa.</li><li>Deformar, girar o recolorear el símbolo.</li></ul></div></div>'''))

mic = lambda x: f'<path d="M{x} 262v-44l14-16" fill="none" stroke="{TI}" stroke-width="5"/><rect x="{x+6}" y="184" width="26" height="22" rx="10" fill="{TI}"/>'
P.append(pag(f'''
<h2>La marca en la calle y en pantalla</h2>
<div style="display:grid;grid-template-columns:318px minmax(0,1fr);gap:26px;margin-bottom:26px">
<div style="background:{AM};height:450px;padding:22px;position:relative;overflow:hidden;color:{TI}">
<div style="position:absolute;right:20px;bottom:20px;width:122px">{sim(PA, AZ)}</div>
<div class="af" style="font-size:25px">Unidad Móvil</div><div class="af" style="font-size:94px;line-height:.82;margin:8px 0 14px">San<br>Martín</div>
<b style="font-size:17px;line-height:1.3;display:block">Traé un problema.<br>Llevate una tarea.</b><span style="position:absolute;left:22px;bottom:20px;font-size:13px;line-height:1.35;font-weight:600">Foro abierto<br>Entrada libre</span></div>
<div style="display:flex;flex-direction:column;gap:20px"><div style="background:{AZ};color:{PA};flex:1;padding:22px;position:relative;overflow:hidden">
<div style="display:flex;justify-content:space-between;font-size:13px"><span>La tapa del jueves</span><span>18 de marzo</span></div>
<div class="af" style="font-size:55px;line-height:.9;margin-top:20px">Se busca joven con experiencia</div><p style="margin-top:14px;font-size:15px;max-width:230px">El primer trabajo, contado por quienes lo están buscando.</p></div>
<div style="display:flex;gap:20px;align-items:center"><div style="width:118px;height:118px;border-radius:50%;background:{AZ};display:grid;place-items:center"><div style="width:52px">{sim(PA, AM)}</div></div><div style="width:118px;height:118px;border-radius:50%;background:{AM};display:grid;place-items:center"><div style="width:52px">{sim(TI, TI)}</div></div></div></div></div>
<svg viewBox="0 0 666 330" style="width:100%;display:block"><rect width="666" height="330" fill="{AZ}"/><g transform="translate(365 -50) scale(3.7)"><path d="{L}" fill="#3341DA"/><path d="{R}" fill="#4351E8"/></g>
<rect x="0" y="236" width="666" height="94" fill="#141C7C"/><path d="M96 262H570L606 330H60Z" fill="{PA}"/><path d="M60 330 96 262H570L574 270H104L74 330Z" fill="#fff"/>{mic(180)}{mic(318)}{mic(456)}
<rect x="28" y="254" width="376" height="50" fill="{AM}"/><text x="42" y="277" font-size="20" font-weight="900" style="font-stretch:62%" fill="{TI}">UNIDAD DE ACCIÓN</text><text x="42" y="295" font-size="13" font-weight="500" fill="{TI}">La propuesta de hoy la escribimos con el chat</text>
<g transform="translate(596 18) scale(.46)"><path d="{L}" fill="{PA}"/><path d="{R}" fill="{AM}"/></g><rect x="28" y="24" width="66" height="25" fill="{PA}"/><text x="61" y="42" text-anchor="middle" font-size="13" font-weight="700" fill="{TI}">En vivo</text></svg>
<p class="nota" style="margin-top:12px">Afiche de foro, tapa semanal, perfiles (principal y escuela) y gráfica en vivo. Piezas de muestra.</p>'''))

rows = [('20:00', 'Apertura', 'La tapa de la semana, presentada por quien vive el problema.', 10), ('20:10', 'Unidad Móvil', 'Los cables: informes de corresponsales desde el barrio, la fábrica o el último foro.', 20), ('20:30', 'Unidad de Concepción', 'El debate de fondo, con historia, datos y doctrina.', 35), ('21:05', 'La otra campana', 'Alguien que piensa distinto discute la idea. Sin emboscadas y con tiempo para responder.', 20), ('21:25', 'Unidad de Acción', 'La mesa y el chat redactan la propuesta en vivo.', 25), ('21:50', 'Cierre', 'Quién se hace cargo, cuándo vuelve a contarlo y dónde es el próximo foro.', 10)]
P.append(pag('''
<h2>Un problema por jueves</h2>
<p class="lead">Dos horas en vivo. Cada emisión toma un solo tema y termina con una propuesta escrita.</p>
<div style="margin-bottom:26px">''' + ''.join(f'<div style="display:grid;grid-template-columns:72px 1fr 64px;gap:16px;align-items:center;padding:0 18px;height:{44+m*1.35:.0f}px;margin-bottom:3px;{"background:var(--az);color:var(--pa)" if "Concep" in b else "background:var(--am)" if "Acción" in b else "background:#E7F0F9"}"><b style="font-size:18px">{h}</b><span><b style="font-size:17px">{b}</b><br><span style="font-size:14px;line-height:1.35;display:block">{t}</span></span><span style="text-align:right;font-size:13px">{m} min</span></div>' for h, b, t, m in rows) + '''</div>
<div class="g2"><div><h3>La mesa</h3><p>Dos conductores, una persona joven y otra con trayectoria, y una voz fija del territorio. Cada tema lo discuten alguien de menos de 35 y alguien con décadas de militancia o gestión.</p></div>
<div><h3>Dónde se ve</h3><p>En vivo por YouTube. Después, clips verticales para Instagram y TikTok, podcast y placas para WhatsApp. Una vez por mes sale completo desde un foro.</p></div></div>
<div style="border-top:2px solid var(--ti);padding-top:14px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px;font-size:13.5px;line-height:1.4">''' + ''.join(f'<div><b>{a}</b><br>{b}</div>' for a, b in [('Lunes', 'Cierran los cables'), ('Martes', 'Se elige la tapa'), ('Miércoles', 'Verificación y guion'), ('Jueves', 'Programa en vivo'), ('Viernes', 'Clips y propuesta')]) + '</div>'))

em = [('11 de marzo', '¿Qué es una Argentina de todos?', 'Presentación, a 54 años de la elección de 1973.'), ('18 de marzo', 'El primer trabajo', 'Informalidad, aplicaciones y derechos.'), None, ('1 de abril', 'Malvinas y soberanía', 'En la víspera del 2 de abril.'), ('8 de abril', 'Alquilar o irse', 'Vivienda, tierra y alquileres.'), ('15 de abril', '¿Qué hace un concejo?', 'El presupuesto municipal, explicado con un caso real.')]
def fila(e):
    if e: return f'<div style="display:grid;grid-template-columns:130px 1fr;gap:20px;padding:17px 0;border-bottom:1px solid var(--li)"><b>{e[0]}</b><div><div class="af" style="font-size:31px;line-height:1">{e[1]}</div>{e[2]}</div></div>'
    return '''<div style="margin:0 -64px;padding:30px 64px;background:var(--az);color:var(--pa)"><div style="display:grid;grid-template-columns:130px 1fr;gap:20px"><b>25 de marzo</b><div><div class="af" style="font-size:78px;line-height:.86;margin-bottom:14px">Rompa el aislamiento</div><p>A 50 años de la desaparición de Rodolfo Walsh. Una emisión especial sobre qué significa informar hoy, con la presentación pública de la red de corresponsales.</p><p style="margin:0">Es Jueves Santo: se propone grabarla antes y estrenarla ese día.</p></div></div></div>'''
P.append(pag('<h2>Las primeras seis emisiones</h2><p class="lead">Cada fecha dialoga con el calendario de la memoria y con un problema de hoy.</p><div style="border-top:2px solid var(--ti)">' + ''.join(map(fila, em)) + '</div>'))

P.append(pag('''
<h2>La red en el territorio</h2>
<p class="lead">Un problema del barrio entra como cable y sale como propuesta con responsables.</p>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:4px;margin-bottom:32px">''' + ''.join(f'<div style="padding:18px 16px;height:158px;{c}"><div class="big" style="font-size:33px;margin-bottom:9px">{a}</div>{b}</div>' for a, b, c in [('Foro', 'El barrio trae un problema concreto.', 'background:#E7F0F9'), ('Programa', 'Se debate en vivo y sale un borrador.', 'background:#E7F0F9'), ('Escuela', 'Un equipo joven lo trabaja y le pone costo.', 'background:var(--az);color:var(--pa)'), ('Propuesta', 'Se publica firmada y vuelve al barrio.', 'background:var(--am)')]) + '''</div>
<div class="g2" style="margin-bottom:28px"><div><h3>Corresponsales</h3><p>Dos por organización fundadora. Pueden ser delegadas, docentes, estudiantes o gente del club.</p><ul><li>Cada cable lleva dos fuentes o un documento.</li><li>Nadie aparece sin su consentimiento.</li><li>Si hay un error, se corrige en público.</li></ul></div>
<div><h3>Unidad Móvil: los foros</h3><p>Dos por mes, de 90 minutos y con entrada libre, en bares, clubes, universidades y sedes.</p><ol><li>Tres vecinos cuentan un problema.</li><li>Cada mesa escribe una propuesta.</li><li>La sala vota cuál llega al programa.</li><li>Queda un grupo local y fecha de regreso.</li></ol></div></div>
<div style="border-top:2px solid var(--ti);padding-top:20px"><h3>Primer recorrido sugerido</h3><div class="af" style="font-size:43px;line-height:1.02;color:var(--az);margin:8px 0 12px">San Martín, La Matanza, Quilmes, Moreno, Rosario, Córdoba, Tucumán, Mar del Plata</div><p>Se ajusta según las sedes de cada organización: uno en el conurbano y otro en el interior o en CABA, cada mes.</p></div>'''))

P.append(pag('''
<h2>Unidad Básica: escuela de cuadros</h2>
<p class="lead">Doce encuentros para jóvenes de 18 a 35 años, del 10 de abril al 26 de junio de 2027. Cada participante trabaja con una persona mentora de más experiencia.</p>
<table style="margin-bottom:22px"><tr><th style="width:190px">Eje</th><th>Qué se aprende</th></tr>
<tr><td>Doctrina e historia</td><td>El movimiento obrero, el justicialismo y sus debates actuales</td></tr>
<tr><td>Estado y presupuesto</td><td>Cómo se lee un presupuesto y quién decide cada gasto</td></tr>
<tr><td>Escribir para cambiar</td><td>El cable, el proyecto de ordenanza y el proyecto de ley</td></tr>
<tr><td>Hablar en público</td><td>Oratoria, cámara y debate con quien piensa distinto</td></tr>
<tr><td>Organizar</td><td>Foros, equipos y trabajo territorial</td></tr></table>
<p>La primera camada tiene 40 lugares, con paridad y cupo para el interior.</p>
<div style="position:absolute;left:0;right:0;bottom:0;height:458px;background:var(--az);color:var(--pa);padding:40px 64px"><div class="af" style="font-size:50px;line-height:.92;margin-bottom:16px">Las candidaturas van por fuera</div>
<p style="font-size:17px;max-width:610px">La Unidad informa, debate y forma. No elige, no lanza ni promociona candidatos: eso ocurre en los partidos, con sus propias reglas y recursos.</p>
<div class="g2" style="margin-top:20px;gap:18px 34px"><div>En el programa, los foros y la escuela no se pide el voto ni se presentan listas.</div><div>Quien se postula deja la conducción y el consejo editorial mientras dure la campaña.</div><div>El nombre, la imagen y los clips no se usan en piezas de campaña.</div><div>Las propuestas son públicas. Cualquier fuerza puede tomarlas, sin aval del programa.</div></div></div>''', 'esc'))
P[-1] = P[-1].replace('p esc', 'p').replace('<div class="pie">', '<div class="pie" style="color:#D5D8F5">').replace(f'<div class="pie" style="color:#D5D8F5"><span>{sim(AZ, AM)}', f'<div class="pie" style="color:#D5D8F5"><span>{sim(PA, AM)}')

P.append(pag('''
<h2>Quiénes la sostienen</h2>
<p class="lead">Una fundación o asociación civil es la titular: firma convenios, recibe aportes, rinde cuentas y es dueña del canal, la marca y el archivo.</p>
<table style="margin-bottom:14px"><tr><th style="width:150px">Órgano</th><th>Quiénes</th><th>Qué decide</th></tr>
<tr><td>Mesa fundadora</td><td>Una persona por organización</td><td>Línea general, presupuesto e ingreso de socios</td></tr>
<tr><td>Consejo editorial</td><td>Conducción, producción y tres representantes, al menos uno menor de 35</td><td>Tapa, temas e invitados</td></tr>
<tr><td>Producción</td><td>Estudio, redes y foros</td><td>Emisión y calendario</td></tr></table>
<p style="margin-bottom:34px">La mesa fundadora no interviene en una emisión en curso. Esa regla cuida la credibilidad del espacio.</p>
<h3 style="font-size:24px;margin-bottom:14px">Formas de participar</h3>
<div style="background:var(--az);color:var(--pa);padding:24px 26px;display:grid;grid-template-columns:190px 1fr 1fr;gap:24px;margin-bottom:4px"><div class="big">Fundadora</div><div><b>Aporta</b><br>Un monto mensual, una sede y dos corresponsales</div><div><b>Recibe</b><br>Lugar en la mesa fundadora, presencia en cada emisión y dos becas</div></div>
<div style="background:var(--am);padding:20px 26px;display:grid;grid-template-columns:190px 1fr 1fr;gap:24px;margin-bottom:4px"><div class="big" style="font-size:38px">Territorial</div><div><b>Aporta</b><br>Sede y convocatoria para foros</div><div><b>Recibe</b><br>Foro propio y presencia en ese contenido</div></div>
<div style="background:#E7F0F9;padding:18px 26px;display:grid;grid-template-columns:190px 1fr 1fr;gap:24px;margin-bottom:4px"><div class="big" style="font-size:32px">Amiga</div><div><b>Aporta</b><br>Difusión, equipos o especialistas</div><div><b>Recibe</b><br>Mención y acceso a la escuela</div></div>
<div style="background:#E7F0F9;padding:18px 26px;display:grid;grid-template-columns:190px 1fr 1fr;gap:24px"><div class="big" style="font-size:32px">Comunidad</div><div><b>Aporta</b><br>Una cuota individual y voluntaria</div><div><b>Recibe</b><br>Encuentros, votación de temas y afiches</div></div>'''))

P.append(pag('''
<h2>Presupuesto de referencia</h2>
<p class="lead">Producir y publicar el programa cuesta $3.340.000 por mes, con cuatro emisiones.</p>
<table style="margin-bottom:24px;font-size:16px"><tr><th>Concepto</th><th>Frecuencia</th><th style="text-align:right;padding-right:0">Valor</th></tr>
''' + ''.join(f'<tr><td>{a}</td><td>{b}</td><td style="text-align:right;padding-right:0">{c}</td></tr>' for a, b, c in [('Dos horas de estudio, técnica y producción', 'Por emisión', '$360.000'), ('Edición del programa', 'Por emisión', '$250.000'), ('Quince clips verticales', 'Por emisión', '$225.000')]) + '''
<tr style="background:var(--am)"><td style="padding-left:14px">Total por emisión</td><td></td><td style="text-align:right;font-weight:800">$835.000</td></tr>
<tr><td>Gráfica en vivo</td><td>Única vez</td><td style="text-align:right;padding-right:0">$300.000</td></tr><tr><td>Identidad visual y manual</td><td>Única vez</td><td style="text-align:right;padding-right:0">$350.000</td></tr></table>
<p style="margin-bottom:36px">Valores de referencia de Nexo Studios, en pesos argentinos y a confirmar al cierre. No incluyen recargo nocturno, conducción, foros, viajes, versión podcast, pauta ni impuestos.</p>
<div style="border-top:2px solid var(--ti);padding-top:24px"><div class="af" style="font-size:44px;line-height:.95;margin-bottom:14px">Cuentas claras desde el primer día</div>
<p style="font-size:16px">La ley de financiamiento de partidos políticos (26.215) limita quién puede aportar a la política partidaria. Antes de recibir fondos, un dictamen legal confirma el encuadre de cada organización, en especial el de los sindicatos.</p>
<div class="g2" style="margin-top:20px"><ul><li>Los fondos no pagan actos, piezas ni gastos de ningún candidato o partido.</li><li>Se publican los aportantes y una rendición periódica.</li></ul><ul><li>Los convenios declaran el fin institucional y excluyen el uso electoral de fondos, sedes y contenidos.</li><li>Cada organización verifica que su estatuto permita el aporte.</li></ul></div></div>'''))

import datetime as d
t0, t1 = d.date(2027, 1, 4), d.date(2027, 6, 30)
x = lambda a: (a - t0).days / (t1 - t0).days * 100
cr = [('Socios, nombre y legal', (1, 4), (1, 22), '4 al 22 de enero'), ('Identidad y equipo', (1, 18), (2, 12), '18 de enero al 12 de febrero'), ('Piloto grabado', (2, 18), None, '18 de febrero'), ('Foro cero en un bar', (2, 25), None, '25 de febrero'), ('Primera emisión', (3, 11), None, '11 de marzo'), ('Especial Walsh', (3, 25), None, '25 de marzo'), ('Gira de foros', (4, 1), (6, 30), 'Desde el 1 de abril'), ('Escuela, camada 1', (4, 10), (6, 26), '10 de abril al 26 de junio')]
def crf(r):
    a = d.date(2027, *r[1]); l = x(a); w = x(d.date(2027, *r[2])) - l if r[2] else 1.6
    col = 'var(--am)' if r[0] == 'Primera emisión' else 'var(--az)'
    return f'<div style="display:grid;grid-template-columns:225px 1fr;align-items:center;height:47px;border-bottom:1px solid var(--li)"><div style="line-height:1.25"><b>{r[0]}</b><br><span class="nota">{r[3]}</span></div><div style="position:relative;height:100%">' + ''.join(f'<i style="position:absolute;left:{x(d.date(2027, m, 1)):.1f}%;top:0;bottom:0;border-left:1px solid var(--li)"></i>' for m in range(2, 7)) + f'<i style="position:absolute;left:{l:.1f}%;width:{w:.1f}%;top:13px;height:20px;background:{col};{"outline:2px solid var(--ti)" if "am" in col else ""}"></i></div></div>'
P.append(pag('''
<h2>Nueve semanas para salir al aire</h2>
<div style="display:grid;grid-template-columns:225px 1fr;font-size:13px;color:var(--gr);border-bottom:2px solid var(--ti);height:26px"><span></span><div style="position:relative">''' + ''.join(f'<span style="position:absolute;left:{x(d.date(2027, m, 1)) if m > 1 else 0:.1f}%">{k}</span>' for m, k in enumerate(['Enero', 'Febrero', 'Marzo', 'Abril', 'Mayo', 'Junio'], 1)) + '</div></div>' + ''.join(map(crf, cr)) + '''
<div class="g2" style="margin-top:34px"><div><h3 style="font-size:22px">Metas a los 90 días</h3><ul><li>13 emisiones, sin saltear semanas</li><li>5 foros, con 60 asistentes promedio</li><li>40 participantes en la escuela y 80% de permanencia</li><li>8 propuestas publicadas, con responsable</li><li>La mitad de la audiencia, menor de 35 años</li></ul></div>
<div><h3 style="font-size:22px">Para la primera reunión</h3><ol><li>Aprobar nombre e identidad</li><li>Definir la entidad titular</li><li>Confirmar fundadoras y aporte mensual</li><li>Encargar el dictamen legal</li><li>Elegir a la dupla de conducción</li><li>Confirmar estudio, día y horario</li></ol></div></div>
<div style="margin:30px -64px 0;background:var(--am);padding:26px 64px;font-size:18px"><b>Fecha clave: 22 de enero.</b> Con socios, nombre y dictamen resueltos ese día, se llega al 11 de marzo.</div>'''))

P.append(pag(f'''<div style="position:absolute;left:-90px;bottom:-170px;width:570px">{sim('#1B27A6', AM)}</div>
<div class="af" style="position:relative;font-size:122px;line-height:.84">Traé un problema. Llevate una tarea.</div>
<div style="position:absolute;right:64px;bottom:60px;text-align:right"><b class="af" style="font-size:64px;line-height:.86">La<br>Unidad</b></div>''', 'az', False))
(A/'propuesta.html').write_text(f'<!doctype html><html lang="es"><meta charset="utf-8"><title>La Unidad · Propuesta institucional</title><style>{CSS}</style><body>{"".join(P)}</body></html>')
