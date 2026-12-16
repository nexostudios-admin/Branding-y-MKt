# FABBenok × Huelga Afectiva · operación editorial

Plan del 15 de diciembre de 2026 al 31 de marzo de 2027: 9 piezas diarias por cuenta (3 posts, 3 carruseles y 3 reels). **Están escritas las 1.926 piezas** (642 de cada formato) en 16 semanas, con imágenes, música original y reels en video.

Web privada (usuario y clave): https://nexostudios-admin.github.io/Branding-y-MKt/fabbenok/ — elegí la semana arriba (agrupadas por mes) y después el día.

## Qué hay

| Carpeta | Qué es |
|---|---|
| `plan/temporada.json` · `plan/semanas/semana-NN.json` | El plan de la temporada: tema del mes, subtema de cada semana, fechas especiales y cada lugar (fecha, hora, formato, plano, foto y texto aprobado asignado). Lo genera `plan/temporada.py`. |
| `plan/brief_redaccion.md` · `plan/validar.py` | La guía de redacción (voces, reglas, campos de cada plano) y el validador que se corre en cada semana: `python3 plan/validar.py semana-NN fab|ha`. |
| `semana-NN/datos/*.json` | **La fuente de todo**: un archivo por marca y formato. Se edita acá y se regenera lo demás. |
| `PROYECTO/<MARCA>/<MES>/SEMANA_NN/` | Las piezas finales: posts y diapositivas 1080×1350, portadas 1080×1920, reels MP4 1080×1920 con música. En el repo está solo la semana 01; las demás se generan con `plantillas/producir.sh` y se publican cifradas en la web. |
| `plantillas/render.html` | Los 20 planos maestros (12 originales + 8 de tendencia) y el encuadre de fotos por punto focal. |
| `plantillas/reel.html` · `exportar_reels.js` | El motor de reels: arma cada video cuadro a cuadro a partir del storyboard con tipografía cinética. |
| `plantillas/sonido/` | Música original: `componer.py` (semana 01, recetas a mano) y `temporada.py` (semanas 02–16, receta según la indicación musical de cada reel). |
| `assets/fotos/catalogo.js` | Las fotos reales con su punto focal (dónde está la cara) y qué evitar del fondo; `bn/` son las versiones en blanco y negro para video. |
| `assets/video/` | Videos reales de Fabricio y `clips.js`, con los tramos que usan los reels. `plantillas/clips.js` arma los cuadros en blanco y negro. |
| `web/` | La web: `USUARIO=… CLAVE=… node web/build.js` genera `web/dist/` cifrado (la clave no se guarda en ningún archivo). Para publicar, copiar `web/dist/` a la carpeta `fabbenok/` de la rama `gh-pages`. |
| `direccion/` | Dirección creativa: tendencias, laboratorio A/B/C de piezas clave y sonido. |

## Formatos de tendencia (nuevos desde la semana 02)

| FABBenok | Huelga Afectiva |
|---|---|
| **FB-07 Revista:** tapa editorial con volanta, titular gigante, bajada en serif y número de serie. | **HA-07 Ticket:** lo que costó un vínculo, impreso como ticket de almacén. |
| **FB-08 Proceso visible:** texto a máquina con una palabra tachada y la corrección a mano. | **HA-08 Notas del celular:** el borrador que no se mandó, con una línea tachada. |
| **FB-09 Collage:** recorte de Fabricio con borde blanco, bloque azul y tira de papel con cinta. | **HA-09 Poema borrado:** una prosa cotidiana tapada en negro que deja ver el poema. |
| **FB-10 Fotocopia:** foto en alto contraste con trama, texto en tiras y sello amarillo. | **HA-10 Definición:** una palabra como entrada de diccionario íntimo. |

En los reels, cada escena tiene su animación: golpe, tachado, máquina, foto, lista, contador y subrayado (FABBenok); palabra, pincel, carta, notas, ticket, afiche, foto y borrado (Huelga). Todos cierran con la placa de firma.

## Cómo se produce una semana

```bash
python3 plan/validar.py semana-NN fab && python3 plan/validar.py semana-NN ha
plantillas/producir.sh semana-NN      # imágenes + música + reels en video
USUARIO=… CLAVE=… node web/build.js   # web cifrada (solo cambia lo que cambió)
```

