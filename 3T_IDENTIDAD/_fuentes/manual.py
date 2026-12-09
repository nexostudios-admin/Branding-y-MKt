"""Compone el Manual de Marca 3T (HTML editable, A4). Exportar a PDF con render_pdf.js.

Uso: python3 manual.py  ->  ../01_MANUAL/Archivo_Editable/Manual_de_Marca_3T.html
"""
from pathlib import Path
import json
import mockups as mk

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "01_MANUAL/Archivo_Editable/Manual_de_Marca_3T.html"
L = "../../02_LOGOTIPOS"
I = "../../03_RECURSOS/Iconografia"
VERSION = "Versión 1.0 · Diciembre 2026"

pages = []
CH = {}  # capítulo -> página


def logo(name, style=""):
    return f'<img src="{L}/{name}.svg" alt="" style="display:block;{style}">'


def ico(name, color="verde", style="width:10mm"):
    return f'<img src="{I}/svg_{color}/{name}.svg" alt="" style="{style}">'


def tag(kind):
    txt = {"doc": "Documentado", "prop": "Propuesta", "pend": "Pendiente de validación"}[kind]
    return f'<span class="tag {kind}">{txt}</span>'


def page(body, chapter="", cls="", run=True, chap_id=None):
    n = len(pages) + 1
    if chap_id:
        CH[chap_id] = n
    runh = (f'<div class="run"><span><b>3T</b> · Manual de Marca</span><span>{chapter}</span></div>' if run else "")
    foot = (f'<div class="foot"><span>Cooperativa de Trabajo 3T · {VERSION}</span><span class="n">{n:02d}</span></div>' if run else "")
    pages.append(f'<section class="page {cls}">{runh}{body}{foot}</section>')


def head(kicker, title, lead=None, tags=""):
    l = f'<p class="lead" style="margin-top:4mm">{lead}</p>' if lead else ""
    tg = f'<div style="margin-top:4mm;display:flex;gap:2mm">{tags}</div>' if tags else ""
    return f'<div class="head"><div class="kicker">{kicker}</div><h1>{title}</h1>{l}{tg}</div>'


def diag(name, style=""):
    import re
    s = (ROOT / f"01_MANUAL/Archivo_Editable/diagramas/{name}.svg").read_text()
    return re.sub(r'width="\d+" height="\d+"', f'style="display:block;width:100%;height:auto;{style}"', s, count=1)


def ph(title, desc, icon="seguridad", h="64mm"):
    return (f'<div class="ph" style="height:{h}">{ico(icon, "blanco", "")}'
            f'<div class="t">{title}</div><div class="d">{desc}</div></div>').replace('<img src', '<img class="ico" src', 1)


# ============================================================ 00 PORTADA
page(f'''
<div class="cover" style="position:absolute;inset:0;background:var(--verde)">
  <div class="diag"></div><div class="diag2"></div><div class="diag3"></div><div class="band"></div>
  <div style="position:absolute;left:24mm;top:30mm">{logo("Logo_Principal_Negativo", "width:82mm")}</div>
  <div style="position:absolute;left:24mm;bottom:58mm;color:var(--blanco)">
    <div class="kicker" style="margin-bottom:6mm">Identidad corporativa</div>
    <div style="font:800 44pt/0.98 Montserrat;text-transform:uppercase">Manual<br>de marca</div>
    <div style="font:700 10pt/1.45 Montserrat;color:var(--ocre);letter-spacing:.06em;margin-top:8mm;text-transform:uppercase">Cooperativa de Trabajo<br>3T de Limpieza y Reciclado Limitada</div>
  </div>
  <div style="position:absolute;left:24mm;bottom:22mm;right:24mm;display:flex;justify-content:space-between;font:600 7.4pt Montserrat;letter-spacing:.16em;color:var(--piedra);text-transform:uppercase">
    <span>Trabajo que transforma.</span><span>{VERSION}</span></div>
</div>''', run=False, cls="dark")

# ============================================================ ÍNDICE
toc_items = [
    ("01", "Presentación", "Cooperativa, propósito, misión, visión, valores y concepto", "c1"),
    ("02", "Identidad visual", "Logotipo, construcción, variantes, isotipo y fondos", "c2"),
    ("03", "Sistema cromático", "Paleta, códigos, proporciones y combinaciones", "c3"),
    ("04", "Tipografía", "Montserrat, Inter, pesos y jerarquías", "c4"),
    ("05", "Sistema gráfico", "Iconografía, geometría, retícula y fotografía", "c5"),
    ("06", "Identidad aplicada", "Indumentaria, vehículos, señalética y papelería", "c6"),
    ("07", "Comunicación", "Tono de voz y mensajes por público", "c7"),
    ("08", "Usos incorrectos", "Lo que nunca debe hacerse con la marca", "c8"),
    ("09", "Ecosistema digital", "Redes, plantillas, presentaciones y web", "c9"),
    ("10", "Cierre", "Reglas esenciales, archivos maestros y pendientes", "c10"),
]
TOC_PLACEHOLDER = "<!--TOC-->"
page(f'''
{head("Contenido", "Índice")}
<div class="toc">{TOC_PLACEHOLDER}</div>
<div class="hr" style="margin-top:12mm"></div>
<div class="grid g12" style="gap:10mm">
  <div><h3>Cómo leer este manual</h3><p class="small muted">Cada página distingue el origen de la información. La cooperativa debe revisar los contenidos marcados antes de imprimir o publicar.</p></div>
  <div style="display:grid;gap:3mm">
    <div style="display:flex;gap:4mm;align-items:center">{tag("doc")}<span class="small">Dato legal o institucional provisto por la cooperativa (a verificar contra el acta original).</span></div>
    <div style="display:flex;gap:4mm;align-items:center">{tag("prop")}<span class="small">Redacción o aplicación propuesta por el equipo de diseño. Requiere aprobación.</span></div>
    <div style="display:flex;gap:4mm;align-items:center">{tag("pend")}<span class="small">Información faltante que la cooperativa debe completar o confirmar.</span></div>
  </div>
</div>''', "Índice")

# ============================================================ 01 PRESENTACIÓN
page(f'''
{head("01 · Presentación", "Una marca para<br>presentarse <em>en serio.</em>",
      "Este manual reúne las reglas para que 3T se vea y se exprese igual en un uniforme, un vehículo, una propuesta para un municipio o una publicación en redes.")}
<div class="grid g2" style="gap:10mm">
  <div>
    <h3>Para qué sirve</h3>
    <p>La identidad visual es una herramienta de trabajo. Ordena cómo se usa el logotipo, los colores y la tipografía, y evita que cada pieza se resuelva de manera distinta. La consistencia construye confianza: un organismo público o una empresa evalúa también cómo se presenta quien le ofrece un servicio.</p>
    <p>El manual está pensado para asociados y asociadas, proveedores de impresión, diseñadores y cualquier persona que produzca piezas en nombre de la cooperativa.</p>
  </div>
  <div>
    <h3>Qué contiene</h3>
    <ul class="list small">
      <li>Fundamentos de la marca: concepto, propósito y valores (en propuesta).</li>
      <li>El sistema visual completo: logotipo, color, tipografía y recursos gráficos.</li>
      <li>Aplicaciones propuestas en indumentaria, vehículos, señalética y papelería.</li>
      <li>Criterios de comunicación para cada público.</li>
      <li>Archivos maestros y reglas de implementación.</li>
    </ul>
    <div class="box" style="margin-top:6mm"><p class="small"><b>Importante.</b> Las aplicaciones y fotografías de este manual son propuestas de diseño. No representan elementos, obras ni equipamiento existentes de la cooperativa.</p></div>
  </div>
</div>
<div style="position:absolute;left:var(--m);right:var(--m);bottom:24mm" class="quote">“3T no es solo un nombre: es la forma en que la cooperativa quiere ser reconocida en el territorio.”</div>
''', "01 · Presentación", chap_id="c1")

