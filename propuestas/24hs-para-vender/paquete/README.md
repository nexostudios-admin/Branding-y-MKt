# 24 hs para vender: paquete

- `../pdf/horizontal` y `../pdf/vertical`: las seis piezas en cada formato.
- `../logos`: logo e isotipo en SVG y PNG.
- `sistema.js`: estilos y componentes. Cada pieza tiene su archivo de contenido (`manual.js`, `programa.js`, `sponsor.js`, `comercial.js`, `casting.js`, `token.js`).
- `node build.js [pieza]` vuelve a generar los PDF.
- `escenas/`: modelos 3D en Python (Blender como módulo `bpy`) y el retoque de color.
