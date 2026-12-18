# BBM STORE · Tienda online con pedidos por WhatsApp

Tienda multiproducto (Bazar, Blanquería, Mueblería e Indumentaria) con catálogo, carrito persistente,
pedido por WhatsApp y panel de administración. En esta primera etapa **no hay pasarela de pago**: el cliente
arma el pedido, el sistema lo guarda con un número único y abre WhatsApp con el detalle listo para enviar.
El comercio confirma la venta desde el panel.

| Documento | Para quién |
|---|---|
| Este README | Documentación técnica: arquitectura, base de datos, desarrollo local |
| [`docs/DESPLIEGUE.md`](docs/DESPLIEGUE.md) | Publicar online (Supabase + Vercel) y configurar el dominio |
| [`docs/MANUAL-ADMIN.md`](docs/MANUAL-ADMIN.md) | Manual del panel: productos, pedidos, promociones y configuración |
| [`.env.example`](.env.example) | Variables de entorno, con explicación de cada una |

---

## 1. Stack y decisiones

| Capa | Elección | Por qué |
|---|---|---|
| Framework | **Next.js 15** (App Router) + **React 19** + **TypeScript** | Páginas renderizadas en el servidor (SEO de productos y categorías), server actions para el panel, un solo proyecto para tienda + admin + API. |
| Estilos | **Tailwind CSS v4** | Tokens de marca en `src/app/globals.css` (`@theme`): azul institucional `#1534C8`, blanco, negro y grises. |
| Base de datos | **PostgreSQL en Supabase** con **Drizzle ORM** | Esquema tipado en `src/db/schema.ts` y migraciones SQL versionadas en `drizzle/`. |
| Fotos | **Supabase Storage** (bucket público) | Las fotos se convierten a WebP (máx. 1600 px) con `sharp` antes de subirlas. Sin credenciales, se guardan en `.uploads/` para desarrollo. |
| Estado del carrito | **zustand** + `localStorage` | El carrito, los favoritos y los datos del cliente sobreviven a recargas y a cerrar el navegador. |
| Validación | **zod** | Toda entrada (pedido, producto, configuración) se valida en el servidor. |

### Decisiones que se apartan de lo sugerido (y por qué)

- **Autenticación propia del panel en lugar de Supabase Auth.** El panel tiene pocos usuarios internos con dos
  roles (Administrador y Operador). Se implementó con contraseñas `bcrypt` (costo 12) y una sesión firmada (JWT HS256,
  cookie `httpOnly`, `SameSite=Lax`, 12 h). Ventajas: no depende del servicio de Auth ni de configurar emails/SMTP,
  los permisos se verifican contra la base en cada acción (un usuario desactivado pierde el acceso al instante) y
  todo el sistema se puede probar localmente con un Postgres común. Si más adelante se quieren cuentas de clientes
  con login, se puede sumar Supabase Auth sin tocar el panel.
- **Acceso a la base solo desde el servidor (conexión directa), no desde el navegador.** Los precios, el stock y
  los cupones se recalculan en el servidor al crear cada pedido; el navegador nunca escribe en la base. Por eso
  la migración `0002_seguridad_rls.sql` activa RLS **sin políticas** y revoca permisos a `anon`/`authenticated`:
  la API REST pública de Supabase no expone ninguna tabla.

## 2. Desarrollo local

Requisitos: Node.js 20+ y PostgreSQL 14+ (local o un proyecto de Supabase).

```bash
cd bbm-store
npm install
cp .env.example .env.local      # completar DATABASE_URL y AUTH_SECRET (openssl rand -base64 48)

npm run db:migrar               # crea tablas, índices y extensiones (unaccent, pg_trgm)
npm run db:semilla              # 5 categorías + subcategorías y configuración inicial
npm run catalogo:importar       # catálogo real (productos y fotos de catalogo/ y public/catalogo/)
ADMIN_PASSWORD="una-clave-segura" npm run admin:crear -- vos@tudominio.com "Tu Nombre" admin

# npm run db:demo               # OPCIONAL: productos de demostración (no hace falta con el catálogo real)
npm run dev                     # http://localhost:3000 · panel en /admin
```

Comandos útiles:

| Comando | Qué hace |
|---|---|
| `npm run typecheck` / `npm run lint` | Verificación de tipos y lint |
| `npm run build` && `npm start` | Compilación y servidor de producción |
| `npm run db:generar` | Genera una nueva migración después de cambiar `src/db/schema.ts` |
| `npm run catalogo:importar` | Carga o actualiza el catálogo real. Es repetible: no pisa precio, stock ni publicación editados en el panel. `-- --borrar-demo` además quita los productos de demostración |
| `npm run db:demo -- --borrar` | Elimina los productos de demostración (también desde el panel) |
| `npm run admin:crear -- email "Nombre" staff` | Crea o restablece un usuario (la clave va en `ADMIN_PASSWORD`) |

