# Copia a una carpeta lo que hace falta para la web pública (GitHub Pages): la web de producción, los paneles y las descargas.
# Uso: python3 publicar.py /ruta/al/checkout/de/gh-pages/hablemos-de-mecanica
import os, shutil, sys, glob
aqui = os.path.dirname(os.path.abspath(__file__)); dest = sys.argv[1]
PATRONES = ["index.html", "Hablemos_de_Mecanica_grafica.html", "Consola_del_Mago_Hablemos_de_Mecanica.html", "Hablemos_de_Mecanica_PNG.zip", "muestra-animaciones.mp4", "vista-previa.jpg",
            "assets/logo.png", "assets/nexo.png", "centro/portadas/*.jpg", "png/*.png", "video/*.webm", "video/muestras/*.mp4",
            "loops/*.mp4", "trivia/Hablemos_de_Mecanica_trivia.html", "trivia/exportado/*", "ruleta/Hablemos_de_Mecanica_ruleta.html", "tanda/exportado/*.mp4", "cierre/exportado/*.mp4", "saludos/exportado/*.mp4", "liqui-moly/exportado/*"]
if os.path.isdir(dest): shutil.rmtree(dest)
n = tam = 0
for p in PATRONES:
    for f in glob.glob(os.path.join(aqui, p)):
        r = os.path.relpath(f, aqui); d = os.path.join(dest, r); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copy2(f, d)
        n += 1; tam += os.path.getsize(f)
print(n, "archivos,", round(tam / 1e6), "MB en", dest)
