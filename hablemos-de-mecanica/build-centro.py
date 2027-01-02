# Arma index.html: el centro de control de Hablemos de Mecánica (gráfica, trivia, loops, videos y PNG en una sola página).
# Se vuelve a correr después de exportar, así la página lista lo que hay en las carpetas.
import base64, html, os
aqui = os.path.dirname(os.path.abspath(__file__))
def hay(r): return os.path.exists(os.path.join(aqui, r))
def lista(carpeta, ext): 
    d = os.path.join(aqui, carpeta)
    return sorted(f for f in os.listdir(d) if f.endswith(ext)) if os.path.isdir(d) else []
def mb(r): return "%.1f MB" % (os.path.getsize(os.path.join(aqui, r)) / 1e6)
def nombre(f): return f.rsplit(".", 1)[0].replace("-", " ").replace("_", " ")
logo = "data:image/png;base64," + base64.b64encode(open(os.path.join(aqui, "assets", "logo.png"), "rb").read()).decode()

import subprocess
def portada(r):
    # Un cuadro del medio del video, para que no se vea negro antes de darle play
    dest = os.path.join("centro", "portadas", r.replace("/", "__").rsplit(".", 1)[0] + ".jpg")
    abs_ = os.path.join(aqui, dest); os.makedirs(os.path.dirname(abs_), exist_ok=True)
    if not os.path.exists(abs_) or os.path.getmtime(abs_) < os.path.getmtime(os.path.join(aqui, r)):
        try: dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(aqui, r)], capture_output=True, text=True).stdout or 4)
        except ValueError: dur = 4
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(min(5.0, dur * .45)), "-i", os.path.join(aqui, r), "-frames:v", "1", "-vf", "scale=640:-2", "-q:v", "4", abs_], check=False)
        if not os.path.exists(abs_): return ""
    return dest
def tarjeta_video(r, titulo, nota, loop=True):
    return f'''<figure class="vid"><video src="{r}" poster="{portada(r)}" controls preload="none" {"loop" if loop else ""} playsinline></video>
<figcaption><b>{html.escape(titulo)}</b><span>{html.escape(nota)}</span><a href="{r}" download>Descargar · {mb(r)}</a></figcaption></figure>'''

RES = "cierre/exportado/Hablemos_de_Mecanica_resumen_primera_temporada.mp4"
loops = [("loops/Hablemos_de_Mecanica_loop_previa.mp4", "Previa · antes de salir al aire", "30 s · 1080p60 · con sonido de motor · en loop"),
         ("loops/Hablemos_de_Mecanica_loop_ya_volvemos.mp4", "Ya volvemos · tanda", "20 s · 1080p60 · con sonido de motor · en loop")]
trivia = [f for f in lista("trivia/exportado", ".mp4")]
anim = lista("video/muestras", ".mp4")
pngs = lista("png", ".png")