objeto = [
    ("construccion", "Construcción", "Construcción, reparación y mantenimiento de obras públicas y privadas."),
    ("pintura", "Oficios", "Albañilería, pintura, electricidad, herrería, carpintería, plomería e instalaciones."),
    ("produccion", "Fabricación", "Fabricación de elementos para la construcción."),
    ("vial", "Vial", "Señalización, bacheo y mantenimiento vial."),
    ("espacios-verdes", "Espacios verdes", "Creación y mantenimiento de espacios verdes, zanjeo, desmalezamiento y parquización."),
    ("capacitacion", "Capacitación", "Capacitación teórica y práctica."),
]
page(f'''
{head("01 · Presentación", "La cooperativa", None, tag("doc") + tag("pend"))}
<div class="grid g2" style="gap:9mm">
  <div>
    <table class="data">
      <tr><th colspan="2">Datos institucionales</th></tr>
      <tr><td>Denominación</td><td>Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada</td></tr>
      <tr><td>Matrícula INAES</td><td>66345</td></tr>
      <tr><td>Acta de inscripción</td><td>53290</td></tr>
      <tr><td>Resolución</td><td>RESFC-2023-232-APN-DI#INAES</td></tr>
      <tr><td>Constitución</td><td>28 de octubre de 2022</td></tr>
      <tr><td>Contacto institucional</td><td>Juan Pablo Cucci, secretario · +54 9 11 6381-1773</td></tr>
      <tr><td>Forma jurídica</td><td>Cooperativa de trabajo (trabajo asociado)</td></tr>
    </table>
    <p class="note" style="margin-top:4mm">Datos transcriptos de la información provista. El acta constitutiva no fue adjuntada a este trabajo: verificar cada dato contra la documentación original antes de su publicación.</p>
  </div>
  <div>
    <h3>Objeto social (síntesis)</h3>
    <div style="display:grid;gap:3.2mm">
      {"".join(f'<div style="display:grid;grid-template-columns:11mm 1fr;gap:3mm;align-items:start">{ico(i, "verde", "width:8mm")}<div><b class="mono" style="color:var(--verde);font-size:8.4pt;text-transform:uppercase">{n}</b><div class="small">{d}</div></div></div>' for i, n, d in objeto)}
    </div>
    <div class="box" style="margin-top:5mm;border-left:1.2mm solid var(--ocre)"><p class="small"><b>Limpieza y reciclado.</b> Forman parte de la denominación, pero el alcance de las prestaciones efectivamente operativas en esas áreas debe ser confirmado por la cooperativa antes de comunicarlas como servicio.</p></div>
  </div>
</div>''', "01 · Presentación")

page(f'''
{head("01 · Presentación", "Propósito,<br>misión y visión", "Redacciones propuestas para revisar y aprobar en asamblea o por el consejo de administración.", tag("prop"))}
<div class="grid" style="gap:7mm">
  <div class="card v" style="padding:9mm"><h3>Propósito</h3><p style="font:700 16pt/1.3 Montserrat">Transformar los espacios donde vivimos y trabajamos a través del trabajo colectivo, organizado y responsable.</p></div>
  <div class="grid g2">
    <div class="card"><h3>Misión</h3><p>Brindar soluciones en construcción, mantenimiento, infraestructura y cuidado de espacios verdes con calidad, cumplimiento y compromiso social, generando trabajo digno y autogestionado para nuestras asociadas y asociados.</p></div>
    <div class="card"><h3>Visión</h3><p>Ser una cooperativa de referencia en La Matanza y el conurbano bonaerense por su capacidad de ejecución, su transparencia y su aporte al desarrollo del territorio.</p></div>
  </div>
  <div class="grid g3">
    <div class="box"><h3>Para municipios</h3><p class="small">Un actor local organizado, con figura legal y capacidad de articular trabajo y desarrollo territorial.</p></div>
    <div class="box"><h3>Para empresas</h3><p class="small">Un proveedor formal, con interlocución clara y foco en el cumplimiento.</p></div>
    <div class="box"><h3>Para la comunidad</h3><p class="small">Trabajo cercano, que mejora los espacios compartidos del barrio.</p></div>
  </div>
</div>''', "01 · Presentación")

valores = [("trabajo-asociado", "Trabajo colectivo", "Las decisiones y los resultados se construyen entre todos."),
           ("compromiso", "Compromiso", "Cumplimos lo que acordamos, en tiempo y forma."),
           ("seguridad", "Responsabilidad", "Cuidamos a las personas, los espacios y los recursos."),
           ("mantenimiento", "Profesionalismo", "Hacemos bien el trabajo y lo mejoramos con formación."),
           ("documentacion", "Transparencia", "Información clara para asociados, clientes y organismos."),
           ("territorio", "Arraigo territorial", "Trabajamos donde vivimos y para quienes viven ahí.")]
page(f'''
{head("01 · Presentación", "Concepto de marca", None, tag("prop"))}
<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin-bottom:8mm">
  {"".join(f'<div style="background:{bg};color:{fg};padding:7mm 6mm;height:58mm;display:flex;flex-direction:column;justify-content:space-between"><div style="font:800 38pt/1 Montserrat;color:var(--ocre)">T</div><div><div style="font:800 13pt Montserrat;text-transform:uppercase">{n}</div><div class="small" style="margin-top:1.5mm;opacity:.85">{d}</div></div></div>' for n, d, bg, fg in [("Trabajo", "Esfuerzo colectivo, oficio y compromiso con cada tarea.", "var(--verde)", "var(--blanco)"), ("Transformación", "Mejorar espacios y construir futuro con cada intervención.", "var(--grafito)", "var(--blanco)"), ("Territorio", "Pertenencia, comunidad y desarrollo local.", "#fff", "var(--verde)")])}
</div>
<p class="small muted" style="margin-bottom:6mm">Trabajo · Transformación · Territorio es una <b>interpretación creativa</b> de la sigla 3T para la comunicación de la marca. No constituye una definición legal de la denominación.</p>
<div class="grid g2" style="gap:10mm;align-items:start">
  <div><h3>Claim</h3><div style="font:800 24pt/1.05 Montserrat;color:var(--verde);text-transform:uppercase">Trabajo que<br><span style="color:var(--ocre)">transforma.</span></div>
    <p class="small" style="margin-top:4mm">Sintetiza la promesa de la marca: el trabajo como herramienta concreta de cambio. Se escribe siempre en mayúsculas en piezas gráficas y con punto final.</p></div>
  <div><h3>Valores propuestos</h3>
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:3mm 5mm">
    {"".join(f'<div style="display:flex;gap:2.5mm">{ico(i, "verde", "width:6.5mm;flex:none")}<div><b class="mono" style="color:var(--verde);font-size:7.8pt;text-transform:uppercase">{n}</b><div style="font-size:7.4pt;line-height:1.35">{d}</div></div></div>' for i, n, d in valores)}
    </div></div>
</div>''', "01 · Presentación")

# ============================================================ 02 IDENTIDAD VISUAL
page(f'''
{head("02 · Identidad visual", "Logotipo principal", "Un identificador tipográfico, contundente y legible. El 3 en verde profundo aporta solidez; la T en ocre, la energía del trabajo.")}
<div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:120mm">{logo("Logo_Principal", "width:92mm")}</div>
<div class="grid g3" style="margin-top:7mm">
  <div><h3>El signo 3T</h3><p class="small">Construido sobre Montserrat ExtraBold y ajustado ópticamente: el 3 de remate plano y la T se aproximan hasta formar un bloque único.</p></div>
  <div><h3>Descriptor</h3><p class="small">“Cooperativa de Trabajo” en Montserrat Medium, justificado al ancho del signo. Declara la naturaleza de la organización.</p></div>
  <div><h3>Archivo maestro</h3><p class="small mono" style="font-size:7.6pt">02_LOGOTIPOS/Logo_Principal.svg</p><p class="small">Usar siempre el archivo original; nunca recomponer el logo con tipografía.</p></div>
</div>
<p class="note" style="margin-top:6mm">Reconstrucción vectorial realizada a partir de las imágenes de referencia de la dirección visual. El archivo final requiere aprobación formal de la cooperativa antes de su producción.</p>
''', "02 · Identidad visual", chap_id="c2")

page(f'''
{head("02 · Identidad visual", "Construcción", "El logotipo se modula a partir de <b>x</b>, una cuarta parte de la altura del signo 3T. Todas las relaciones internas se expresan en x.")}
<div class="panel" style="background:#fff;border:.3mm solid var(--arena);padding:6mm">
  <div style="width:150mm">{diag("construccion")}</div>
</div>
<div class="grid g4" style="margin-top:7mm">
  <div class="box"><h3>Altura 3T</h3><p class="small">4x. Es la referencia de todo el sistema.</p></div>
  <div class="box"><h3>Separación</h3><p class="small">El 3 y la T se separan 0,14x. No modificar el interletrado.</p></div>
  <div class="box"><h3>Descriptor</h3><p class="small">Dos líneas justificadas al ancho exacto del signo.</p></div>
  <div class="box"><h3>Ángulos</h3><p class="small">30° y 60°, derivados del hexágono del isotipo, rigen los recursos diagonales.</p></div>
</div>''', "02 · Identidad visual")

minis = [("Logo_Principal", "Principal", "25 mm", "120 px", "30mm"), ("Logo_Horizontal_Sin_Claim", "Horizontal", "35 mm", "160 px", "42mm"),
         ("Logo_Reducido", "Reducido", "10 mm", "32 px", "18mm"), ("Isotipo", "Isotipo", "12 mm", "40 px", "18mm")]
page(f'''
{head("02 · Identidad visual", "Área de seguridad<br>y tamaño mínimo")}
<div class="grid g12" style="gap:8mm;align-items:center">
  <div><h3>Área de protección</h3><p>Alrededor del logotipo se reserva un espacio libre equivalente a <b>1x</b> en todos los lados. Ningún texto, imagen o borde puede invadir esa zona.</p><p class="small muted">En piezas de gran formato (cartelería, vehículos) se recomienda ampliar el margen a 2x.</p></div>
  <div class="panel" style="background:#fff;border:.3mm solid var(--arena);padding:4mm">{diag("area_seguridad")}</div>
</div>
<div class="hr"></div>
<h3>Tamaños mínimos de reproducción</h3>
<div class="grid g4" style="margin-top:4mm">
  {"".join(f'<div class="box" style="display:flex;flex-direction:column;justify-content:space-between;height:52mm"><div style="height:24mm;display:flex;align-items:center">{logo(n, "width:" + w)}</div><div><b class="mono" style="color:var(--verde);text-transform:uppercase;font-size:8pt">{t}</b><div class="small">Impreso: {mm}<br>Pantalla: {px}</div></div></div>' for n, t, mm, px, w in minis)}
</div>
<p class="small muted" style="margin-top:5mm">Debajo de estos tamaños el descriptor pierde legibilidad: usar el logo reducido o el isotipo.</p>
''', "02 · Identidad visual")

