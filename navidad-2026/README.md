# Nochebuena 2026 · Nexo Studios

Historia vertical 1080×1920, 30 fps, 33,5 s: `Nexo_Nochebuena_2026.mp4` (H.264 + AAC, -14 LUFS, lista para Instagram, WhatsApp y TikTok).

- **Imagen:** un árbol hecho de luz que se dibuja en espiral, estrella con destello, nieve en dos planos, bokeh, estallido de chispas en «¡Feliz Navidad!», viñeta y grano de película. Paleta azul medianoche y oro champagne con acentos granate; tipografías Cinzel, Cormorant Garamond y Pinyon Script.
- **Música:** arreglo propio de «Noche de paz» (Gruber, 1818, dominio público): celesta, glockenspiel, arpa, cuerdas, cascabeles y campanas, sintetizados en `fuente/musica.py`. Sin derechos de terceros.
- **Voz:** locutora argentina (voz neural es-AR «Elena»), texto en `fuente/frases.txt`.

Flyers: `Nexo_Navidad_flyer_feed.png` (1080×1350) y `Nexo_Navidad_flyer_historia.png` (1080×1920), hechos con `fuente/flyer.html`.

Regenerar: servir `fuente/` por HTTP, `python3 musica.py 33.5 20.5` y `node render.js`, y unir video y `mezcla.wav` con ffmpeg.
