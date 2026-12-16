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
| `plantillas/` | Los 12 planos maestros (`render.html`), ilustraciones de línea, exportador y generadores. |

## Cómo se regenera

```bash
node plantillas/exportar.js semana-01            # todas las imágenes (o un filtro: ... semana-01 2026-12-15)
node plantillas/documento.js semana-01           # los dos documentos de aprobación
python3 plantillas/hoja_contacto.py semana-01    # hojas de contacto
```

Fotos reales: poner la ruta en `window.FOTOS = { "<id>": "ruta.jpg" }` (o `"<id>#<n>"` para una diapositiva) y volver a exportar; FB-02, FB-06 y HA-03 las usan de fondo (HA-03 en blanco y negro).

## Estado de la semana 01

- **126 piezas escritas** · 375 imágenes · 291 diapositivas.
- **Aprobadas (21):** las 12 frases de FABBenok, los 6 poemas y «No todo amor necesita un lugar donde quedarse», y las dos frases de reel del lunes 15. Van palabra por palabra.
- **Borrador (105):** todo lo demás lo escribió Claude siguiendo la grilla. El plan dice que no se publica texto inventado: **nada en borrador sale sin aprobación de la dirección creativa.**

## Pendientes y decisiones

1. **Fechas:** la semana arranca el lun 15/12 y hoy es 16/12. Lo del 15 ya no se publica a tiempo: correr la semana un día o publicar el 15 y 16 juntos.
2. **Fotos de Fabricio:** FB-06 (carruseles 17/12 nº 3 y 20/12 nº 1; reels 15/12 nº 2, 17/12 nº 1, 18/12 nº 3, 20/12 nº 3, 21/12 nº 1) va con su cara real. Hoy salen con un fondo azul que marca el lugar de la foto.
3. **Textos en primera persona:** esos FB-06 cuentan vivencias de Fabricio (sets, guiones viejos, por qué escribe en dos cuentas) que Claude no conoce: confirmarlas o reescribirlas.
4. **Fotografía cinematográfica:** FB-02 y HA-03 tienen la foto descrita en cada pieza; mientras no esté, sale una atmósfera de color y grano.
5. **Ilustración:** los 6 posts FB-03/HA-05 tienen dibujo de línea propio; en carruseles y portadas de esos planos hay un motivo geométrico provisorio para un ilustrador.
6. **Formato de Huelga:** el plan pide «afiches cuadrados negros» y a la vez posts 1080×1350. Se exportó todo a 1080×1350; si el afiche tiene que ser cuadrado, es un cambio de una línea.
7. **Repeticiones a revisar:** la imagen del abrigo aparece tres veces en Huelga (post 16/12, carrusel y reel del 20/12).
8. **Volumen:** 9 piezas diarias por cuenta es mucho; conviene medir retención por franja desde la semana 01 y recortar lo que no rinda.
