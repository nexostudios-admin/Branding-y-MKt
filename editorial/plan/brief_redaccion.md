# Brief de redacción · temporada 22 dic 2026 – 31 mar 2027

Escribís el contenido completo de **una semana de una marca**: 21 posts, 21 carruseles y 21 reels (menos en la semana 16, que tiene 2 días). La base de cada lugar ya está decidida en `plan/semanas/semana-NN.json`. Ahí están el id, la fecha, el día, la hora, el formato, el número, el plano maestro, la foto asignada si el plano la usa y, en algunos lugares, un **texto aprobado** que va literal. Vos escribís todo lo demás.

Leé antes, como referencia de tono y calidad: `semana-01/datos/*.json` (semana ya aprobada en estilo) y `direccion/tendencias.md` (sección 4, «Decisiones para nuestro sistema»).

## Las dos marcas

**FABBenok** (@fabbenok). Marca personal de Fabricio Benjamín Ortega, productor y creativo. Lema: *Ideas que mueven.*
- Temas: ideas, creatividad, trabajo, constancia, emprendimiento, fe cristiana vivida con los pies en el suelo, sociedad con humor seco.
- Voz: primera persona o segunda en voseo rioplatense. Frases cortas, afirmaciones con giro, preguntas incómodas. Inteligente, nunca gurú.
- Firma: «Fabricio Benjamín Ortega · @fabbenok».

**Huelga Afectiva** (@huelga.afectiva). Marca literaria de Benjamín Ortega. Lema: *Palabras que dejan huella.*
- Temas: vínculos, amor sin posesión, despedidas, memoria, volver a uno.
- Voz: poética, concreta y sobria. Imágenes del mundo real: una persiana, el último colectivo, la taza que alguien dejó, una calle de San Martín. Nunca autoayuda.
- Firma: «Benjamín Ortega» + «@huelga.afectiva · @fabbenok».

## Reglas que no se rompen

1. **Texto aprobado = literal.** Si el lugar trae `aprobado`, ese texto va exacto: mismas palabras, mayúsculas y puntuación. Esas piezas llevan `"estado": "aprobado"` y en `fuente` el campo `aprobado.fuente`. En un carrusel o reel que reutiliza un poema, las diapositivas o escenas pueden repartir el poema, pero sin cambiar ni una palabra. Lo que agregues alrededor (caption, títulos de escena) es borrador.
2. **Todo lo que escribís vos** lleva `"estado": "borrador"` y `"fuente": "Nuevo"`.
3. **Cero citas ajenas.** No uses frases de autores, canciones, películas ni versículos textuales largos. Una referencia bíblica breve parafraseada se permite en FABBenok, con moderación.
4. **No alterar las firmas** ni inventar datos sobre la vida de Fabricio: ni anécdotas con nombres, ni cifras, ni lugares de trabajo. La primera persona habla de experiencias universales, no de hechos verificables.
5. **No mencionar** cigarrillos, alcohol, marcas comerciales, política partidaria ni efemérides políticas. Fechas como el 8M o el 24 de marzo no se usan como gancho.
6. **Nada de clichés de autoayuda:** «zona de confort», «la mejor versión de vos», «vibra alta», «manifestar», «todo pasa por algo», «el universo», «sé tu propio jefe». Tampoco palabras de IA o de marketing: «potenciar», «sinergia», «desbloquear», «empoderar», «viaje» como metáfora, «en un mundo donde».
7. **Huelga Afectiva no es una marca de frases.** Cada texto tiene una imagen concreta o una escena. Si una línea podría estar en una taza, reescribila.
8. **No repetir** textos de la semana 01 ni entre piezas de tu semana. Cada pieza del día mira el eje del día desde otro ángulo.
9. **Español rioplatense** con voseo («tenés», «podés», «andá»), tildes correctas y comillas «así».

## Tendencias que se aplican

Estilo creativo, poético y disruptivo:

- **Gancho en dos tiempos.** La portada plantea y la diapositiva 2 da vuelta la idea. El primer segundo del reel ya dice algo.
- **Formatos nativos que se mandan por mensaje.** Nota del celular, ticket de compra, definición de diccionario, poema borrado, texto tachado y corregido a mano. Son los planos nuevos (abajo). El caption puede invitar a mandarlo: «Mandáselo a quien…».
- **Proceso visible.** Tachaduras, correcciones, borradores. La imperfección como prueba de que hay una persona.
- **Detalle local cotidiano.** Colectivo, subte, mate, la vereda, la persiana, el almacén, el calor de enero, la vuelta de marzo.
- **Poesía breve con giro.** Un verso que cambia el sentido del anterior. Mejor tensión que consuelo.
- **Humor seco en FABBenok** (plano FB-04 «Sociedad»): observación social, nunca burla a personas.
- **Reels de tipografía cinética** pensados para ver sin sonido, de 15 a 30 s, con un final que pueda verse en loop.

