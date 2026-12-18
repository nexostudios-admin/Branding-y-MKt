# Manual del panel · BBM STORE

Ingreso: **`https://tudominio.com.ar/admin`** con tu email y contraseña. La sesión dura 12 horas.
Tras varios intentos fallidos el ingreso se bloquea 15 minutos.

| Rol | Puede |
|---|---|
| **Administrador** | Todo, incluida Configuración y Usuarios |
| **Operador** | Pedidos, productos, categorías, promociones y clientes |

---

## 1. Cómo funciona un pedido

1. El cliente arma el carrito, completa sus datos y toca **CONFIRMAR PEDIDO POR WHATSAPP**.
2. El sistema **guarda el pedido** con un número (`BBM-261217-AB3CD`) y abre WhatsApp con el mensaje listo.
3. El cliente envía el mensaje desde su WhatsApp. **Abrir WhatsApp no garantiza que lo haya enviado**: por eso cada
   pedido queda en el panel aunque el mensaje no llegue.
4. Vos respondés por WhatsApp, acordás pago y entrega, y **confirmás la venta en el panel**.

### Estados

| Estado | Significado | Stock |
|---|---|---|
| **Nuevo** | Pedido guardado; el cliente todavía no abrió WhatsApp | No se descuenta |
| **Pendiente de confirmación** | El cliente abrió WhatsApp con el pedido | No se descuenta |
| **Confirmado** | Acordaste la venta con el cliente | **Se descuenta** |
| **Preparando** | Armando el pedido | Descontado |
| **Despachado** | Enviado o listo para retirar | Descontado |
| **Entregado** | Recibido por el cliente | Descontado |
| **Cancelado** | No se concretó | **Se repone** si estaba descontado |

El stock se descuenta al confirmar (no al recibir el pedido) para que los pedidos que nunca se concretan no bloqueen
mercadería. Las ventas y la facturación del tablero cuentan solo pedidos confirmados en adelante.

> Un pedido **Nuevo** con la marca “WhatsApp sin abrir” puede significar que el cliente no llegó a enviarlo.
> Entrá al pedido y usá **Escribirle** para contactarlo.

### Atender un pedido (Pedidos → elegir uno)

1. Revisá productos, variantes, cantidades, datos de entrega y observaciones.
2. **Escribirle** abre un chat de WhatsApp con el cliente.
3. Cargá lo acordado en **Datos del pedido**: costo de envío (si era “a confirmar”), forma de pago acordada, estado
   del pago, transporte, código y enlace de seguimiento, y notas internas (el cliente no las ve).
   El cliente ve el envío, el estado y el seguimiento en la página de su pedido.
4. Cambiá el **Estado** y, si querés, dejá una nota. Todos los cambios quedan en el historial con fecha y usuario.

En la lista podés filtrar por estado y buscar por número, nombre, teléfono o localidad.

## 2. Productos

**Productos → Nuevo producto.**

| Campo | Consejo |
|---|---|
| Nombre | Claro y buscable: “Juego de sábanas 2 plazas 180 hilos”. |
| Categoría | Elegí la subcategoría más específica (ej.: Blanquería → Sábanas). |
| Descripción corta | Una línea que aparece junto al precio. |
| Descripción completa | Medidas, materiales, cuidados, contenido. |
| Precio de venta | En pesos, sin puntos ni signos. **Vacío = “a consultar”**: la tienda muestra “Consultá el precio por WhatsApp”. |
| Precio anterior | Solo si está en oferta: debe ser **mayor** al precio de venta. Se muestra tachado con el % OFF y el producto aparece en **Ofertas**. |
| Controlar stock | Activado: no se puede pedir más de lo disponible. Desactivado: siempre se puede pedir y la disponibilidad se confirma por WhatsApp. |
| Publicado / Destacado / Novedad | Visible en la tienda / aparece en “Recomendados” / etiqueta “Nuevo” y sección Novedades. |
| SEO | Opcional: título y descripción para Google. Si quedan vacíos, se usan el nombre y la descripción corta. |

Tocá **Crear producto**. Recién entonces se habilita la carga de fotos.

### Fotos
- **Agregar fotos** (o arrastrarlas). JPG, PNG o WebP de hasta 8 MB; se optimizan automáticamente.
- La **primera** es la principal (la que se ve en el listado). Reordená con las flechas.
- **ALT**: una descripción breve de la foto (mejora accesibilidad y SEO).
- Recomendación: fotos cuadradas, fondo claro, mínimo 1000 × 1000 px.

### Variantes (talles, colores, medidas)
1. En **Variantes**, **Agregar opción**: nombre (ej. `Talle`) y valores separados por coma (`S, M, L, XL`).
   Hasta 3 opciones (ej. Talle + Color).
2. Se genera una fila por combinación. Cargá el **stock** de cada una.
3. **Precio propio**: solo si esa variante cuesta distinto (ej. la medida King). Vacío = usa el precio general.
4. Desmarcá **Activa** para ocultar una combinación que no vendés.

