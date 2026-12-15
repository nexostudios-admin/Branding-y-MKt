#!/usr/bin/env python3
"""Manual de marca de La Isla del Natural (16:9, 1920×1080) + mockup del perfil de Instagram.
Usa las piezas ya exportadas en out/ (correr antes gen_isla.py y render.js piezas.html)."""
import pathlib
from gen_isla import C, marca_agua, palabra, sello, ondas, CSS, IMG

AQUI = pathlib.Path(__file__).parent
O = "out"


def cmyk(h):
    r, g, b = (int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
    k = 1 - max(r, g, b)
    if k >= 1:
        return "C0 M0 Y0 K100"
    f = lambda x: round((1 - x - k) / (1 - k) * 100)
    return f"C{f(r)} M{f(g)} Y{f(b)} K{round(k * 100)}"


PALETA = [  # nombre, hex, rol, cmyk (los compartidos con El Natural usan los valores del manual)
    ("Río", C["rio"], "Color principal de La Isla. Fondos, logo y textos.", cmyk(C["rio"]) + " *"),
    ("Junco", C["junco"], "Es la Arena de El Natural. Logo sobre fondos oscuros y destacados.", "C6 M16 Y50 K0"),
    ("Atardecer", C["atardecer"], "Acento: Stream, vivos y lo que es urgente. Usar poco.", cmyk(C["atardecer"]) + " *"),
    ("Bosque", C["bosque"], "Compartido con El Natural. Une las dos marcas.", "C91 M50 Y81 K56"),
    ("Marfil", C["marfil"], "Fondo claro y textos sobre fotos.", "C3 M5 Y14 K0"),
    ("Brote", C["brote"], "Detalles de cultivo. Nunca para textos largos.", "C53 M0 Y87 K0"),
]


def rgb(h):
    return " ".join(str(int(h[i:i + 2], 16)) for i in (1, 3, 5))


def pg(n, bg, fg, inner, titulo=""):
    pie = (f'<div style="position:absolute;left:110px;right:110px;bottom:54px;display:flex;justify-content:space-between;'
           f'font-family:Montserrat;font-size:20px;color:{fg};opacity:.75"><span>La Isla del Natural · Manual de marca</span><span>{n:02d}</span></div>') if n > 1 else ""
    cab = f'<div style="font-family:Montserrat;font-weight:600;font-size:22px;color:{C["atardecer"] if bg != C["atardecer"] else C["marfil"]};margin-bottom:18px">{titulo}</div>' if titulo else ""
    return f'<section class="pg" style="background:{bg};color:{fg}"><div class="in">{cab}{inner}</div>{pie}</section>'


def h(t, fg=None, s=76):
    return f'<h2 style="font-family:Cormorant;font-weight:600;font-size:{s}px;line-height:1.02;margin:0 0 26px;{f"color:{fg}" if fg else ""}">{t}</h2>'


def p(t, s=27, extra=""):
    return f'<p style="font-family:Montserrat;font-size:{s}px;line-height:1.5;margin:0 0 18px;{extra}">{t}</p>'


def img(src, style=""):
    return f'<img src="{src}" style="display:block;{style}">'


# Mockup del perfil (también se exporta a PNG)
grid = [f"{O}/04 Posteos de lanzamiento/{n}.png" for n in
        ["09-familia", "08-mentorias", "07-cultivo-vivo", "06-stream", "05-tres-muelles", "04-lema", "03-capitulo-1", "02-a-20-minutos", "01-bienvenidos"]]
dest = [("Llegada", f"{O}/03 Destacados/01-llegada.png"), ("La isla", f"{O}/03 Destacados/02-la-isla.png"),
        ("Stream", f"{O}/03 Destacados/03-stream.png"), ("Encuentros", f"{O}/03 Destacados/04-encuentros.png"),
        ("Mentorías", f"{O}/03 Destacados/05-mentorias.png"), ("Vital Grass", f"{O}/03 Destacados/06-vital-grass.png")]
MOCK = f'''<div data-out="07 Mockup/perfil-instagram.png" style="width:620px;height:1300px;border-radius:70px;background:#0d0f0e;padding:20px;box-shadow:0 40px 80px rgba(0,0,0,.35)">
 <div style="width:100%;height:100%;border-radius:52px;background:#fff;overflow:hidden;font-family:Montserrat;color:#111">
  <div style="display:flex;justify-content:space-between;padding:22px 38px 6px;font-size:20px;font-weight:600"><span>9:41</span><span>5G ▮</span></div>
  <div style="text-align:center;font-weight:700;font-size:24px;padding:8px 0 16px">laisladelnatural</div>
  <div style="display:flex;align-items:center;gap:26px;padding:0 28px">
   <img src="{O}/02 Perfil/la-isla-foto-de-perfil.png" style="width:150px;height:150px;border-radius:50%;flex:none">
   <div style="flex:1;display:flex;justify-content:space-around;text-align:center;font-size:18px;color:#444"><div><b style="display:block;font-size:24px;color:#111">9</b>posts</div><div><b style="display:block;font-size:24px;color:#111">—</b>seguidores</div><div><b style="display:block;font-size:24px;color:#111">—</b>seguidos</div></div>
  </div>
  <div style="padding:16px 28px 0;font-size:19px;line-height:1.42"><b>La Isla del Natural</b><br>La isla de El Natural en el Delta de Tigre.<br>Proceso, encuentros y Stream desde la Isla.<br>Mentorías de cultivo en enero · <span style="color:#00376b">@elnaturalvitalgrass</span></div>
  <div style="display:flex;gap:8px;padding:16px 28px"><div style="flex:1;background:#0095f6;color:#fff;border-radius:10px;text-align:center;padding:11px;font-size:18px;font-weight:600">Seguir</div><div style="flex:1;background:#efefef;border-radius:10px;text-align:center;padding:11px;font-size:18px;font-weight:600">Mensaje</div></div>
  <div style="display:flex;gap:14px;padding:4px 22px 16px">{"".join(f'<div style="text-align:center;font-size:14px;width:84px"><div style="width:84px;height:84px;border-radius:50%;border:2px solid #ddd;padding:3px"><div style="width:100%;height:100%;border-radius:50%;background:url(&quot;{s}&quot;) center/cover"></div></div>{t}</div>' for t, s in dest)}</div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px">{"".join(f'<div style="aspect-ratio:3/4;background:url(&quot;{g}&quot;) center/cover"></div>' for g in grid)}</div>
 </div></div>'''

pal_html = "".join(f'''<div style="display:grid;grid-template-rows:260px auto">
  <div style="background:{hx};border-radius:22px 22px 0 0;{'border:2px solid #d9d4c3;' if hx in (C['marfil'],) else ''}"></div>
  <div style="padding:20px 4px 0"><div style="font-family:Cormorant;font-weight:700;font-size:44px;line-height:1">{n}</div>
  <div style="font-family:Montserrat;font-size:19px;line-height:1.55;margin-top:10px;color:#3a4a44"><b>{hx}</b><br>RGB {rgb(hx)}<br>{cm}</div>
  <div style="font-family:Montserrat;font-size:19px;line-height:1.45;margin-top:12px">{rol}</div></div></div>''' for n, hx, rol, cm in PALETA)

L = f"{O}/01 Logo"
PAGS = [
    # 1 portada
    f'''<section class="pg" style="background:{C["rio"]};color:{C["marfil"]}">
      <svg width="1920" height="1080" style="position:absolute;inset:0">{"".join(ondas(960, 860 + i * 52, 2100, C["rio2"], n=1, amp=12, per=90, sw=10) for i in range(5))}</svg>
      <div style="position:absolute;left:150px;top:0;bottom:0;display:flex;align-items:center">{sello(C["rio"], C["junco"], size=620)}</div>
      <div style="position:absolute;left:900px;top:300px">
        <div style="font-family:Montserrat;font-weight:600;font-size:26px;color:{C["atardecer"]}">Manual de marca · Diciembre 2026</div>
        <div style="font-family:Allura;font-size:240px;line-height:.85;color:{C["junco"]};margin-top:40px">La Isla</div>
        <div style="font-family:Cormorant;font-weight:700;font-size:78px;letter-spacing:.32em;margin-top:16px">DEL NATURAL</div>
        <div style="font-family:Montserrat;font-size:28px;margin-top:50px;max-width:820px;line-height:1.5">Identidad e Instagram de la nueva unidad de El Natural: eventos, Stream desde la Isla y mentorías.</div></div>
      <div style="position:absolute;left:900px;bottom:70px;display:flex;align-items:center;gap:20px;font-family:Montserrat;font-size:22px;opacity:.85">Nexo Social Media para El Natural <img src="../img/nexo-logo-sin-fondo-oscuro.png" style="height:44px"></div></section>''',
    # 2 concepto
    pg(2, C["marfil"], C["tinta"], f'''<div style="display:grid;grid-template-columns:1fr 760px;gap:90px;align-items:center;height:100%">
      <div>{h("Una bitácora de río")}
      {p("La Isla del Natural cuenta un lugar que se construye a la vista de todos. La marca se lee como un cuaderno de campo: el río, el cultivo y la gente que llega en lancha.", 30)}
      {p("Es hija de El Natural y se nota. Comparte el isotipo, las tres tipografías y el Bosque. Suma color propio, el sello circular y las ondas del agua.", 30)}
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:30px;margin-top:40px">
       <div style="border-top:3px solid {C["bosque"]};padding-top:18px"><div style="font-family:Cormorant;font-weight:700;font-size:40px">Comparte</div>{p("Isotipo, Cormorant Garamond, Montserrat, Allura, Bosque y Arena (Junco).", 23)}</div>
       <div style="border-top:3px solid {C["atardecer"]};padding-top:18px"><div style="font-family:Cormorant;font-weight:700;font-size:40px">Suma</div>{p("Río y Atardecer, el sello “Delta de Tigre”, las ondas y el tono de bitácora.", 23)}</div></div></div>
      <div style="height:820px;border-radius:30px;overflow:hidden;position:relative"><img src="{IMG}/atardecer.jpg" style="width:100%;height:100%;object-fit:cover"></div></div>''', "Concepto"),
    # 3 logos
    pg(3, C["crudo"], C["tinta"], f'''{h("El logo y sus versiones")}
      <div style="display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:30px;height:620px">
       <div style="background:{C["marfil"]};border-radius:26px;display:grid;place-items:center;position:relative">{img(L + "/Principal/la-isla-principal-color-sobre-claro.png", "height:560px")}<div class="lb">Principal</div></div>
       <div style="display:grid;grid-template-rows:1fr 1fr;gap:30px">
        <div style="background:{C["rio"]};border-radius:26px;display:grid;place-items:center;position:relative">{img(L + "/Horizontal/la-isla-horizontal-crema-sobre-oscuro.png", "width:470px")}<div class="lb" style="color:{C["marfil"]}">Horizontal</div></div>
        <div style="background:{C["junco"]};border-radius:26px;display:grid;place-items:center;position:relative">{img(L + "/Monograma/la-isla-monograma-una-tinta-rio.png", "height:220px")}<div class="lb">Monograma</div></div></div>
       <div style="background:{C["bosque"]};border-radius:26px;display:grid;place-items:center;position:relative">{img(L + "/Sello/la-isla-sello-rio.png", "width:420px")}<div class="lb" style="color:{C["marfil"]}">Sello</div></div></div>
      {p("Principal para piezas verticales y portadas. Horizontal para banners y firmas. Monograma para espacios chicos y marcas de agua. Sello para el perfil, stickers y merchandising.", 24, "margin-top:30px")}''', "Logo"),
    # 4 usos
    pg(4, C["marfil"], C["tinta"], f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:80px">
      <div>{h("Color, una tinta y resguardo")}
      {p("El logo va en Río o Bosque sobre fondos claros, y en Junco o blanco sobre fondos oscuros o fotos. Para bordado, sellos y grabado se usa la versión de una tinta.", 27)}
      {p("<b>Resguardo:</b> alrededor del logo se deja libre, como mínimo, la altura de la palabra “DEL NATURAL”.", 27)}
      {p("<b>Tamaño mínimo:</b> 24 px de ancho el monograma y 120 px el logo principal. En impresión, 10 mm y 30 mm.", 27)}
      {p("<b>No:</b> deformar, rotar, cambiar los colores fuera de la paleta, separar el isotipo de las ondas ni poner el logo sobre fotos sin contraste.", 27)}</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:24px">
       <div class="tile" style="background:{C["marfil"]};border:2px solid #ddd6c4">{img(L + "/Principal/la-isla-principal-una-tinta-rio.png", "height:300px")}</div>
       <div class="tile" style="background:{C["rio"]}">{img(L + "/Principal/la-isla-principal-crema-sobre-oscuro.png", "height:300px")}</div>
       <div class="tile" style="background:{C["bosque"]}">{img(L + "/Principal/la-isla-principal-una-tinta-blanco.png", "height:300px")}</div>
       <div class="tile" style="background:url({IMG}/rio-muelle.jpg) center/cover">{img(L + "/Principal/la-isla-principal-una-tinta-blanco.png", "height:300px")}</div></div></div>''', "Usos"),
    # 5 paleta
    pg(5, C["crudo"], C["tinta"], f'''{h("Paleta")}
      <div style="display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:26px">{pal_html}</div>
      {p("* CMYK de referencia, convertido desde RGB. Antes de imprimir hay que ajustarlo con una prueba de color. Proporción sugerida: 50 % Río y Bosque, 30 % Marfil, 15 % Junco y 5 % Atardecer.", 21, "margin-top:34px;color:#5a6a64")}''', "Color"),
    # 6 tipografía
    pg(6, C["marfil"], C["tinta"], f'''{h("Tipografía")}
      <div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:50px;margin-top:20px">
       <div style="border-top:3px solid {C["rio"]};padding-top:26px"><div style="font-family:Allura;font-size:150px;line-height:.9;color:{C["rio"]}">La Isla</div><div style="font-family:Cormorant;font-weight:700;font-size:38px;margin-top:20px">Allura</div>{p("Solo para la firma “La Isla” y palabras sueltas con carácter: Stream, La llegada, Bitácora. Nunca en frases largas.", 23)}<div style="font-family:Allura;font-size:64px;color:{C["rio"]};margin-top:30px;line-height:1.1">Aa Bb Cc Dd Ee<br>Ff Gg Hh Ii Jj</div></div>
       <div style="border-top:3px solid {C["rio"]};padding-top:26px"><div style="font-family:Cormorant;font-weight:600;font-size:96px;line-height:1;color:{C["rio"]}">Volver a la tierra</div><div style="font-family:Cormorant;font-weight:700;font-size:38px;margin-top:20px">Cormorant Garamond</div>{p("Títulos y frases. Semibold 600 y Bold 700. Mayúsculas espaciadas solo en “DEL NATURAL”.", 23)}<div style="font-family:Cormorant;font-weight:600;font-size:52px;color:{C["rio"]};margin-top:30px;line-height:1.15">Aa Bb Cc Dd Ee Ff<br>0123456789</div></div>
       <div style="border-top:3px solid {C["rio"]};padding-top:26px"><div style="font-family:Montserrat;font-weight:500;font-size:44px;line-height:1.3;color:{C["rio"]}">Proceso, encuentros y cultivo en el Delta.</div><div style="font-family:Cormorant;font-weight:700;font-size:38px;margin-top:20px">Montserrat</div>{p("Textos, datos y etiquetas. Regular 400 a Bold 700. En Instagram, nunca menos de 26 px en una placa de 1080.", 23)}<div style="font-family:Montserrat;font-weight:500;font-size:40px;color:{C["rio"]};margin-top:30px;line-height:1.3">Aa Bb Cc Dd Ee Ff<br>0123456789</div></div></div>''', "Tipografía"),
    # 7 elementos
    pg(7, C["rio"], C["marfil"], f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:90px;align-items:center;height:100%">
      <div>{h("Ondas, sello y fotografía", C["marfil"])}
      {p("<b>Ondas:</b> dos o tres líneas de agua que se acortan hacia abajo. Separan bloques, subrayan títulos y van bajo el isotipo. Siempre en un solo color y con trazo redondeado.", 26)}
      {p("<b>Sello:</b> para la foto de perfil, stickers, la apertura de un vivo y el merchandising de eventos.", 26)}
      {p("<b>Fotografía:</b> luz natural, río, manos que trabajan y el proceso real. Sin filtros fuertes. Las fotos actuales son de la ficha de la propiedad y hay que reemplazarlas por fotos propias antes de publicar.", 26)}</div>
      <div style="display:grid;grid-template-columns:1fr 1fr;gap:26px">
       <div class="tile" style="background:{C["rio2"]};height:360px"><svg width="400" height="140" viewBox="0 0 400 140">{ondas(200, 30, 380, C["junco"], n=3, gap=40, amp=12, per=70, sw=9)}</svg></div>
       <div class="tile" style="background:{C["marfil"]};height:360px">{sello(C["marfil"], C["rio"], size=300, iso_col=C["bosque"])}</div>
       <div class="tile" style="height:360px;background:url({IMG}/mesa-rio.jpg) center/cover"></div>
       <div class="tile" style="height:360px;background:url({IMG}/bosque-luz.jpg) center/cover"></div></div></div>''', "Elementos gráficos"),
    # 8 perfil
    pg(8, C["crudo"], C["tinta"], f'''<div style="display:grid;grid-template-columns:1fr 700px;gap:80px;height:100%;align-items:start">
      <div>{h("El perfil en Instagram")}
      {p("<b>Foto:</b> el sello sin anillo de texto sobre Río, porque se lee mejor en el círculo chico.", 26)}
      {p("<b>Bio:</b> La isla de El Natural en el Delta de Tigre. Proceso, encuentros y Stream desde la Isla. Mentorías de cultivo en enero · @elnaturalvitalgrass", 26)}
      {p("<b>Destacados:</b> Llegada, La isla, Stream, Encuentros, Mentorías y Vital Grass. Cada tapa tiene un color de la paleta.", 26)}
      {p("<b>Grilla:</b> alterna placas de color y fotos para que el perfil se lea como una sola pieza. Los 9 posteos de lanzamiento ya respetan el recorte 3:4 de la grilla.", 26)}
      {p("<b>Ritmo:</b> 3 posteos por semana (reel de bitácora, carrusel, corte o reel) e historias en cada día de isla.", 26)}</div>
      <div style="transform:scale(.72);transform-origin:top center;margin-top:-40px">{MOCK}</div></div>''', "Instagram"),
    # 9 posteos
    pg(9, C["marfil"], C["tinta"], f'''{h("Posteos de lanzamiento", s=64)}
      <div style="display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:14px">{"".join(f'<img src="{g}" style="width:100%;border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,.12)">' for g in grid[::-1])}</div>
      <div style="display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px;margin-top:40px;align-items:end">
       {"".join(f'<img src="{O}/05 Historias/{s}.png" style="width:100%;border-radius:12px;box-shadow:0 6px 18px rgba(0,0,0,.12);max-height:470px;object-fit:cover;object-position:top">' for s in ["01-nueva-cuenta", "02-en-vivo", "03-preguntale-a-la-isla", "04-bitacora"])}</div>''', "Posteos e historias"),
    # 10 stream
    pg(10, C["rio"], C["marfil"], f'''{h("Stream desde la Isla", C["marfil"])}
      <div style="display:grid;grid-template-columns:680px 1fr 280px;gap:50px;align-items:start">
       <div>{img(O + "/06 Stream desde la Isla/miniatura-youtube-episodio-1.png", "width:100%;border-radius:16px")}<div class="lb2">Miniatura de YouTube · 1280×720</div>
        {img(O + "/06 Stream desde la Isla/banner-youtube-2560x1440.png", "width:100%;border-radius:16px;margin-top:30px;outline:2px solid rgba(235,208,145,.45)")}<div class="lb2">Banner del canal · 2560×1440</div></div>
       <div>{p("El programa usa Atardecer como acento: el punto de “en vivo”, la etiqueta de episodio y la portada del vivo.", 26)}
        {p("Cada episodio lleva el número y el tema en la miniatura. La foto cambia según lo que se grabó ese día.", 26)}
        {p("En el banner del canal, el texto queda dentro de la zona segura central, la que se ve en todos los dispositivos.", 26)}</div>
       <div>{img(O + "/06 Stream desde la Isla/portada-vivo-1080x1920.png", "width:100%;border-radius:16px;outline:2px solid rgba(235,208,145,.45)")}<div class="lb2">Portada del vivo</div></div></div>''', "Programa"),
    # 11 voz
    pg(11, C["marfil"], C["tinta"], f'''<div style="display:grid;grid-template-columns:1fr 1fr;gap:90px">
      <div>{h("Cómo habla La Isla")}
      {p("Cercana, tranquila y concreta. Habla de vos. Cuenta lo que pasa en la isla, sin prometer.", 30)}
      <div style="font-family:Cormorant;font-weight:700;font-size:40px;margin-top:30px">Sí</div>{p("Proceso, río, cultivo, encuentro, mesa, cosecha, comunidad, bitácora, día de isla.", 26)}
      <div style="font-family:Cormorant;font-weight:700;font-size:40px;margin-top:20px">No</div>{p("Promesas de salud o propiedades medicinales, “detox”, “cura”, datos sin verificar ni urgencias falsas.", 26)}
      {p("<b>Hashtags base:</b> #LaIslaDelNatural #DeltaDeTigre #StreamDesdeLaIsla #CultivoVivo", 24, "margin-top:30px")}</div>
      <div style="background:{C["rio"]};color:{C["marfil"]};border-radius:30px;padding:60px;display:flex;flex-direction:column;justify-content:space-between;height:820px">
       <div style="font-family:Cormorant;font-weight:600;font-size:64px;line-height:1.1">“Así empieza la isla: la lancha, el muelle y el primer recorrido.”</div>
       <div><div style="font-family:Allura;font-size:120px;color:{C["junco"]};line-height:.9">Volver a la tierra es volver a vos.</div>
       <div style="display:flex;align-items:center;gap:20px;margin-top:40px;font-family:Montserrat;font-size:22px">Nexo Social Media · Federico Aguirre, Micaela Liporacci y Fabricio Benjamín Ortega</div></div></div></div>''', "Voz"),
]

MCSS = CSS + f'''
@page{{size:1920px 1080px;margin:0}}
.pg{{width:1920px;height:1080px;position:relative;overflow:hidden;break-after:page}}
.pg:last-child{{break-after:auto}}
.in{{position:absolute;left:110px;right:110px;top:90px;bottom:120px}}
.lb{{position:absolute;left:26px;bottom:20px;font-family:Montserrat;font-weight:600;font-size:20px;color:{C["rio"]}}}
.lb2{{font-family:Montserrat;font-size:19px;margin-top:10px;opacity:.85}}
.tile{{border-radius:22px;display:grid;place-items:center;height:330px;overflow:hidden}}
'''
(AQUI / "manual.html").write_text(
    f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>La Isla del Natural · Manual de marca</title><style>{MCSS}</style></head>'
    f'<body data-pdf="00 Manual/Manual_de_marca_La_Isla_del_Natural.pdf">{"".join(PAGS)}</body></html>')
print(len(PAGS), "páginas")