page(f'''
{head("02 · Identidad visual", "Variantes del logotipo", "Cada variante responde a un formato. Elegir según el espacio disponible, nunca deformar.")}
<div class="grid g2" style="gap:5mm">
  <div><div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:52mm">{logo("Logo_Horizontal", "width:72mm")}</div>
    <div class="cap">Horizontal · espacios apaisados, encabezados, web, vehículos</div></div>
  <div><div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:52mm">{logo("Logo_Vertical", "width:56mm")}</div>
    <div class="cap">Vertical · piezas centradas, portadas, cartelería</div></div>
  <div><div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:62mm">{logo("Logo_Institucional", "width:66mm")}</div>
    <div class="cap">Institucional · documentos formales y presentaciones a organismos</div></div>
  <div><div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:62mm">{logo("Logo_Reducido", "width:42mm")}</div>
    <div class="cap">Reducido · tamaños chicos, bordados, sellos</div></div>
</div>
<div class="grid g2" style="margin-top:6mm">
  <div class="box"><h3>Con o sin claim</h3><p class="small">La versión horizontal se ofrece con y sin el claim. Usar la versión sin claim cuando el mensaje “Trabajo que transforma.” ya aparece en la pieza.</p></div>
  <div class="box"><h3>Denominación legal</h3><p class="small">La versión institucional incorpora “3T de Limpieza y Reciclado Limitada”. Es la indicada para notas, contratos y documentación oficial.</p></div>
</div>''', "02 · Identidad visual")

page(f'''
{head("02 · Identidad visual", "Isotipo", "Un hexágono abierto que se lee como cubierta, muro y territorio. Dos franjas en ocre evocan la obra y el trabajo en curso. Contiene al signo 3T.")}
<div class="grid g12" style="gap:8mm">
  <div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:88mm">{logo("Isotipo", "width:56mm")}</div>
  <div style="display:grid;gap:4mm;align-content:start">
    <div class="box"><h3>Lectura</h3><p class="small"><b>Techo:</b> los espacios que se construyen y cuidan. <b>Muros abiertos:</b> una organización que se abre a la comunidad. <b>Franjas:</b> el trabajo en marcha, la señalización de obra.</p></div>
    <div class="box"><h3>Geometría</h3><p class="small">Hexágono regular de punta superior. Las franjas son paralelas a la arista inferior derecha (30°).</p></div>
    <div class="box"><h3>Cuándo usarlo</h3><p class="small">Avatar alternativo, sellos, credenciales, señalética, bordados y elementos donde la marca ya está identificada.</p></div>
  </div>
</div>
<h3 style="margin-top:8mm">Versiones del isotipo</h3>
<div class="grid g4" style="margin-top:3mm">
  <div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:42mm">{logo("Isotipo", "width:28mm")}</div>
  <div class="panel" style="background:var(--verde);height:42mm">{logo("Isotipo_Negativo", "width:28mm")}</div>
  <div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:42mm">{logo("Isotipo_Sello_Ocre", "width:30mm")}</div>
  <div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:42mm">{logo("Isotipo_Mono_Negro", "width:28mm")}</div>
</div>''', "02 · Identidad visual")

page(f'''
{head("02 · Identidad visual", "Versiones monocromáticas<br>y negativas")}
<div class="grid g3" style="gap:5mm">
  <div><div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:58mm">{logo("Logo_Principal", "width:40mm")}</div><div class="cap">Color · fondos claros</div></div>
  <div><div class="panel" style="background:var(--verde);height:58mm">{logo("Logo_Principal_Negativo", "width:40mm")}</div><div class="cap">Negativa · fondos oscuros</div></div>
  <div><div class="panel" style="background:var(--grafito);height:58mm">{logo("Logo_Principal_Negativo", "width:40mm")}</div><div class="cap">Negativa · sobre grafito</div></div>
  <div><div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:58mm">{logo("Logo_Principal_Mono_Verde", "width:40mm")}</div><div class="cap">Monocromática verde · una tinta</div></div>
  <div><div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:58mm">{logo("Logo_Principal_Mono_Negro", "width:40mm")}</div><div class="cap">Negro · fax, sellos, fotocopias</div></div>
  <div><div class="panel" style="background:#111;height:58mm">{logo("Logo_Principal_Mono_Blanco", "width:40mm")}</div><div class="cap">Blanco · grabados, calados, vinilo</div></div>
</div>
<div class="grid g2" style="margin-top:7mm">
  <div class="box"><h3>Regla de color</h3><p class="small">En la versión a color el 3 adopta el color del texto (verde sobre claro, blanco cálido sobre oscuro) y la T se mantiene siempre en ocre.</p></div>
  <div class="box"><h3>Una tinta</h3><p class="small">Cuando la técnica no permite dos colores (bordado económico, serigrafía, grabado láser) se usa la versión monocromática completa. Nunca se elimina la T.</p></div>
</div>''', "02 · Identidad visual")

page(f'''
{head("02 · Identidad visual", "Aplicación sobre fondos")}
<div class="grid g3" style="gap:5mm">
  <div><div class="panel" style="background:var(--blanco);border:.3mm solid var(--arena);height:44mm">{logo("Logo_Horizontal_Sin_Claim", "width:46mm")}</div><div class="ok">Blanco cálido: fondo preferido.</div></div>
  <div><div class="panel" style="background:#fff;border:.3mm solid var(--arena);height:44mm">{logo("Logo_Horizontal_Sin_Claim", "width:46mm")}</div><div class="ok">Blanco puro.</div></div>
  <div><div class="panel" style="background:var(--verde);height:44mm">{logo("Logo_Horizontal_Negativo_Sin_Claim", "width:46mm")}</div><div class="ok">Verde profundo: fondo institucional.</div></div>
  <div><div class="panel" style="background:var(--grafito);height:44mm">{logo("Logo_Horizontal_Negativo_Sin_Claim", "width:46mm")}</div><div class="ok">Grafito.</div></div>
  <div><div class="panel" style="background:var(--ocre);height:44mm">{logo("Logo_Horizontal_Mono_Verde", "width:46mm")}</div><div class="ok">Ocre: solo versión monocromática verde.</div></div>
  <div><div class="panel ph" style="height:44mm;justify-content:center;align-items:center">{logo("Logo_Horizontal_Negativo_Sin_Claim", "width:46mm;position:relative")}</div><div class="ok">Fotografía oscura o con velo verde al 70 %.</div></div>
</div>
<div class="hr"></div>
<div class="grid g3" style="gap:5mm">
  <div><div class="bad" style="background:var(--ocre)">{logo("Logo_Horizontal_Sin_Claim", "width:46mm")}</div><div class="x">Versión color sobre ocre: la T desaparece.</div></div>
  <div><div class="bad" style="background:#7E8A6A">{logo("Logo_Horizontal_Sin_Claim", "width:46mm")}</div><div class="x">Fondos de valor medio sin contraste suficiente.</div></div>
  <div><div class="bad" style="background:repeating-linear-gradient(45deg,#C9C3B0 0 4mm,#7D8780 4mm 8mm)">{logo("Logo_Horizontal_Sin_Claim", "width:46mm")}</div><div class="x">Fondos con texturas o fotos recargadas.</div></div>
</div>''', "02 · Identidad visual")

# ============================================================ 03 COLOR
pal = json.loads((ROOT / "03_RECURSOS/Paleta/paleta.json").read_text())["paleta"]
def swatch(p, h="70mm"):
    dark = p["token"] in ("verde", "grafito", "verde-medio")
    fg = "var(--blanco)" if dark else "var(--verde)"
    border = "" if dark or p["token"] == "ocre" else "border:.3mm solid var(--arena);"
    return (f'<div class="sw" style="background:{p["hex"]};color:{fg};height:{h};{border}"><div><div class="nm">{p["nombre"]}</div>'
            f'<div class="small" style="opacity:.85;margin-top:1.5mm">{p["uso"]}</div></div><div class="codes">'
            f'<b>HEX</b>{p["hex"]}<br><b>RGB</b>{", ".join(map(str, p["rgb"]))}<br><b>CMYK</b>{" / ".join(map(str, p["cmyk_aprox"]))}</div></div>')

page(f'''
{head("03 · Sistema cromático", "Paleta principal", "Cuatro colores definen la marca. Verde y ocre la identifican; grafito y blanco cálido la ordenan.")}
<div class="grid g2" style="gap:5mm">{"".join(swatch(p, "78mm") for p in pal[:4])}</div>
<p class="note" style="margin-top:5mm">CMYK: conversión aproximada. Antes de imprimir, solicitar prueba de color y equivalencia Pantone al proveedor. Para vinilos y pinturas, validar con muestra física.</p>
''', "03 · Sistema cromático", chap_id="c3")

