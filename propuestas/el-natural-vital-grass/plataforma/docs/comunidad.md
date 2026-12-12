# Comunidad

La página `/comunidad/` funciona en dos estados:

- **Sin configurar (hoy):** muestra "Estamos preparando el espacio", las categorías y enlaces a Instagram y contacto. No simula publicaciones.
- **Activa:** registro e ingreso con e-mail y contraseña, búsqueda, filtro por categoría, publicar, responder y reportar.

## Activar (plan gratuito de Supabase)

1. Crear un proyecto en supabase.com (con la cuenta de El Natural).
2. SQL Editor → pegar y correr `supabase/esquema.sql`.
3. Authentication → URL Configuration → Site URL = dominio del sitio.
4. Project Settings → API → copiar `Project URL` y `anon public key`.
5. En Netlify → Site configuration → Environment variables: `NEXT_PUBLIC_SUPABASE_URL` y `NEXT_PUBLIC_SUPABASE_ANON_KEY`. Volver a construir.
6. Nombrar moderadores: en la tabla `perfiles`, poner `rol = 'moderador'` (o `admin`) a las cuentas del equipo.

## Moderación

- Las publicaciones se muestran al publicarse; los miembros pueden reportarlas (tabla `reportes`).
- Moderadores y admins pueden ocultar (`estado = 'oculto'`) publicaciones y comentarios desde el panel de Supabase.
- Reglas de la comunidad: `/terminos/`.

## Pendiente para fase 2

Notificaciones por e-mail de respuestas, perfiles públicos con foto, subida de imágenes (el esquema ya tiene el bucket `media`) y una vista de moderación dentro del sitio.

> La comunidad **no fue probada contra un proyecto de Supabase real** porque todavía no existe. El código compila y el estado "sin configurar" está verificado; el flujo con base real se prueba al activarla.