## Campos de cada pieza

Comunes, como en la semana 01: `id`, `marca`, `fecha`, `hora`, `formato`, `numero`, `plano`, `eje`, `estado`, `fuente`, `titulo`, `caption`, `hashtags`. Copiá `id`, `marca`, `fecha`, `hora`, `formato`, `numero` y `plano` del lugar. Si el lugar trae `foto`, copiala también como `"foto": "<clave>"`.

- `eje`: el eje del día. Inventá uno por día que baje el subtema semanal (está en `dias[].subtema_fab` / `subtema_ha`) y, si existe, tome en cuenta la fecha `especial`. Es el mismo para las 9 piezas del día de tu marca.
- `caption`: 2 a 5 líneas, con `\n` entre líneas. Termina en una pregunta concreta o en una invitación a mandarlo. Máximo 1 emoji, o ninguno. Sin hashtags en el cuerpo. En Huelga Afectiva cerrá con `\n\nBenjamín Ortega\n@huelga.afectiva · @fabbenok`.
- `hashtags`: de 5 a 8, en minúscula, pertinentes. Incluí #fabbenok o #huelgaafectiva.

### Post

Campos: `texto` (lo que se lee en la pieza), `destacado` (opcional) y `arte` (una línea sobre la intención visual). `destacado` es un fragmento **literal** de `texto` que va intervenido en amarillo.

Campos extra según el plano:

| Plano | Qué es | Campos extra |
|---|---|---|
| FB-01 Impacto | Fondo negro, condensada enorme, una palabra en amarillo | — (texto de hasta 14 palabras) |
| FB-02 Cinemático | Foto asignada con franjas de cine | `rotulo`: volanta corta tipo «ESCENA 4 · LUNES 7:40» |
| FB-03 Metáfora | Dibujo de línea + frase | `arte` describe el dibujo (una idea simple) |
| FB-04 Sociedad | Observación social con sello | `sello`: 1–2 palabras («Sociedad», «Oficina», «Familia») |
| FB-05 Minimalismo | Blanco, mucho aire | — (hasta 20 palabras) |
| FB-06 Personal | Foto asignada, primera persona | texto en primera persona, hasta 30 palabras |
| **FB-07 Revista** | Página de revista: volanta numerada, titular grande, bajada | `volanta` (p. ej. «Construir · Nº 3»), `bajada` (1–2 oraciones) |
| **FB-08 Proceso visible** | Texto mecanografiado con una palabra tachada y corregida a mano en amarillo | `tachado`: fragmento literal de `texto` que se tacha; `correccion`: lo que se escribe a mano encima (el sentido cambia) |
| **FB-09 Collage** | Recorte de Fabricio sobre papel, cinta, titular | texto de hasta 12 palabras |
| **FB-10 Fotocopia** | Foto en alto contraste tipo fotocopia + texto mecanografiado | texto de hasta 18 palabras |
| HA-01 Afiche negro | Afiche cuadrado negro, condensada blanca | hasta 12 palabras |
| HA-02 Página blanca | Poema en serif | `titulo_poema`; `texto`: poema de 4 a 12 versos (`\n` entre versos, `\n\n` entre estrofas) |
| HA-03 Cinemático | Foto asignada en blanco y negro + verso | hasta 25 palabras |
| HA-04 Fragmentos | Cita entre comillas | hasta 30 palabras |
| HA-05 Metáforas | Dibujo de línea + verso | `arte` describe el dibujo |
| HA-06 Cartas | Carta con fecha «San Martín, …» | `texto`: carta breve (40–90 palabras) que empieza con un vocativo («Vos:», «A quien todavía tiene mi buzo:») |
| **HA-07 Ticket** | Ticket de compra de un afecto | `ticket`: `{"comercio": "…", "lineas": [["concepto","importe"], …3 a 6], "total": ["TOTAL","…"], "pie": "…"}`; `texto`: el remate (1 oración) |
| **HA-08 Notas del celular** | Pantalla de notas, texto que alguien se escribió | `titulo_nota` (como lo titula el teléfono), `texto` (4–10 líneas), `tachado` opcional (fragmento literal que aparece tachado) |
| **HA-09 Poema borrado** | Página de prosa tapada con negro; solo quedan las palabras del poema | `fuente_borrado`: un párrafo en prosa de 50–90 palabras **escrito por vos** que contiene, en orden, todas las palabras de `texto`; `texto`: el poema que queda (6–20 palabras) |
| **HA-10 Definición** | Entrada de diccionario | `termino`, `categoria` (p. ej. «s. f.»), `acepciones` (lista de 2–3), `ejemplo` (una oración de uso); `texto` = la primera acepción |

