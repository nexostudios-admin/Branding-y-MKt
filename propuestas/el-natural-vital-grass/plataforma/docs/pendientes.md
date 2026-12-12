# Datos pendientes del cliente

El sitio funciona con lo confirmado; estos campos se muestran como "a confirmar" o no aparecen hasta completarse.

| Dato | Dónde se carga | Qué pasa mientras falta |
| --- | --- | --- |
| Precio, contenido (ml/g) y disponibilidad de cada presentación | Panel → Productos | "Precio a confirmar", "A confirmar" |
| Vida útil, temperatura y si se puede congelar | Panel → Productos → Conservación | Se muestra "Siempre refrigerado" |
| Número de WhatsApp de pedidos | Panel → Ajustes | Los pedidos van a Instagram |
| URL de la tienda y de cada producto en Liberty | Panel → Productos / Ajustes | Sin botón de Liberty |
| Razón social, CUIT, RNE, RNPA | Panel → Ajustes → Legales | No aparecen en el pie; legales marcados como borrador |
| E-mail institucional | Panel → Ajustes | No aparece |
| Historia: año de inicio, fundadores, fotos del equipo | `src/app/nuestra-historia/page.tsx` | Bloque "contenido en preparación" |
| Fotos reales de producto y cultivo | `public/img/fotos` | Se usan las maquetas de identidad |
| Análisis nutricional propio | Panel → Productos → Información nutricional | Se muestran valores bibliográficos, rotulados así |
| Dominio definitivo | `sitio.json → url` y Netlify | `elnatural.netlify.app` |
| Proyecto de Supabase y moderadores | Ver `docs/comunidad.md` | Comunidad en preparación |
| Revisión profesional de notas científicas | — | Notas basadas en una revisión bibliográfica (Tullo y Abera, 2023) |
| Rama de publicación del repo | `public/admin/config.yml` | Configurada como `main`, a confirmar |
