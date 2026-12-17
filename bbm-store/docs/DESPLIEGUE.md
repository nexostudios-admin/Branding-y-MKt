# Publicar BBM STORE online

Arquitectura recomendada: **Supabase** (base de datos + fotos) y **Vercel** (hosting de la aplicación).
Ambos tienen planes gratuitos suficientes para empezar. Tiempo estimado: 30–45 minutos.

```
Cliente ──► tudominio.com.ar (Vercel · Next.js) ──► Supabase Postgres
                                                └─► Supabase Storage (fotos)
            └─► wa.me ─► WhatsApp del comercio
```

## 1. Supabase

1. Crear una cuenta en <https://supabase.com> y un proyecto nuevo (región **São Paulo** para menor latencia desde Argentina).
   Guardá la contraseña de la base que te pide.
2. **Base de datos:** *Project Settings → Database → Connection string* (o botón **Connect**). Copiá dos cadenas:
   - **Transaction pooler** (puerto **6543**) → será `DATABASE_URL` en Vercel.
   - **Session pooler** (puerto **5432**) → para correr las migraciones desde tu computadora.
   Reemplazá `[YOUR-PASSWORD]` por la contraseña del paso 1.
3. **Fotos:** *Storage → New bucket* → nombre `bbm-store`, marcá **Public bucket**. Límite sugerido: 10 MB, tipos `image/*`.
4. **Claves:** *Project Settings → API*: copiá **Project URL** (`SUPABASE_URL`) y la clave **service_role**
   (`SUPABASE_SERVICE_ROLE_KEY`). La service_role es secreta: solo va en Vercel, nunca en el navegador ni en el repositorio.

## 2. Preparar la base (una sola vez, desde tu computadora)

```bash
cd bbm-store
npm install
# .env.local con la cadena "Session pooler" (puerto 5432)
echo 'DATABASE_URL=postgresql://postgres.xxxx:TU-CLAVE@aws-0-sa-east-1.pooler.supabase.com:5432/postgres' > .env.local

npm run db:migrar          # tablas, índices, extensiones y bloqueo de la API pública (RLS)
npm run db:semilla         # categorías y configuración inicial
ADMIN_PASSWORD="clave-larga-y-segura" npm run admin:crear -- tu@email.com "Tu Nombre" admin
```

> No cargues los productos de demostración en producción (`db:demo`). Si los cargaste, borralos desde el tablero.

## 3. Vercel

1. Crear una cuenta en <https://vercel.com> e **importar el repositorio** de GitHub.
2. En la configuración del proyecto:
   - **Root Directory:** `bbm-store`
   - Framework: Next.js (se detecta solo). Comandos por defecto.
3. **Environment Variables** (Production y Preview):

   | Variable | Valor |
   |---|---|
   | `DATABASE_URL` | Cadena **Transaction pooler** (puerto 6543) |
   | `DATABASE_POOL_MAX` | `2` |
   | `AUTH_SECRET` | Resultado de `openssl rand -base64 48` (distinto al de desarrollo) |
   | `NEXT_PUBLIC_SITE_URL` | `https://tudominio.com.ar` (sin barra final) |
   | `SUPABASE_URL` | Project URL de Supabase |
   | `SUPABASE_SERVICE_ROLE_KEY` | Clave service_role |
   | `SUPABASE_STORAGE_BUCKET` | `bbm-store` |

   `SUPABASE_URL` tiene que estar cargada **antes** de compilar: Next.js la usa para autorizar las fotos.
   Si la agregás después, hacé **Redeploy**.
4. **Deploy.** Al terminar, entrá a `https://<proyecto>.vercel.app/admin` con el usuario creado en el paso 2.
5. **Región de funciones:** *Settings → Functions → Region* → `São Paulo (gru1)`, la misma zona que la base.

## 4. Dominio

### Comprar el dominio
- `.com.ar`: en <https://nic.ar> (requiere CUIT/CUIL y clave fiscal).
- `.com` u otros: en cualquier registrador (Namecheap, GoDaddy, Cloudflare, Google/Squarespace, Donweb, etc.).

### Conectarlo a Vercel
1. Vercel → proyecto → *Settings → Domains* → agregar `tudominio.com.ar` y `www.tudominio.com.ar`.
   Elegí cuál es el principal; el otro redirige automáticamente.
2. Vercel te muestra los registros a crear. Usá **exactamente** los valores que figuran ahí. Habitualmente son:

   | Tipo | Nombre | Valor |
   |---|---|---|
   | A | `@` (raíz) | `76.76.21.21` |
   | CNAME | `www` | `cname.vercel-dns.com` |

3. Dónde cargarlos:
   - **Registrador con DNS propio** (.com, Cloudflare, etc.): en el panel DNS del registrador. En Cloudflare, dejá
     los registros en modo “DNS only” (nube gris).
   - **NIC Argentina (.com.ar):** NIC no aloja registros; hay que *delegar* el dominio a servidores DNS.
     Opción simple: en *Mis dominios → Delegar*, cargá `ns1.vercel-dns.com` y `ns2.vercel-dns.com`, y Vercel
     administra todo. Si el dominio también se usa para email, delegalo a un proveedor DNS (por ejemplo, Cloudflare
     gratuito) y cargá ahí los registros de la tabla más los de tu correo.
4. La propagación tarda de minutos a 24–48 h. Vercel emite el certificado HTTPS automáticamente.
5. Actualizá `NEXT_PUBLIC_SITE_URL` con el dominio final y hacé **Redeploy**.

## 5. Antes de anunciar la tienda (checklist)

- [ ] Panel → **Configuración**: número de WhatsApp real y botón “Probar el enlace”.
- [ ] Teléfono visible, email, horario, redes y dirección (si hay local).
- [ ] Modalidades de entrega con sus costos (o vacío = “a confirmar”) y medios de pago.
- [ ] Textos de Envíos, Formas de pago y Cambios y devoluciones.
- [ ] Productos de demostración **eliminados** (el tablero avisa si quedan).
- [ ] Productos reales cargados con fotos, precio y stock.
- [ ] Al menos un banner de campaña (si no hay, se muestra la portada institucional).
- [ ] Hacer un pedido de prueba desde un celular y verificar que llegue el mensaje; después cancelarlo en el panel.
- [ ] Opcional: IDs de Google Analytics y Meta Pixel en Configuración → Medición.
- [ ] Opcional: enviar `https://tudominio.com.ar/sitemap.xml` en Google Search Console.

## 6. Mantenimiento

- **Copias de seguridad:** Supabase hace backups diarios en los planes pagos. En el gratuito, exportá periódicamente
  (*Database → Backups* o `pg_dump` con la cadena Session pooler).
- **Proyecto pausado:** Supabase pausa los proyectos gratuitos sin actividad por una semana; con una tienda en uso no
  ocurre, pero si pasa, se reactiva desde el panel de Supabase.
- **Actualizar el sitio:** cada `push` a la rama de producción en GitHub genera un despliegue nuevo en Vercel.
- **Cambios en la base:** después de modificar `src/db/schema.ts`, `npm run db:generar` y luego `npm run db:migrar`
  contra producción (con la cadena Session pooler) **antes** de desplegar el código nuevo.
- **Olvido de contraseña del panel:** otro administrador la cambia en *Usuarios*, o se restablece con
  `ADMIN_PASSWORD="nueva" npm run admin:crear -- email@… "Nombre" admin`.