### Carrusel

`slides`: entre 5 y 8. Cada una es `{ "n", "rol", "titular", "texto", "destacado"? }`, con `rol` de `portada`, `desarrollo` o `firma`.

- La portada engancha.
- La 2 da vuelta la idea.
- La última tiene `"rol": "firma"`, con titular de remate y texto que invita a guardar o mandar.
- Para FB-08 se pueden usar `tachado` y `correccion` por diapositiva.
- Para HA-09, `fuente_borrado` por diapositiva.
- Para HA-07, `ticket` por diapositiva.
- Para HA-10, `termino`, `categoria`, `acepciones` y `ejemplo` en la portada.
- Para FB-07, `volanta` en la portada.

Agregá `titulo_poema` si el carrusel es un poema.

### Reel

Campos:

- `concepto`: una oración que diga la idea audiovisual.
- `duracion_s`: entre 15 y 32.
- `voz_en_off`: el texto completo o `null`. Se sobreimprime como subtítulo, porque Benjamín o Fabricio la graban después.
- `storyboard`: entre 4 y 7 escenas que cubran la duración sin huecos.
- `musica`: género y clima, sin canciones reales.
- `portada`: `{ "texto": "…" }`, de hasta 6 palabras.

Cada escena:

```json
{ "tiempo": "0–3 s", "motion": "golpe", "texto_pantalla": "…", "vo": "…", "foto": "clave opcional", "destacado": "…" }
```

Valores de `motion` (cada uno ya tiene animación diseñada):

- **FABBenok:**
  - `golpe`: palabras grandes en condensada que entran de a una.
  - `tachado`: frase en la que una palabra se tacha y aparece la corrección; necesita `tachado` y `correccion`.
  - `maquina`: texto que se escribe a máquina con cursor.
  - `foto`: foto con movimiento lento y texto abajo; necesita `foto`.
  - `lista`: ítems numerados que se apilan; necesita `lineas`, una lista de 2 a 5 ítems cortos.
  - `contador`: número enorme que cuenta; necesita `numero` y el texto debajo.
  - `subrayado`: frase en serif con resaltador amarillo en `destacado`.
- **Huelga Afectiva:**
  - `palabra`: verso que aparece palabra por palabra.
  - `pincel`: frase con pincelada amarilla bajo `destacado`.
  - `carta`: renglones de carta que aparecen.
  - `notas`: se escribe en la nota del celular y una parte se borra; necesita `borrado`, un fragmento literal de `texto_pantalla` que se borra.
  - `ticket`: ticket que se imprime; necesita `lineas`, una lista de `["concepto","importe"]`.
  - `afiche`: bloque negro con condensada blanca.
  - `foto`: foto en blanco y negro; necesita `foto`.
  - `borrado`: poema borrado; necesita `fuente_borrado`.
- **Las dos marcas:** `firma`, la placa de cierre. Usala en la última escena, con `texto_pantalla` vacío.

`texto_pantalla`: hasta 16 palabras por escena; se lee sin sonido. Para fotos en escenas usá solo claves del catálogo:

- FABBenok: book_avenida, book_avenida_2, book_camara, book_cuclillas, book_estacion_anteojos, book_muro_torre, book_parada_colectivo, book_pared_calle, book_pared_calle_2, book_reja, book_silla_blanca, fabricio_atardecer, fabricio_palmera, book_anden_subte.
- Huelga Afectiva: las mismas más ha_espera_bn.

Las descripciones de cada foto están en `assets/fotos/catalogo.js`. Si el lugar del reel trae `foto`, usala en al menos una escena.

## Entrega

1. Escribí tres archivos: `semana-NN/datos/<marca>_posts.json`, `<marca>_carruseles.json` y `<marca>_reels.json`, con `<marca>` = `fab` o `ha`. Cada uno es un array JSON ordenado por fecha y número, en UTF-8, con indentación de 2 espacios.
2. Corré `python3 plan/validar.py semana-NN <marca>` y corregí todo lo que marque, hasta que diga OK.
3. Respondé con un resumen de 5 líneas: ejes de cada día y cualquier duda.
