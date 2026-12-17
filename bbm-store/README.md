# BBM STORE · tienda online

Sitio estático (HTML, CSS y JS, sin dependencias) armado a partir del mockup de BBM Store.
Abrí `index.html` en el navegador o subí la carpeta completa a cualquier hosting estático (Netlify, Vercel, GitHub Pages, Hostinger, etc.).

## Cómo funciona la compra
1. El cliente agrega productos al carrito (con talle/color si corresponde).
2. Revisa el carrito y completa sus datos (entrega y forma de pago).
3. Confirma el resumen y se abre WhatsApp con el pedido ya escrito, al número de la tienda.
4. La tienda responde y coordina pago y entrega.

El carrito, los favoritos y los datos del cliente quedan guardados en su navegador.

## Qué hay que completar antes de publicar
Todo se edita en `js/productos.js`:
- `CONFIG.whatsapp`: **número real** de WhatsApp (ej. `5491123456789`). Hoy tiene uno de ejemplo.
- Teléfono visible, email, horario, links de Instagram y Facebook.
- Costo de envío y monto para envío gratis.
- `PRODUCTOS`: nombre, precio, precio anterior (oferta), cuotas, talles/colores.
- **Fotos**: guardar las fotos en `img/productos/` y poner `foto: 'img/productos/archivo.jpg'` en cada producto. Mientras no haya foto se muestra una ilustración.

Los textos de Envíos, Formas de pago y Cambios están en `js/tienda.js` (objeto `INFO`).

## Archivos
- `index.html` · estructura de la página
- `css/estilos.css` · estilos (escritorio y celular)
- `js/productos.js` · datos de la tienda (lo único que hace falta tocar)
- `js/tienda.js` · catálogo, buscador, favoritos, carrito y armado del mensaje
- `img/` · logos (azul, blanco 3D, isotipos) y favicon
- `fonts/` · Montserrat (incluida, no depende de Google Fonts)
