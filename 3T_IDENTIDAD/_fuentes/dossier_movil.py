"""Dossier de servicios 3T para pantallas: versión vertical (1080×1920) y horizontal (1920×1080).

Letra grande para leer en el celular sin hacer zoom (cuerpo ≥ 40 px, notas ≥ 32 px).
Uso: python3 dossier_movil.py  →  ../05_DOSSIER_SERVICIOS/Archivo_Editable/Dossier_Servicios_3T_{Vertical,Horizontal}.html
"""
from pathlib import Path
from dossier import SERVICIOS, CONTACTO_NOMBRE, CONTACTO_CARGO, CONTACTO_TEL  # mismo contenido que la versión A4

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "05_DOSSIER_SERVICIOS/Archivo_Editable"
L = "../../02_LOGOTIPOS"
I = "../../03_RECURSOS/Iconografia"
F = "../../03_RECURSOS/Tipografias"

FORMATOS = {
    "Vertical": dict(W=1080, H=1920, pad="120px 90px 130px", cls="v"),
    "Horizontal": dict(W=1920, H=1080, pad="90px 120px 100px", cls="h"),
}

CSS = """
@font-face { font-family: "Montserrat"; src: url("FONT/Montserrat[wght].ttf"); font-weight: 100 900; }
@font-face { font-family: "Inter"; src: url("FONT/Inter[opsz,wght].ttf"); font-weight: 100 900; }
:root { --verde:#172B27; --vm:#2A4640; --ocre:#D6A642; --grafito:#30383A; --blanco:#F2F1EB; --piedra:#8B9391; --arena:#E3E0D5; --suave:#4F5957; }
@page { size: Wpx Hpx; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: Inter, sans-serif; color: var(--grafito); background: #666; }
.page { width: Wpx; height: Hpx; position: relative; overflow: hidden; background: var(--blanco); padding: PAD;
  page-break-after: always; break-after: page; display: flex; flex-direction: column; }
.dark { background: var(--verde); color: var(--blanco); }
.gr { background: var(--grafito); color: var(--blanco); }

/* tipografía (grande) */
.kicker { font: 700 32px Montserrat; letter-spacing: .2em; text-transform: uppercase; color: #7A5A12; display: flex; align-items: center; gap: 22px; }
.kicker::before { content: ""; width: 64px; height: 9px; background: var(--ocre); }
.dark .kicker, .gr .kicker, .band .kicker { color: var(--ocre); }
h1 { font: 800 104px/1.0 Montserrat; text-transform: uppercase; color: var(--verde); letter-spacing: -.01em; margin-top: 34px; }
h1 em, h2 em { font-style: normal; color: var(--ocre); }
.dark h1, .gr h1, .band h1 { color: var(--blanco); }
h2 { font: 800 56px/1.1 Montserrat; color: var(--verde); text-transform: uppercase; }
.dark h2, .gr h2 { color: var(--blanco); }
h3 { font: 800 38px/1.15 Montserrat; color: var(--verde); text-transform: uppercase; letter-spacing: .02em; }
.dark h3, .gr h3 { color: var(--ocre); }
.lead { font: 400 46px/1.38 Inter; margin-top: 36px; color: var(--grafito); }
.dark .lead, .gr .lead, .band .lead { color: #DCDFDA; }
p, li { font-size: 42px; line-height: 1.4; }
.note { font-size: 32px; line-height: 1.4; color: var(--suave); }
.dark .note, .gr .note { color: #B9BFBC; }
ul.b { list-style: none; display: grid; gap: 22px; margin-top: 26px; }
ul.b li { padding-left: 50px; position: relative; }
ul.b li::before { content: ""; position: absolute; left: 0; top: 17px; width: 22px; height: 22px; background: var(--ocre); clip-path: polygon(0 0, 100% 50%, 0 100%); }

/* piezas */
.run { position: absolute; left: 0; right: 0; bottom: 0; height: 84px; padding: 0 90px; display: flex; justify-content: space-between; align-items: center;
  font: 700 26px Montserrat; letter-spacing: .16em; text-transform: uppercase; color: var(--piedra); border-top: 2px solid rgba(139,147,145,.25); z-index: 5; }
.run b { color: var(--verde); } .dark .run b, .gr .run b, .svc .run b { color: var(--ocre); }
.run .n { font: 800 32px Montserrat; color: var(--verde); letter-spacing: 0; }
.dark .run .n, .gr .run .n { color: var(--ocre); }
.h .run { padding: 0 120px; }
.diag { position: absolute; top: -10%; bottom: -10%; width: 34px; background: var(--ocre); transform: skewX(-30deg); }
.plane { position: absolute; top: 0; bottom: 0; right: -20%; width: 60%; background: var(--vm); opacity: .55; transform: skewX(-30deg); }
.hex { position: absolute; inset: 0; opacity: .5; background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='104' height='180'%3E%3Cpath d='M52 0l52 30v60L52 120 0 90V30zM52 120v60' fill='none' stroke='%23D6A642' stroke-opacity='.18' stroke-width='2.4'/%3E%3C/svg%3E"); }
.rel { position: relative; z-index: 2; }
.card { background: #fff; border: 2px solid var(--arena); padding: 46px; }
.card.v { background: var(--verde); color: var(--blanco); border: 0; }
.card.v h3 { color: var(--ocre); }
.card.o { border-top: 12px solid var(--ocre); }
.card.g { border-top: 12px solid var(--verde); }
.grid { display: grid; gap: 34px; }
.split { display: grid; gap: 40px; }
.h .split { grid-template-columns: 1fr 1fr; gap: 56px; }
.v .split { grid-template-columns: 1fr; }
.num { font: 800 230px/0.8 Montserrat; color: var(--ocre); }
.tagv { display: inline-flex; align-items: center; gap: 14px; background: #F3E6C4; color: #6E5010; font: 700 30px Montserrat; letter-spacing: .08em; text-transform: uppercase; padding: 14px 24px; }
.cta { background: var(--verde); color: var(--blanco); padding: 44px 50px; display: flex; justify-content: space-between; align-items: center; gap: 30px; }
.cta .t { font: 800 40px/1.15 Montserrat; text-transform: uppercase; }
.cta .tel { font: 800 52px Montserrat; color: var(--ocre); white-space: nowrap; }
.v .cta { flex-direction: column; align-items: flex-start; }
.spacer { flex: 1; }

/* páginas de servicio */
.svc { padding: 0; }
.svc .band { background: var(--verde); color: var(--blanco); position: relative; overflow: hidden; }
.svc.alt .band { background: var(--grafito); }
.v .svc .band { padding: 120px 90px 80px; min-height: 1000px; display: flex; flex-direction: column; justify-content: flex-end; }
.h .svc { flex-direction: row; }
.h .svc .band { width: 46%; height: 100%; padding: 100px 80px 140px 120px; display: flex; flex-direction: column; justify-content: flex-end; }
.svc .body { padding: 70px 90px 140px; flex: 1; display: flex; flex-direction: column; gap: 44px; }
.h .svc .body { padding: 100px 120px 140px 80px; justify-content: center; }
.svc .band .num { position: absolute; top: 90px; right: 80px; }
.icons { display: grid; gap: 26px; }
.v .icons { grid-template-columns: repeat(2, 1fr); }
.h .icons { grid-template-columns: repeat(2, 1fr); }
.icon { display: flex; align-items: center; gap: 26px; background: #fff; border: 2px solid var(--arena); padding: 26px 30px; }
.icon img { width: 76px; height: 76px; flex: none; }
.icon span { font: 700 34px/1.15 Montserrat; color: var(--verde); }

/* listas de pasos */
.steps { display: grid; gap: 0; }
.step { display: grid; grid-template-columns: 130px 1fr; gap: 20px; padding: 34px 0; border-bottom: 2px solid var(--arena); }
.step .k { font: 800 74px/1 Montserrat; color: var(--ocre); }
.step b { font: 800 40px Montserrat; text-transform: uppercase; color: var(--verde); }
.step p { font-size: 38px; margin-top: 8px; }
.h .steps { grid-template-columns: repeat(5, 1fr); gap: 30px; }
.h p, .h li { font-size: 40px; }
.h .card { padding: 34px 40px; }
.h ul.b { gap: 14px; margin-top: 18px; }
.h ul.b li::before { top: 15px; }
.h .cta { padding: 26px 44px; }
.h .cta .t { font-size: 36px; }
.card.m { padding: 34px 40px; } .card.m p { font-size: 36px; }
.h .split.pub { grid-template-columns: 1fr 1.3fr; }
.h .card.m { padding: 22px 36px; } .h .card.m p { font-size: 34px; }
.h .nh { display: none; }
.h .step b { font-size: 32px; }
.h .step p { font-size: 34px; }
.h .step { grid-template-columns: 1fr; border-bottom: 0; border-top: 10px solid var(--ocre); padding: 30px 0 0; }
"""


