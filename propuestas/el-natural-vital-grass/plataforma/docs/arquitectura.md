# Arquitectura

## Decisión principal

Sitio **estático** generado con Next.js (`output: "export"`). Cada página es HTML prerenderizado en el build: carga rápida, sin servidor que mantener, hosting gratuito y superficie de ataque mínima. Lo único dinámico (comunidad) habla directamente con Supabase desde el navegador, protegido por políticas por fila.

Alternativas evaluadas:

| Opción | Por qué no (por ahora) |
| --- | --- |
| Shopify / Tiendanube | La venta pasa por Liberty y mensaje; un e-commerce propio duplicaría catálogo y costos. Además, el brief pide no parecer una plantilla. |
| Next.js con servidor (SSR) en Vercel/Netlify Functions | Sin necesidad hoy: no hay pagos propios ni datos privados en el servidor. Se puede migrar quitando `output: "export"`. |
| CMS headless pago (Sanity, Contentful) | El volumen de contenido no lo justifica. Sveltia CMS edita los mismos archivos del repo, gratis. |
| Foro externo (Discourse, Circle) | Costo mensual y otra identidad visual. El esquema propio en Supabase ya cubre cuentas, publicaciones, comentarios, reportes y moderación. |

## Estructura

```
src/
  app/                    rutas (una carpeta = una URL)
    page.tsx              inicio
    productos/[slug]/     ficha de producto (generada por cada JSON)
    conocimiento/[slug]/  nota (generada por cada Markdown)
    sitemap.ts robots.ts  SEO técnico, generados en el build
  components/             piezas de interfaz (Cabecera, Pie, Foto, Piezas, FormContacto, Comunidad)
  content/                CONTENIDO EDITABLE
    sitio.json            contacto, WhatsApp, Liberty, datos legales
    categorias.json       categorías de producto
    productos/*.json      un archivo por producto
    conocimiento/*.md     un archivo por nota, con frontmatter
    preguntas.json        preguntas frecuentes
  lib/
    contenido.ts          lectura y VALIDACIÓN del contenido (el build falla si falta un dato obligatorio)
    seo.ts                metadatos, Open Graph, JSON-LD
    supabase.ts           cliente de la comunidad
  fonts/                  tipografías de marca servidas localmente
public/
  img/marca, img/fotos, img/iconos
  admin/                  panel Sveltia CMS
  _headers                cabeceras de seguridad y caché
  __forms.html            registro del formulario para Netlify Forms
supabase/esquema.sql      base de la comunidad
scripts/                  verificar.cjs (pruebas), imagenes.py (optimización)
```

## Catálogo extensible

Un producto es un JSON en `src/content/productos/`. Una categoría nueva se agrega en `categorias.json` (y en las opciones del panel). `lib/contenido.ts` valida campos obligatorios, categoría, disponibilidad y que el enlace de Liberty sea de `libertyclub.io`. Precio `null` se muestra como "Precio a confirmar" y el producto no publica `offers` en datos estructurados.

## SEO técnico

- Metadatos, canónica y Open Graph por página (`lib/seo.ts`).
- `sitemap.xml` y `robots.txt` generados en el build.
- JSON-LD: Organization, WebSite, BreadcrumbList, Product, Article, FAQPage.
- URLs en español con barra final; `hreflang` hacia `/en/`.
- Imágenes WebP en dos anchos con `srcset`, medidas fijas (sin saltos de diseño), carga diferida salvo la principal.
- Tipografías locales con `font-display: swap` (sin llamadas a Google Fonts).

## Seguridad

- Sin servidor ni base propia expuesta; la clave de Supabase del navegador es la pública ("anon") y la base aplica RLS.
- Contenido de terceros (comunidad) se renderiza como texto, nunca como HTML.
- JSON-LD con `<` escapado.
- Formulario con validación, honeypot y tiempo mínimo de llenado.
- Cabeceras: `nosniff`, `Referrer-Policy`, `X-Frame-Options`, `Permissions-Policy`, HSTS.

## Accesibilidad

Enlace "saltar al contenido", navegación por teclado con foco visible, etiquetas en todos los campos, errores asociados con `aria-describedby`, contraste AA verificado con axe, animaciones desactivadas con `prefers-reduced-motion`.
