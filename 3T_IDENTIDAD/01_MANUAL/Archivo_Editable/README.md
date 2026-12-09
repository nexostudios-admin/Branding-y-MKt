# Archivo editable del manual

`Manual_de_Marca_3T.html` + `manual.css` son la fuente del PDF. Se abren en cualquier navegador
(cada página es un A4) y usan los logos, íconos y tipografías de las carpetas hermanas por ruta relativa,
así que hay que conservar la estructura de `3T_IDENTIDAD/`.

- Cambios de estilo: editar `manual.css`.
- Cambios de contenido: editar `../../_fuentes/manual.py` y regenerar (`python3 manual.py`), luego `node render_pdf.js`.
- También se puede imprimir a PDF desde Chrome: Imprimir → Guardar como PDF → márgenes: ninguno → gráficos de fondo: activado.