> **Productos de demostración.** Sirven solo para ver la tienda funcionando: llevan la etiqueta DEMO, no tienen fotos,
> no se indexan en buscadores y el tablero muestra un aviso con el botón para eliminarlos. **Borralos antes de publicar.**

### Catálogo real y modo “sin precios”

- `catalogo/productos.json` + `public/catalogo/<producto>/NN.webp`: productos tomados de la carpeta de Drive del
  comercio (FOTOS), con fotos optimizadas a WebP (máx. 1200 px) y una marca de agua chica de BBM en la esquina. Los
  videos de la carpeta todavía no se importaron. La lista de precios de Drive **no** se usó.
- Los productos importados entran con **precio 0 = “a consultar”** y **sin control de stock**.
- Configuración → **Mostrar precios** (apagado por defecto). Apagado: la tienda no muestra precios, ofertas, cupones ni
  filtros/orden por precio; el carrito muestra unidades; el pedido se guarda con total 0 (“a cotizar”) y el mensaje
  de WhatsApp dice “Precios y total: a confirmar por WhatsApp”. Encendido: se muestran los precios cargados; un producto
  sin precio sigue como “Consultá el precio por WhatsApp” y, si el carrito tiene alguno así, el pedido entero se cotiza
  por WhatsApp.

## 3. Estructura

```
bbm-store/
├── drizzle/                      Migraciones SQL (se aplican con npm run db:migrar)
├── scripts/                      migrar, semilla, demo, crear-admin
├── public/marca/                 Logos e isotipos
└── src/
    ├── app/
    │   ├── (tienda)/             Tienda pública: inicio, catálogo, categoría, producto, carrito,
    │   │                         checkout, pedido/[codigo], favoritos, cuenta, ayuda, ofertas, novedades
    │   ├── admin/login           Ingreso al panel
    │   ├── admin/(panel)/        Tablero, pedidos, productos, categorías, promociones, clientes,
    │   │                         configuración (solo admin), usuarios (solo admin)
    │   ├── api/                  pedidos, carrito (precios vigentes), buscar, vista, productos, pedido-estado
    │   ├── media/[...ruta]       Sirve fotos locales en desarrollo
    │   └── sitemap.ts, robots.ts
    ├── components/tienda | admin | ui
    ├── db/                       schema.ts (tablas) e index.ts (conexión)
    ├── lib/                      utilidades compartidas (formato, carrito, ajustes, sesión)
    │   └── servidor/             lógica solo-servidor: catálogo, pedidos, auth, almacenamiento, acciones del panel
    └── middleware.ts             Protege /admin y /api/admin
```

## 4. Flujo del pedido por WhatsApp

1. **Carrito.** Se guarda en el navegador (`localStorage`, clave `bbm-carrito`). Al abrirlo se consultan los precios
   y el stock vigentes (`POST /api/carrito`): si algo cambió o se agotó, se avisa en la línea.
2. **Checkout** (`/checkout`). Pide nombre y apellido, teléfono, provincia, localidad, dirección y código postal
   (solo si la modalidad lo requiere), modalidad de entrega y observaciones. Los datos se recuerdan para la próxima compra.
3. **`POST /api/pedidos`** (servidor):
   - valida con zod, aplica límite de 8 pedidos cada 10 min por IP y un campo trampa anti-bots;
   - **recalcula** precios, ofertas, cupón y costo de envío desde la base (nunca confía en el navegador);
   - verifica stock disponible;
   - en **una transacción**: crea/actualiza el cliente (por teléfono), guarda el pedido, sus líneas y el historial;
   - genera el número `BBM-AAMMDD-XXXXX` y una clave de acceso privada;
   - arma el mensaje con el formato acordado y devuelve el enlace `https://wa.me/<número>?text=<mensaje codificado>`.
4. El navegador abre WhatsApp **después** de que el pedido quedó guardado y muestra la página de confirmación
   (`/pedido/BBM-…`) con el número, el detalle y el botón para volver a abrir WhatsApp.
5. **El carrito no se vacía** hasta que el cliente toca “Sí, ya lo envié”. Si WhatsApp no se abrió, puede reintentar
   o copiar el mensaje.
6. Abrir WhatsApp **no** confirma la venta. El pedido entra como **Nuevo** → **Pendiente de confirmación** (cuando se
   abrió WhatsApp) y el comercio lo pasa a **Confirmado** desde el panel.

**Stock.** Se descuenta cuando el pedido pasa a Confirmado (o a Preparando/Despachado/Entregado) y se repone si se
cancela. Así los pedidos que nunca se concretan no bloquean stock. La marca `stock_applied` evita descuentos dobles.

**Formato internacional del número.** Se guarda solo con dígitos, sin `+` ni espacios: Argentina = `549` + código
de área sin 0 + número sin 15 (ej.: `5491123456789`). Se configura en **Panel → Configuración**.

## 5. Base de datos