page(f'''
{head("03 · Sistema cromático", "Paleta secundaria<br>y proporciones")}
<div class="grid g4" style="gap:4mm">{"".join(swatch(p, "62mm") for p in pal[4:])}</div>
<p class="small muted" style="margin-top:3mm">La paleta secundaria es de apoyo: fondos alternos, bordes, estados de interfaz y textos auxiliares. Nunca reemplaza a la principal.</p>
<div class="hr"></div>
<h3>Proporción de uso recomendada</h3>
<div style="display:flex;height:22mm;margin-top:4mm">
  <div style="flex:55;background:var(--blanco);border:.3mm solid var(--arena);display:flex;align-items:end;padding:2mm"><span class="mono small">55 % Blanco cálido</span></div>
  <div style="flex:25;background:var(--verde);color:var(--blanco);display:flex;align-items:end;padding:2mm"><span class="mono small">25 % Verde</span></div>
  <div style="flex:12;background:var(--grafito);color:var(--blanco);display:flex;align-items:end;padding:2mm"><span class="mono small">12 %</span></div>
  <div style="flex:8;background:var(--ocre);display:flex;align-items:end;padding:2mm"><span class="mono small">8 %</span></div>
</div>
<p class="small" style="margin-top:4mm">El ocre funciona como acento: botones, líneas de énfasis, palabras clave. Usado en exceso pierde fuerza y se asocia a señalización de riesgo.</p>
''', "03 · Sistema cromático")

combos = [("#F2F1EB", "#172B27", "13,2 : 1", True, "Texto blanco cálido sobre verde"),
          ("#D6A642", "#172B27", "6,7 : 1", True, "Ocre sobre verde"),
          ("#172B27", "#D6A642", "6,7 : 1", True, "Verde sobre ocre (botones)"),
          ("#30383A", "#F2F1EB", "10,6 : 1", True, "Grafito sobre blanco cálido"),
          ("#D6A642", "#30383A", "5,4 : 1", True, "Ocre sobre grafito"),
          ("#8B9391", "#172B27", "4,7 : 1", True, "Piedra sobre verde (textos auxiliares)"),
          ("#D6A642", "#F2F1EB", "2,0 : 1", False, "Ocre sobre blanco cálido para texto"),
          ("#FFFFFF", "#D6A642", "2,2 : 1", False, "Blanco sobre ocre"),
          ("#30383A", "#172B27", "1,2 : 1", False, "Grafito sobre verde")]
page(f'''
{head("03 · Sistema cromático", "Combinaciones", "Verificadas según contraste WCAG 2.2. El mínimo para texto de lectura es 4,5 : 1.")}
<div class="grid g3" style="gap:5mm">
{"".join(f'<div><div class="{"" if ok else "bad"}" style="background:{bg};height:34mm;display:flex;align-items:center;justify-content:center;{"border:.3mm solid var(--arena)" if bg in ("#F2F1EB","#FFFFFF") else ""}"><span style="font:800 15pt Montserrat;color:{fg};position:relative;z-index:1">Trabajo</span></div><div class="{"ok" if ok else "x"}">{d} · <b>{r}</b></div></div>' for fg, bg, r, ok, d in combos)}
</div>
<div class="box" style="margin-top:7mm"><p class="small"><b>Regla práctica:</b> el ocre se usa como texto solo sobre verde o grafito. Sobre fondos claros, el ocre aparece únicamente en elementos gráficos (barras, íconos grandes, la T del logo) o como fondo de botones con texto verde.</p></div>
''', "03 · Sistema cromático")

# ============================================================ 04 TIPOGRAFÍA
page(f'''
{head("04 · Tipografía", "Montserrat", "Tipografía principal. Geométrica, de raíz urbana y gran presencia en mayúsculas. Licencia libre (SIL Open Font License).")}
<div style="font:800 120pt/0.9 Montserrat;color:var(--verde);letter-spacing:-.02em">Aa<span style="color:var(--ocre)">3T</span></div>
<div style="font:500 13pt/1.5 Montserrat;color:var(--grafito);margin-top:6mm;letter-spacing:.02em">ABCDEFGHIJKLMNÑOPQRSTUVWXYZ<br>abcdefghijklmnñopqrstuvwxyz<br>0123456789 ¿?¡! áéíóú (&amp;) @ # %</div>
<div class="hr"></div>
<div class="grid g4">
  {"".join(f'<div><div style="font:{w} 22pt Montserrat;color:var(--verde)">Obra</div><b class="mono small" style="color:var(--verde);text-transform:uppercase">{n}</b><div class="small muted">{u}</div></div>' for w, n, u in [(700, "Bold", "Titulares"), (600, "SemiBold", "Subtítulos"), (500, "Medium", "Navegación, datos técnicos, etiquetas"), (400, "Regular", "Textos breves")])}
</div>
<div class="grid g2" style="margin-top:8mm;gap:5mm">
  <div style="background:var(--verde);padding:8mm;height:54mm;display:flex;flex-direction:column;justify-content:space-between"><div class="kicker" style="margin:0">3T Infraestructura</div><div style="font:800 21pt/1.02 Montserrat;color:var(--blanco);text-transform:uppercase">Mantenimiento<br><span style="color:var(--ocre)">vial y bacheo</span></div></div>
  <div style="background:#fff;border:.3mm solid var(--arena);padding:8mm;height:54mm;display:flex;flex-direction:column;justify-content:space-between"><div style="font:600 7.6pt Montserrat;letter-spacing:.18em;color:var(--piedra)">MATRÍCULA INAES 66345</div><div style="font:700 15pt/1.2 Montserrat;color:var(--verde)">Mayúsculas para titulares breves; mayúsculas y minúsculas para títulos largos.</div></div>
</div>
<p class="small muted" style="margin-top:6mm">ExtraBold (800) se reserva para titulares de gran tamaño y portadas. Descarga oficial: fonts.google.com/specimen/Montserrat · Archivo incluido en 03_RECURSOS/Tipografias.</p>
''', "04 · Tipografía", chap_id="c4")

escala = [("H1 · Titular", "800 30pt/1.05 Montserrat", "TRABAJO QUE TRANSFORMA.", "Montserrat ExtraBold · 30–40 pt / 48–64 px · mayúsculas"),
          ("H2 · Sección", "700 18pt/1.2 Montserrat", "Soluciones para el territorio", "Montserrat Bold · 18–22 pt / 28–36 px"),
          ("H3 · Subtítulo", "600 11pt/1.3 Montserrat", "Mantenimiento de espacios verdes", "Montserrat SemiBold · 11–13 pt / 18–22 px"),
          ("Etiqueta", "700 7.6pt Montserrat", "<span style='letter-spacing:.2em'>ÁREA DE TRABAJO</span>", "Montserrat Bold · 7–8 pt / 12–13 px · interletrado +20 %"),
          ("Cuerpo", "400 10pt/1.55 Inter", "Somos una cooperativa de trabajo orientada al desarrollo de soluciones para la construcción y el cuidado de los espacios.", "Inter Regular · 9–11 pt / 16–18 px · interlineado 150 %"),
          ("Nota", "400 8pt/1.45 Inter", "Imágenes ilustrativas. No corresponden a obras realizadas.", "Inter Regular · 7,5–8 pt / 13–14 px")]
page(f'''
{head("04 · Tipografía", "Inter y jerarquías", "Inter es la tipografía secundaria: textos extensos, formularios e interfaces. Diseñada para leerse bien en pantalla y en cuerpos chicos.")}
<div style="display:flex;gap:10mm;align-items:end;margin-bottom:6mm">
  <div style="font:600 64pt/0.9 Inter;color:var(--verde)">Aa</div>
  <div class="small">Pesos: Regular 400 · Medium 500 · SemiBold 600<br>Descarga oficial: fonts.google.com/specimen/Inter<br>Licencia SIL Open Font License</div>
</div>
<table class="data">
<tr><th>Nivel</th><th>Ejemplo</th><th style="width:52mm">Especificación (impreso / web)</th></tr>
{"".join(f'<tr><td>{n}</td><td style="font:{f};color:var(--verde)">{e}</td><td class="small muted">{s}</td></tr>' for n, f, e, s in escala)}
</table>
<div class="grid g2" style="margin-top:6mm">
  <div class="box"><h3>Tipografía de sistema</h3><p class="small">Si Montserrat o Inter no están disponibles (correo, documentos compartidos), usar Arial. Nunca sustituir por tipografías decorativas.</p></div>
  <div class="box"><h3>Alineación</h3><p class="small">Textos alineados a la izquierda. Evitar justificado en párrafos y centrados extensos.</p></div>
  <div class="box"><h3>Impreso</h3><p class="small">Cuerpo mínimo 8 pt. En cartelería, el titular debe leerse a la distancia prevista: 2,5 cm de altura por cada 10 m.</p></div>
  <div class="box"><h3>Digital</h3><p class="small">Cuerpo base 16–17 px, interlineado 1,6, líneas de 60–75 caracteres. Fuentes servidas desde el propio sitio.</p></div>
</div>''', "04 · Tipografía")

