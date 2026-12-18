# Publicar BBM STORE online (Vercel + Supabase, sin usar la terminal)

Todo se hace desde el navegador y con planes gratuitos. Tiempo estimado: 15–20 minutos.

```
Cliente ──► bbm-store.vercel.app (Vercel · Next.js) ──► Supabase Postgres (productos, pedidos, usuarios)
                                                    └─► Supabase Storage (fotos que subas desde el panel)
            └─► wa.me ─► WhatsApp del comercio
```

Las 423 fotos del catálogo importado ya viajan con el código; Supabase guarda las que subas después desde el panel.

## 1. Crear el proyecto en Vercel

1. Entrá a <https://vercel.com> y tocá **Sign Up → Continue with GitHub** (con la cuenta que tiene el repositorio
   `nexostudios-admin/Branding-y-MKt`).
2. **Add New… → Project** → elegí `Branding-y-MKt` → **Import**.
   Si no aparece, tocá *Adjust GitHub App Permissions* y dale acceso a ese repositorio.
3. En la pantalla de configuración:
   - **Root Directory:** tocá *Edit* y elegí la carpeta **`bbm-store`**. (Es el único dato obligatorio de esta pantalla.)
   - Framework: Next.js (se detecta solo). No cambies los comandos.
   - **Environment Variables**: cargá estas tres (Name → Value):

     | Name | Value |
     |---|---|
     | `AUTH_SECRET` | Una frase larga inventada, de **40 caracteres o más** (letras y números, sin espacios). Ej.: escribí tres palabras al azar con números. No la compartas. |
     | `ADMIN_EMAIL` | El email con el que vas a entrar al panel. |
     | `ADMIN_PASSWORD` | La contraseña del panel (10 caracteres o más). Después podés cambiarla desde el panel. |

     Opcional: `WHATSAPP_NUMERO` = tu WhatsApp en formato `549` + área sin 0 + número sin 15 (ej. `5492211234567`).
     Si no lo tenés todavía, lo cargás después en Panel → Configuración.
4. Tocá **Deploy**. **El primer deploy va a fallar o quedar sin datos porque todavía no hay base**: es normal, seguí con el paso 2.

## 2. Crear la base de datos (desde Vercel)

1. En tu proyecto de Vercel: pestaña **Storage → Create Database → Supabase** (Marketplace) → **Continue**.
2. Región: **São Paulo (sa-east-1)**. Plan: **Free**. Aceptá y creala.
3. En la pantalla siguiente, conectala al proyecto `bbm-store` para los entornos **Production** y **Preview**.
   Vercel carga solo las variables (`POSTGRES_URL`, `SUPABASE_URL`, `SUPABASE_SERVICE_ROLE_KEY`, etc.).

## 3. Publicar de nuevo

1. Pestaña **Deployments** → en el último, menú **⋯ → Redeploy** (sin marcar “use existing build cache”).
2. En el registro del deploy vas a ver:
   ```
   ✓ Migraciones aplicadas
   ✓ Categorías y configuración inicial cargadas
   ✓ Catálogo importado: 423 productos nuevos …
   ✓ Usuario tu@email.com (admin) creado
   ✓ Bucket de fotos "bbm-store" creado
   ✓ Base lista para producción
   ```
3. Listo: la tienda queda en `https://<nombre-del-proyecto>.vercel.app` y el panel en `/admin`.

> **Rama.** Vercel publica como *Production* la rama principal del repositorio (`master`). Si el código está en otra
> rama, en *Settings → Git → Production Branch* poné esa rama, o uní la rama a `master`.

## 4. Primeros pasos en el panel

1. Entrá a `/admin` con `ADMIN_EMAIL` y `ADMIN_PASSWORD`.
2. **Configuración → WhatsApp comercial**: cargá el número y tocá **Probar el enlace**.
3. Revisá **Configuración → Entregas** y **Pagos y mensajes**.
4. Por seguridad, cambiá la contraseña desde **Usuarios** y borrá `ADMIN_PASSWORD` de Vercel
   (ya no se usa: el usuario se crea sólo si no hay ninguno).
5. Hacé un pedido de prueba desde el celular y confirmá que te llega el WhatsApp.

## Qué pasa en cada deploy

El script `vercel-build` (`scripts/preparar-produccion.mts`) corre antes de compilar y es seguro repetirlo:

- aplica migraciones pendientes y completa categorías nuevas sin pisar lo editado;
- importa `catalogo/productos.json` **sólo si cambió** desde el último deploy (no pisa precio, stock ni publicación
  editados en el panel; un producto borrado en el panel no vuelve salvo que cambie el catálogo);
- crea el primer usuario del panel sólo si no existe ninguno;
- carga `WHATSAPP_NUMERO` sólo si el número todavía está vacío en la configuración;
- crea el bucket público de fotos en Supabase si falta.

## Dominio propio (opcional)

*Settings → Domains → Add* `tudominio.com.ar` y seguí las instrucciones de DNS (en NIC.ar o tu proveedor). Después
agregá la variable `NEXT_PUBLIC_SITE_URL` = `https://tudominio.com.ar` y hacé Redeploy (se usa en Google y en los links).

## Alternativa: base de Supabase creada a mano

Si preferís crear el proyecto directamente en <https://supabase.com> (región São Paulo), cargá en Vercel:

| Variable | Valor |
|---|---|
| `DATABASE_URL` | *Connect → Transaction pooler* (puerto **6543**), con tu contraseña |
| `SUPABASE_URL` | *Project Settings → API → Project URL* |
| `SUPABASE_SERVICE_ROLE_KEY` | Clave **service_role** (secreta) |

Y hacé Redeploy. El resto es igual.

## Problemas frecuentes

| Síntoma | Solución |
|---|---|
| El deploy dice “Sin DATABASE_URL ni POSTGRES_URL” | Falta conectar la base (paso 2) o no se hizo Redeploy después. |
| “AUTH_SECRET debe tener al menos 32 caracteres” | Alargá `AUTH_SECRET` y Redeploy. |
| No puedo entrar al panel | Revisá `ADMIN_EMAIL`/`ADMIN_PASSWORD`. Si ya existía un usuario, el script no lo reemplaza. |
| “La tienda todavía no configuró su número de WhatsApp” al confirmar | Cargalo en Panel → Configuración. |
| Las fotos que subo no se ven | Verificá que `SUPABASE_URL` y `SUPABASE_SERVICE_ROLE_KEY` estén en Vercel y hacé Redeploy. |