| Tabla | Contenido |
|---|---|
| `categories` | Árbol de categorías (`parent_id`), orden, imagen, SEO, visibilidad. Se crean desde el panel sin recompilar. |
| `products` | Datos, precio y precio anterior (oferta), stock, `track_stock`, destacado, novedad, SEO, contadores de vistas y ventas, `is_demo`. |
| `product_variants` | Combinaciones de opciones (`options` jsonb, ej. `{"Talle":"M","Color":"Negro"}`), stock, precio propio opcional. |
| `product_images` | Fotos ordenadas con texto alternativo. |
| `banners` | Campañas del inicio con vigencia (desde/hasta), imagen y botón. |
| `coupons` | Cupones por porcentaje o monto, mínimo de compra, usos máximos y vigencia. |
| `customers` | Clientes (únicos por teléfono), creados automáticamente con cada pedido. |
| `orders` / `order_items` | Pedido con copia de los datos del cliente, totales, mensaje enviado y **copia** de nombre/variante/precio de cada línea (el pedido no cambia si después se edita el producto). Incluye campos listos para pasarela de pago y operador logístico (`payment_*`, `shipping_provider`, `tracking_*`). |
| `order_status_history` | Cada cambio de estado con fecha, usuario y nota. |
| `admin_users` | Usuarios del panel (rol `admin` o `staff`). |
| `store_settings` | Configuración comercial editable (fila única, jsonb): WhatsApp, contacto, entregas, medios de pago, textos, medición. |

Todos los importes son **pesos enteros** (sin centavos). El buscador ignora acentos y mayúsculas, y tolera errores
de tipeo (`unaccent` + `pg_trgm`, con índices GIN).

## 6. Seguridad

- `/admin` y `/api/admin` protegidos por middleware; cada página y acción vuelve a validar la sesión y el rol contra la base.
- Roles: **Administrador** (todo) y **Operador** (productos, categorías, promociones, pedidos y clientes; sin configuración ni usuarios).
- Límite de intentos de ingreso (10 por IP y 6 por email cada 15 min); misma respuesta y tiempo exista o no el email.
- La página de cada pedido solo se ve con su clave privada (`?t=`); el panel no se indexa ni se cachea.
- Cabeceras de seguridad (`X-Frame-Options`, `nosniff`, `Referrer-Policy`, `Permissions-Policy`).
- La clave `service_role` de Supabase solo se usa en el servidor para subir fotos.

> Los límites de intentos se guardan en memoria de cada instancia: frenan abusos básicos. Para tráfico alto,
> conviene sumar protección del proveedor (por ejemplo, Vercel Firewall).

## 7. SEO y medición

- Título, descripción, URL canónica y Open Graph por producto y por categoría (editables en el panel).
- Datos estructurados JSON-LD: `Store`, `Product` con `Offer`/`AggregateOffer` y `BreadcrumbList`.
- `sitemap.xml` y `robots.txt` automáticos (excluyen panel, carrito, checkout y productos DEMO).
- **Google Analytics 4 y Meta Pixel** se activan al cargar sus IDs (Panel → Configuración → Medición).
  Eventos: `page_view`, `view_item`, `add_to_cart`, `begin_checkout`, `generate_lead` (pedido generado) /
  `ViewContent`, `AddToCart`, `InitiateCheckout`, `Lead`.

## 8. Preparado para la etapa 2

- **Pagos:** los pedidos ya tienen `payment_method`, `payment_status`, `payment_provider` y `payment_reference`.
  Una integración (ej. Mercado Pago) se agrega como un paso opcional después de guardar el pedido y un webhook que
  actualice `payment_status`; el flujo por WhatsApp sigue funcionando igual.
- **Envíos:** las modalidades de entrega son configurables y el pedido guarda `shipping_cost`, `shipping_provider`,
  `tracking_code` y `tracking_url` (el cliente ve el seguimiento en la página de su pedido).

## 9. Pruebas realizadas

Sobre la compilación de producción (`next build` + `next start`) con Postgres 16, en navegador Chromium:

- Navegación de inicio, catálogo, categoría con filtros (precio, subcategoría, disponibilidad, talle/color), orden y
  paginación, búsqueda sin acentos (“sabana” → “sábanas”), ficha de producto, favoritos y diseño móvil sin desbordes.
- Carrito: agregar con variantes, cambiar cantidad y variante, quitar, cupón (10 % aplicado y validación de código
  repetido), persistencia después de recargar.
- Checkout: validaciones, creación del pedido, número único, página de confirmación, enlace `wa.me` con el número
  configurado y el mensaje exacto del formato pedido; el carrito se mantiene hasta “Sí, ya lo envié”.
- Panel: redirección sin sesión, contraseña incorrecta, tablero, cambio de estado a Confirmado con descuento de stock
  y conteo de ventas (sin descuento doble), alta de producto con variantes y foto, configuración, alta de operador y
  bloqueo del operador en Configuración y Usuarios.
