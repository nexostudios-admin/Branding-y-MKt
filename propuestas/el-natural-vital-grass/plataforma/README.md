# El Natural · Plataforma digital

Sitio institucional, comercial y educativo de **El Natural** (marca de producto: **Vital Grass**).
Diseño y desarrollo: Nexo Social Media.

- **Stack:** Next.js 16 (App Router, exportación estática) · React 19 · TypeScript · Tailwind 4 + CSS propio
- **Contenido:** archivos JSON y Markdown en `src/content`, editables desde el panel `/admin` (Sveltia CMS)
- **Comunidad:** Supabase (`supabase/esquema.sql`), se activa con dos variables de entorno
- **Hosting:** cualquier hosting estático; pensado para Netlify (formularios, cabeceras en `public/_headers`)

## Comandos

```bash
npm install
npm run dev          # desarrollo en http://localhost:3000
npm run build        # genera out/ (sitio estático completo)
npm run verificar    # accesibilidad (axe), errores JS, enlaces rotos y desborde en mobile sobre out/
npm run imagenes -- foto.jpg   # optimiza fotos a WebP en public/img/fotos
```

`npm run verificar` necesita Playwright con Chromium. En el entorno de Nexo: `NODE_PATH=/opt/node-tools/node_modules npm run verificar`.

## Documentación

| Documento | Para qué |
| --- | --- |
| [docs/arquitectura.md](docs/arquitectura.md) | Decisiones técnicas, estructura de carpetas, SEO, seguridad |
| [docs/mantenimiento.md](docs/mantenimiento.md) | Cómo cargar productos, notas, precios, Liberty; cómo publicar |
| [docs/liberty.md](docs/liberty.md) | Qué es Liberty, qué integración existe y sus límites |
| [docs/comunidad.md](docs/comunidad.md) | Cómo activar y moderar la comunidad en Supabase |
| [docs/internacional.md](docs/internacional.md) | Plan de idiomas y expansión |
| [docs/pendientes.md](docs/pendientes.md) | Datos que tiene que confirmar el cliente |
| [docs/pruebas.md](docs/pruebas.md) | Qué se probó, cómo y con qué resultado |

## Reglas de contenido

Vital Grass es un alimento. No se publican propiedades terapéuticas, certificaciones sin documento, precios o datos comerciales no confirmados, ni traducciones automáticas de contenido científico.