Los valores de las variantes también funcionan como **filtros** en el catálogo (ej.: filtrar por Talle M).

### Acciones rápidas en la lista
Desde **Productos** podés publicar/ocultar y destacar con un clic, buscar y filtrar por categoría.
**Eliminar** un producto no afecta a los pedidos anteriores, que conservan una copia del nombre y el precio.

## 3. Categorías

**Categorías → Nueva categoría.** Elegí si es principal o a qué categoría **pertenece** (subcategoría).
El **orden** define la posición en el menú (menor número, primero). Podés ocultar una categoría sin borrarla.
No hace falta tocar código: aparece en el menú, el catálogo y el sitemap al guardar.
No se puede eliminar una categoría que tiene subcategorías; los productos de una categoría eliminada quedan
“sin categoría” (revisalos).

## 4. Promociones

### Banners de campaña (carrusel del inicio)
Etiqueta superior (ej. “HOT SALE”), título, texto, botón con su enlace (ej. `/ofertas` o `/categoria/blanqueria`),
estilo (fondo azul o claro), imagen opcional y vigencia **desde/hasta**: el banner aparece y desaparece solo.
Sin banners activos se muestra la portada institucional.

### Cupones
| Campo | Ejemplo |
|---|---|
| Código | `BIENVENIDA10` (el cliente lo escribe en el carrito; no distingue mayúsculas) |
| Tipo y valor | Porcentaje `10` = 10 % · Monto fijo `5000` = $5.000 |
| Compra mínima | `30000` = solo para compras desde $30.000 |
| Usos máximos | Vacío = sin límite. Cuenta pedidos no cancelados |
| Vigencia | Fechas desde/hasta opcionales |

El descuento se calcula en el servidor y figura en el mensaje de WhatsApp y en el pedido.

### Destacados y ofertas
- **Destacado** (en el producto) → sección “Recomendados para vos”.
- **Precio anterior** mayor al de venta → sección “Ofertas” y etiqueta % OFF.
- **Novedad** → sección “Novedades”. “Más vendidos” se calcula solo con los pedidos confirmados.

## 5. Clientes

Se crean solos con cada pedido (uno por teléfono; si vuelve a comprar, se actualizan sus datos).
En el detalle ves sus pedidos, el total comprado (solo pedidos confirmados) y el botón **Escribirle**.

## 6. Configuración (solo Administrador)

| Sección | Qué cargar |
|---|---|
| **Precios en la tienda** | “Mostrar precios” apagado (así arranca): no se ven precios, ofertas ni cupones; los pedidos llegan **a cotizar** y les pasás el precio por WhatsApp. Encendelo cuando tengas los precios cargados. |
| **WhatsApp comercial** | Número que recibe los pedidos, **solo números** con código de país: `549` + área sin 0 + número sin 15 → `5491123456789`. Usá **Probar el enlace** después de guardar. |
| Datos de la tienda | Nombre, email, dirección, horario, descripción, redes, umbral de “stock bajo”. |
| **Entregas** | Modalidades (Envío a domicilio, Retiro en el local, Correo…): costo fijo, vacío = “a confirmar por WhatsApp”, envío gratis desde cierto monto, si pide dirección y si está habilitada. |
| Pagos y mensajes | Medios de pago aceptados, mensajes de la barra superior y beneficios del inicio. |
| Páginas de ayuda | Textos de Envíos, Formas de pago y Cambios. Vacío = la página no se publica. |
| Medición | ID de Google Analytics 4 (`G-…`) y de Meta Pixel. |

Tocá **Guardar configuración**: los cambios se ven en la tienda al instante.

## 7. Usuarios (solo Administrador)

Creá un usuario por persona (no compartas contraseñas). **Operador** para quien atiende pedidos y carga productos.
Podés cambiar contraseñas, cambiar el rol, desactivar (pierde el acceso al instante) o eliminar. Siempre debe quedar
al menos un administrador activo, y no podés desactivarte ni eliminarte a vos mismo.

## 8. Tablero

Resumen de 7, 30 o 90 días: pedidos recibidos, pedidos por atender, ventas y facturación **confirmadas**, ticket
promedio, gráfico por día, últimos pedidos, más vendidos, más consultados (visitas a la ficha) y productos con stock bajo.

## Preguntas frecuentes

**El cliente dice que no se le abrió WhatsApp.** El pedido igual quedó guardado: buscalo por su nombre o teléfono y
escribile desde el panel. Desde la página de su pedido también puede copiar el mensaje y reintentar.

**Un precio cambió mientras el cliente tenía el producto en el carrito.** El carrito se actualiza al abrirlo y el
pedido siempre se guarda con el precio vigente al confirmarlo.

**Quiero ajustar el stock después de un conteo.** Editá el producto (o cada variante) y guardá el número real.

**Veo productos con la etiqueta DEMO.** Son de demostración: borralos desde el aviso del tablero antes de publicar.
