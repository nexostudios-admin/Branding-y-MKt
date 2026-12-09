"""Dossier corporativo de servicios 3T (A4) para clientes públicos y privados.

Uso: python3 dossier.py && node render_pdf.js --src ../05_DOSSIER_SERVICIOS/Archivo_Editable/Dossier_Servicios_3T.html \
        --out ../05_DOSSIER_SERVICIOS/Dossier_Servicios_3T.pdf

Contenido basado en el objeto social. No incluye clientes, obras ni equipamiento no documentados.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "05_DOSSIER_SERVICIOS/Archivo_Editable/Dossier_Servicios_3T.html"
OUT.parent.mkdir(parents=True, exist_ok=True)
L = "../../02_LOGOTIPOS"
I = "../../03_RECURSOS/Iconografia"
EDICION = "Edición diciembre 2026"
CONTACTO_NOMBRE = "Juan Pablo Cucci"
CONTACTO_CARGO = "Secretario de la cooperativa"
CONTACTO_TEL = "+54 9 11 6381-1773"

pages = []


def logo(name, style=""):
    return f'<img src="{L}/{name}.svg" alt="" style="display:block;{style}">'


def ico(name, color="verde", style="width:10mm"):
    return f'<img src="{I}/svg_{color}/{name}.svg" alt="" style="{style}">'


def page(body, section="", cls="", run=True):
    n = len(pages) + 1
    runh = f'<div class="run"><span><b>3T</b> · Servicios</span><span>{section}</span></div>' if run else ""
    foot = (f'<div class="foot"><span>3T Cooperativa de Trabajo · {CONTACTO_TEL}</span><span class="n">{n:02d}</span></div>' if run else "")
    pages.append(f'<section class="page {cls}">{runh}{body}{foot}</section>')


def head(kicker, title, lead=None):
    l = f'<p class="lead" style="margin-top:4mm">{lead}</p>' if lead else ""
    return f'<div class="head"><div class="kicker">{kicker}</div><h1>{title}</h1>{l}</div>'


def bullets(items, cls="small"):
    return f'<ul class="list {cls}">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"


EXTRA_CSS = """
.run, .foot { z-index: 3; }
.svcp .run b { color: var(--ocre); }
.svc-band { margin: -22mm calc(-1 * var(--m)) 0; padding: 24mm var(--m) 10mm; background: var(--verde); color: var(--blanco); position: relative; overflow: hidden; min-height: 92mm; }
.svc-band.g { background: var(--grafito); }
.svc-band .num { position: absolute; right: var(--m); top: 18mm; font: 800 92pt/1 Montserrat; color: var(--ocre); opacity: .9; }
.svc-band .dg { position: absolute; right: 44mm; top: -10mm; bottom: -10mm; width: 7mm; background: var(--ocre); transform: skewX(-30deg); opacity: .35; }
.svc-band h1 { color: var(--blanco); font-size: 36pt; }
.svc-band h1 em { color: var(--ocre); font-style: normal; }
.svc-band .lead { color: #D9DCD7; max-width: 128mm; }
.svc-band .run b { color: var(--ocre); }
.chip { display: inline-block; border: .3mm solid var(--arena); background: #fff; padding: 1.6mm 3mm; font: 500 8.4pt Inter; color: var(--grafito); margin: 0 1.6mm 1.8mm 0; }
.sector { border-top: 1.2mm solid var(--verde); background: #fff; padding: 5mm; }
.sector.priv { border-color: var(--ocre); }
.sector h3 { display: flex; gap: 2.5mm; align-items: center; }
.step { display: grid; grid-template-columns: 14mm 1fr; gap: 4mm; padding: 4.5mm 0; border-bottom: .3mm solid var(--arena); }
.step .k { font: 800 22pt/1 Montserrat; color: var(--ocre); }
.cta { background: var(--verde); color: var(--blanco); padding: 6mm 7mm; display: flex; justify-content: space-between; align-items: center; gap: 6mm; }
.cta b { font: 800 12pt Montserrat; text-transform: uppercase; }
.cta .tel { font: 800 13pt Montserrat; color: var(--ocre); white-space: nowrap; }
.notice { background: #F3E6C4; border-left: 1.2mm solid var(--ocre); padding: 4mm 5mm; font-size: 8.6pt; }
"""

# ---------------------------------------------------------------- SERVICIOS
SERVICIOS = [
    dict(n="01", slug="construccion", area="Construcción", icon="construccion", band="",
         lead="Obras, reparaciones y mantenimiento edilicio en espacios públicos y privados, organizados por especialidad.",
         que=["Construcción de obras menores y ampliaciones", "Reparación y mantenimiento de edificios", "Puesta en valor de espacios"],
         oficios=[("construccion", "Albañilería"), ("pintura", "Pintura"), ("electricidad", "Instalaciones eléctricas"),
                  ("herreria", "Herrería"), ("mantenimiento", "Carpintería"), ("plomeria", "Plomería e instalaciones")],
         pub=["Mantenimiento de edificios municipales, escuelas y centros de salud", "Reparaciones en espacios comunitarios y polideportivos",
              "Puesta en valor de plazas, paseos y equipamiento urbano", "Obras complementarias de programas de obra pública"],
         priv=["Mantenimiento edilicio de empresas, locales y oficinas", "Reparaciones y pintura en consorcios y barrios cerrados",
               "Subcontratos de oficios para constructoras", "Reformas y reparaciones en viviendas"]),
    dict(n="02", slug="infraestructura", area="Infraestructura", icon="vial", band="g",
         lead="Mantenimiento vial, señalización, bacheo y trabajos de infraestructura urbana contemplados en nuestro objeto social.",
         que=["Mantenimiento vial", "Bacheo", "Señalización", "Zanjeo"],
         oficios=[("vial", "Mantenimiento vial"), ("construccion", "Bacheo"), ("senalizacion", "Señalización"), ("zanjeo", "Zanjeo")],
         pub=["Programas municipales de bacheo y mantenimiento de calles", "Señalización vial horizontal y vertical",
              "Zanjeo y mantenimiento de desagües a cielo abierto", "Mantenimiento de veredas y accesos barriales"],
         priv=["Mantenimiento de calles internas de parques industriales", "Señalización de playas de estacionamiento y predios",
               "Bacheo en accesos y caminos de barrios privados", "Zanjeo en terrenos y obras"]),
    dict(n="03", slug="espacios-verdes", area="Espacios verdes", icon="espacios-verdes", band="",
         lead="Creación y mantenimiento de espacios verdes, parquización y desmalezamiento, con frecuencias planificadas.",
         que=["Creación de espacios verdes", "Mantenimiento periódico", "Parquización", "Desmalezamiento", "Zanjeo"],
         oficios=[("espacios-verdes", "Mantenimiento"), ("parquizacion", "Parquización"), ("zanjeo", "Desmalezamiento y zanjeo"), ("territorio", "Recuperación de predios")],
         pub=["Mantenimiento de plazas, parques y paseos", "Desmalezamiento de banquinas, arroyos y predios fiscales",
              "Parquización de espacios recuperados", "Mantenimiento de escuelas y edificios públicos con parque"],
         priv=["Mantenimiento de parques de empresas e industrias", "Espacios comunes de consorcios y barrios cerrados",
               "Limpieza y desmalezamiento de terrenos", "Parquización de clubes e instituciones"]),
    dict(n="04", slug="produccion-y-reciclado", area="Producción y reciclado", icon="reciclado", band="g", validacion=True,
         lead="Fabricación de elementos para la construcción. Otras prestaciones de limpieza y reciclado vinculadas a nuestra denominación se encuentran en definición.",
         que=["Fabricación de elementos para la construcción"],
         oficios=[("produccion", "Fabricación de elementos"), ("reciclado", "Reciclado (en definición)")],
         pub=["Provisión de elementos para obras de mejoramiento urbano (a confirmar)", "Articulación con programas ambientales del municipio (a confirmar)"],
         priv=["Provisión de elementos para obras y constructoras (a confirmar)", "Consultas sobre prestaciones de limpieza y reciclado"]),
    dict(n="05", slug="capacitacion", area="Capacitación", icon="capacitacion", band="",
         lead="Formación teórica y práctica vinculada a los oficios y actividades que desarrolla la cooperativa.",
         que=["Capacitación teórica", "Capacitación práctica en oficios de la construcción", "Formación en mantenimiento y espacios verdes"],
         oficios=[("capacitacion", "Teórica"), ("mantenimiento", "Práctica en oficios"), ("seguridad", "Seguridad en el trabajo"), ("cooperativismo", "Trabajo cooperativo")],
         pub=["Cursos y talleres de oficios en programas municipales", "Formación para programas de empleo e inclusión",
              "Articulación con escuelas técnicas y centros de formación"],
         priv=["Capacitación en oficios para equipos de empresas", "Talleres para organizaciones sociales y clubes",
               "Formación de cuadrillas de mantenimiento"]),
]


def svc_page(s):
    band = "svc-band g" if s["band"] else "svc-band"
    notice = ('<div class="notice" style="margin-bottom:5mm"><b>Alcance en definición.</b> La cooperativa está definiendo las prestaciones operativas de esta línea. '
              'Las aplicaciones marcadas “a confirmar” se cotizan solo después de validar su disponibilidad.</div>') if s.get("validacion") else ""
    oficios = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:2mm;text-align:center">{ico(i, "verde", "width:11mm")}'
                      f'<span style="font:700 6.8pt Montserrat;letter-spacing:.08em;text-transform:uppercase;color:var(--verde)">{t}</span></div>' for i, t in s["oficios"])
    cols = min(len(s["oficios"]), 6)
    body = f'''
<div class="{band}">
  <div class="dg"></div><div class="num">{s["n"]}</div>
  <div style="position:relative">
    {ico(s["icon"], "ocre", "width:15mm;margin-bottom:6mm")}
    <div class="kicker" style="color:var(--ocre)">Línea de trabajo</div>
    <h1>3T <em>{s["area"]}</em></h1>
    <p class="lead" style="margin-top:4mm">{s["lead"]}</p>
  </div>
</div>
<div style="margin-top:8mm">{notice}
  <h3>Especialidades</h3>
  <div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:4mm;background:#fff;border:.3mm solid var(--arena);padding:6mm 4mm;margin-top:2mm">{oficios}</div>
  <div style="margin-top:5mm">{"".join(f'<span class="chip">{q}</span>' for q in s["que"])}</div>
</div>
<div class="grid g2" style="gap:5mm;margin-top:5mm">
  <div class="sector"><h3>{ico("territorio", "verde", "width:6mm")} Sector público</h3>{bullets(s["pub"])}</div>
  <div class="sector priv"><h3>{ico("trabajo-asociado", "verde", "width:6mm")} Sector privado</h3>{bullets(s["priv"])}</div>
</div>
<div class="grid g3" style="gap:4mm;margin-top:5mm;{'display:none' if s.get('validacion') else ''}">
  {"".join(f'<div style="border-top:1mm solid var(--ocre);padding-top:2.5mm"><b class="mono" style="color:var(--verde);font-size:8pt;text-transform:uppercase">{t}</b><p class="small" style="margin-top:1mm">{d}</p></div>' for t, d in [("Modalidad", "Trabajos puntuales o servicio de mantenimiento periódico."), ("Propuesta", "Por escrito, con alcance, plazos, condiciones y precio."), ("Seguridad", "Elementos de protección personal y señalización en cada tarea.")])}
</div>
<div class="cta" style="position:absolute;left:var(--m);right:var(--m);bottom:20mm">
  <div><b>¿Necesitás 3T {s["area"]}?</b><div class="small" style="color:#C9CDC9;margin-top:1mm">Te enviamos una propuesta con alcance, plazos y condiciones.</div></div>
  <div style="text-align:right"><div class="small" style="color:var(--piedra)">{CONTACTO_NOMBRE}</div><div class="tel">{CONTACTO_TEL}</div></div>
</div>'''
    page(body, f'{s["n"]} · {s["area"]}', cls="svcp")


# ================================================================ PORTADA
page(f'''
<div class="cover" style="position:absolute;inset:0;background:var(--verde)">
  <div class="diag"></div><div class="diag2"></div><div class="diag3"></div><div class="band"></div>
  <div style="position:absolute;left:24mm;top:28mm">{logo("Logo_Horizontal_Negativo", "width:96mm")}</div>
  <div style="position:absolute;left:24mm;bottom:62mm;color:var(--blanco)">
    <div class="kicker" style="margin-bottom:6mm">Dossier corporativo</div>
    <div style="font:800 46pt/0.96 Montserrat;text-transform:uppercase">Servicios<br><span style="color:var(--ocre)">integrales</span></div>
    <div style="font:500 12pt/1.5 Inter;color:#D9DCD7;margin-top:7mm;max-width:118mm">Construcción, infraestructura, espacios verdes y capacitación para el sector público y privado.</div>
  </div>
  <div style="position:absolute;left:24mm;bottom:24mm;right:24mm;display:flex;justify-content:space-between;font:600 7.4pt Montserrat;letter-spacing:.16em;color:var(--piedra);text-transform:uppercase">
    <span>Cooperativa de Trabajo · Matrícula INAES 66345</span><span>{EDICION}</span></div>
</div>''', run=False, cls="dark")

# ================================================================ QUIÉNES SOMOS
page(f'''
{head("Quiénes somos", "Una cooperativa<br>que <em>trabaja</em> el territorio",
      "3T es una cooperativa de trabajo de La Matanza que brinda soluciones en construcción, mantenimiento, infraestructura y cuidado de espacios verdes.")}
<div class="grid g2" style="gap:10mm">
  <div>
    <p>Trabajamos de manera autogestionada, con compromiso, calidad y responsabilidad social. Cada asociada y asociado es parte de la organización: el cumplimiento de cada trabajo es un compromiso de todo el grupo.</p>
    <p>Somos un proveedor formal, con matrícula INAES y documentación institucional disponible, preparado para trabajar con municipios, organismos públicos, empresas, constructoras, instituciones y particulares.</p>
    <div class="quote" style="margin-top:8mm;font-size:13pt">Trabajo que transforma: cada intervención mejora un espacio concreto del territorio.</div>
  </div>
  <div>
    <table class="data">
      <tr><th colspan="2">Datos institucionales</th></tr>
      <tr><td>Denominación</td><td>Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada</td></tr>
      <tr><td>Matrícula INAES</td><td>66345</td></tr>
      <tr><td>Acta de inscripción</td><td>53290</td></tr>
      <tr><td>Resolución</td><td>RESFC-2023-232-APN-DI#INAES</td></tr>
      <tr><td>Constitución</td><td>28 de octubre de 2022</td></tr>
      <tr><td>Zona de trabajo</td><td>La Matanza y conurbano bonaerense</td></tr>
      <tr><td>Contacto</td><td>{CONTACTO_NOMBRE}, {CONTACTO_CARGO.lower()} · {CONTACTO_TEL}</td></tr>
    </table>
  </div>
</div>
<div style="position:absolute;left:var(--m);right:var(--m);bottom:22mm;display:grid;grid-template-columns:repeat(3,1fr);gap:0">
  {"".join(f'<div style="background:{bg};color:{fg};padding:7mm 6mm;height:44mm;display:flex;flex-direction:column;justify-content:space-between"><div style="font:800 30pt/1 Montserrat;color:var(--ocre)">T</div><div><div style="font:800 12pt Montserrat;text-transform:uppercase">{n}</div><div class="small" style="opacity:.85">{d}</div></div></div>' for n, d, bg, fg in [("Trabajo", "Trabajo asociado y autogestionado.", "var(--verde)", "var(--blanco)"), ("Transformación", "Cada obra mejora un espacio concreto.", "var(--grafito)", "var(--blanco)"), ("Territorio", "Desarrollo local donde vivimos.", "#fff", "var(--verde)")])}
</div>''', "Quiénes somos")

# ================================================================ MAPA DE SERVICIOS
cards = "".join(f'''<div style="background:{"var(--verde)" if i % 2 == 0 else "var(--grafito)"};color:var(--blanco);padding:6mm;display:flex;flex-direction:column;gap:3mm;min-height:52mm">
  <div style="display:flex;justify-content:space-between;align-items:start">{ico(s["icon"], "ocre", "width:12mm")}<span style="font:800 18pt Montserrat;color:var(--ocre)">{s["n"]}</span></div>
  <div style="font:800 12.5pt/1.15 Montserrat;text-transform:uppercase">3T {s["area"]}</div>
  <div class="small" style="color:#C9CDC9">{s["lead"].split(".")[0]}.</div>
  {'<span class="tag prop" style="align-self:flex-start;margin-top:auto">Alcance en definición</span>' if s.get("validacion") else ""}
</div>''' for i, s in enumerate(SERVICIOS))
page(f'''
{head("Servicios", "Cinco líneas<br>de <em>trabajo</em>", "Todas contempladas en nuestro objeto social. Cada trabajo se define en una propuesta a medida, según especialidades y capacidad operativa.")}
<div class="grid g2" style="gap:4mm">{cards}
  <div style="border:.4mm solid var(--verde);padding:6mm;display:flex;flex-direction:column;justify-content:space-between;min-height:52mm">
    <div class="kicker" style="margin:0">Soluciones combinadas</div>
    <div style="font:800 12.5pt/1.2 Montserrat;color:var(--verde);text-transform:uppercase">Un solo interlocutor para obras que requieren varias especialidades.</div>
    <div class="small muted">Ejemplo: puesta en valor de una plaza = albañilería + pintura + parquización + señalización.</div>
  </div>
</div>''', "Servicios")

for s in SERVICIOS:
    svc_page(s)

# ================================================================ SECTOR PÚBLICO
page(f'''
{head("Sector público", "Para municipios<br>y <em>organismos</em>", "Una organización local, formal y con capacidad de articular trabajo y desarrollo territorial.")}
<div class="grid g2" style="gap:6mm">
  <div class="card v"><h3>Qué aportamos</h3>{bullets(["Cooperativa de trabajo inscripta en el INAES (matrícula 66345).", "Trabajo local: las asociadas y los asociados viven en el territorio donde trabajan.", "Varias especialidades bajo una misma organización.", "Capacitación como parte del trabajo.", "Interlocución directa y documentación de cada tarea."], "small")}</div>
  <div class="card"><h3>Programas que podemos acompañar</h3>{bullets(["Mantenimiento urbano y de espacios públicos.", "Bacheo, señalización y mantenimiento vial.", "Mantenimiento de edificios públicos y escuelas.", "Recuperación y parquización de espacios verdes.", "Programas de formación en oficios y empleo."], "small")}</div>
</div>
<h3 style="margin-top:8mm">Modalidades de trabajo</h3>
<div class="grid g3" style="margin-top:2mm">
  <div class="box"><b class="mono" style="color:var(--verde);font-size:8.6pt;text-transform:uppercase">Contratación</b><p class="small" style="margin-top:1.5mm">Participación en procesos de compra y contratación según la normativa de cada organismo.</p></div>
  <div class="box"><b class="mono" style="color:var(--verde);font-size:8.6pt;text-transform:uppercase">Convenios</b><p class="small" style="margin-top:1.5mm">Convenios de trabajo con municipios y organismos para programas de mantenimiento o mejora urbana.</p></div>
  <div class="box"><b class="mono" style="color:var(--verde);font-size:8.6pt;text-transform:uppercase">Programas</b><p class="small" style="margin-top:1.5mm">Ejecución de tareas en el marco de programas provinciales o nacionales que incluyan cooperativas.</p></div>
</div>
<div class="box" style="margin-top:6mm;border-left:1.2mm solid var(--ocre)"><h3>Documentación institucional</h3><p class="small">Ponemos a disposición del organismo la documentación institucional que requiera cada proceso (por ejemplo: constancia de inscripción en el INAES, estatuto y autoridades vigentes). Solicitala al contacto de la cooperativa.</p></div>
''', "Sector público")

# ================================================================ SECTOR PRIVADO
page(f'''
{head("Sector privado", "Para empresas<br>e <em>instituciones</em>", "Un proveedor formal para obras, mantenimiento y espacios verdes, con propuesta clara y compromiso de cumplimiento.")}
<div class="grid g2" style="gap:5mm">
  {"".join(f'<div class="box" style="display:grid;grid-template-columns:12mm 1fr;gap:3mm">{ico(i, "verde", "width:10mm")}<div><b class="mono" style="color:var(--verde);font-size:8.6pt;text-transform:uppercase">{t}</b><p class="small" style="margin-top:1mm">{d}</p></div></div>' for i, t, d in [
      ("produccion", "Empresas e industrias", "Mantenimiento edilicio, parques, calles internas y señalización de predios."),
      ("construccion", "Constructoras", "Subcontrato de oficios: albañilería, pintura, instalaciones, herrería."),
      ("trabajo-asociado", "Consorcios y barrios", "Mantenimiento de espacios comunes, parquización y reparaciones."),
      ("cooperativismo", "Instituciones y clubes", "Puesta en valor de sedes, canchas y espacios verdes; capacitación."),
      ("compromiso", "Comercios y oficinas", "Pintura, reparaciones e instalaciones con mínima interrupción."),
      ("territorio", "Particulares", "Reparaciones, mantenimiento y limpieza de terrenos."),
  ])}
</div>
<h3 style="margin-top:8mm">Por qué elegir una cooperativa de trabajo</h3>
<div class="grid g4" style="margin-top:2mm;gap:4mm">
  {"".join(f'<div style="border-top:1mm solid var(--ocre);padding-top:3mm"><b class="mono" style="color:var(--verde);font-size:8.2pt;text-transform:uppercase">{t}</b><p class="small" style="margin-top:1mm">{d}</p></div>' for t, d in [
      ("Formalidad", "Proveedor inscripto, con facturación y documentación."),
      ("Compromiso", "Quienes trabajan son también dueños de la organización."),
      ("Flexibilidad", "Trabajos puntuales o mantenimiento periódico."),
      ("Impacto", "Tu contratación genera trabajo digno en el territorio.")])}
</div>
<div class="quote" style="margin-top:9mm;font-size:12.5pt">Contratar a 3T es resolver una necesidad concreta y, al mismo tiempo, fortalecer el trabajo local.</div>
''', "Sector privado")

# ================================================================ CÓMO TRABAJAMOS
steps = [("Consulta", "Nos contás qué necesitás: tipo de trabajo, lugar, plazos y condiciones."),
         ("Relevamiento", "Visitamos el lugar o analizamos la documentación para dimensionar el trabajo."),
         ("Propuesta", "Enviamos una propuesta escrita con alcance, plazos, condiciones y precio."),
         ("Ejecución", "Trabajamos con planificación, elementos de seguridad y un responsable a cargo."),
         ("Entrega", "Cerramos con una verificación conjunta y registro del trabajo realizado.")]
page(f'''
{head("Metodología", "Cómo<br><em>trabajamos</em>")}
<div class="grid g12" style="gap:10mm">
  <div>{"".join(f'<div class="step"><div class="k">{i:02d}</div><div><b class="mono" style="color:var(--verde);font-size:9.4pt;text-transform:uppercase">{t}</b><p class="small" style="margin-top:1mm">{d}</p></div></div>' for i, (t, d) in enumerate(steps, 1))}</div>
  <div style="display:grid;gap:5mm;align-content:start">
    <div class="card v"><h3>Nuestros compromisos</h3>{bullets(["Propuesta por escrito antes de empezar.", "Cumplimiento de plazos acordados.", "Elementos de protección personal y señalización en cada tarea.", "Un responsable de obra como interlocutor.", "Registro fotográfico del antes y el después."], "small")}</div>
    <div class="box"><h3>Para cotizar más rápido</h3>{bullets(["Ubicación del trabajo", "Tipo de tarea y superficie aproximada", "Fotos del lugar", "Plazo deseado", "Requisitos de documentación"], "small")}</div>
  </div>
</div>
''', "Metodología")

# ================================================================ CONTRAPORTADA / CONTACTO
page(f'''
<div style="position:absolute;inset:0;background:var(--verde)">
  <div class="cover" style="position:absolute;inset:0"><div class="diag"></div><div class="diag2"></div></div>
  <div style="position:absolute;left:24mm;top:30mm">{logo("Logo_Vertical_Negativo", "width:80mm")}</div>
  <div style="position:absolute;left:24mm;right:24mm;bottom:40mm;color:var(--blanco)">
    <div class="kicker">Solicitá una propuesta</div>
    <div style="font:800 30pt/1.05 Montserrat;text-transform:uppercase;margin-top:4mm">Hablemos de<br>tu <span style="color:var(--ocre)">proyecto.</span></div>
    <div style="margin-top:10mm;display:flex;gap:10mm;align-items:end">
      <div><div style="font:800 14pt Montserrat">{CONTACTO_NOMBRE}</div><div class="small" style="color:var(--piedra)">{CONTACTO_CARGO}</div></div>
      <div style="font:800 20pt Montserrat;color:var(--ocre)">{CONTACTO_TEL}</div>
    </div>
    <div class="small" style="color:var(--piedra);margin-top:3mm">Teléfono y WhatsApp</div>
  </div>
  <div style="position:absolute;left:24mm;right:24mm;bottom:16mm;font:500 6.8pt/1.6 Inter;color:var(--piedra)">
    Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada · Matrícula INAES N.º 66345 · {EDICION}<br>
    El alcance de cada servicio se confirma en la propuesta, según especialidades y capacidad operativa disponibles.</div>
</div>''', run=False, cls="dark")

html = f'''<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>3T · Dossier de Servicios</title>
<link rel="stylesheet" href="../../01_MANUAL/Archivo_Editable/manual.css"><style>{EXTRA_CSS}</style></head>
<body>{"".join(pages)}</body></html>'''
OUT.write_text(html, encoding="utf-8")
print(f"{OUT.name}: {len(pages)} páginas")
