import 'server-only';
import { randomBytes, randomInt } from 'node:crypto';
import { and, eq, inArray, sql } from 'drizzle-orm';
import { z } from 'zod';
import { db, schema } from '@/db';
import type { Coupon, OrderStatus } from '@/db/schema';
import { pesos, soloDigitos } from '@/lib/formato';
import { linkWhatsApp, type Ajustes, type MetodoEntrega } from '@/lib/ajustes';

/* ---------- Validación de entrada ---------- */
export const lineaSchema = z.object({
  productId: z.number().int().positive(),
  variantId: z.number().int().positive().nullable(),
  cantidad: z.number().int().min(1).max(99),
});

export const pedidoSchema = z.object({
  items: z.array(lineaSchema).min(1, 'El carrito está vacío').max(50),
  cliente: z.object({
    nombre: z.string().trim().min(3, 'Ingresá tu nombre y apellido').max(160),
    telefono: z.string().trim().refine((t) => soloDigitos(t).length >= 8 && soloDigitos(t).length <= 15, 'Ingresá un teléfono válido'),
    provincia: z.string().trim().min(2, 'Ingresá tu provincia').max(80),
    localidad: z.string().trim().min(2, 'Ingresá tu localidad').max(120),
    direccion: z.string().trim().max(240).default(''),
    codigoPostal: z.string().trim().max(12).default(''),
    observaciones: z.string().trim().max(1000).default(''),
  }),
  entregaId: z.string().min(1).max(40),
  cupon: z.string().trim().max(40).optional().nullable(),
  sitio: z.string().max(0).optional(), // campo trampa anti-bots: debe llegar vacío
});
export type PedidoEntrada = z.infer<typeof pedidoSchema>;

/* ---------- Cotización: precios reales desde la base ---------- */
export type LineaCotizada = {
  productId: number; variantId: number | null; nombre: string; variante: string | null; sku: string | null;
  precio: number; precioAnterior: number | null; cantidad: number; subtotal: number; slug: string;
  disponible: boolean; stock: number | null; mensaje?: string;
};

export async function cotizar(items: z.infer<typeof lineaSchema>[]) {
  const ids = [...new Set(items.map((i) => i.productId))];
  const prods = ids.length ? await db.select().from(schema.products).where(inArray(schema.products.id, ids)) : [];
  const vars = ids.length ? await db.select().from(schema.productVariants).where(inArray(schema.productVariants.productId, ids)) : [];
  const lineas: LineaCotizada[] = [];
  for (const it of items) {
    const pr = prods.find((x) => x.id === it.productId);
    const variantesProd = vars.filter((v) => v.productId === it.productId && v.active);
    if (!pr || !pr.active) {
      lineas.push({ ...it, nombre: 'Producto no disponible', variante: null, sku: null, precio: 0, precioAnterior: null, cantidad: it.cantidad, subtotal: 0, slug: '', disponible: false, stock: 0, mensaje: 'Este producto ya no está a la venta.' });
      continue;
    }
    const v = it.variantId ? variantesProd.find((x) => x.id === it.variantId) : null;
    if (variantesProd.length && !v) {
      lineas.push({ ...it, nombre: pr.name, variante: null, sku: pr.sku, precio: pr.price, precioAnterior: null, cantidad: it.cantidad, subtotal: 0, slug: pr.slug, disponible: false, stock: 0, mensaje: 'Elegí una variante disponible.' });
      continue;
    }
    const precio = v?.price || pr.price;
    const anterior = v ? (v.compareAtPrice ?? (v.price == null ? pr.compareAtPrice : null)) : pr.compareAtPrice;
    const stock = pr.trackStock ? Math.max(0, v ? v.stock : pr.stock) : null;
    const disponible = stock == null || stock >= it.cantidad;
    lineas.push({
      productId: pr.id, variantId: v?.id ?? null, nombre: pr.name, variante: v?.title ?? null, sku: v?.sku ?? pr.sku,
      precio, precioAnterior: anterior && anterior > precio ? anterior : null, cantidad: it.cantidad,
      subtotal: precio * it.cantidad, slug: pr.slug, disponible, stock,
      mensaje: disponible ? undefined : stock === 0 ? 'Sin stock por el momento.' : `Solo quedan ${stock} unidades.`,
    });
  }
  const subtotal = lineas.reduce((s, l) => s + l.subtotal, 0);
  const ahorro = lineas.reduce((s, l) => s + (l.precioAnterior ? (l.precioAnterior - l.precio) * l.cantidad : 0), 0);
  const sinControl = new Set(prods.filter((x) => !x.trackStock).map((x) => x.id));
  return { lineas, subtotal, ahorro, variantes: vars, sinControl };
}

