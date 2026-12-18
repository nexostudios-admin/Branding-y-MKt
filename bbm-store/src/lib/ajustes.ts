import { z } from 'zod';

/* Configuración comercial de la tienda: se edita desde /admin/configuracion. */

export const metodoEntregaSchema = z.object({
  id: z.string().min(1).max(40).regex(/^[a-z0-9-]+$/),
  nombre: z.string().min(1).max(120),
  descripcion: z.string().max(240).default(''),
  // null = el costo se informa por WhatsApp
  costo: z.number().int().min(0).nullable(),
  gratisDesde: z.number().int().min(0).nullable().default(null),
  requiereDireccion: z.boolean().default(true),
  activo: z.boolean().default(true),
});
export type MetodoEntrega = z.infer<typeof metodoEntregaSchema>;

export const ajustesSchema = z.object({
  nombreTienda: z.string().min(1).max(80).default('BBM STORE'),
  descripcion: z.string().max(300).default(''),
  // Formato internacional sin "+", espacios ni guiones. Ej: 5491123456789
  whatsapp: z.string().regex(/^\d{10,15}$/).or(z.literal('')).default(''),
  telefonoVisible: z.string().max(40).default(''),
  email: z.string().email().or(z.literal('')).default(''),
  direccion: z.string().max(200).default(''),
  horario: z.string().max(120).default(''),
  instagram: z.string().url().or(z.literal('')).default(''),
  facebook: z.string().url().or(z.literal('')).default(''),
  tiktok: z.string().url().or(z.literal('')).default(''),
  mensajesBarra: z.array(z.string().max(80)).max(6).default([]),
  beneficios: z.array(z.object({ titulo: z.string().max(60), texto: z.string().max(100), icono: z.string().max(20) })).max(6).default([]),
  metodosEntrega: z.array(metodoEntregaSchema).max(8).default([]),
  mediosDePago: z.array(z.string().max(60)).max(10).default([]),
  cuotasTexto: z.string().max(80).default(''),
  // false = la tienda no muestra precios: el cliente arma el pedido y el precio se informa por WhatsApp.
  mostrarPrecios: z.boolean().default(false),
  umbralStockBajo: z.number().int().min(0).max(1000).default(3),
  textoEnvios: z.string().max(4000).default(''),
  textoCambios: z.string().max(4000).default(''),
  textoPagos: z.string().max(4000).default(''),
  googleAnalyticsId: z.string().regex(/^G-[A-Z0-9]+$/).or(z.literal('')).default(''),
  metaPixelId: z.string().regex(/^\d{5,20}$/).or(z.literal('')).default(''),
});
export type Ajustes = z.infer<typeof ajustesSchema>;

export const AJUSTES_INICIALES: Ajustes = {
  nombreTienda: 'BBM STORE',
  descripcion: 'Tienda online de bazar, blanquería, mueblería, electrodomésticos e indumentaria.',
  whatsapp: '',
  telefonoVisible: '',
  email: '',
  direccion: '',
  horario: '',
  instagram: '',
  facebook: '',
  tiktok: '',
  mensajesBarra: ['Envíos a todo el país', 'Compra segura', 'Atención por WhatsApp'],
  beneficios: [
    { titulo: 'Envíos a todo el país', texto: 'Coordinamos la entrega con vos', icono: 'camion' },
    { titulo: 'Compra segura', texto: 'Confirmamos cada pedido personalmente', icono: 'escudo' },
    { titulo: 'Atención por WhatsApp', texto: 'Te asesoramos antes y después de comprar', icono: 'whatsapp' },
    { titulo: 'Cambios simples', texto: 'Te acompañamos si algo no es lo que esperabas', icono: 'cambio' },
  ],
  metodosEntrega: [
    { id: 'envio', nombre: 'Envío a domicilio', descripcion: 'El costo y el plazo se confirman por WhatsApp según tu localidad.', costo: null, gratisDesde: null, requiereDireccion: true, activo: true },
    { id: 'retiro', nombre: 'Retiro en el local', descripcion: 'Coordinamos día y horario por WhatsApp.', costo: 0, gratisDesde: null, requiereDireccion: false, activo: true },
  ],
  mediosDePago: ['Transferencia bancaria', 'Mercado Pago', 'Efectivo'],
  cuotasTexto: '',
  mostrarPrecios: false,
  umbralStockBajo: 3,
  textoEnvios: '',
  textoCambios: '',
  textoPagos: '',
  googleAnalyticsId: '',
  metaPixelId: '',
};

export const linkWhatsApp = (numero: string, texto?: string) =>
  `https://wa.me/${numero}${texto ? `?text=${encodeURIComponent(texto)}` : ''}`;

/** Un precio se muestra solo si la tienda tiene los precios activados y el producto tiene uno cargado (> 0). */
export const precioVisible = (mostrarPrecios: boolean, precio: number | null | undefined): precio is number =>
  mostrarPrecios && !!precio && precio > 0;
