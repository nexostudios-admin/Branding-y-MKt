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
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(aqui, r)], capture_output=True, text=True).stdout or 4)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(min(5.0, dur * .45)), "-i", os.path.join(aqui, r), "-frames:v", "1", "-vf", "scale=640:-2", "-q:v", "4", abs_], check=True)
    return dest
def tarjeta_video(r, titulo, nota, loop=True):
    return f'''<figure class="vid"><video src="{r}" poster="{portada(r)}" controls preload="none" {"loop" if loop else ""} playsinline></video>
<figcaption><b>{html.escape(titulo)}</b><span>{html.escape(nota)}</span><a href="{r}" download>Descargar · {mb(r)}</a></figcaption></figure>'''

loops = [("loops/Hablemos_de_Mecanica_loop_previa.mp4", "Previa · antes de salir al aire", "30 s · 1080p60 · con sonido de motor · en loop"),
         ("loops/Hablemos_de_Mecanica_loop_ya_volvemos.mp4", "Ya volvemos · tanda", "20 s · 1080p60 · con sonido de motor · en loop")]
trivia = [f for f in lista("trivia/exportado", ".mp4")]
anim = lista("video/muestras", ".mp4")
pngs = lista("png", ".png")

partes = []
partes.append('''<section id="vivo"><h2><span class="tag">En vivo</span> Para operar el programa</h2>
<p class="nota">Abrí el <b>control</b> en una ventana de Chrome y la <b>salida</b> en otra, en la misma compu: se sincronizan solas. En vMix, la salida va como <i>Web Browser</i> (1920×1080).</p>
<div class="grilla dos">
<article class="card"><h3>Gráfica en vivo</h3><p>Mosca, zócalos de panelistas y sponsors, trivia y mensaje por WhatsApp, redes (me gusta, seguinos, suscribite), rotador de sponsors y contador de personas.</p>
<div class="acciones"><a class="btn rojo" href="Hablemos_de_Mecanica_grafica.html" target="_blank">Abrir control</a><a class="btn" href="Hablemos_de_Mecanica_grafica.html#salida" target="_blank">Salida para vMix</a><a class="btn" href="Hablemos_de_Mecanica_grafica.html#mosca" target="_blank">Solo mosca</a></div>
<dl class="teclas"><dt>1–9</dt><dd>Panelistas</dd><dt>Q–P</dt><dd>Sponsors</dd><dt>A · S</dt><dd>Trivia · Mensaje</dd><dt>N</dt><dd>Redes</dd><dt>J</dt><dd>Rotador</dd><dt>C</dt><dd>Contador</dd><dt>M · V</dt><dd>Mosca · En vivo</dd><dt>0 · L</dt><dd>Sacar zócalo · todo</dd></dl></article>
<article class="card"><h3>Trivia</h3><p>Pantalla completa con la pregunta, opciones A a D, WhatsApp, cuenta regresiva y la respuesta correcta revelada en dorado. Se cargan varias preguntas y se pasa de una a otra.</p>
<div class="acciones"><a class="btn rojo" href="trivia/Hablemos_de_Mecanica_trivia.html" target="_blank">Abrir control</a><a class="btn" href="trivia/Hablemos_de_Mecanica_trivia.html#salida" target="_blank">Salida para vMix</a></div>
<dl class="teclas"><dt>T</dt><dd>Mostrar / sacar</dd><dt>R</dt><dd>Revelar respuesta</dd><dt>C</dt><dd>Cuenta regresiva</dd><dt>← →</dt><dd>Otra pregunta</dd><dt>B</dt><dd>Fondo: taller, transparente, verde</dd></dl></article>
</div></section>''')
partes.append('<section id="loops"><h2><span class="tag">Loops</span> Pantalla completa con sonido</h2><p class="nota">En vMix: <i>Add Input → Video</i> y tildar <b>Loop</b>. Empalman sin corte.</p><div class="grilla dos">' +
              "".join(tarjeta_video(r, t, n) for r, t, n in loops if hay(r)) + "</div></section>")