/* ---------- Cupones ---------- */
export async function evaluarCupon(codigo: string | null | undefined, subtotal: number): Promise<{ cupon: Coupon | null; descuento: number; error?: string }> {
  if (!codigo) return { cupon: null, descuento: 0 };
  const cupon = await db.query.coupons.findFirst({ where: eq(schema.coupons.code, codigo.trim().toUpperCase()) });
  const ahora = new Date();
  if (!cupon || !cupon.active) return { cupon: null, descuento: 0, error: 'El cupón no existe o no está activo.' };
  if (cupon.startsAt && cupon.startsAt > ahora) return { cupon: null, descuento: 0, error: 'El cupón todavía no está vigente.' };
  if (cupon.endsAt && cupon.endsAt < ahora) return { cupon: null, descuento: 0, error: 'El cupón está vencido.' };
  if (cupon.maxUses != null && cupon.usedCount >= cupon.maxUses) return { cupon: null, descuento: 0, error: 'El cupón alcanzó su límite de usos.' };
  if (subtotal < cupon.minSubtotal) return { cupon: null, descuento: 0, error: `El cupón es válido en compras desde ${pesos(cupon.minSubtotal)}.` };
  const descuento = cupon.type === 'porcentaje' ? Math.round((subtotal * Math.min(cupon.value, 100)) / 100) : Math.min(cupon.value, subtotal);
  return { cupon, descuento };
}

export function costoEntrega(m: MetodoEntrega, subtotalConDescuento: number): number | null {
  if (m.costo == null) return null;
  if (m.gratisDesde != null && subtotalConDescuento >= m.gratisDesde) return 0;
  return m.costo;
}

/* ---------- Mensaje de WhatsApp ---------- */
export function armarMensaje(o: {
  codigo: string; cliente: PedidoEntrada['cliente']; lineas: LineaCotizada[]; subtotal: number;
  descuento: number; cupon: string | null; envio: number | null; total: number; entrega: MetodoEntrega;
  conPrecios: boolean;
}) {
  const r: string[] = [];
  r.push('¡Hola BBM STORE! Quiero realizar el siguiente pedido:', '');
  r.push(`PEDIDO N.º ${o.codigo}`, '');
  r.push('DATOS DEL CLIENTE:');
  r.push(`Nombre: ${o.cliente.nombre}`);
  r.push(`Teléfono: ${o.cliente.telefono}`);
  r.push(`Localidad: ${o.cliente.localidad}`);
  r.push(`Provincia: ${o.cliente.provincia}`);
  r.push(`Dirección: ${o.entrega.requiereDireccion ? o.cliente.direccion : 'No corresponde (retiro)'}`);
  if (o.cliente.codigoPostal) r.push(`Código postal: ${o.cliente.codigoPostal}`);
  r.push('', 'PRODUCTOS:');
  for (const l of o.lineas) {
    r.push('');
    r.push(`* Producto: ${l.nombre}`);
    r.push(`* Variante: ${l.variante ?? 'Única'}`);
    r.push(`* Cantidad: ${l.cantidad}`);
    if (o.conPrecios) {
      r.push(`* Precio unitario: ${pesos(l.precio)}`);
      r.push(`* Subtotal: ${pesos(l.subtotal)}`);
    }
  }
  if (o.conPrecios) {
    r.push('', 'RESUMEN:');
    r.push(`Subtotal: ${pesos(o.subtotal)}`);
    r.push(`Descuentos: ${o.descuento ? `-${pesos(o.descuento)}${o.cupon ? ` (cupón ${o.cupon})` : ''}` : '$0'}`);
    r.push(`Envío: ${o.envio == null ? 'a confirmar' : o.envio === 0 ? 'sin costo' : pesos(o.envio)}`);
    r.push(`Total estimado: ${pesos(o.total)}${o.envio == null ? ' + envío' : ''}`);
  } else {
    r.push('', 'RESUMEN:');
    r.push(`Unidades: ${o.lineas.reduce((n, l) => n + l.cantidad, 0)}`);
    r.push('Precios y total: a confirmar por WhatsApp');
  }
  r.push('');
  r.push(`Modalidad de entrega: ${o.entrega.nombre}`);
  r.push(`Observaciones: ${o.cliente.observaciones || 'Sin observaciones'}`);
  r.push('', 'Quedo a la espera de la confirmación del pedido. ¡Gracias!');
  return r.join('\n');
}

