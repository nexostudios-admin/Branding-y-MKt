# Mesa Abierta · Propuesta de Nexo Studios

Cuatro PDF verticales (1080×1920, para leer en el celular) con la propuesta de estructura, branding y proyección de Nexo para Mesa Abierta, el show de variedades en vivo de Guido y sus amigos con juegos de mesa como punto de partida.

Base: el dossier del proyecto (v5, nov. 2026): concepto, formato semanal de 2 h en YouTube con Kick como complemento, las cinco secciones (La Mesa Decide, Desafío Improvisado, La Gran Partida, El Pacto de la Semana, La Mesa Manda) y la temporada piloto de tres meses y unas doce emisiones. Lo que agrega Nexo aparece marcado como propuesta o idea.

Colores de Argentina: azul noche, celeste, blanco y sol.

| PDF | Páginas | Contenido |
|---|---|---|
| `Mesa_Abierta_01_Propuesta.pdf` | 8 | Concepto, formato, secciones, cinco jugadas de Nexo, audiencia, branding y lo que aporta Nexo |
| `Mesa_Abierta_02_Mercado.pdf` | 7 | Mercado mundial, España, Latinoamérica, tendencias, el hueco de contenido y rubros (con fuentes) |
| `Mesa_Abierta_03_Lanzamiento.pdf` | 7 | Antes del aire y las doce emisiones del piloto en tres etapas, semana tipo, plataformas y metas |
| `Mesa_Abierta_04_Proyeccion.pdf` | 7 | Audiencia del primer año, salidas por mes, cómo se sostiene, lugares para marcas, horizonte y próximos pasos |

## Editar y regenerar

- Fuentes HTML: `01-propuesta.html` … `04-proyeccion.html`. Estilos comunes en `base.css`; `dados.js` dibuja los dados y los puntos de avance del pie.
- `img/logo-mesa-abierta.svg`: concepto de logo (la mesa vista desde arriba es un dado; cinco lugares ocupados y uno libre, un sol). `img/sol.svg`: sol decorativo.
- Tipografías y logo de Nexo se toman de `../cafe-con-pips/` (carpeta de otra propuesta, compartida solo por los recursos).
- Regenerar: `node render.js 01-propuesta.html Mesa_Abierta_01_Propuesta.pdf` (avisa con `DESBORDE` si algo pisa el pie).

## Para revisar antes de enviar

- Sin precios: el proyecto está en etapa de armado de la estructura del programa.
- Audiencia: rangos de referencia de Nexo para un programa semanal; no son resultados garantizados, en línea con el dossier.
- Tiempos de la emisión (apertura, tres bloques, cierre), la tabla de la temporada, la silla libre y el horizonte de la tercera temporada son ideas de Nexo para conversar.
- El mapa de «el casillero que nadie ocupa» es una lectura de Nexo, no una medición.
