# Publicación del sitio 3T

> Estado: versión estática **publicada en GitHub Pages** → https://nexostudios-admin.github.io/Branding-y-MKt/3t/
> (sin dominio propio; el formulario envía por WhatsApp). La versión completa con envío por correo sigue lista para Vercel.

## 0. GitHub Pages (publicación actual)

La rama `gh-pages` del repositorio también aloja otros sitios: 3T vive solo en la carpeta `3t/`. Para actualizarlo:

```bash
cd 3T_IDENTIDAD/04_WEB/Codigo_Fuente
NEXT_PUBLIC_SITE_URL=https://nexostudios-admin.github.io/Branding-y-MKt/3t \
NEXT_PUBLIC_BASE_PATH=/Branding-y-MKt/3t bash scripts/build-estatico.sh
git fetch origin gh-pages && git worktree add /tmp/pages FETCH_HEAD --detach
rm -rf /tmp/pages/3t && cp -r out /tmp/pages/3t && rm -f /tmp/pages/3t/.nojekyll
cd /tmp/pages && git add -A 3t && git commit -m "3T: actualización del sitio" && git push origin HEAD:gh-pages
```

En modo estático no hay API: el botón «Enviar consulta» se oculta y el formulario abre WhatsApp con la consulta armada.
Al pasar a dominio propio, publicar en Vercel (sección 2) para tener también el envío por correo.

## 1. Envío del formulario (Resend)

1. Crear una cuenta en https://resend.com.
2. *Domains → Add domain*: agregar el dominio de la cooperativa y cargar en el DNS los registros que indique (SPF, DKIM).
3. *API Keys → Create*: generar una clave con permiso de envío.
4. Variables de servidor:
   - `RESEND_API_KEY` — la clave.
   - `CONTACT_TO_EMAIL` — casilla que recibe las consultas (admite varias separadas por coma).
   - `CONTACT_FROM_EMAIL` — remitente del dominio verificado, p. ej. `3T Web <web@dominio.com.ar>`.

Sin estas tres variables el formulario no envía y lo informa al usuario (no hay envíos simulados).
Alternativa sin dominio propio: verificar un dominio cualquiera que la cooperativa controle.

## 2. Vercel (recomendado)

1. Subir `Codigo_Fuente/` a un repositorio de GitHub (o importar este repositorio y fijar *Root Directory* en `3T_IDENTIDAD/04_WEB/Codigo_Fuente`).
2. https://vercel.com → *Add New Project* → importar el repositorio. Framework: Next.js (se detecta solo).
3. *Settings → Environment Variables*: cargar las de `.env.example` (al menos `NEXT_PUBLIC_SITE_URL` y las de Resend).
4. *Deploy*. Cada cambio en la rama principal se publica automáticamente.

## 3. Netlify (alternativa)

*Add new site → Import from Git*, base directory `3T_IDENTIDAD/04_WEB/Codigo_Fuente`, build `npm run build`.
Netlify instala automáticamente su adaptador para Next.js. Cargar las mismas variables.

## 4. Hosting propio (Node)

```bash
npm ci && npm run build
PORT=3000 npm start      # detrás de Nginx/Apache con HTTPS (Let's Encrypt)
```

## 5. Dominio y DNS (pendiente)

1. Registrar el dominio (p. ej. en NIC Argentina para `.com.ar` / `.coop.ar` si corresponde).
2. En el hosting: *Domains → Add* `www.dominio.com.ar` y el dominio raíz.
3. En el DNS: registro `A` del dominio raíz y `CNAME` de `www` según indique el hosting.
4. HTTPS se emite automáticamente en Vercel/Netlify.
5. Actualizar `NEXT_PUBLIC_SITE_URL` con la URL final y volver a desplegar (sitemap, canonical y Open Graph la usan).

## 6. Después de publicar

- Verificar en el celular: menú, formulario (enviar una consulta real de prueba), WhatsApp y llamada al teléfono del secretario.
- Confirmar que +54 9 11 6381-1773 tiene WhatsApp activo: todos los botones verdes y la opción «Enviar por WhatsApp» del formulario abren un chat con ese número. Mientras Resend no esté configurado, WhatsApp es el único canal del formulario que entrega mensajes.
- Alta en Google Search Console y envío de `/sitemap.xml`.
- Crear o reclamar el perfil de Google Business como negocio con zona de servicio (La Matanza), sin mostrar la dirección.
- Probar la vista previa al compartir el enlace (Open Graph) en WhatsApp.
