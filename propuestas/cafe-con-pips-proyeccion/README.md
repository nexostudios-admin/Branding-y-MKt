# Café con Pips · Propuesta comercial de proyección

Cuatro PDF verticales (1080×1920, para leer en el celular) que convierten la propuesta de producción de `../cafe-con-pips/` en una propuesta de proyección: comunidad de juegos de mesa de habla hispana, branding, mercado, lanzamiento y crecimiento.

| PDF | Páginas | Contenido |
|---|---|---|
| `Cafe_con_Pips_01_Propuesta.pdf` | 8 | Idea, perfiles de la comunidad, las cinco reglas del formato, escaleta de 2 h, sistema de pips, branding y paquetes de Nexo |
| `Cafe_con_Pips_02_Mercado.pdf` | 7 | Mercado mundial, España, Latinoamérica, tendencias, el hueco de contenido y rubros (con fuentes) |
| `Cafe_con_Pips_03_Lanzamiento.pdf` | 7 | Fases 0 a 3 (seis meses), semana tipo de contenido, plataformas y metas |
| `Cafe_con_Pips_04_Proyeccion.pdf` | 7 | Audiencia del primer año, salidas por mes, ingresos, paquetes para marcas, tres temporadas y próximos pasos |

## Editar y regenerar

- Fuentes HTML: `01-propuesta.html` … `04-proyeccion.html`. Estilos comunes en `base.css`; `dados.js` dibuja los dados y los pips del pie.
- Tipografías y logo de Nexo se toman de `../cafe-con-pips/`.
- Regenerar: `node render.js 01-propuesta.html Cafe_con_Pips_01_Propuesta.pdf` (avisa con `DESBORDE` si algo pisa el pie).

## Para revisar antes de enviar

- Precios: salen de la propuesta de producción (episodio completo $835.000, identidad $350.000, gráfica $300.000). El paquete «Arranque» ($1.260.000) es la suma de identidad + gráfica + piloto con producción + edición. «Proyección» queda a cotizar.
- Audiencia: usa los rangos conservador/base de Nexo para un programa semanal; la curva mes a mes es una estimación.
- El logo es un concepto; se desarrolla en el módulo de identidad.
- El mapa de «el casillero que nadie ocupa» es una lectura de Nexo, no una medición.
