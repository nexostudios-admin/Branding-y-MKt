# Mesa Abierta · Propuesta comercial de proyección

Cuatro PDF verticales (1080×1920, para leer en el celular) con la propuesta de proyección de Mesa Abierta, un streaming de juegos de mesa: comunidad de juegos de mesa de habla hispana, branding, mercado, lanzamiento y crecimiento.

| PDF | Páginas | Contenido |
|---|---|---|
| `Mesa_Abierta_01_Propuesta.pdf` | 8 | Idea, perfiles de la comunidad, las cinco reglas del formato, escaleta de 2 h, sistema de fichas, branding y paquetes de Nexo |
| `Mesa_Abierta_02_Mercado.pdf` | 7 | Mercado mundial, España, Latinoamérica, tendencias, el hueco de contenido y rubros (con fuentes) |
| `Mesa_Abierta_03_Lanzamiento.pdf` | 7 | Fases 0 a 3 (seis meses), semana tipo de contenido, plataformas y metas |
| `Mesa_Abierta_04_Proyeccion.pdf` | 7 | Audiencia del primer año, salidas por mes, ingresos, paquetes para marcas, tres temporadas y próximos pasos |

## Editar y regenerar

- Fuentes HTML: `01-propuesta.html` … `04-proyeccion.html`. Estilos comunes en `base.css`; `dados.js` dibuja los dados y los puntos de avance del pie.
- Tipografías y logo de Nexo se toman de `../cafe-con-pips/` (carpeta de otra propuesta, compartida solo por los recursos).
- Regenerar: `node render.js 01-propuesta.html Mesa_Abierta_01_Propuesta.pdf` (avisa con `DESBORDE` si algo pisa el pie).

## Para revisar antes de enviar

- Precios: toman como base las tarifas de la propuesta de producción de Café con Pips (episodio completo $835.000, identidad $350.000, gráfica $300.000). El paquete «Arranque» ($1.260.000) es la suma de identidad + gráfica + piloto con producción + edición. «Proyección» queda a cotizar.
- Audiencia: usa los rangos conservador/base de Nexo para un programa semanal; la curva mes a mes es una estimación.
- El logo (`img/logo-mesa-abierta.svg`: la mesa vista desde arriba es un dado, con cinco lugares ocupados y uno libre) es un concepto; se desarrolla en el módulo de identidad.
- El mapa de «el casillero que nadie ocupa» es una lectura de Nexo, no una medición.