partes = []
nexo = "data:image/png;base64," + base64.b64encode(open(os.path.join(aqui, "assets", "nexo.png"), "rb").read()).decode()
TECLAS = "QWERTYUIOP"
sponsors = sorted((f for f in pngs if f.startswith("sponsor-")), key=lambda f: int(f.split("-")[1]))
partes.append(f'''<section id="vivo" class="hero"><div class="hero-txt"><span class="tag">Al aire</span>
<h2 class="grande">Todo el programa, desde la consola del mago</h2>
<p class="nota">El mago abre la <b>botonera</b> en la compu de vMix: cada botón grande pone al aire un zócalo con el branding del programa (equipo, sponsors, zócalo libre, trivia, redes, rotador, contador) y también corta a la previa, la tanda o “ya volvemos”. Le habla a vMix directo, por su API: no depende de internet.</p>
<div class="grilla dos">
<article class="card"><h3>Gráfica en vivo</h3><p>Mosca, panelistas, sponsors, zócalo libre, trivia y WhatsApp, redes, rotador de sponsors y contador de personas.</p>
<div class="acciones"><a class="btn rojo" href="Hablemos_de_Mecanica_grafica.html#botonera" target="_blank">Abrir consola del mago</a> <a class="btn" href="Consola_del_Mago_Hablemos_de_Mecanica.html" download>Descargar consola (para la compu de vMix)</a></div>
<p class="nota">Se entra con usuario y contraseña. En la consola está todo junto: los botones para poner cada zócalo al aire y <b>Editar zócalos ✎</b> para cambiar nombres, roles, sponsors y textos con el branding del programa.</p>
<dl class="teclas"><dt>1–9</dt><dd>Panelistas</dd><dt>Q–P</dt><dd>Sponsors</dd><dt>X</dt><dd>Zócalo libre</dd><dt>A · S</dt><dd>Trivia · Mensaje</dd><dt>N</dt><dd>Redes</dd><dt>J</dt><dd>Rotador</dd><dt>C</dt><dd>Contador</dd><dt>0 · L</dt><dd>Sacar zócalo · todo</dd></dl></article>
<article class="card"><h3>Trivia</h3><p>Pantalla completa con la pregunta, opciones, WhatsApp, cuenta regresiva y la respuesta correcta revelada en dorado.</p>
<div class="acciones"><a class="btn rojo" href="trivia/Hablemos_de_Mecanica_trivia.html" target="_blank">Abrir panel de trivia</a></div>
<dl class="teclas"><dt>T</dt><dd>Mostrar · sacar</dd><dt>R</dt><dd>Revelar respuesta</dd><dt>C</dt><dd>Cuenta regresiva</dd><dt>← →</dt><dd>Otra pregunta</dd></dl></article>
</div></div>
<ol class="pasos"><li><span><b>En vMix:</b> Settings → <i>Web Controller</i> → tildá <i>Enable</i> (puerto 8088).</span></li>
<li><span><b>Abrí la botonera</b> en la compu de vMix y desplegá <i>Conectar con vMix</i>: copiá el link de la gráfica.</span></li>
<li><span><b>En vMix:</b> Add Input → <i>Web Browser</i>, pegá el link, 1920×1080, y ponele de título <b>Grafica</b>. En la botonera tocá <i>Gráfica al Overlay 1</i>.</span></li>
<li><span><b>Listo:</b> cada botón cambia la gráfica al instante (arriba se ve <i>vMix conectado</i> en verde). Los nombres y textos se cambian en <i>Editar textos</i>.</span></li></ol>
</section>''')
if sponsors:
    partes.append('<section id="sponsors"><h2><span class="tag">Sponsors</span> Zócalos para pasar durante el programa</h2><p class="nota">Cada sponsor tiene su zócalo con la marca del programa. En el panel de gráfica salen con su tecla (o con su botón) y el <b>rotador</b> (tecla J) los va pasando solo abajo a la derecha. Tocá uno para bajar el PNG.</p><div class="grilla tres">' +
        "".join(f'<a class="png" href="png/{f}" download><img class="zp" src="png/{f}" alt="" loading="lazy"><span>{html.escape(nombre(f)[len(f.split("-")[1]) + 9:].title())}<kbd>{TECLAS[int(f.split("-")[1]) - 1] if int(f.split("-")[1]) <= 10 else "Panel"}</kbd></span></a>' for f in sponsors) + "</div></section>")
if hay(RES):
    partes.append('<section id="cierre"><h2><span class="tag">Hoy</span> Cierre de la primera temporada</h2><p class="nota">El resumen del año a pantalla completa. En vMix: <i>Add Input → Video</i>, <b>sin</b> Loop. En la consola, poné ese input en <i>Conectar con vMix → Input del resumen del año</i> y largalo con el botón <b>Resumen del año</b>: arranca siempre desde el principio. Antes, sacá la mosca y el zócalo.</p><div class="grilla dos">' +
                  tarjeta_video(RES, "Resumen · primera temporada 2026", "1 min 12 s · 1080p · con música", False) + "</div></section>")
SAL = [("saludos/exportado/Hablemos_de_Mecanica_saludos_sponsors.mp4", "Todos los saludos seguidos", "2 min 40 s · 1080p"),
       ("saludos/exportado/saludo-liqui-moly.mp4", "Liqui Moly", "44 s"), ("saludos/exportado/saludo-akpot.mp4", "AKPOT", "30 s"),
       ("saludos/exportado/saludo-mariano.mp4", "Mariano Climatización", "34 s"), ("saludos/exportado/saludo-volks-tootal.mp4", "Volks-Tootal", "51 s")]
