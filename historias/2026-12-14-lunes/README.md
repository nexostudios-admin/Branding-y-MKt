# Historias de Instagram · Lunes 14/12

Tres historias animadas 1080×1920 (9:16), 30 fps, H.264 + AAC, con música original sintetizada (sin copyright). Todas cierran con el logo de Nexo Studios.

| Archivo | Duración | Contenido |
|---|---|---|
| `out/1-grilla-hoy-lunes.mp4` | 14 s | HOY · LUNES 14/12 → 18 h CreArte → 20 h Hablemos de Mecánica → cierre Nexo |
| `out/2-crearte-18hs.mp4` | 12 s | Pinceladas de color, el logo se "pinta", 18 HS → cierre Nexo |
| `out/3-hablemos-de-mecanica-20hs.mp4` | 12 s | Tacómetro que acelera, golpe del logo con chispas, 20 HS → cierre Nexo |

Orden sugerido para publicar: 1 → 2 → 3.

## Cómo regenerar
```
python3 musica.py grilla out/grilla.wav          # música (numpy)
node render.js grilla /tmp/fr-grilla 30          # cuadros (Playwright)
ffmpeg -framerate 30 -i /tmp/fr-grilla/f%04d.jpg -i out/grilla.wav -c:v libx264 -crf 16 -pix_fmt yuv420p -c:a aac -b:a 256k -shortest out/1-grilla-hoy-lunes.mp4
```
Vista previa en vivo: abrir `historia.html?s=grilla` (o `crearte`, `mecanica`) en el navegador.
Para otro día: cambiar fecha y horarios en `historia.html`.
