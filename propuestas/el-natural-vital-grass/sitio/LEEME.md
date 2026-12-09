# Sitio El Natural × Vital Grass

Sitio estático (HTML + CSS + JS). Se puede subir tal cual a Netlify, Vercel, GitHub Pages o cualquier hosting.

## Páginas
- `index.html`: institucional. Hero, nosotros, Vital Grass, Instagram, próximos eventos, comunidad, cómo comprar y contacto.
- `vital-grass.html`: producto, proceso, presentaciones y preguntas frecuentes.
- `eventos.html`: calendario 2027 con filtros por tipo.
- `comunidad.html`: foro con categorías, conversaciones, respuestas y me gusta.

Las páginas se generan con `python3 build.py`. Para cambiar textos, editá `build.py` y volvé a correrlo.

## Configuración (`js/config.js`)
- **Instagram**: `instagram.usuario`. Para mostrar publicaciones reales, pegá los links de los posts en `instagram.posts`.
- **WhatsApp**: completá `whatsapp.numero` (formato 54911xxxxxxxx). Los botones de pedido pasan a WhatsApp.
- **Liberty**: cuando la tienda esté activa, poné `compra.destino: 'liberty'` y `compra.libertyUrl`. Todos los botones de compra pasan a decir "Comprar en Liberty" y el estado cambia a "Tienda activa en Liberty".
- **Contacto**: el formulario de la portada usa Netlify Forms. Los mensajes llegan a Netlify → sitio elnatural → Forms (ahí se activan avisos por mail a quien quieran).

## Eventos (`js/eventos.js`)
Cada evento es una línea de la lista `EVENTOS`. Cuando se confirma la fecha, completá `dia`.

## Foro (`js/foro.js`)
Versión demo: guarda lo publicado en el navegador de cada persona. Incluye moderación básica de mensajes con promesas de salud.
Para producción se conecta un backend con registro, perfiles y moderación (Supabase, Firebase o Discourse). Solo hay que reemplazar el objeto `Datos`.
