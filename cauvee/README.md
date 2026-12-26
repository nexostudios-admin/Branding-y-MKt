# Cauveé: zócalo y mosca
- `propuesta-cauvee.png`: lámina de presentación. `video/demo_*.mp4`: demos.
- `png/`: piezas fijas con transparencia.
- `video/*.mov`: ProRes 4444 con transparencia, 30 fps (no se versionan por peso). Se regeneran con `NODE_PATH=$(npm root -g) node fuente/render.js` (requiere Playwright y ffmpeg).
- Textos y colores: `fuente/zocalo.html`. Logo: `fuente/logo.js`, redibujado desde capturas; reemplazar por el vector original.
