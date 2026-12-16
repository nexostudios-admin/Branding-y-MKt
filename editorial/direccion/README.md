# Dirección creativa · laboratorio A/B/C, tendencias y motion

Aplicación del *Master Prompt · Global Creative Intelligence & Art Direction* sobre la Semana 01.

| Archivo | Qué es |
|---|---|
| `tendencias.md` | Relevamiento 2025–2026 (diseño, editorial, tipografía, motion, Instagram) con fuentes y la clasificación del punto 11. Separa lo que dice la fuente de nuestra interpretación. |
| `laboratorio/` | Tres propuestas por pieza clave (A editorial premium · B experimental disruptiva · C conceptual cinematográfica) y `lamina_ABC.jpg` para compararlas. |
| `elegidas.json` | Qué propuesta reemplaza a qué archivo de `PROYECTO/`. El exportador la aplica solo. |
| `../plantillas/laboratorio.html` | Las 18 composiciones, una por una (no salen de la plantilla general). |
| `../plantillas/motion.html` + `exportar_motion.js` | Reels animados cuadro a cuadro a MP4 1080×1920, 30 fps. |

## Lo que tomamos del relevamiento

Ver `tendencias.md`. En corto: el eje del año es la reacción contra lo pulido por IA (textura real, collage, maqueta de revista, serif con carácter). Las dos marcas ya están del lado correcto; lo que suma es **producir la textura de verdad** (fotos propias, escaneos, objetos del oficio) y no simularla. Evitamos: grano como preset, amarillo como fondo dominante, frase motivacional sobre fondo liso, imágenes generadas por IA y motion porque sí.

## Laboratorio: seis piezas, tres caminos cada una

Criterio (punto 12): idea, impacto, tipografía, composición, reconocimiento de marca, legibilidad en celular, potencial de envío/guardado. Puntaje 1–5 de cada propuesta en **concepto · impacto · marca · legibilidad**.

### P1 · FABBenok · «No confundas estar ocupado con estar construyendo algo que realmente te importa.» (post 15/12 nº 1)
- **A · Suizo tipográfico** (4·4·4·5): OCUPADO ≠ CONSTRUYENDO como ecuación. Claro y elegante, pero cualquier cuenta de frases podría hacerlo.
- **B · Collage con cinta** (3·5·4·4): mucho impacto, pero el recorte con anteojos no dice nada de la idea.
- **C · Fotograma con subtítulo** (5·4·5·4) ✅ **elegida**: la foto es literalmente alguien en la parada hablando por teléfono, ocupado. El subtítulo convierte la frase en una escena de la vida de Fabricio y abre una serie («Esc. 01, Esc. 02…») propia de un director de cine.

### P2 · FABBenok · portada del carrusel «Lo que un set me enseñó sobre la fe» (17/12 nº 3)
- **A · Tapa de revista** (5·5·5·4) ✅ **elegida**: FABBENOK como cabezal, la cabeza por delante del nombre (recorte real de la foto), Fabricio con la cámara en la mano. Instala FB-06 como «la revista de Fabricio»: reconocible desde la grilla.
- **B · Collage con tira de película** (4·4·4·4): divertido, pero el azul pleno compite con la foto.
- **C · Claqueta** (4·4·3·5): buena metáfora del oficio; sin la persona, pierde lo personal que pide FB-06.

### P3 · FABBenok · «No confundas seguir a todos con encontrar tu camino.» (post 20/12 nº 3)
- **A · Grilla de flechas** (4·3·3·5): la flecha que sale es clara; queda chica en el feed.
- **B · La multitud hecha de texto** (5·5·4·4) ✅ **elegida**: «SEGUIR A TODOS» repetido hasta formar masa, y una banda amarilla «ENCONTRAR TU CAMINO» que rompe la diagonal. La idea se entiende antes de leer.
- **C · Andén del subte** (3·4·4·4): la multitud real tiene caras de desconocidos (lo evitamos) y la foto ya se usa en otra pieza.

### P4 · Huelga · «No todo amor necesita un lugar donde quedarse.» (post 15/12 nº 2)
- **A · Afiche negro cuadrado sobre la página** (4·4·5·5): resuelve «afiche cuadrado» dentro del 4:5. Queda como sistema para todos los HA-01.
- **B · La palabra que se va** (4·3·4·4): «quedarse» se cae de la página; lindo, pero roza el efecto.
- **C · La espera** (5·5·5·4) ✅ **elegida**: piernas en el borde del andén, sin rostro, con la línea del cordón intervenida en amarillo a mano. El «lugar donde quedarse» se ve; la identidad (b/n + amarillo) queda intacta.

### P5 · Huelga · poema 01 «Amar sin pertenecer» (post 15/12 nº 1)
- **A · Página de libro** (5·4·5·5) ✅ **elegida**: cabezal, capitular condensada, folio. Se siente impreso: es la tendencia «hecho por personas» sin disfrazarla. Pasa a ser el estándar de HA-02.
- **B · «Y está bien.» gigante** (4·5·4·3): impacto alto; parte el poema y la lectura se corta.
- **C · Créditos finales** (3·3·4·4): poético, pero en negro se pierde la página blanca que es la marca.

### P6 · Huelga · «Entregar lo que sentís no obliga a nadie a devolverlo.» (post 19/12 nº 3)
- **A · Afiche negro** (3·4·5·5): correcto, previsible.
- **B · El ticket** (5·5·4·4) ✅ **elegida**: el amor no es una transacción, dicho con un objeto cotidiano: un ticket que dice «lo que sentí: entregado · precio: —» y un sello amarillo «no requiere devolución». Es la frase más compartible de la semana. *Los textos del ticket y del sello son microcopy de diseño en borrador: aprobar o cambiar.*
- **C · Fotograma negro** (3·3·4·4): elegante, sin idea visual propia.

**Lo que queda como sistema:** «Esc. NN» con subtítulo (FB-02 cinematográfico), tapa de revista (FB-06), página de libro (HA-02), afiche cuadrado sobre papel (HA-01), objetos cotidianos como metáfora (ticket, claqueta) para FB-04/HA-05.

## Motion: dos prototipos

- `PROYECTO/FABBenok/…/REELS/FABBENOK_2026-12-15_REEL_MOTION_PROTOTIPO.mp4` (13 s): foto del book con acercamiento lento, «OCUPADO» entra, una raya amarilla lo tacha, «CONSTRUYENDO» se arma letra por letra, la frase aparece como subtítulo y cierra la placa «FABBENOK · Ideas que mueven.». Usa el texto aprobado 01.
- `PROYECTO/HUELGA_AFECTIVA/…/REELS/HUELGA_AFECTIVA_2026-12-15_REEL_01_MOTION.mp4` (12 s): página blanca, la frase aprobada del reel 01 aparece palabra por palabra al ritmo de una lectura y el pincel amarillo pinta «todo lo que necesitabas entender». Firma y lema.

Los dos van **sin audio**: la música y la voz se suman en edición (sugerencias en el guion de cada reel). Están hechos para verse sin sonido.

## Fotos

- Book (14 fotos de la carpeta «Book» de Drive, 12 usadas): `assets/fotos/book/`, reducidas a 1800 px. Recortes con fondo transparente para composiciones en capas: `assets/fotos/recortes/`.
- Las fotos se usan sin retocar el rostro: solo encuadre, blanco y negro y tono de marca.
- Huelga Afectiva usa fotos sin rostro (detalle, espalda, piernas): la marca es literaria y el autor no aparece.
- Las fotos son de 2017: si la imagen actual de Fabricio cambió mucho, conviene una sesión nueva para FB-06.