if any(hay(r) for r, _, _ in SAL):
    partes.append('<section id="saludos"><h2><span class="tag">Fin de año</span> Saludos de los sponsors</h2><p class="nota">En vMix: <i>Add Input → Video</i>, <b>sin</b> Loop. Poné ese input en <i>Conectar con vMix → Input de los saludos de sponsors</i> y largalos con el botón <b>Saludos de sponsors</b>. También están de a uno.</p><div class="grilla">' +
                  "".join(tarjeta_video(r, t, n, False) for r, t, n in SAL if hay(r)) + "</div></section>")
partes.append('<section id="loops"><h2><span class="tag">Loops</span> Pantalla completa con sonido</h2><p class="nota">En vMix: <i>Add Input → Video</i> y tildar <b>Loop</b>. Empalman sin corte.</p><div class="grilla dos">' +
              "".join(tarjeta_video(r, t, n) for r, t, n in loops if hay(r)) + "</div></section>")
if trivia:
    desc = {"entrada": "La pregunta entrando · 4 s", "loop": "La pregunta en pantalla, en movimiento · 14 s · en loop", "respuesta": "Se revela la respuesta correcta · 8 s"}
    partes.append('<section id="trivia"><h2><span class="tag">Trivia del lunes</span> En video</h2><p class="nota">Por si se prefiere el video en vez del HTML: <i>entrada</i>, después <i>loop</i> mientras la gente responde, y <i>respuesta</i> al revelar. Los PNG están en <code>trivia/exportado/</code>.</p><div class="grilla tres">' +
                  "".join(tarjeta_video("trivia/exportado/" + f, nombre(f).capitalize(), next((v for k, v in desc.items() if k in f), ""), "loop" in f) for f in trivia) + "</div></section>")
ml = [("liqui-moly/exportado/liqui-moly-verano-con-link.mp4", "Liqui Moly · verano, con link y cupón", "34 s · 1080p · el video vertical con el QR, el link de Mercado Libre y el cupón al costado")]
if any(hay(r) for r, _, _ in ml):
    partes.append('<section id="liqui"><h2><span class="tag">Liqui Moly</span> Mercado Libre y cupón HablemosDeMecanica</h2><p class="nota">Para cuando lo mencionan al aire. Link: <b>mercadolibre.com.ar/pagina/dazsa</b> · cupón <b>HablemosDeMecanica</b>. El QR lleva a la tienda. En vMix: la <b>placa</b> como imagen a pantalla completa y el <b>zócalo</b> como imagen en un Overlay (tiene transparencia).</p><div class="grilla">' +
                  "".join(tarjeta_video(r, t, n, False) for r, t, n in ml if hay(r)) +
                  "".join(f'<a class="png" href="{r}" download><img src="{r}" alt="" loading="lazy"><span>{t}</span></a>' for r, t in [("liqui-moly/exportado/liqui-moly-mercadolibre-placa.png", "Placa pantalla completa"), ("liqui-moly/exportado/liqui-moly-mercadolibre-zocalo.png", "Zócalo con QR (transparente)")] if hay(r)) +
                  "</div></section>")
tanda = [("tanda/exportado/Hablemos_de_Mecanica_tanda_publicitaria.mp4", "Tanda publicitaria · en loop", "4 min 44 s · 1080p · todo en pantalla grande: primero los videos de las marcas (con Nonno Autopartes y El Desborde mayorista), después los demás sponsors uno por vez"),
         ("tanda/exportado/tanda-volks-tootal.mp4", "Volks-Tootal · publicidad", "78 s · 1080p · video vertical en marco horizontal"),
         ("tanda/exportado/tanda-condistelec.mp4", "Condistelec · GPS Taller", "25 s · 1080p · video vertical en marco horizontal"),
         ("tanda/exportado/tanda-liqui-moly.mp4", "Liqui Moly · publicidad", "9 s · 1080p · video vertical en marco horizontal"),
         ("tanda/exportado/tanda-liqui-moly-2.mp4", "Liqui Moly · publicidad 2", "15 s · 1080p · video vertical en marco horizontal"),
         ("tanda/exportado/tanda-liqui-moly-horizontal.mp4", "Liqui Moly · publicidad 3", "17 s · 1080p · pantalla completa"),
         ("tanda/exportado/tanda-nonno-autopartes.mp4", "Nonno Autopartes", "40 s · 1080p · pantalla completa · vino sin sonido: lleva ambiente de boxes"),
         ("tanda/exportado/tanda-el-desborde.mp4", "El Desborde · mayorista", "12 s · 1080p · flyer animado, con ambiente de boxes")]
