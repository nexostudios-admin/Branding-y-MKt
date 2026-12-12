# Pruebas

## Automáticas (`npm run verificar`)

Sobre el sitio exportado (`out/`), en viewport mobile de 390 px:

- Todas las URLs del sitemap + la página 404.
- **axe-core** con reglas WCAG 2.0/2.1 A y AA.
- Errores de JavaScript en consola.
- Enlaces internos que no resuelven a un archivo.
- Desborde horizontal.

Resultado al 12/12/2026: **26 páginas, 25 enlaces internos, 0 problemas.**

## Visuales

Capturas de página completa de 12 rutas en 1440 × 900 (desktop), 820 × 1180 (tablet) y 390 × 844 (mobile), revisadas a ojo. Sin desbordes ni errores.

## No probado todavía (y por qué)

| Qué | Motivo |
| --- | --- |
| Envío real del formulario a Netlify Forms | Requiere el sitio desplegado en Netlify y enviaría un mensaje real al cliente. |
| Comunidad con base de datos real | No existe aún el proyecto de Supabase. |
| Panel /admin con login real | Requiere token o app OAuth de GitHub del cliente; Sveltia se carga desde unpkg. |
| Lighthouse / Core Web Vitals en producción | Se mide sobre la URL publicada. |
