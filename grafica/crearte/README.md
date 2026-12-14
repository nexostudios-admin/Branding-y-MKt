# Crearte

**Programa que sale los lunes a las 18 h por Nexo Studios.**

Plataforma cultural, integrada y totalmente gratuita para los talentos de General San Martín.
IG [@crearte_san_martin](https://www.instagram.com/crearte_san_martin/) · [crearte.ar](https://crearte.ar)

## Gráfica en vivo (zócalos, títulos y mosca animados)

![Zócalo animado](vista-previa.gif)

![Vista previa](vista-previa.jpg)

Para vMix, en 1920×1080, con el mismo estilo de las placas: la "A" de pincelada, el trazo verde agua y la tipografía Saira Semi Condensed.

**Cómo se mueve:** la A entra girando, el trazo se pinta de izquierda a derecha y las letras aparecen una tras otra (≈1,2 s). Al salir, el texto se va, el trazo se borra hacia la derecha y la A se achica (≈0,7 s).

| Pieza | Dónde | Cómo se usa |
| --- | --- | --- |
| Control | `Crearte_grafica.html` (sin nada al final) | Panel para editar textos y sacar o poner cada capa con teclas o con el Stream Deck. |
| Salida | `Crearte_grafica.html#salida` | La ventana que captura vMix. Se sincroniza sola con la de control. |
| Solo mosca | `Crearte_grafica.html#mosca` | Logo de Crearte con el cartel "En vivo". |
| Videos con transparencia | `video/` | `.mov` QuickTime Animation con alfa: entra, queda 6 s y sale. Zócalos de Damián, Rober, Federico Ferrari, Gonzalo Salaya y Crearte, y los siete títulos. |
| PNG transparentes | `png/` o `Crearte_grafica_PNG.zip` | Las mismas piezas quietas, más la mosca con y sin "En vivo". |

Online: https://claude.ai/artifact/BRcnHeHdu1ABbf6WvpCjX8 (privada hasta que se comparta; para vMix conviene el archivo local, que funciona sin internet).

### En vMix

- **Con el panel (textos editables en el momento):** Add Input → Web Browser → `Crearte_grafica.html#salida`, 1920×1080 (fondo transparente). Si no sale transparente, Desktop Capture de una ventana de Chrome con `#salida`, fondo verde (tecla B) y Chroma Key. La ventana de control queda abierta en el monitor del operador.
- **Con los videos:** cada `.mov` como input de video y se lanza como overlay. Sirve para lo que ya está confirmado (conductores, Crearte y títulos).

### Teclas

| Tecla | Qué hace |
| --- | --- |
| `1`–`9` | Zócalo de esa persona (otra vez lo saca; si hay otro al aire, sale y entra el nuevo) |
| `Q` `W` `E` `R` `T` `Y` `U` `I` `O` | Título 1 a 9 |
| `0` / `P` / `L` | Saca el zócalo / el título / los dos |
| `M` | Mosca |
| `V` | Cartel "En vivo" |
| `B` | Fondo de la salida: transparente, verde o negro |
| `F` | Pantalla completa |

**Zócalos de fábrica:** 1 Damián Pagano · @damianpagano (Conducción) · 2 Rober Chiussi · @robertooscarchiussi (Co-conducción) · 3 Federico Ferrari (Director de Coral Joven) · 4 Gonzalo Salaya (Guionista) · 5 música en vivo, para completar en el panel · 6 CREARTE · @crearte_san_martin.

**Títulos de fábrica:** Esto es Crearte · Dirigir un coro joven · Escribir un guion · Desde el live set de Nexo · Lo que pasa esta semana en San Martín · Mostrá tu talento en crearte.ar · Todos los lunes, 18 h. Entre asteriscos va la parte en magenta.

### Editar y volver a exportar

- Se edita `fuente.html` y se corre `python3 build.py` (arma el archivo local y el online, con imágenes y tipografía adentro).
- `node exportar.js` vuelve a generar los PNG y los videos con los textos de fábrica (necesita Playwright y ffmpeg).
- `assets/`: la A recortada, el logo con letras blancas para usar sobre video y la tipografía.

## Logos (`logos/`)

| Archivo | Qué es |
| --- | --- |
| `crearte-logo-transparente.png` | Logo completo "CreArte" (A de pincelada multicolor + lettering negro), fondo transparente, 1312×1199. La versión de mejor calidad. |
| `crearte-logo-fondo-blanco.png` | Logo completo sobre blanco, 1080×1350 (formato post de IG). |
| `crearte-a-sola.png` | Solo la "A" de pincelada, 1080×1350. |

## Placas de crédito (`placas/`)

PNG de 1080×1350 (4:5, IG): la "A" a la izquierda, trazo de pincel verde agua y el texto "Nombre - @usuario", en la franja inferior.

- `placa-rober-chiussi.png` — Rober Chiussi · @robertooscarchiussi
- `placa-damian-pagano.png` — Damián Pagano · @damianpagano
- `placa-crearte.png` — CREARTE · @crearte_san_martin

## Guion técnico

- Lunes 14/12, 18 a 19 h en vivo, con entrevistas a Federico Ferrari (Coral Joven) y Gonzalo Salaya (guionista): `pilotos/crearte/` (página para celular y PDF). Online: https://claude.ai/artifact/MjQzpJTvbmynKkiEgvyBcJ

## Referencias (`referencias/`)

- `instagram-crearte-san-martin.jpg` — captura del perfil de Instagram.
