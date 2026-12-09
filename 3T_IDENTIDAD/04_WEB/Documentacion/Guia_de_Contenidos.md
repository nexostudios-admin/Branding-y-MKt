# Guía para actualizar el sitio 3T

Todo el contenido editable está en `Codigo_Fuente/src/content/`. No hace falta tocar el diseño.
Después de cada cambio: `npm run build` para verificar y volver a publicar (en Vercel/Netlify alcanza con subir el cambio al repositorio).

## Datos de contacto — variables de entorno

Se cargan en el panel del hosting (o en `.env.local`). Un canal vacío **no se muestra**.

| Variable | Ejemplo | Dónde aparece |
|---|---|---|
| `NEXT_PUBLIC_WHATSAPP_NUMBER` | `5491112345678` | Botón flotante, contacto, servicios |
| `NEXT_PUBLIC_CONTACT_EMAIL` | `contacto@dominio.com.ar` | Pie, contacto, privacidad |
| `NEXT_PUBLIC_PHONE` | `+54 11 1234-5678` | Pie, contacto |
| `NEXT_PUBLIC_HORARIO` | `Lunes a viernes de 8 a 17 h` | Pie, contacto |
| `NEXT_PUBLIC_INSTAGRAM_URL` / `FACEBOOK` / `LINKEDIN` | URL completa | Pie |

## Servicios — `servicios.ts`

- `alcance`: lista de prestaciones. **Dejar solo las confirmadas como operativas.**
- `enValidacion: true`: muestra el aviso “alcance en definición”. Quitarlo cuando la línea esté confirmada.
- `imagen`: `{ src: "/fotos/servicios/construccion.jpg", alt: "…", ilustrativa: false }`.
  Si la foto no es de un trabajo propio, poner `ilustrativa: true`: el sitio la rotula automáticamente.

## Proyectos — `proyectos.ts`

Copiar el ejemplo comentado del archivo, completar y guardar las fotos en `public/fotos/proyectos/<slug>/`.
Mientras la lista esté vacía, la página muestra “Estamos documentando nuestros trabajos”.
Publicar solo trabajos reales, con permiso del comitente.

## Novedades — `novedades.ts`

Una entrada por novedad, de la más reciente a la más antigua. Fecha en formato `AAAA-MM-DD`.

## Documentación institucional descargable — `site.ts`

Copiar el PDF a `public/documentos/` y agregarlo en `documentos`:
`{ titulo: "Constancia de inscripción INAES", archivo: "/documentos/constancia-inaes.pdf", peso: "320 KB" }`.
Solo con autorización de la cooperativa.

## Textos institucionales

Misión, visión y valores están en `src/app/nosotros/page.tsx`. Son **propuestas**: reemplazarlos por la versión aprobada.

## Fotografías

- Formato JPG o WebP, 1600–2000 px de ancho, menos de 500 KB (Next.js las optimiza al servirlas).
- Los espacios rotulados “Espacio para fotografía propia” se reemplazan por `<Image>` en cada página.
  Ver brief en `03_RECURSOS/Fotografias/`.

## CMS (opcional, a futuro)

El contenido ya está separado en archivos tipados. Si la cooperativa necesita editarlo sin tocar código,
se puede conectar un CMS basado en Git (Decap CMS, TinaCMS) o uno headless (Sanity) sin cambiar el diseño.