# ============================================================ 05 SISTEMA GRÁFICO
icons = [("construccion", "Construcción"), ("vial", "Vial"), ("infraestructura", "Infraestructura"), ("senalizacion", "Señalización"), ("espacios-verdes", "Espacios verdes"), ("parquizacion", "Parquización"),
         ("zanjeo", "Zanjeo"), ("reciclado", "Reciclado"), ("produccion", "Producción"), ("capacitacion", "Capacitación"), ("cooperativismo", "Cooperativismo"), ("trabajo-asociado", "Trabajo asociado"),
         ("compromiso", "Compromiso"), ("seguridad", "Seguridad"), ("territorio", "Territorio"), ("pintura", "Pintura"), ("electricidad", "Electricidad"), ("plomeria", "Plomería")]
page(f'''
{head("05 · Sistema gráfico", "Iconografía", "Íconos lineales, de trazo uniforme y esquinas redondeadas. Basados en la familia Lucide (licencia ISC), recoloreados con la paleta.")}
<div class="icons">{"".join(f'<figure>{ico(i)}<figcaption>{n}</figcaption></figure>' for i, n in icons)}</div>
<div class="grid g3" style="margin-top:7mm">
  <div class="box"><h3>Trazo</h3><p class="small">1,6 px sobre retícula de 24 px. Mantener el mismo grosor en todo el set.</p></div>
  <div class="box"><h3>Color</h3><p class="small">Verde sobre claro, blanco cálido u ocre sobre oscuro. Sin rellenos ni degradés.</p></div>
  <div class="box"><h3>Archivos</h3><p class="small mono" style="font-size:7.4pt">03_RECURSOS/Iconografia/svg_verde · svg_ocre · svg_blanco</p></div>
</div>
<h3 style="margin-top:8mm">Aplicación sobre verde</h3>
<div style="background:var(--verde);display:grid;grid-template-columns:repeat(5,1fr);margin-top:3mm">
{"".join(f'<div style="padding:7mm 4mm;border-right:.3mm solid rgba(242,241,235,.12);text-align:center">{ico(i, "ocre", "width:12mm")}<div style="font:700 6.8pt Montserrat;letter-spacing:.1em;color:var(--blanco);margin-top:3mm;text-transform:uppercase">{n}</div></div>' for i, n in [("construccion","Construcción"),("vial","Infraestructura"),("espacios-verdes","Espacios verdes"),("reciclado","Producción y reciclado"),("capacitacion","Capacitación")])}
</div>''', "05 · Sistema gráfico", chap_id="c5")

page(f'''
{head("05 · Sistema gráfico", "Recursos geométricos", "Elementos derivados del isotipo que dan ritmo a las piezas sin competir con el logotipo.")}
<div class="grid g2" style="gap:6mm">
  <div><div style="height:76mm;background:var(--verde);position:relative;overflow:hidden">
      <div style="position:absolute;right:-20mm;top:0;bottom:0;width:70mm;background:var(--verde-medio);transform:skewX(-30deg)"></div>
      <div style="position:absolute;right:30mm;top:0;bottom:0;width:6mm;background:var(--ocre);transform:skewX(-30deg)"></div></div>
    <h3 style="margin-top:3mm">Corte diagonal</h3><p class="small">Planos inclinados a 60° que dividen la composición. Remiten al avance y la transformación.</p></div>
  <div><div style="height:76mm;background:#fff;border:.3mm solid var(--arena);display:flex;align-items:center;justify-content:center;gap:0">
      <svg viewBox="0 0 200 100" width="70%"><path d="M30,80 L120,28" stroke="#D6A642" stroke-width="12"/><path d="M60,92 L150,40" stroke="#D6A642" stroke-width="12"/></svg></div>
    <h3 style="margin-top:3mm">Franjas de obra</h3><p class="small">Dos franjas paralelas a 30°, tomadas del isotipo. Para separadores, esquinas y vehículos.</p></div>
  <div><div style="height:76mm;background:var(--verde)"><svg width="100%" height="100%"><defs><pattern id="hx" width="34.64" height="60" patternUnits="userSpaceOnUse"><path d="M17.32,0 L34.64,10 L34.64,30 L17.32,40 L0,30 L0,10 Z M17.32,40 L17.32,60" stroke="#D6A642" stroke-opacity=".28" fill="none" stroke-width="1.2"/></pattern></defs><rect width="100%" height="100%" fill="url(#hx)"/></svg></div>
    <h3 style="margin-top:3mm">Trama hexagonal</h3><p class="small">Textura de fondo a baja opacidad (20–30 %). Solo sobre verde o grafito.</p></div>
  <div><div style="height:76mm;background:#fff;border:.3mm solid var(--arena);padding:14mm 12mm">
      <div class="kicker">Etiqueta de sección</div><div style="font:800 18pt/1.1 Montserrat;color:var(--verde)">Titular con<br>línea de acento</div><div class="rule"></div></div>
    <h3 style="margin-top:3mm">Línea de acento</h3><p class="small">Barra ocre de 8–12 mm acompañando etiquetas y titulares. Es la firma gráfica más frecuente.</p></div>
</div>''', "05 · Sistema gráfico")

page(f'''
{head("05 · Sistema gráfico", "Retícula y composición", "Las piezas se ordenan sobre retículas modulares. Los márgenes generosos y la jerarquía clara transmiten solidez.")}
<div class="grid g2" style="gap:8mm">
  <div>
    <div style="aspect-ratio:210/297;background:#fff;border:.3mm solid var(--arena);position:relative;padding:8%">
      <div style="position:absolute;inset:7.6% 7.6% 6.8%;display:grid;grid-template-columns:repeat(6,1fr);gap:4%">{"".join('<div style="background:rgba(214,166,66,.14)"></div>' for _ in range(6))}</div>
      <div style="position:relative">{logo("Logo_Horizontal_Sin_Claim", "width:42%")}<div style="font:800 15pt/1.05 Montserrat;color:var(--verde);margin-top:30%">TITULAR DE<br>LA PIEZA</div><div class="rule" style="margin:3mm 0"></div>
      <div style="height:1.4mm;background:#D9D7CF;width:80%;margin-top:2mm"></div><div style="height:1.4mm;background:#D9D7CF;width:70%;margin-top:2mm"></div><div style="height:1.4mm;background:#D9D7CF;width:76%;margin-top:2mm"></div></div>
    </div><div class="cap">A4 · 6 columnas · margen 16 mm · medianil 5 mm</div>
  </div>
  <div style="display:grid;gap:5mm;align-content:start">
    <div><div style="aspect-ratio:16/9;background:var(--verde);position:relative;padding:6%">
      <div style="position:absolute;inset:6%;display:grid;grid-template-columns:repeat(12,1fr);gap:1.6%">{"".join('<div style="background:rgba(214,166,66,.16)"></div>' for _ in range(12))}</div>
      <div style="position:relative;font:800 13pt/1.05 Montserrat;color:var(--blanco);margin-top:14%">TRABAJO QUE<br><span style="color:var(--ocre)">TRANSFORMA.</span></div></div>
      <div class="cap">16:9 · web y presentaciones · 12 columnas</div></div>
    <div class="box"><h3>Márgenes por formato</h3><table class="data" style="font-size:7.6pt"><tr><td>A4</td><td>16 mm · 6 col.</td></tr><tr><td>Tarjeta</td><td>5 mm</td></tr><tr><td>Post 1080</td><td>80 px</td></tr><tr><td>Historia</td><td>80 px lat. · 250 px sup./inf.</td></tr><tr><td>Web</td><td>máx. 1240 px · 12 col.</td></tr></table></div>
    <div class="box"><h3>Principios</h3><ul class="list small"><li>Un mensaje principal por pieza.</li><li>Logo en una esquina superior o inferior, respetando márgenes.</li><li>Texto alineado a la izquierda sobre el borde de una columna.</li><li>El ocre marca el foco de atención, no decora.</li></ul></div>
  </div>
</div>''', "05 · Sistema gráfico")

page(f'''
{head("05 · Sistema gráfico", "Fotografía", "Documental, real y cercana. Mostrar el trabajo, las personas, las herramientas y los resultados.", tag("pend"))}
<div class="grid g3" style="gap:4mm">
  {ph("Equipo en obra", "Plano medio, personas trabajando con elementos de seguridad visibles. Luz natural.", "seguridad")}
  {ph("Antes y después", "Mismo encuadre, mismo punto de vista. Registrar fecha y lugar.", "construccion")}
  {ph("Espacios verdes", "Plaza o predio intervenido. Horizonte recto, cielo limpio.", "espacios-verdes")}
  {ph("Herramientas y detalle", "Primer plano de manos, materiales y oficio.", "mantenimiento")}
  {ph("Vía pública", "Señalización y vallado correctos durante la tarea.", "vial")}
  {ph("Capacitación", "Situaciones de formación con consentimiento de los participantes.", "capacitacion")}
</div>
<div class="grid g2" style="margin-top:7mm;gap:8mm">
  <div><h3>Criterios</h3>
    <div class="ok">Fotografías propias de la cooperativa, con fecha, lugar y servicio identificados.</div>
    <div class="ok">Elementos de protección personal siempre visibles y bien usados.</div>
    <div class="ok">Color natural, contraste moderado, leve calidez.</div>
    <div class="ok">Consentimiento de las personas retratadas.</div></div>
  <div><h3>Evitar</h3>
    <div class="x">Fotos de stock o generadas presentadas como obras propias.</div>
    <div class="x">Imágenes de personas sin elementos de seguridad.</div>
    <div class="x">Filtros saturados, viñetas o efectos.</div>
    <div class="x">Menores de edad identificables.</div></div>
</div>
<p class="note" style="margin-top:6mm">La cooperativa aún no dispone de un banco de fotografías propias. Los recuadros indican la dirección de cada toma. Si se usan imágenes ilustrativas, deben rotularse como tales.</p>
''', "05 · Sistema gráfico")