function generarCodigo() {
  const d = new Date();
  const f = `${String(d.getFullYear()).slice(2)}${String(d.getMonth() + 1).padStart(2, '0')}${String(d.getDate()).padStart(2, '0')}`;
  const alfabeto = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
  let s = '';
  for (let i = 0; i < 5; i++) s += alfabeto[randomInt(alfabeto.length)];
  return `BBM-${f}-${s}`;
}

export class ErrorPedido extends Error {
  constructor(msg: string, public detalle?: unknown) { super(msg); }
}

/* ---------- Crear pedido (se guarda ANTES de abrir WhatsApp) ---------- */
export async function crearPedido(entrada: PedidoEntrada, ajustes: Ajustes) {
  if (!ajustes.whatsapp) throw new ErrorPedido('La tienda todavía no configuró su número de WhatsApp. Probá más tarde.');
  const entrega = ajustes.metodosEntrega.find((m) => m.id === entrada.entregaId && m.activo);
  if (!entrega) throw new ErrorPedido('Elegí una modalidad de entrega válida.');
  if (entrega.requiereDireccion && entrada.cliente.direccion.length < 4) throw new ErrorPedido('Ingresá la dirección de entrega.');

  const { lineas, subtotal, ahorro } = await cotizar(entrada.items);
  const conProblemas = lineas.filter((l) => !l.disponible);
  if (conProblemas.length) throw new ErrorPedido('Algunos productos cambiaron de disponibilidad. Revisá tu carrito.', conProblemas);

  // Sin precios visibles (o con algún producto sin precio cargado) el pedido es una consulta: precios, cupón y envío se cotizan por WhatsApp.
  const conPrecios = ajustes.mostrarPrecios && lineas.every((l) => l.precio > 0);
  const { cupon, descuento, error } = conPrecios ? await evaluarCupon(entrada.cupon, subtotal) : { cupon: null, descuento: 0, error: null };
  if (error) throw new ErrorPedido(error);
  const envio = conPrecios ? costoEntrega(entrega, subtotal - descuento) : null;
  const total = conPrecios ? subtotal - descuento + (envio ?? 0) : 0;
  const telefono = soloDigitos(entrada.cliente.telefono);

  return db.transaction(async (tx) => {
    let codigo = generarCodigo();
    for (let i = 0; i < 5; i++) {
      const existe = await tx.query.orders.findFirst({ where: eq(schema.orders.code, codigo), columns: { id: true } });
      if (!existe) break;
      codigo = generarCodigo();
    }
    const mensaje = armarMensaje({ codigo, cliente: entrada.cliente, lineas, subtotal, descuento, cupon: cupon?.code ?? null, envio, total, entrega, conPrecios });

    const [cliente] = await tx.insert(schema.customers).values({
      name: entrada.cliente.nombre, phone: telefono, province: entrada.cliente.provincia, city: entrada.cliente.localidad,
      address: entrada.cliente.direccion || null, postalCode: entrada.cliente.codigoPostal || null, ordersCount: 1, lastOrderAt: new Date(),
    }).onConflictDoUpdate({
      target: schema.customers.phone,
      set: {
        name: entrada.cliente.nombre, province: entrada.cliente.provincia, city: entrada.cliente.localidad,
        address: sql`coalesce(nullif(${entrada.cliente.direccion}, ''), ${schema.customers.address})`,
        postalCode: sql`coalesce(nullif(${entrada.cliente.codigoPostal}, ''), ${schema.customers.postalCode})`,
        ordersCount: sql`${schema.customers.ordersCount} + 1`, lastOrderAt: new Date(),
      },
    }).returning({ id: schema.customers.id });

    const [pedido] = await tx.insert(schema.orders).values({
      code: codigo, accessToken: randomBytes(24).toString('hex'), customerId: cliente.id, status: 'nuevo',
      customerName: entrada.cliente.nombre, customerPhone: telefono, province: entrada.cliente.provincia, city: entrada.cliente.localidad,
      address: entrega.requiereDireccion ? entrada.cliente.direccion : null, postalCode: entrada.cliente.codigoPostal || null,
      notes: entrada.cliente.observaciones || null, deliveryMethodId: entrega.id, deliveryMethodName: entrega.nombre,
      shippingCost: envio, subtotal, productSavings: ahorro, couponCode: cupon?.code ?? null, couponDiscount: descuento, total,
      whatsappMessage: mensaje,
    }).returning();

    await tx.insert(schema.orderItems).values(lineas.map((l) => ({
      orderId: pedido.id, productId: l.productId, variantId: l.variantId, productName: l.nombre, variantTitle: l.variante,
      sku: l.sku, unitPrice: l.precio, compareAtPrice: l.precioAnterior, quantity: l.cantidad, subtotal: l.subtotal,
    })));
    await tx.insert(schema.orderStatusHistory).values({ orderId: pedido.id, status: 'nuevo', note: 'Pedido generado desde la tienda' });
    if (cupon) await tx.update(schema.coupons).set({ usedCount: sql`${schema.coupons.usedCount} + 1` }).where(eq(schema.coupons.id, cupon.id));

    return { codigo, token: pedido.accessToken, total, mensaje, url: linkWhatsApp(ajustes.whatsapp, mensaje) };
  });
}