if any(hay(r) for r, _, _ in tanda):
    partes.append('<section id="tanda"><h2><span class="tag">Tanda</span> Publicidad de sponsors</h2><p class="nota">La tanda va en pantalla completa y <b>en loop</b> (en vMix: Add Input → Video, tildar Loop). Todo en grande: primero pasan los videos de las marcas, con su sonido, y después los sponsors uno por vez, con el logo en alta, su dato y su Instagram o WhatsApp, sobre un ambiente de boxes (autos en ralentí, pistola neumática, criquet, herramientas) hecho para el programa y libre de derechos. Abajo, los videos de las marcas sueltos.</p><div class="grilla dos">' +
                  "".join(tarjeta_video(r, t, n, False) for r, t, n in tanda if hay(r)) + "</div></section>")
partes.append('<section id="anim"><h2><span class="tag">Zócalos animados</span> Videos con transparencia</h2><p class="nota">Acá se ven sobre gris. Para vMix: el <b>.mov</b> (ProRes 4444 con alfa, se genera con <code>node exportar-video.js</code>) o el <b>.webm</b> con alfa de la carpeta <code>video/</code>.</p><div class="grilla tres">' +
              "".join(tarjeta_video("video/muestras/" + f, nombre(f).capitalize(), ("en loop" if "loop" in f else "entra, queda y sale"), "loop" in f).replace(f'<a href="video/muestras/{f}" download>', f'<a href="video/{f[:-4]}.webm" download>WebM con alfa · ' if hay("video/" + f[:-4] + ".webm") else f'<a href="video/muestras/{f}" download>').replace("Descargar · ", "", 1 if hay("video/" + f[:-4] + ".webm") else 0) for f in anim) + "</div></section>")
partes.append('<section id="png"><h2><span class="tag">PNG</span> Fijos, con transparencia</h2><p class="nota">Para cargar en vMix como imagen. Todos juntos en <a href="Hablemos_de_Mecanica_PNG.zip" download>Hablemos_de_Mecanica_PNG.zip</a>.</p><div class="grilla cuatro">' +
              "".join(f'<a class="png" href="png/{f}" download><img src="png/{f}" alt="" loading="lazy"><span>{html.escape(nombre(f))}</span></a>' for f in pngs if not f.startswith("sponsor-")) + "</div></section>")