# ============================================================ 06 APLICACIONES
DISCL = '<p class="note" style="margin-top:5mm">Propuestas de aplicación. No representan elementos existentes de la cooperativa.</p>'
page(f'''
{head("06 · Identidad aplicada", "Indumentaria", None, tag("prop"))}
<div class="grid g2" style="gap:5mm">
  <div><div class="mock" style="height:98mm;gap:4mm;padding:6mm"><div style="width:48%">{mk.polo()}</div><div style="width:48%">{mk.polo(True)}</div></div><div class="cap">Remera tipo polo · frente y espalda</div></div>
  <div><div class="mock" style="height:98mm;padding:6mm"><div style="width:62%">{mk.camisa()}</div></div><div class="cap">Camisa de trabajo · grafito con banda reflectiva</div></div>
  <div><div class="mock" style="height:98mm;padding:6mm"><div style="width:62%">{mk.chaleco()}</div></div><div class="cap">Chaleco de alta visibilidad · parche institucional</div></div>
  <div><div class="mock" style="height:98mm;padding:10mm"><div style="width:86%">{mk.casco()}</div></div><div class="cap">Casco · logo reducido en vinilo</div></div>
</div>
<div class="grid g2" style="margin-top:5mm"><p class="small"><b>Seguridad primero.</b> En chalecos y ropa de alta visibilidad se respetan los colores y bandas reglamentarios. La marca se aplica en un parche, sin cubrir material reflectivo.</p><p class="small"><b>Técnicas sugeridas:</b> bordado (logo reducido) en polos y camisas; vinilo de corte o transfer en espaldas y cascos.</p></div>
''', "06 · Identidad aplicada", chap_id="c6")

page(f'''
{head("06 · Identidad aplicada", "Vehículos y cartelería", None, tag("prop"))}
<div class="mock" style="height:100mm;padding:8mm 10mm">{mk.camioneta()}</div><div class="cap">Ploteo de vehículo utilitario · lateral</div>
<div class="grid g2" style="gap:5mm;margin-top:6mm">
  <div><div class="mock" style="height:92mm;padding:6mm">{mk.cartel_obra()}</div><div class="cap">Cartel de obra · campos editables</div></div>
  <div><div class="mock" style="height:92mm;padding:6mm"><div style="width:84%">{mk.placa_sede()}</div></div><div class="cap">Placa de sede</div></div>
</div>
<p class="small" style="margin-top:4mm">En obras públicas, el cartel reglamentario del comitente tiene prioridad. El cartel 3T se usa como complemento y sus campos se completan con datos reales de cada obra.</p>
''', "06 · Identidad aplicada")

page(f'''
{head("06 · Identidad aplicada", "Señalética y credenciales", None, tag("prop"))}
<div class="grid g3" style="gap:5mm">
  <div><div class="mock" style="height:112mm;padding:6mm">{mk.senal()}</div><div class="cap">Señal de obra</div></div>
  <div><div class="mock" style="height:112mm;padding:6mm"><div style="width:56%">{mk.credencial()}</div></div><div class="cap">Credencial de asociado/a</div></div>
  <div><div class="mock" style="height:112mm;padding:6mm;flex-direction:column;gap:4mm"><div style="width:90%">{mk.tarjeta_frente()}</div></div><div class="cap">Identificación para eventos</div></div>
</div>
<div class="grid g2" style="margin-top:7mm;gap:8mm">
  <div class="box"><h3>Señalética de obra</h3><p class="small">Los carteles de prevención siguen la normativa vigente (colores de seguridad, pictogramas). La identidad 3T se incorpora en una franja superior, sin alterar el mensaje de seguridad.</p></div>
  <div class="box"><h3>Credenciales</h3><p class="small">Foto real, nombre completo, condición de asociado/a y número interno. Datos a completar por la cooperativa; no publicar datos personales en otros soportes.</p></div>
</div>''', "06 · Identidad aplicada")

page(f'''
{head("06 · Identidad aplicada", "Papelería institucional", None, tag("prop"))}
<div class="grid g3" style="gap:5mm">
  <div><div class="mock" style="height:128mm;padding:6mm"><div style="width:86%">{mk.hoja()}</div></div><div class="cap">Hoja membretada A4</div></div>
  <div><div class="mock" style="height:128mm;padding:6mm"><div style="width:86%">{mk.carpeta()}</div></div><div class="cap">Carpeta institucional</div></div>
  <div><div class="mock" style="height:128mm;padding:6mm;flex-direction:column;gap:5mm"><div style="width:92%">{mk.tarjeta_frente()}</div><div style="width:92%">{mk.tarjeta_dorso()}</div></div><div class="cap">Tarjeta personal 85 × 55 mm</div></div>
</div>
<div class="grid g12" style="gap:5mm;margin-top:6mm">
  <div><div class="mock" style="height:60mm;padding:6mm">{mk.sobre()}</div><div class="cap">Sobre DL</div></div>
  <div class="box"><h3>Especificaciones</h3><p class="small">Papel obra 90 g para hojas; ilustración mate 350 g para tarjetas y carpetas. Tipografía Montserrat para nombre y cargo, Inter para datos. Los datos de contacto entre corchetes deben reemplazarse por información confirmada.</p></div>
</div>''', "06 · Identidad aplicada")

page(f'''
{head("06 · Identidad aplicada", "Presentaciones y correo", None, tag("prop"))}
<div class="grid g2" style="gap:5mm">
  <div><div class="mock" style="padding:5mm">{mk.slide()}</div><div class="cap">Portada de presentación comercial</div></div>
  <div><div class="mock" style="padding:5mm">{mk.slide_contenido()}</div><div class="cap">Diapositiva de contenido</div></div>
</div>
<div class="box" style="margin-top:5mm"><h3>Estructura sugerida de una presentación comercial</h3>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:2mm 5mm;margin-top:2mm" class="small">{"".join(f'<div><b style="color:var(--ocre);font-family:Montserrat">{i:02d}</b> {t}</div>' for i, t in enumerate(["Portada", "Quiénes somos", "Datos institucionales", "Áreas de trabajo", "Metodología y seguridad", "Proyectos documentados", "Propuesta y alcance", "Contacto"], 1))}</div></div>
<div class="hr"></div>
<h3>Firma de correo electrónico</h3>
<div class="grid g12" style="gap:8mm;margin-top:3mm;align-items:start">
  <div class="small"><p>Texto en Arial o Inter, 10–11 px. Logo horizontal sin claim en PNG de 360 px de ancho (se muestra a 180 px). Sin frases motivacionales ni imágenes adicionales.</p></div>
  <div style="background:#fff;border:.3mm solid var(--arena);padding:7mm;font-family:Arial,sans-serif">
    <div style="font:700 11pt Arial;color:var(--verde)">Juan Pablo Cucci</div>
    <div style="font:9pt Arial;color:#5E6866;margin-top:.8mm">Secretario · Cooperativa de Trabajo 3T</div>
    <div style="height:.6mm;width:14mm;background:var(--ocre);margin:3.5mm 0"></div>
    <div style="display:flex;gap:6mm;align-items:center">{logo("Logo_Horizontal_Sin_Claim", "width:42mm")}
      <div style="font:8.5pt/1.6 Arial;color:var(--grafito)">+54 9 11 6381-1773<br>[correo]<br>[sitio web]</div></div>
  </div>
</div>''', "06 · Identidad aplicada")