/* ---------- Estados ---------- */
export const ESTADOS: { id: OrderStatus; nombre: string; color: string }[] = [
  { id: 'nuevo', nombre: 'Nuevo', color: 'bg-blue-50 text-blue-700 ring-blue-200' },
  { id: 'pendiente', nombre: 'Pendiente de confirmación', color: 'bg-amber-50 text-amber-800 ring-amber-200' },
  { id: 'confirmado', nombre: 'Confirmado', color: 'bg-indigo-50 text-indigo-700 ring-indigo-200' },
  { id: 'preparando', nombre: 'Preparando', color: 'bg-violet-50 text-violet-700 ring-violet-200' },
  { id: 'despachado', nombre: 'Despachado', color: 'bg-sky-50 text-sky-700 ring-sky-200' },
  { id: 'entregado', nombre: 'Entregado', color: 'bg-emerald-50 text-emerald-700 ring-emerald-200' },
  { id: 'cancelado', nombre: 'Cancelado', color: 'bg-zinc-100 text-zinc-600 ring-zinc-200' },
];
const CONSUMEN_STOCK: OrderStatus[] = ['confirmado', 'preparando', 'despachado', 'entregado'];

/** Cambia el estado. El stock se descuenta al confirmar y se repone si un pedido confirmado se cancela. */
export async function cambiarEstado(pedidoId: number, nuevo: OrderStatus, nota: string | null, adminId: number | null) {
  return db.transaction(async (tx) => {
    const [pedido] = await tx.select().from(schema.orders).where(eq(schema.orders.id, pedidoId)).for('update');
    if (!pedido) throw new ErrorPedido('Pedido inexistente');
    if (pedido.status === nuevo) return pedido;
    const items = await tx.select().from(schema.orderItems).where(eq(schema.orderItems.orderId, pedidoId));
    let stockApplied = pedido.stockApplied;
    const aplicar = CONSUMEN_STOCK.includes(nuevo) && !pedido.stockApplied;
    const reponer = nuevo === 'cancelado' && pedido.stockApplied;
    if (aplicar || reponer) {
      const signo = aplicar ? -1 : 1;
      for (const it of items) {
        if (it.variantId) {
          await tx.update(schema.productVariants).set({ stock: sql`${schema.productVariants.stock} + ${signo * it.quantity}` })
            .where(and(eq(schema.productVariants.id, it.variantId), sql`exists(select 1 from products p where p.id = ${schema.productVariants.productId} and p.track_stock)`));
        } else if (it.productId) {
          await tx.update(schema.products).set({ stock: sql`${schema.products.stock} + ${signo * it.quantity}` })
            .where(and(eq(schema.products.id, it.productId), eq(schema.products.trackStock, true)));
        }
        if (it.productId) await tx.update(schema.products).set({ salesCount: sql`greatest(0, ${schema.products.salesCount} + ${-signo * it.quantity})` }).where(eq(schema.products.id, it.productId));
      }
      stockApplied = aplicar;
    }
    // Un pedido cancelado libera el uso del cupón; si se reactiva, lo vuelve a consumir.
    if (pedido.couponCode && (nuevo === 'cancelado') !== (pedido.status === 'cancelado')) {
      const delta = nuevo === 'cancelado' ? -1 : 1;
      await tx.update(schema.coupons).set({ usedCount: sql`greatest(0, ${schema.coupons.usedCount} + ${delta})` })
        .where(sql`upper(${schema.coupons.code}) = upper(${pedido.couponCode})`);
    }
    const [act] = await tx.update(schema.orders).set({ status: nuevo, stockApplied, updatedAt: new Date() }).where(eq(schema.orders.id, pedidoId)).returning();
    await tx.insert(schema.orderStatusHistory).values({ orderId: pedidoId, status: nuevo, note: nota, adminUserId: adminId });
    return act;
  });
}