pagina = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Hablemos de Mecánica · Producción</title>
<meta name="description" content="Producción en vivo de Hablemos de Mecánica (Nexo Studios): panel de gráfica y trivia para vMix, sponsors, tanda, loops y descargas.">
<link rel="icon" href="assets/logo.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Russo+One&family=Barlow+Condensed:ital,wght@0,700;0,800;1,800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root {{ color-scheme: dark; --rojo: #e3161f; --amarillo: #ffc21a; --blanco: #f4f6f7; --gris: #9aa1a8; --linea: #2b2e33; --panel: #131417;
  --cromo-borde: linear-gradient(90deg, #6d747a, #ffffff 30%, #9aa1a8 55%, #ffffff 80%, #6d747a); --cuadros: conic-gradient(#f4f6f7 25%, #0c0c0c 0 50%, #f4f6f7 0 75%, #0c0c0c 0); }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: radial-gradient(ellipse 80% 50% at 50% 0, rgba(227,22,31,.16), transparent 60%), #0a0b0c; color: var(--blanco); font: 15px/1.5 Inter, system-ui, sans-serif; }}
header {{ position: sticky; top: 0; z-index: 5; display: flex; align-items: center; gap: 18px; padding: 12px max(20px, env(safe-area-inset-left)); background: rgba(10,11,12,.92); backdrop-filter: blur(8px); border-bottom: 1px solid var(--linea); }}
header::after {{ content: ""; position: absolute; left: 0; right: 0; bottom: -4px; height: 4px; background: var(--cuadros) 0 0 / 8px 8px; opacity: .5; }}
header img {{ width: 92px; }}
header h1 {{ margin: 0; font: 400 24px "Russo One", sans-serif; text-transform: uppercase; line-height: 1.1; }}
header h1 small {{ display: block; font: 800 13px "Barlow Condensed", sans-serif; letter-spacing: .2em; color: var(--gris); }}
nav {{ margin-left: auto; display: flex; gap: 6px; flex-wrap: wrap; }}
nav a {{ color: var(--blanco); text-decoration: none; font: 800 14px "Barlow Condensed", sans-serif; letter-spacing: .12em; text-transform: uppercase; padding: 6px 12px; border: 1px solid var(--linea); border-radius: 8px; }}
nav a:hover, nav a:focus-visible {{ border-color: var(--rojo); outline: none; }}
main {{ max-width: 1400px; margin: 0 auto; padding: 10px 20px 60px; }}
section {{ padding-top: 34px; scroll-margin-top: 90px; }}
h2 {{ display: flex; align-items: center; gap: 14px; margin: 0 0 6px; font: 400 26px "Russo One", sans-serif; text-transform: uppercase; }}
.tag {{ display: inline-block; font: italic 800 16px "Barlow Condensed", sans-serif; letter-spacing: .16em; text-transform: uppercase; color: #fff; background: linear-gradient(180deg, #ff2a32, var(--rojo) 55%, #b30f16); padding: 3px 18px 2px; clip-path: polygon(8px 0, 100% 0, calc(100% - 8px) 100%, 0 100%); }}
.nota {{ color: var(--gris); margin: 0 0 16px; max-width: 80ch; }}
.nota b {{ color: var(--blanco); }}
code {{ font-size: 13px; background: #1c1e21; padding: 1px 6px; border-radius: 5px; }}
a {{ color: var(--amarillo); }}
.grilla {{ display: grid; gap: 18px; }}
.grilla.dos {{ grid-template-columns: repeat(auto-fit, minmax(min(100%, 520px), 1fr)); }}
.grilla.tres {{ grid-template-columns: repeat(auto-fit, minmax(min(100%, 360px), 1fr)); }}
.grilla.cuatro {{ grid-template-columns: repeat(auto-fill, minmax(min(100%, 240px), 1fr)); }}
.card, .vid, .png {{ position: relative; background: var(--panel); border: 1px solid var(--linea); border-radius: 14px; overflow: hidden; }}
.card::before, .vid::before {{ content: ""; position: absolute; left: 0; right: 0; top: 0; height: 3px; background: var(--cromo-borde); }}
.card {{ padding: 22px 22px 18px; }}
.card h3 {{ margin: 0 0 6px; font: 400 22px "Russo One", sans-serif; text-transform: uppercase; }}
.card p {{ margin: 0 0 14px; color: #c9cdd1; }}
.acciones {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 16px; }}
.btn {{ display: inline-block; padding: 10px 16px; border-radius: 10px; border: 1px solid #3a3d42; color: var(--blanco); text-decoration: none; font-weight: 600; background: #1c1e21; }}
.btn:hover, .btn:focus-visible {{ border-color: var(--rojo); outline: none; }}
.btn.rojo {{ background: var(--rojo); border-color: var(--rojo); }}
.teclas {{ display: grid; grid-template-columns: auto 1fr auto 1fr; gap: 4px 10px; margin: 0; font-size: 13px; color: var(--gris); }}
.teclas dt {{ font: 700 14px "Barlow Condensed", sans-serif; color: var(--blanco); background: #1e2023; border: 1px solid var(--linea); border-radius: 5px; padding: 0 7px; text-align: center; }}
.teclas dd {{ margin: 0; }}
.vid video {{ display: block; width: 100%; aspect-ratio: 16 / 9; background: #000; }}
.vid figcaption {{ display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 10px; padding: 10px 14px 12px; }}
.vid figcaption b {{ font: 800 18px "Barlow Condensed", sans-serif; letter-spacing: .04em; text-transform: uppercase; }}
.vid figcaption span {{ color: var(--gris); font-size: 13px; flex: 1 1 auto; }}
.vid figcaption a {{ font-size: 13px; white-space: nowrap; }}
.vid {{ margin: 0; }}
.png {{ display: block; color: var(--blanco); text-decoration: none; }}
.png img {{ display: block; width: 100%; aspect-ratio: 16 / 9; object-fit: contain; background: repeating-conic-gradient(#2a2d31 0 25%, #212327 0 50%) 0 0 / 22px 22px; }}
.png span {{ display: block; padding: 8px 12px; font: 700 14px "Barlow Condensed", sans-serif; letter-spacing: .04em; text-transform: uppercase; }}
.png:hover, .png:focus-visible {{ border-color: var(--rojo); outline: none; }}
.nexo {{ display: flex; flex-direction: column; align-items: flex-end; gap: 2px; text-decoration: none; color: var(--gris); }}
.nexo small {{ font: 800 10px "Barlow Condensed", sans-serif; letter-spacing: .18em; text-transform: uppercase; }}
.nexo img {{ width: 120px; }}
.hero {{ display: grid; grid-template-columns: minmax(0, 1.6fr) minmax(0, 1fr); gap: 28px; align-items: start; padding-top: 30px; }}
.hero .grande {{ font-size: clamp(30px, 4vw, 48px); line-height: 1.05; margin: 12px 0 10px; display: block; }}
.pasos {{ list-style: none; counter-reset: p; margin: 0; padding: 22px; background: var(--panel); border: 1px solid var(--linea); border-radius: 14px; display: grid; gap: 16px; align-self: start; align-content: start; }}
.pasos li {{ counter-increment: p; display: grid; grid-template-columns: 40px 1fr; gap: 12px; color: #c9cdd1; }}
.pasos li::before {{ content: counter(p); display: grid; place-items: center; width: 40px; height: 40px; border-radius: 10px; background: var(--rojo); font: 400 20px "Russo One", sans-serif; color: #fff; }}
.png img.zp {{ aspect-ratio: 1150 / 280; object-fit: cover; object-position: 0 97%; }}
.pasos b {{ color: var(--blanco); }}
.png span kbd {{ float: right; font: 700 13px "Barlow Condensed", sans-serif; background: #1e2023; border: 1px solid var(--linea); border-radius: 5px; padding: 0 7px; color: var(--amarillo); }}
footer {{ display: flex; align-items: center; gap: 18px; flex-wrap: wrap; max-width: 1400px; margin: 30px auto 0; padding: 26px 20px 40px; border-top: 1px solid var(--linea); color: var(--gris); }}
footer div {{ display: grid; flex: 1; }} footer b {{ color: var(--blanco); font: 400 18px "Russo One", sans-serif; text-transform: uppercase; }}
.f-hdm {{ width: 80px; }} .f-nexo {{ width: 170px; }}
@media (max-width: 960px) {{ .hero {{ grid-template-columns: 1fr; }} }}
@media (max-width: 720px) {{ .nexo {{ display: none; }} header {{ flex-wrap: wrap; }} nav {{ margin-left: 0; }} .teclas {{ grid-template-columns: auto 1fr; }} }}
</style></head>
<body>
<header><img src="{logo}" alt="Hablemos de Mecánica"><h1>Hablemos de Mecánica<small>Producción en vivo · Lunes 20 h</small></h1>
<nav aria-label="Secciones"><a href="#vivo">Al aire</a><a href="#sponsors">Sponsors</a><a href="#loops">Loops</a>{'<a href="#trivia">Trivia</a>' if trivia else ''}<a href="#liqui">Liqui Moly</a><a href="#tanda">Tanda</a><a href="#anim">Animados</a><a href="#png">PNG</a></nav><a class="nexo" href="https://www.instagram.com/nexo.studios.ar/" target="_blank" rel="noopener"><small>Una producción de</small><img src="{nexo}" alt="Nexo Studios"></a></header>
<main>{"".join(partes)}</main>
<footer><img src="{logo}" alt="" class="f-hdm"><div><b>Hablemos de Mecánica</b><span>Lunes 20 h · En vivo desde Nexo Studios por el canal de Hablemos de Mecánica</span></div><a href="https://www.instagram.com/nexo.studios.ar/" target="_blank" rel="noopener"><img src="{nexo}" alt="Nexo Studios" class="f-nexo"></a></footer>
</body></html>
'''
open(os.path.join(aqui, "index.html"), "w").write(pagina)
print("index.html listo")