# ============================================================ 07 COMUNICACIÓN
page(f'''
{head("07 · Comunicación", "Tono de voz", "3T habla como una organización que trabaja: clara, concreta y respetuosa. Sin exageraciones ni promesas que no pueda cumplir.")}
<div class="grid g2" style="gap:6mm">
  <div class="card v"><h3>Somos</h3><ul class="list small" style="color:var(--blanco)"><li><b>Claros.</b> Frases cortas, verbos concretos.</li><li><b>Profesionales.</b> Vocabulario técnico cuando aporta precisión.</li><li><b>Cercanos.</b> Voseo y lenguaje del territorio.</li><li><b>Colectivos.</b> Hablamos en primera persona del plural.</li><li><b>Verificables.</b> Solo afirmamos lo que podemos demostrar.</li></ul></div>
  <div class="card"><h3>No somos</h3><ul class="list small"><li>Grandilocuentes: “líderes del mercado”, “los mejores”.</li><li>Informales en exceso: jerga, emojis en documentos formales.</li><li>Vagos: “soluciones innovadoras” sin decir cuáles.</li><li>Asistencialistas: el trabajo es nuestro valor, no la necesidad.</li><li>Imprecisos con datos: cifras sin respaldo.</li></ul></div>
</div>
<div class="hr"></div>
<h3>Así sí / así no</h3>
<table class="data" style="margin-top:2mm">
<tr><th>Así no</th><th>Así sí</th></tr>
<tr><td style="font:400 8.6pt Inter;color:#8A3A22;width:50%">Somos la cooperativa número uno de la provincia.</td><td>Somos una cooperativa de trabajo de La Matanza.</td></tr>
<tr><td style="font:400 8.6pt Inter;color:#8A3A22">Hacemos todo tipo de trabajos.</td><td>Trabajamos en construcción, mantenimiento vial y espacios verdes.</td></tr>
<tr><td style="font:400 8.6pt Inter;color:#8A3A22">¡¡Contratanos ya!!</td><td>Contanos tu proyecto y te enviamos una propuesta.</td></tr>
<tr><td style="font:400 8.6pt Inter;color:#8A3A22">Cientos de obras realizadas.</td><td>[Cantidad verificada] obras documentadas desde [año].</td></tr>
</table>
<h3 style="margin-top:7mm">Vocabulario preferido</h3>
<div class="grid g4" style="margin-top:2mm;gap:3mm">
{"".join(f'<div class="box" style="padding:3.5mm"><div class="small" style="color:#8A3A22;text-decoration:line-through">{a}</div><div style="font:700 8.6pt Montserrat;color:var(--verde);margin-top:1mm">{b}</div></div>' for a, b in [("empleados", "asociadas y asociados"), ("la empresa", "la cooperativa"), ("cotización", "propuesta"), ("changas", "trabajos / servicios"), ("el dueño", "el consejo de administración"), ("barato", "conveniente / eficiente"), ("clientes VIP", "organismos, empresas y vecinos"), ("garantizado 100 %", "con compromiso de cumplimiento")])}
</div>''', "07 · Comunicación", chap_id="c7")

page(f'''
{head("07 · Comunicación", "Mensajes clave", None, tag("prop"))}
<div class="grid g2" style="gap:6mm">
  <div class="box"><h3>Presentación corta</h3><p>3T es una cooperativa de trabajo de La Matanza que brinda soluciones en construcción, mantenimiento, infraestructura y cuidado de espacios verdes. Trabajo que transforma.</p></div>
  <div class="box"><h3>Presentación extensa</h3><p class="small">La Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada fue constituida el 28 de octubre de 2022 y cuenta con matrícula INAES N.º 66345. Organizada bajo el modelo de trabajo asociado, desarrolla tareas de construcción, reparación y mantenimiento de obras, mantenimiento vial, señalización y creación y mantenimiento de espacios verdes, además de capacitación teórica y práctica. Su propósito es transformar los espacios del territorio a través del trabajo colectivo, organizado y responsable.</p></div>
  <div class="card v"><h3>Para organismos públicos</h3><p class="small" style="color:var(--blanco)">Ofrecemos capacidad de trabajo local, organizada y formalizada bajo la figura cooperativa, para acompañar programas de mantenimiento urbano, obra pública y desarrollo territorial. Contamos con matrícula INAES y documentación institucional disponible.</p></div>
  <div class="card"><h3>Para empresas privadas</h3><p class="small">Somos un proveedor formal para tareas de construcción, mantenimiento y espacios verdes. Trabajamos con presupuesto previo, interlocución directa y compromiso con los plazos acordados.</p></div>
</div>
<div class="box" style="margin-top:6mm;border-left:1.2mm solid var(--ocre)"><h3>Cómo nombrar a la organización</h3><p class="small">Primera mención en documentos formales: <b>Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada</b>. Luego: <b>3T</b> o <b>la cooperativa</b>. Las líneas de trabajo se nombran “3T Construcción”, “3T Infraestructura”, “3T Espacios Verdes”, “3T Producción y Reciclado” y “3T Capacitación”.</p></div>
<h3 style="margin-top:7mm">Redes sociales</h3>
<div class="grid g3" style="margin-top:2mm">
  <div class="box"><p class="small"><b>Qué publicar:</b> avances de trabajos (con permiso del comitente), capacitaciones, vida cooperativa, fechas del cooperativismo.</p></div>
  <div class="box"><p class="small"><b>Cómo:</b> una idea por publicación, foto propia, texto breve con lugar y servicio. Cerrar con un llamado a la acción concreto.</p></div>
  <div class="box"><p class="small"><b>Ejemplo:</b> “Terminamos el desmalezamiento del predio de [lugar]. Trabajo de 3T Espacios Verdes. ¿Necesitás un presupuesto? Escribinos.”</p></div>
</div>''', "07 · Comunicación")

# ============================================================ 08 USOS INCORRECTOS
H = "Logo_Principal"
bads = [(logo(H, "width:36mm;transform:scaleX(1.45)"), "Deformar o cambiar las proporciones."),
        (logo(H, "width:36mm;filter:hue-rotate(160deg) saturate(2)"), "Cambiar los colores del logotipo."),
        ('<div style="text-align:center"><div style="font:400 40pt/1 Georgia;color:var(--verde)">3<span style="color:var(--ocre)">T</span></div><div style="font:italic 9pt Georgia;color:var(--verde);letter-spacing:.2em">COOPERATIVA</div></div>', "Recomponer con otras tipografías."),
        (logo(H, "width:36mm;transform:rotate(-14deg)"), "Rotar o inclinar el logotipo."),
        (logo(H, "width:36mm;filter:drop-shadow(3px 4px 3px rgba(0,0,0,.6))"), "Agregar sombras, biseles o efectos 3D."),
        (logo("Logo_Reducido", "width:36mm;opacity:.35"), "Usar con transparencia o baja opacidad."),
        ('<div style="position:relative">' + logo("Logo_Reducido", "width:34mm") + '<div style="position:absolute;left:-3mm;right:-3mm;top:7mm;height:6mm;background:#fff;border:.3mm solid #C0392B;font:700 7pt Montserrat;color:#C0392B;text-align:center;line-height:6mm">OFERTA</div></div>', "Superponer textos o elementos."),
        ('<div style="display:flex;gap:2mm;align-items:center">' + logo("Logo_Reducido", "width:22mm") + logo("Isotipo", "width:20mm") + '</div>', "Usar isotipo y logotipo juntos."),
        ('<div style="display:flex;gap:1mm;align-items:center">' + logo("Logo_Reducido", "width:20mm;clip-path:inset(0 52% 0 0)") + '</div>', "Separar o recortar el 3 y la T."),
        ('<div style="background:#E9CF8E;padding:4mm">' + logo("Logo_Horizontal_Sin_Claim", "width:40mm") + '</div>', "Usar sobre fondos sin contraste."),
        (logo("Logo_Principal_Negativo", "width:36mm"), "Usar la versión negativa sobre fondos claros."),
        ('<div style="outline:.6mm solid var(--verde);padding:1mm">' + logo(H, "width:34mm") + '</div>', "Encerrar en marcos no previstos.")]
page(f'''
{head("08 · Usos incorrectos", "Lo que nunca<br>se hace con la marca", "Cualquier alteración debilita el reconocimiento. Ante la duda, usar el archivo original sin modificar.")}
<div class="grid g4" style="gap:5mm">
{"".join(f'<div><div class="bad">{b}</div><div class="x">{d}</div></div>' for b, d in bads)}
</div>''', "08 · Usos incorrectos", chap_id="c8")

# ============================================================ 09 DIGITAL
page(f'''
{head("09 · Ecosistema digital", "Redes sociales", None, tag("prop"))}
<div class="grid" style="grid-template-columns:44mm 1fr;gap:6mm;align-items:start">
  <div><div class="mock" style="height:44mm"><div style="width:34mm;height:34mm;border-radius:50%;overflow:hidden">{logo("Avatar_Redes", "width:100%")}</div></div><div class="cap">Avatar · recorte circular</div></div>
  <div><div class="mock" style="height:44mm;padding:4mm">{mk.portada_redes()}</div><div class="cap">Portada · Facebook / LinkedIn (proporción 3:1)</div></div>
</div>
<div class="grid" style="grid-template-columns:repeat(3,1fr) 30mm;gap:5mm;margin-top:6mm;align-items:start">
  <div><div class="mock" style="padding:3mm">{mk.post_servicio()}</div><div class="cap">Post · línea de trabajo</div></div>
  <div><div class="mock" style="padding:3mm">{mk.post_foto()}</div><div class="cap">Post · registro fotográfico</div></div>
  <div><div class="mock" style="padding:3mm">{mk.post_mensaje()}</div><div class="cap">Post · mensaje institucional</div></div>
  <div><div class="mock" style="padding:3mm">{mk.story()}</div><div class="cap">Historia 9:16</div></div>
</div>
<div class="grid g3" style="margin-top:6mm">
  <div class="box"><h3>Formatos</h3><p class="small">Post 1080 × 1080 o 1080 × 1350 px. Historia 1080 × 1920 px. Avatar 1080 × 1080 px.</p></div>
  <div class="box"><h3>Zona segura</h3><p class="small">En historias, mantener textos fuera de los 250 px superiores e inferiores.</p></div>
  <div class="box"><h3>Plantillas</h3><p class="small">Alternar fondos verde, foto y blanco cálido para dar ritmo al perfil.</p></div>
</div>''', "09 · Ecosistema digital", chap_id="c9")