def logo(name, style=""):
    return f'<img src="{L}/{name}.svg" alt="" style="display:block;{style}">'


def ico(name, color="verde", style="width:76px"):
    return f'<img src="{I}/svg_{color}/{name}.svg" alt="" style="{style}">'


def fit(txt, ancho, maximo):
    """Tamaño de h1 para que la palabra más larga entre en `ancho` (Montserrat 800 ≈ 0.76 em por letra)."""
    larga = max(len(w) for w in txt.split())
    return min(maximo, int(ancho / (larga * 0.76)))


def build(fmt, spec):
    pages = []
    h = fmt == "Horizontal"

    def page(body, cls="", label="Servicios", run=True):
        n = len(pages) + 1
        r = f'<div class="run"><span><b>3T</b> · {label}</span><span class="n">{n:02d}</span></div>' if run else ""
        pages.append(f'<section class="page {cls}">{body}{r}</section>')

    # 1 PORTADA
    page(f'''<div class="plane"></div><div class="hex"></div>
<div class="diag" style="right:{'26%' if h else '22%'};{'' if h else 'bottom:52%'}"></div><div class="diag" style="right:{'22%' if h else '14%'};width:16px;opacity:.5;{'' if h else 'bottom:52%'}"></div>
<div style="position:absolute;left:0;top:0;bottom:0;width:22px;background:var(--ocre)"></div>
<div class="rel">{logo("Logo_Horizontal_Negativo", "width:" + ("760px" if h else "800px"))}</div>
<div class="spacer"></div>
<div class="rel">
  <div class="kicker">Dossier de servicios</div>
  <h1 style="font-size:{'150px' if h else '128px'};line-height:.95">Servicios<br><em>integrales</em></h1>
  <p class="lead" style="max-width:{'1100px' if h else '880px'}">Construcción, infraestructura, espacios verdes y capacitación para el sector público y privado.</p>
  <p class="note" style="margin-top:50px;font:700 28px Montserrat;letter-spacing:.16em;text-transform:uppercase;color:var(--piedra)">Cooperativa de Trabajo · Matrícula INAES 66345</p>
</div>''', "dark", run=False)

    # 2 QUIÉNES SOMOS
    datos = [("Matrícula INAES", "66345"), ("Constitución", "2022"), ("Zona", "La Matanza")]
    page(f'''<div class="kicker">Quiénes somos</div>
<h1>Una cooperativa que <em>trabaja</em> el territorio</h1>
<div class="split" style="margin-top:50px;align-items:start">
  <div><p class="lead" style="margin-top:0">Brindamos soluciones en construcción, mantenimiento, infraestructura y cuidado de espacios verdes.</p>
  <p style="margin-top:30px">Somos un proveedor formal, organizado bajo el modelo de trabajo asociado y preparado para trabajar con organismos públicos, empresas e instituciones.</p></div>
  <div class="grid" style="gap:0;border-top:4px solid var(--verde)">{"".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:30px 0;border-bottom:2px solid var(--arena)"><span style="font:700 30px Montserrat;letter-spacing:.12em;text-transform:uppercase;color:var(--suave)">{k}</span><span style="font:800 60px Montserrat;color:var(--verde)">{v}</span></div>' for k, v in datos)}</div>
</div>''', label="Quiénes somos")

    # 3 LAS TRES T
    tt = [("Trabajo", "Trabajo asociado y autogestionado.", "var(--verde)", "var(--blanco)"),
          ("Transformación", "Cada obra mejora un espacio concreto.", "var(--grafito)", "var(--blanco)"),
          ("Territorio", "Desarrollo local donde vivimos.", "#fff", "var(--verde)")]
    cols = "repeat(3,1fr)" if h else "1fr"
    page(f'''<div class="kicker">Nuestra marca</div>
<h1>Trabajo que <em>transforma.</em></h1>
<div class="spacer"></div>
<div style="display:grid;grid-template-columns:{cols};gap:0;margin-bottom:{'40px' if h else '60px'}">
{"".join(f'<div style="background:{bg};color:{fg};padding:50px;min-height:{"420px" if h else "330px"};display:flex;flex-direction:column;justify-content:space-between;{"border:2px solid var(--arena)" if bg == "#fff" else ""}"><div style="font:800 120px/1 Montserrat;color:var(--ocre)">T</div><div><div style="font:800 52px Montserrat;text-transform:uppercase">{n}</div><div style="font-size:38px;margin-top:10px;opacity:.9">{d}</div></div></div>' for n, d, bg, fg in tt)}
</div>''', label="Nuestra marca")

    # 4 ÍNDICE DE SERVICIOS
    rows = "".join(f'''<div style="display:grid;grid-template-columns:{'110px 1fr auto' if True else ''};gap:34px;align-items:center;padding:{'26px' if h else '34px'} 0;border-bottom:2px solid rgba(242,241,235,.14)">
  {ico(s["icon"], "ocre", "width:96px")}
  <div><div style="font:800 {'46px' if h else '50px'}/1.1 Montserrat;text-transform:uppercase">3T {s["area"]}</div>
  {'<div class="tagv" style="margin-top:14px;font-size:26px;padding:8px 18px">Alcance en definición</div>' if s.get("validacion") else ""}</div>
  <div style="font:800 64px Montserrat;color:var(--ocre)">{s["n"]}</div></div>''' for s in SERVICIOS)
    page(f'''<div class="hex"></div><div class="rel" style="display:flex;flex-direction:column;height:100%">
<div class="kicker">Servicios</div>
<h1>Cinco líneas de <em>trabajo</em></h1>
<div style="margin-top:{'40px' if h else '70px'};{'display:grid;grid-template-columns:1fr 1fr;column-gap:80px' if h else ''}">{rows}</div></div>''', "dark", label="Servicios")

    # SERVICIOS: 2 páginas cada uno
    for i, s in enumerate(SERVICIOS):
        alt = " alt" if i % 2 else ""
        band = f'''<div class="band"><div class="hex"></div><div class="diag" style="right:{'18%' if h else '30%'};opacity:.3"></div>
  <div class="num rel" style="position:absolute">{s["n"]}</div>
  <div class="rel">{ico(s["icon"], "ocre", "width:120px;margin-bottom:46px")}
  <div class="kicker">Línea de trabajo</div>
  <h1 style="font-size:{fit(s["area"], 600 if h else 880, 92 if h else 100)}px">3T <em>{s["area"]}</em></h1></div></div>'''
        especial = "".join(f'<div class="icon">{ico(ic)}<span>{t}</span></div>' for ic, t in s["oficios"])
        aviso = ('<div class="tagv">Alcance en definición</div>' if s.get("validacion") else "")
        page(f'''{band}<div class="body">
  <p class="lead" style="margin-top:0;color:var(--grafito)">{s["lead"]}</p>{aviso}
  <div><h3>Especialidades</h3><div class="icons" style="margin-top:26px">{especial}</div></div>
</div>''', f"svc{alt}", label=f'{s["n"]} · {s["area"]}')

        nota = '<p class="note">Las aplicaciones “a confirmar” se cotizan solo después de validar su disponibilidad.</p>' if s.get("validacion") else ""
        n_items = 3
        page(f'''<div class="kicker">3T {s["area"]} · aplicaciones</div>
<h2 style="margin-top:30px">¿Dónde <em>trabajamos?</em></h2>
<div class="split" style="margin-top:{'50px' if h else '60px'}">
  <div class="card g"><h3>Sector público</h3><ul class="b">{"".join(f"<li>{x}</li>" for x in s["pub"][:n_items])}</ul></div>
  <div class="card o"><h3>Sector privado</h3><ul class="b">{"".join(f"<li>{x}</li>" for x in s["priv"][:n_items])}</ul></div>
</div>{nota}
<div class="spacer"></div>
<div class="cta"><div class="t">¿Necesitás 3T {s["area"]}?<div style="font:400 34px Inter;text-transform:none;color:#C9CDC9;margin-top:10px">Te enviamos una propuesta a medida.</div></div><div class="tel">{CONTACTO_TEL}</div></div>''',
             label=f'{s["n"]} · {s["area"]}')

    # SECTOR PÚBLICO
    modal = [("Contratación", "Procesos de compra según la normativa de cada organismo."),
             ("Convenios", "Programas de mantenimiento y mejora urbana."),
             ("Programas", "Provinciales o nacionales que incluyan cooperativas.")]
    page(f'''<div class="kicker">Sector público</div>
<h1>Para municipios y <em>organismos</em></h1>
<div class="split pub" style="margin-top:50px">
  <div class="card v"><h3>Qué aportamos</h3><ul class="b" style="color:var(--blanco)">
    <li>Inscripción en el INAES (matrícula 66345).</li><li>Varias especialidades, un solo interlocutor.</li><li>Capacitación como parte del trabajo.</li></ul></div>
  <div class="grid" style="gap:24px;align-content:start">{"".join(f'<div class="card m"><h3 style="font-size:34px">{t}</h3><p style="margin-top:8px">{d}</p></div>' for t, d in modal)}</div>
</div>
<div class="spacer"></div>
<p class="note nh">Documentación institucional disponible a pedido del organismo.</p>''', label="Sector público")

    # SECTOR PRIVADO
    clientes = [("produccion", "Empresas e industrias"), ("construccion", "Constructoras"), ("trabajo-asociado", "Consorcios y barrios"),
                ("cooperativismo", "Instituciones y clubes"), ("compromiso", "Comercios y oficinas"), ("territorio", "Particulares")]
    page(f'''<div class="kicker">Sector privado</div>
<h1>Para empresas e <em>instituciones</em></h1>
<p class="lead">Un proveedor formal, con propuesta clara y compromiso de cumplimiento.</p>
<div class="icons" style="margin-top:50px;grid-template-columns:{'repeat(3,1fr)' if h else '1fr 1fr'}">{"".join(f'<div class="icon">{ico(i)}<span>{t}</span></div>' for i, t in clientes)}</div>''', label="Sector privado")

    # POR QUÉ UNA COOPERATIVA
    pq = [("Formalidad", "Proveedor inscripto, con documentación."), ("Compromiso", "Quienes trabajan son dueños de la organización."),
          ("Flexibilidad", "Trabajos puntuales o mantenimiento periódico."), ("Impacto", "Tu contratación genera trabajo en el territorio.")]
    page(f'''<div class="plane"></div><div class="rel" style="display:flex;flex-direction:column;height:100%">
<div class="kicker">Por qué elegirnos</div>
<h1>¿Por qué una <em>cooperativa?</em></h1>
<div style="display:grid;grid-template-columns:{'1fr 1fr' if h else '1fr'};gap:{'40px 70px' if h else '0'};margin-top:{'50px' if h else '60px'}">
{"".join(f'<div style="border-top:10px solid var(--ocre);padding:{"26px 0 0" if h else "30px 0 40px"}"><div style="font:800 48px Montserrat;text-transform:uppercase">{t}</div><p style="margin-top:8px;color:#DCDFDA">{d}</p></div>' for t, d in pq)}
</div></div>''', "dark", label="Por qué elegirnos")

    # CÓMO TRABAJAMOS
    steps = [("Consulta", "Nos contás qué necesitás."), ("Relevamiento", "Visitamos el lugar y dimensionamos el trabajo."),
             ("Propuesta", "Alcance, plazos, condiciones y precio por escrito."), ("Ejecución", "Con planificación, seguridad y un responsable."),
             ("Entrega", "Verificación conjunta y registro del trabajo.")]
    page(f'''<div class="kicker">Metodología</div>
<h1>Cómo <em>trabajamos</em></h1>
<div class="steps" style="margin-top:{'70px' if h else '50px'}">{"".join(f'<div class="step"><div class="k">{i:02d}</div><div><b>{t}</b><p>{d}</p></div></div>' for i, (t, d) in enumerate(steps, 1))}</div>''', label="Metodología")

    # PARA COTIZAR
    page(f'''<div class="kicker">Para cotizar más rápido</div>
<h1>Contanos tu <em>proyecto</em></h1>
<div class="split" style="margin-top:50px">
  <div class="card"><h3>Envianos</h3><ul class="b"><li>Ubicación del trabajo</li><li>Tipo de tarea y superficie</li><li>Fotos del lugar</li><li>Plazo deseado</li></ul></div>
  <div class="card v"><h3>Te enviamos</h3><ul class="b" style="color:var(--blanco)"><li>Propuesta por escrito</li><li>Alcance y plazos</li><li>Condiciones y precio</li><li>Un responsable a cargo</li></ul></div>
</div>''', label="Cotización")

    # CONTACTO
    page(f'''<div class="plane"></div><div class="hex"></div>
<div class="diag" style="right:{'7%' if h else '18%'};{'bottom:55%' if h else 'bottom:58%'}"></div>
<div class="rel">{logo("Logo_Vertical_Negativo" if not h else "Logo_Horizontal_Negativo", "width:" + ("700px" if h else "620px"))}</div>
<div class="spacer"></div>
<div class="rel">
  <div class="kicker">Solicitá una propuesta</div>
  <h1 style="font-size:{'120px' if h else '118px'}">Hablemos de tu <em>proyecto.</em></h1>
  <div style="margin-top:60px;display:flex;flex-direction:{'row' if h else 'column'};gap:{'90px' if h else '24px'};align-items:{'flex-end' if h else 'flex-start'}">
    <div><div style="font:800 56px Montserrat">{CONTACTO_NOMBRE}</div><div style="font-size:36px;color:var(--piedra);margin-top:6px">{CONTACTO_CARGO}</div></div>
    <div><div style="font:800 {'84px' if h else '80px'} Montserrat;color:var(--ocre)">{CONTACTO_TEL}</div><div style="font-size:34px;color:var(--piedra)">Teléfono y WhatsApp</div></div>
  </div>
  <p class="note" style="margin-top:56px;font-size:28px">Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada · Matrícula INAES N.º 66345</p>
</div>''', "dark", run=False)

    css = CSS.replace("FONT", F).replace("Wpx", f'{spec["W"]}px').replace("Hpx", f'{spec["H"]}px').replace("PAD", spec["pad"])
    html = f'<!DOCTYPE html><html lang="es"><head><meta charset="utf-8"><title>3T · Servicios ({fmt})</title><style>{css}</style></head><body class="{spec["cls"]}">{"".join(pages)}</body></html>'
    out = DIR / f"Dossier_Servicios_3T_{fmt}.html"
    out.write_text(html, encoding="utf-8")
    print(f"{out.name}: {len(pages)} páginas")


for fmt, spec in FORMATOS.items():
    build(fmt, spec)
