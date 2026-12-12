# Liberty

## Qué es

Con alta probabilidad, **Liberty Club** (libertyclub.io), marketplace argentino operado por LBC CLUB SA. Se presenta como marketplace descentralizado; cobra en pesos, transferencia o stablecoins; plan anual de USD 97 con 14 días de prueba (según su sitio, no verificado de primera mano: el dominio no fue accesible desde el entorno de desarrollo).

Sus términos dicen que la plataforma no es parte ni garante de pagos y envíos. Para un producto refrigerado, la entrega y la cadena de frío quedan a cargo de El Natural.

## Qué integración existe

| Opción | Estado |
| --- | --- |
| API de catálogo, pedidos o webhooks | No encontrada. No se simula. |
| Widget o iframe | No existe. |
| Enlace por producto | **Implementado.** Campo `libertyUrl` de cada producto. |
| Enlace a la tienda | **Implementado.** `sitio.json → liberty.tienda`. |

Comportamiento: si un producto no tiene `libertyUrl`, el botón "Comprar en Liberty" no aparece y la compra va por WhatsApp/Instagram. No hay botones que no lleven a ningún lado.

## Límites

- Precio y stock no se sincronizan: se cargan a mano en el panel.
- El sitio no confirma compras ni muestra estado de pedidos.
- No hay programa de afiliados ni atribución de ventas.

## Preguntas para el cliente

1. URL exacta de la tienda y de cada producto.
2. ¿Es libertyclub.io u otra app?
3. ¿Cómo se cierra la venta: pago dentro de Liberty o por mensaje?
4. ¿Liberty les dio API, exportación de catálogo o contacto técnico? (consultar a contacto@libertyclub.io)
