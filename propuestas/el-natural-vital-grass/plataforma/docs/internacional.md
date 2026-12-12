# Plan internacional

## Hoy

- Español (Argentina) en la raíz: `/`.
- `/en/`: página institucional en inglés, con `hreflang` cruzado. No incluye contenido científico.

## Cómo crece

1. **Contenido institucional y de producto** (inicio, historia, productos, comprar): traducción profesional, revisada por El Natural.
2. **Centro de conocimiento:** cada nota se traduce y la revisa una persona con formación en nutrición antes de publicarse. No se usan traducciones automáticas sin revisión.
3. **Estructura técnica:** mover las páginas a `src/app/[lang]/` con `generateStaticParams` para `es` y `en`, diccionarios por idioma y notas en `src/content/conocimiento/<lang>/`. Next.js documenta este patrón en `node_modules/next/dist/docs/app/guides/internationalization.md`.
4. **Mercados:** antes de vender fuera de Argentina, revisar la regulación de alimentos del país destino (rotulado, registros, claims permitidos) y la logística de frío.

## Prioridad sugerida

Inglés (turismo y comunidad internacional en Nordelta) → portugués (Brasil, por cercanía) solo si hay distribución allí.
