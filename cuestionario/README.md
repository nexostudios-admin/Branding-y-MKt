# Nexo Studios · Cuestionario para potenciales clientes

Web para que un potencial cliente cuente qué quiere hacer con Nexo (podcast, streaming, live session, contenido para redes, gráfica, identidad, web, alquiler del estudio…). Cada respuesta queda como una fila en una planilla de Google Sheets: esa planilla es la base de información de clientes.

- **Web:** https://nexostudios-admin.github.io/Branding-y-MKt/cuestionario/
- **Planilla de respuestas (Drive, privada):** «Nexo · Cuestionario de clientes (respuestas)»

## Qué pregunta

Seis pasos, pensados para el celular. En cada pregunta hay respuestas sugeridas (una o varias) y un campo para escribir la propia, de hasta 500 caracteres.

1. **Qué quiere hacer:** podcast, streaming, live session, entrevistas, programa de marca, contenido para redes, gráfica para transmisiones, trivias y juegos, identidad visual, web, contenido para chicos, alquilar el estudio. Al marcar una opción aparece **«Ya lo hicimos en Nexo»** con los proyectos de ese tipo.
2. **Su proyecto:** etapa, tema, objetivo, público.
3. **Formato:** frecuencia, duración, personas al aire, vivo o grabado, plataformas.
4. **Qué necesita:** estudio, producción, edición, clips, podcast, gráfica, identidad, redes, pauta, sponsors; para cuándo; presupuesto (sin montos sugeridos); cómo nos conoció.
5. **Contacto:** nombre, proyecto, **mail obligatorio**, teléfono/WhatsApp opcional, forma preferida. Si no deja mail, tiene que dejar otra forma de contacto (Instagram, etc.) o un teléfono.
6. **Revisar y enviar.**

El borrador se guarda en el navegador de la persona: si cierra la página, sigue donde dejó.

## Proyectos que muestra («Ya lo hicimos»)

Están en `HICIMOS`, al principio del `<script>` de `index.html`. **Es público:** revisar que todo lo que figura se pueda mostrar. Hoy:

| Tipo | Proyectos |
|---|---|
| Streaming | Tercer Tiempo · El Motivo (Somos Como Somos) · Crearte · Hablemos de Mecánica |
| Entrevistas / podcast | El Motivo · Crearte |
| Live session | La Previa Tropical · Una más y nos vamos · Crearte |
| Chicos y familias | Pequeños Grandes Sabios |
| Gráfica en vivo | Tercer Tiempo · Hablemos de Mecánica · Crearte · La Previa Tropical |
| Trivias y juegos | Tercer Tiempo (Thor pregunta, Hulk castiga; botonera) · Hablemos de Mecánica |
| Redes | Tercer Tiempo (reels, sorteos) |
| Programa de marca / sponsors | Tercer Tiempo (sorteos y anuncios de marcas) |
| Identidad visual | 3T Cooperativa · Una más y nos vamos |
| Web | 3T Cooperativa · BBM Store |

No figuran propuestas que no se concretaron (Café con Pips, El Natural Vital Grass, Con Todo Respeto, Mesa Abierta) ni precios.

## Conectar la planilla (una sola vez, 3 minutos)

Hasta que esto se haga, al enviar el cuestionario se abre WhatsApp con todas las respuestas para mandárselas a Nexo (no se pierde nada, pero no queda en la planilla).

1. Abrir la planilla **«Nexo · Cuestionario de clientes (respuestas)»** en Google Drive.
2. Menú **Extensiones → Apps Script**.
3. Borrar lo que haya y pegar todo el contenido de `apps-script.gs`. Guardar (ícono de disquete).
4. **Implementar → Nueva implementación**. En el engranaje elegir **Aplicación web**.
   - Ejecutar como: **Yo**
   - Quién tiene acceso: **Cualquier persona**
5. **Implementar**, aceptar los permisos (Google avisa que la app no está verificada: «Configuración avanzada» → «Ir a…»).
6. Copiar la **URL de la aplicación web** (termina en `/exec`) y ponerla en `var ENVIO = "…"` en `index.html` (o pasársela a Claude para que la cargue y publique).

Cada respuesta nueva llega como una fila, con una columna **Estado** para seguimiento (Nuevo, Contactado, Propuesta enviada…), y un mail de aviso a la cuenta que instaló el script.

## Archivos

- `index.html`: la web (todo en un archivo). Al principio del `<script>`: `ENVIO` (URL de la planilla), `WHATSAPP` (número de Nexo) y `HICIMOS`.
- `apps-script.gs`: el código que guarda en la planilla.
- `img/nexo.png`: logo.

Publicar: copiar esta carpeta (sin `README.md` ni `apps-script.gs` si se prefiere) a `cuestionario/` en la rama `gh-pages`.
