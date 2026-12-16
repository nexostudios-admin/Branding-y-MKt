# FABBenok × Huelga Afectiva · operación editorial

Plan dic 2026 – mar 2027: 9 piezas diarias por cuenta (3 posts, 3 carruseles, 3 reels), 1.926 en total. Se trabaja por semana: primero los textos para aprobar, después la producción.

## Qué hay

| Carpeta | Qué es |
|---|---|
| `semana-01/grilla.md` | Ejes por día, textos aprobados asignados y plano maestro de cada lugar (15–21 dic). |
| `semana-01/FABBenok.md` · `semana-01/HUELGA_AFECTIVA.md` | **Documento para aprobar**: las 63 piezas de cada marca con texto, diapositivas, guion, storyboard, caption y hashtags. Cada pieza dice si es ✅ aprobada (de la biblioteca) o 📝 borrador. |
| `semana-01/hoja_contacto_*.jpg` | Vista de toda la semana de cada marca en una imagen. |
| `semana-01/datos/*.json` | La fuente: un archivo por marca y formato (esquema en `semana-01/esquema.md`). Se edita acá y se regenera todo. |
| `PROYECTO/<MARCA>/DICIEMBRE/SEMANA_01/` | Las imágenes finales en JPG: posts 1080×1350, carruseles 1080×1350 por diapositiva, portadas de reel 1080×1920 (texto dentro del área segura). Nombre: `MARCA_FECHA_FORMATO_NUMERO`. |
| `PROYECTO/.../REELS/*_MUSICA.mp3` | **Música original de cada reel** (42 pistas + 2 de los reels animados, que ya la tienen mezclada en el MP4). Sin copyright de terceros: ver `direccion/sonido.md`. |
| `web/` | Web privada con usuario y clave: `USUARIO=… CLAVE=… node web/build.js` genera `web/dist/` cifrado (la clave no se guarda en ningún archivo). Publicada en https://nexostudios-admin.github.io/Branding-y-MKt/fabbenok/ (rama `gh-pages`, carpeta `fabbenok/`): para actualizarla, copiar `web/dist/` ahí. |
| `direccion/` | **Dirección creativa:** relevamiento de tendencias, laboratorio A/B/C de piezas clave (las elegidas reemplazan a las de plantilla) y prototipos de reels animados. |
| `plantillas/` | Los 12 planos maestros (`render.html`), ilustraciones de línea, exportador y generadores. |

## Cómo se regenera

```bash
node plantillas/exportar.js semana-01            # todas las imágenes (o un filtro: ... semana-01 2026-12-15)
node plantillas/exportar_lab.js                  # laboratorio A/B/C (correr antes que exportar.js si cambió)
node plantillas/exportar_motion.js               # reels animados MP4 (después, correr componer.py motion para volver a mezclar la música)
python plantillas/sonido/componer.py semana-01   # música original de los reels (requiere numpy y scipy)
node plantillas/documento.js semana-01           # los dos documentos de aprobación
python3 plantillas/hoja_contacto.py semana-01    # hojas de contacto
```

Fotos reales: van en `assets/fotos/` y se asignan en `plantillas/fotos.js` (`"<id>"` para posts y reels, `"<id>#<n>"` para una diapositiva), con el encuadre en `pos`. FB-02, FB-06 y HA-03 las usan de fondo; FB-06 y HA-03 las pasan a blanco y negro. Las fotos no se retocan: el rostro queda como está.

## Estado de la semana 01

- **126 piezas escritas** · 375 imágenes · 291 diapositivas.
- **Aprobadas (31):** las 12 frases de FABBenok, los 6 poemas y «No todo amor necesita un lugar donde quedarse», las dos frases de reel del lunes 15 y 10 frases de las colecciones de la referencia («Pensar diferente» y «Lo que sentimos»). Van palabra por palabra; los captions de esas 10 están en borrador.
- **Borrador (95):** todo lo demás lo escribió Claude siguiendo la grilla. El plan dice que no se publica texto inventado: **nada en borrador sale sin aprobación de la dirección creativa.**

## Pendientes y decisiones

1. **Fechas:** la semana arranca el lun 15/12 y hoy es 16/12. Lo del 15 ya no se publica a tiempo: correr la semana un día o publicar el 15 y 16 juntos.
2. **Fotos de Fabricio:** con el book de Drive y las dos fotos sueltas, cada portada FB-06 tiene su foto (7 piezas, sin repetir). Las del book son de 2017. Los reels igual hay que filmarlos, salvo los dos prototipos animados.
3. **Textos en primera persona:** esos FB-06 cuentan vivencias de Fabricio (sets, guiones viejos, por qué escribe en dos cuentas) que Claude no conoce: confirmarlas o reescribirlas.
4. **Fotografía cinematográfica:** FB-02 y HA-03 tienen la foto descrita en cada pieza; mientras no esté, sale una atmósfera de color y grano.
5. **Ilustración:** los 6 posts FB-03/HA-05 tienen dibujo de línea propio; en carruseles y portadas de esos planos hay un motivo geométrico provisorio para un ilustrador.
6. **Formato de Huelga:** el plan pide «afiches cuadrados negros» y a la vez posts 1080×1350. Se exportó todo a 1080×1350; si el afiche tiene que ser cuadrado, es un cambio de una línea.
7. **Repeticiones a revisar:** la imagen del abrigo aparece tres veces en Huelga (post 16/12, carrusel y reel del 20/12).
8. **Volumen:** 9 piezas diarias por cuenta es mucho; conviene medir retención por franja desde la semana 01 y recortar lo que no rinda.

## Referencia (conversación de estrategia)

- Lemas: **FABBenok · Ideas que mueven.** · **Huelga Afectiva · Palabras que dejan huella.** Van en la diapositiva de cierre de cada carrusel. Concepto rector: *Ideas que despiertan. Palabras que transforman. Imágenes que permanecen.*
- Seis formatos recurrentes (01 Una idea, una imagen · 02 Dibujos que hablan · 03 Pensamientos incómodos · 04 Conversaciones con uno mismo · 05 La sociedad en un dibujo · 06 Cartas que nunca envié): cada pieza del documento de aprobación dice a cuál pertenece.
- Frases de las colecciones que quedan para la semana 02: «NO TODO LO QUE PENSÁS ES LO QUE CREÉS.» y «Tu entorno también puede convertirse en tu límite.» (de Huelga, «Amar sin pertenecer» ya es el título del poema 01).
- Frases en borrador que salieron de la grilla al entrar las aprobadas (reservadas por si se quieren usar): «Rezar y trabajar no compiten. Se turnan.» · «Insistir no es repetir. Es volver con algo aprendido.» · «No necesitás permiso para empezar algo que nadie te pidió.» · «Nadie que te enseñó a querer se va del todo.» · «Despedirse también puede ser una forma de respeto.»
- El estilo de referencia (Ulises Bahena: metáforas con animales, personajes y dibujo animado) pide ilustración de verdad. Las ilustraciones de línea de acá alcanzan para posts; para «Dibujos que hablan» animados hace falta un ilustrador o animador, o las imágenes de referencia para definir el trazo.