if trivia:
    desc = {"entrada": "La pregunta entrando · 4 s", "loop": "La pregunta en pantalla, en movimiento · 14 s · en loop", "respuesta": "Se revela la respuesta correcta · 8 s"}
    partes.append('<section id="trivia"><h2><span class="tag">Trivia del lunes</span> En video</h2><p class="nota">Por si se prefiere el video en vez del HTML: <i>entrada</i>, después <i>loop</i> mientras la gente responde, y <i>respuesta</i> al revelar. Los PNG están en <code>trivia/exportado/</code>.</p><div class="grilla tres">' +
                  "".join(tarjeta_video("trivia/exportado/" + f, nombre(f).capitalize(), next((v for k, v in desc.items() if k in f), ""), "loop" in f) for f in trivia) + "</div></section>")
tanda = [("tanda/exportado/Hablemos_de_Mecanica_tanda_completa.mp4", "Tanda completa · pantalla grande", "2 min 39 s · 1080p · apertura, los 11 sponsors, los dos videos y cierre"),
         ("tanda/exportado/tanda-volks-tootal.mp4", "Volks-Tootal · publicidad", "78 s · 1080p · video vertical en marco horizontal"),
         ("tanda/exportado/tanda-liqui-moly.mp4", "Liqui Moly · publicidad", "9 s · 1080p · video vertical en marco horizontal")]
if any(hay(r) for r, _, _ in tanda):
    partes.append('<section id="tanda"><h2><span class="tag">Tanda</span> Publicidad de sponsors</h2><p class="nota">Los videos verticales de los sponsors, pasados a 16:9 con el marco del programa. Se rearman con <code>node tanda/exportar-tanda.js</code>.</p><div class="grilla dos">' +
                  "".join(tarjeta_video(r, t, n, False) for r, t, n in tanda if hay(r)) + "</div></section>")
partes.append('<section id="anim"><h2><span class="tag">Zócalos animados</span> Videos con transparencia</h2><p class="nota">Acá se ven sobre gris. Para vMix: el <b>.mov</b> (ProRes 4444 con alfa, se genera con <code>node exportar-video.js</code>) o el <b>.webm</b> con alfa de la carpeta <code>video/</code>.</p><div class="grilla tres">' +
              "".join(tarjeta_video("video/muestras/" + f, nombre(f).capitalize(), ("en loop" if "loop" in f else "entra, queda y sale"), "loop" in f).replace(f'<a href="video/muestras/{f}" download>', f'<a href="video/{f[:-4]}.webm" download>WebM con alfa · ' if hay("video/" + f[:-4] + ".webm") else f'<a href="video/muestras/{f}" download>').replace("Descargar · ", "", 1 if hay("video/" + f[:-4] + ".webm") else 0) for f in anim) + "</div></section>")
partes.append('<section id="png"><h2><span class="tag">PNG</span> Fijos, con transparencia</h2><p class="nota">Para cargar en vMix como imagen. Todos juntos en <a href="Hablemos_de_Mecanica_PNG.zip" download>Hablemos_de_Mecanica_PNG.zip</a>.</p><div class="grilla cuatro">' +
              "".join(f'<a class="png" href="png/{f}" download><img src="png/{f}" alt="" loading="lazy"><span>{html.escape(nombre(f))}</span></a>' for f in pngs) + "</div></section>")

pagina = f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Hablemos de Mecánica · Centro de control</title>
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
@media (max-width: 720px) {{ header {{ flex-wrap: wrap; }} nav {{ margin-left: 0; }} .teclas {{ grid-template-columns: auto 1fr; }} }}
</style></head>
<body>
<header><img src="{logo}" alt="Hablemos de Mecánica"><h1>Hablemos de Mecánica<small>Centro de control · Nexo Studios · Lunes 20 h</small></h1>
<nav aria-label="Secciones"><a href="#vivo">En vivo</a><a href="#loops">Loops</a>{'<a href="#trivia">Trivia</a>' if trivia else ''}<a href="#tanda">Tanda</a><a href="#anim">Zócalos animados</a><a href="#png">PNG</a></nav></header>
<main>{"".join(partes)}</main>
</body></html>
'''
open(os.path.join(aqui, "index.html"), "w").write(pagina)
print("index.html listo")