page(f'''
{head("09 · Ecosistema digital", "Sistema visual web", "El sitio institucional aplica el sistema completo: tipografía, color, iconografía y recursos geométricos, con foco en la lectura móvil.")}
<div class="grid" style="grid-template-columns:1fr 46mm;gap:6mm;align-items:start">
  <div><img src="capturas/web_desktop.png" style="width:100%;display:block;border:.3mm solid var(--arena)"><div class="cap">Inicio · escritorio</div></div>
  <div><img src="capturas/web_mobile.png" style="width:100%;display:block;border:.3mm solid var(--arena)"><div class="cap">Inicio · celular</div></div>
</div>
<div class="grid g4" style="margin-top:6mm">
  <div class="box"><h3>Botones</h3><div style="display:flex;flex-direction:column;gap:2mm;margin-top:2mm"><span style="background:var(--ocre);color:var(--verde);font:700 7pt Montserrat;letter-spacing:.1em;padding:2.4mm 3mm;text-align:center">SOLICITAR PROPUESTA</span><span style="border:.4mm solid var(--verde);color:var(--verde);font:700 7pt Montserrat;letter-spacing:.1em;padding:2.2mm 3mm;text-align:center">VER SERVICIOS</span></div></div>
  <div class="box"><h3>Tipografía</h3><p class="small">Montserrat en títulos y navegación; Inter en textos y formularios. Cuerpo base 17 px.</p></div>
  <div class="box"><h3>Accesibilidad</h3><p class="small">Contraste AA, foco visible, navegación por teclado y textos alternativos.</p></div>
  <div class="box"><h3>Imágenes</h3><p class="small">Espacios reservados para fotografía propia, rotulados hasta su reemplazo.</p></div>
</div>''', "09 · Ecosistema digital")

# ============================================================ 10 CIERRE
page(f'''
{head("10 · Cierre", "Reglas esenciales")}
<div class="grid g2" style="gap:5mm">
{"".join(f'<div style="display:grid;grid-template-columns:12mm 1fr;gap:3mm;border-top:.4mm solid var(--verde);padding-top:3mm"><div style="font:800 18pt/1 Montserrat;color:var(--ocre)">{i:02d}</div><div><b class="mono" style="color:var(--verde);font-size:8.6pt;text-transform:uppercase">{a}</b><div class="small">{b}</div></div></div>' for i, (a, b) in enumerate([("Archivo original", "Usar siempre los archivos de 02_LOGOTIPOS. Nunca redibujar el logo."), ("Área de seguridad", "Respetar 1x libre alrededor del logotipo."), ("La T es ocre", "En versiones a color, la T va siempre en ocre."), ("Contraste", "Ocre como texto solo sobre verde o grafito."), ("Dos tipografías", "Montserrat para titular, Inter para leer."), ("Fotos reales", "Nunca presentar imágenes ilustrativas como trabajos propios."), ("Datos verificados", "Toda cifra, cliente u obra publicada debe poder respaldarse."), ("Ante la duda", "Consultar este manual o a la persona responsable de comunicación.")], 1))}
</div>
<div class="hr"></div>
<div class="grid g2" style="gap:8mm">
  <div><h3>Archivos maestros</h3>
  <table class="data"><tr><td>01_MANUAL</td><td class="small">PDF y fuente HTML editable</td></tr><tr><td>02_LOGOTIPOS</td><td class="small">29 SVG + PNG transparentes</td></tr><tr><td>03_RECURSOS</td><td class="small">Paleta, tipografías, íconos, fotografía</td></tr><tr><td>04_WEB</td><td class="small">Código fuente del sitio y documentación</td></tr></table></div>
  <div><h3>Versionado</h3>
  <table class="data"><tr><td>1.0 · Dic. 2026</td><td class="small">Versión inicial del sistema. Logo reconstruido en vector, pendiente de aprobación.</td></tr><tr><td>Próxima</td><td class="small">Incorporar aprobación del logo, contactos confirmados y fotografías propias.</td></tr></table>
  <p class="small muted" style="margin-top:3mm">Cada cambio se registra con número de versión y fecha en la portada.</p></div>
</div>
<div style="background:var(--verde);color:var(--blanco);padding:8mm;margin-top:8mm;display:grid;grid-template-columns:1fr auto;gap:8mm;align-items:center">
  <div><h3>Responsable de la marca</h3><p class="small" style="color:#D9DCD7">Designar una persona o comisión que apruebe las piezas antes de producirlas y custodie los archivos maestros.<br>Contacto: Juan Pablo Cucci, secretario · +54 9 11 6381-1773</p></div>
  {logo("Isotipo_Negativo", "width:26mm")}
</div>''', "10 · Cierre", chap_id="c10")

pend = [("Aprobación del logotipo vectorial", "Validar la reconstrucción frente al diseño original aprobado."),
        ("Acta constitutiva", "Verificar matrícula, acta y resolución contra el documento original."),
        ("Alcance de servicios", "Confirmar qué prestaciones están operativas, en especial limpieza, producción y reciclado."),
        ("Misión, visión y valores", "Aprobar o ajustar las redacciones propuestas."),
        ("Datos de contacto", "Correo, horarios y redes oficiales. Confirmar que el teléfono del secretario recibe WhatsApp."),
        ("Fotografías propias", "Producir un banco de imágenes con autorización de las personas."),
        ("Proyectos realizados", "Documentar obras con nombre, lugar, fecha y permiso del comitente."),
        ("Impresión", "Pruebas de color y equivalencias Pantone con el proveedor.")]
page(f'''
{head("10 · Cierre", "Implementación", "Recomendaciones para llevar el sistema a la práctica de forma ordenada.")}
<div class="grid g3" style="gap:5mm">
  <div class="card v"><h3>Etapa 1 · Inmediata</h3><ul class="list small" style="color:var(--blanco)"><li>Aprobar logo y textos.</li><li>Avatar y portadas de redes.</li><li>Firma de correo.</li><li>Publicar el sitio web.</li></ul></div>
  <div class="card"><h3>Etapa 2 · Operativa</h3><ul class="list small"><li>Indumentaria y cascos.</li><li>Credenciales.</li><li>Papelería y carpeta.</li><li>Sesión de fotos.</li></ul></div>
  <div class="card"><h3>Etapa 3 · Presencia</h3><ul class="list small"><li>Ploteo de vehículos.</li><li>Placa de sede.</li><li>Carteles de obra.</li><li>Presentación comercial.</li></ul></div>
</div>
<h3 style="margin-top:8mm">Pendientes de validación</h3>
<table class="data" style="margin-top:2mm">{"".join(f'<tr><td>{a}</td><td class="small">{b}</td><td style="width:34mm">{tag("pend")}</td></tr>' for a, b in pend)}</table>
<div class="box" style="margin-top:7mm"><h3>Checklist antes de publicar o imprimir</h3>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.5mm 8mm;margin-top:2mm" class="small">{"".join(f'<div>☐ {c}</div>' for c in ["Logo desde archivo original y sin deformar", "Área de seguridad respetada", "Colores de la paleta y contraste correcto", "Montserrat / Inter en los pesos indicados", "Datos institucionales verificados", "Fotos propias o rotuladas como ilustrativas", "Sin cifras, clientes ni obras sin respaldo", "Ortografía y tildes revisadas"])}</div></div>
''', "10 · Cierre")

page(f'''
<div style="position:absolute;inset:0;background:var(--verde)">
  <div class="cover" style="position:absolute;inset:0"><div class="diag"></div><div class="diag2"></div></div>
  <div style="position:absolute;left:24mm;top:50%;transform:translateY(-60%)">{logo("Logo_Vertical_Negativo", "width:92mm")}</div>
  <div style="position:absolute;left:24mm;bottom:24mm;color:var(--piedra);font:500 7.6pt/1.7 Inter">
    Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada<br>Matrícula INAES N.º 66345<br>Contacto: Juan Pablo Cucci, secretario · +54 9 11 6381-1773<br><br>
    <span style="font:600 6.8pt Montserrat;letter-spacing:.14em;text-transform:uppercase">Manual de Marca · {VERSION}</span></div>
</div>''', run=False, cls="dark")

# --- índice con números reales
toc_html = "".join(f'<div><span class="c">{n}</span><span class="t">{t}<small>{s}</small></span><span class="p">{CH.get(k, 0):02d}</span></div>' for n, t, s, k in toc_items)
html = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>Manual de Marca 3T · Cooperativa de Trabajo</title>
<link rel="stylesheet" href="manual.css"></head>
<body>
{"".join(pages).replace(TOC_PLACEHOLDER, toc_html)}
</body></html>'''
OUT.write_text(html, encoding="utf-8")
print(f"{OUT.name}: {len(pages)} páginas")