## Reglas que cuida la producción

- Los textos aprobados van palabra por palabra y **nunca se intervienen en pantalla**: si un plano tacha o borra, en un texto aprobado no lo hace.
- La firma del autor no se toca; las fotos de Fabricio no se retocan y se encuadran por la cara, sin deformar.
- Sin cigarrillos ni alcohol (el validador rechaza esas palabras), sin marcas ni política. En Huelga Afectiva no hay azul, dorado ni sepia.

## Decisiones pendientes para la dirección creativa

1. **Aprobación de textos:** 119 piezas usan texto aprobado de la biblioteca; las otras 1.807 son borradores escritos siguiendo la guía. Nada en borrador debería salir sin aprobación.
2. **La biblioteca aprobada es chica:** 12 frases, 6 poemas y algunas frases de colecciones para 16 semanas, así que cada texto aprobado vuelve varias veces en la temporada. Sumar textos aprobados reduce la repetición.
3. **Primera persona:** los FB-06 de FABBenok y varias cartas de Huelga hablan en primera persona con escenas generales (un andén, una abuela, un hermano). No son datos de la vida real, pero conviene que cada autor confirme que se siente cómodo diciéndolas.
4. **Fe y fechas religiosas:** hay referencias bíblicas parafraseadas (como mucho una o dos por semana) y piezas para Miércoles de Ceniza, Domingo de Ramos y Semana Santa. En Huelga Afectiva se tratan desde lo familiar.
5. **Fotos y videos:** hay 18 fotos reales y 3 videos (traje en la calle, golf, manejando). Los videos abren una escena en 104 reels (`assets/video/clips.js`). Con más material alcanza con sumarlo al catálogo, marcar el punto de la cara y correr `plan/material_nuevo.py`. Hay tres cosas para confirmar:
   - **La foto del jardín con la taza quedó afuera.** Es té, pero se puede leer como alcohol.
   - **La foto de la ventana está editada con Meta AI.** Hay que confirmar que la cara no haya cambiado.
   - **El video del auto muestra a Fabricio manejando y filmando,** con la camiseta de Racing.
6. **Reels:** los videos son versiones en motion graphics (tipografía cinética, fotos y música). Los storyboards siguen sirviendo para filmar versiones con cámara.
7. **Voz en off:** donde el guion tiene voz, va como subtítulo; la música ya está mezclada más baja para dejarle lugar cuando se grabe.
8. **Web:** las imágenes se ven en calidad completa y los videos a 720×1280, para que el sitio entre en el límite de 1 GB de GitHub Pages. Los originales a 1080×1920 se regeneran con `producir.sh`.

## Referencia (conversación de estrategia)

- Lemas: **FABBenok · Ideas que mueven.** · **Huelga Afectiva · Palabras que dejan huella.** Van en la diapositiva de cierre de cada carrusel. Concepto rector: *Ideas que despiertan. Palabras que transforman. Imágenes que permanecen.*
- Seis formatos recurrentes (01 Una idea, una imagen · 02 Dibujos que hablan · 03 Pensamientos incómodos · 04 Conversaciones con uno mismo · 05 La sociedad en un dibujo · 06 Cartas que nunca envié): cada pieza del documento de aprobación dice a cuál pertenece.
- Frases de las colecciones que quedan para la semana 02: «NO TODO LO QUE PENSÁS ES LO QUE CREÉS.» y «Tu entorno también puede convertirse en tu límite.» (de Huelga, «Amar sin pertenecer» ya es el título del poema 01).
- Frases en borrador que salieron de la grilla al entrar las aprobadas (reservadas por si se quieren usar): «Rezar y trabajar no compiten. Se turnan.» · «Insistir no es repetir. Es volver con algo aprendido.» · «No necesitás permiso para empezar algo que nadie te pidió.» · «Nadie que te enseñó a querer se va del todo.» · «Despedirse también puede ser una forma de respeto.»
- El estilo de referencia (Ulises Bahena: metáforas con animales, personajes y dibujo animado) pide ilustración de verdad. Las ilustraciones de línea de acá alcanzan para posts; para «Dibujos que hablan» animados hace falta un ilustrador o animador, o las imágenes de referencia para definir el trazo.
