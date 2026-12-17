import { sql } from 'drizzle-orm';
import {
  pgTable, serial, integer, text, boolean, timestamp, jsonb, varchar, index, uniqueIndex, pgEnum, type AnyPgColumn,
} from 'drizzle-orm/pg-core';

/* Precios: enteros en pesos argentinos (sin centavos). */

export const orderStatus = pgEnum('order_status', [
  'nuevo', 'pendiente', 'confirmado', 'preparando', 'despachado', 'entregado', 'cancelado',
]);
export const adminRole = pgEnum('admin_role', ['admin', 'staff']);
export const couponType = pgEnum('coupon_type', ['porcentaje', 'monto']);

export const categories = pgTable('categories', {
  id: serial('id').primaryKey(),
  parentId: integer('parent_id').references((): AnyPgColumn => categories.id, { onDelete: 'set null' }),
  name: varchar('name', { length: 120 }).notNull(),
  slug: varchar('slug', { length: 140 }).notNull().unique(),
  description: text('description'),
  imageUrl: text('image_url'),
  sortOrder: integer('sort_order').notNull().default(0),
  active: boolean('active').notNull().default(true),
  seoTitle: varchar('seo_title', { length: 160 }),
  seoDescription: varchar('seo_description', { length: 320 }),
  createdAt: timestamp('created_at', { withTimezone: true }).notNull().defaultNow(),
}, (t) => [index('categories_parent_idx').on(t.parentId)]);

export type ProductOption = { name: string; values: string[] };

export const products = pgTable('products', {
  id: serial('id').primaryKey(),
  name: varchar('name', { length: 200 }).notNull(),
  slug: varchar('slug', { length: 220 }).notNull().unique(),
  shortDescription: varchar('short_description', { length: 300 }),
  description: text('description'),
  categoryId: integer('category_id').references(() => categories.id, { onDelete: 'set null' }),
  brand: varchar('brand', { length: 120 }),
  sku: varchar('sku', { length: 80 }),
  price: integer('price').notNull(),
  compareAtPrice: integer('compare_at_price'),
  stock: integer('stock').notNull().default(0),
  trackStock: boolean('track_stock').notNull().default(true),
  options: jsonb('options').$type<ProductOption[]>().notNull().default([]),
  active: boolean('active').notNull().default(true),
  featured: boolean('featured').notNull().default(false),
  isNew: boolean('is_new').notNull().default(false),
  isDemo: boolean('is_demo').notNull().default(false),
  seoTitle: varchar('seo_title', { length: 160 }),
  seoDescription: varchar('seo_description', { length: 320 }),
  views: integer('views').notNull().default(0),
  salesCount: integer('sales_count').notNull().default(0),
  createdAt: timestamp('created_at', { withTimezone: true }).notNull().defaultNow(),
  updatedAt: timestamp('updated_at', { withTimezone: true }).notNull().defaultNow(),
}, (t) => [
  index('products_category_idx').on(t.categoryId),
  index('products_active_idx').on(t.active),
  index('products_name_trgm_idx').using('gin', sql`unaccent_imm(${t.name}) gin_trgm_ops`),
]);

export const productImages = pgTable('product_images', {
  id: serial('id').primaryKey(),
  productId: integer('product_id').notNull().references(() => products.id, { onDelete: 'cascade' }),
  url: text('url').notNull(),
  alt: varchar('alt', { length: 200 }),
  width: integer('width'),
  height: integer('height'),
  sortOrder: integer('sort_order').notNull().default(0),
}, (t) => [index('product_images_product_idx').on(t.productId)]);

export const productVariants = pgTable('product_variants', {
  id: serial('id').primaryKey(),
  productId: integer('product_id').notNull().references(() => products.id, { onDelete: 'cascade' }),
  options: jsonb('options').$type<Record<string, string>>().notNull(),
  title: varchar('title', { length: 200 }).notNull(),
  sku: varchar('sku', { length: 80 }),
  price: integer('price'),
  compareAtPrice: integer('compare_at_price'),
  stock: integer('stock').notNull().default(0),
  active: boolean('active').notNull().default(true),
  sortOrder: integer('sort_order').notNull().default(0),
}, (t) => [index('product_variants_product_idx').on(t.productId)]);

export const banners = pgTable('banners', {
  id: serial('id').primaryKey(),
  eyebrow: varchar('eyebrow', { length: 80 }),
  title: varchar('title', { length: 140 }).notNull(),
  subtitle: varchar('subtitle', { length: 280 }),
  ctaLabel: varchar('cta_label', { length: 60 }),
  ctaHref: varchar('cta_href', { length: 300 }),
  imageUrl: text('image_url'),
  theme: varchar('theme', { length: 20 }).notNull().default('azul'),
  sortOrder: integer('sort_order').notNull().default(0),
  active: boolean('active').notNull().default(true),
  startsAt: timestamp('starts_at', { withTimezone: true }),
  endsAt: timestamp('ends_at', { withTimezone: true }),
});

export const coupons = pgTable('coupons', {
  id: serial('id').primaryKey(),
  code: varchar('code', { length: 40 }).notNull().unique(),
  description: varchar('description', { length: 200 }),
  type: couponType('type').notNull(),
  value: integer('value').notNull(),
  minSubtotal: integer('min_subtotal').notNull().default(0),
  maxUses: integer('max_uses'),
  usedCount: integer('used_count').notNull().default(0),
  startsAt: timestamp('starts_at', { withTimezone: true }),
  endsAt: timestamp('ends_at', { withTimezone: true }),
  active: boolean('active').notNull().default(true),
  createdAt: timestamp('created_at', { withTimezone: true }).notNull().defaultNow(),
});

export const customers = pgTable('customers', {
  id: serial('id').primaryKey(),
  name: varchar('name', { length: 160 }).notNull(),
  phone: varchar('phone', { length: 30 }).notNull().unique(),
  email: varchar('email', { length: 200 }),
  province: varchar('province', { length: 80 }),
  city: varchar('city', { length: 120 }),
  address: varchar('address', { length: 240 }),
  postalCode: varchar('postal_code', { length: 12 }),
  ordersCount: integer('orders_count').notNull().default(0),
  notes: text('notes'),
  createdAt: timestamp('created_at', { withTimezone: true }).notNull().defaultNow(),
  lastOrderAt: timestamp('last_order_at', { withTimezone: true }),
});

export const orders = pgTable('orders', {
  id: serial('id').primaryKey(),
  code: varchar('code', { length: 24 }).notNull().unique(),
  accessToken: varchar('access_token', { length: 64 }).notNull(),
  customerId: integer('customer_id').references(() => customers.id, { onDelete: 'set null' }),
  status: orderStatus('status').notNull().default('nuevo'),
  customerName: varchar('customer_name', { length: 160 }).notNull(),
  customerPhone: varchar('customer_phone', { length: 30 }).notNull(),
  province: varchar('province', { length: 80 }).notNull(),
  city: varchar('city', { length: 120 }).notNull(),
  address: varchar('address', { length: 240 }),
  postalCode: varchar('postal_code', { length: 12 }),
  notes: text('notes'),
  deliveryMethodId: varchar('delivery_method_id', { length: 40 }).notNull(),
  deliveryMethodName: varchar('delivery_method_name', { length: 120 }).notNull(),
  shippingCost: integer('shipping_cost'),
  subtotal: integer('subtotal').notNull(),
  productSavings: integer('product_savings').notNull().default(0),
  couponCode: varchar('coupon_code', { length: 40 }),
  couponDiscount: integer('coupon_discount').notNull().default(0),
  total: integer('total').notNull(),
  whatsappMessage: text('whatsapp_message').notNull(),
  whatsappOpenedAt: timestamp('whatsapp_opened_at', { withTimezone: true }),
  stockApplied: boolean('stock_applied').notNull().default(false),
  // Preparado para pasarelas de pago y operadores logísticos (etapa 2)
  paymentMethod: varchar('payment_method', { length: 60 }),
  paymentStatus: varchar('payment_status', { length: 30 }).notNull().default('pendiente'),
  paymentProvider: varchar('payment_provider', { length: 60 }),
  paymentReference: varchar('payment_reference', { length: 120 }),
  shippingProvider: varchar('shipping_provider', { length: 80 }),
  trackingCode: varchar('tracking_code', { length: 120 }),
  trackingUrl: text('tracking_url'),
  internalNotes: text('internal_notes'),
  createdAt: timestamp('created_at', { withTimezone: true }).notNull().defaultNow(),
  updatedAt: timestamp('updated_at', { withTimezone: true }).notNull().defaultNow(),
}, (t) => [
  index('orders_status_idx').on(t.status),
  index('orders_created_idx').on(t.createdAt),
  index('orders_customer_idx').on(t.customerId),
]);

export const orderItems = pgTable('order_items', {
  id: serial('id').primaryKey(),
  orderId: integer('order_id').notNull().references(() => orders.id, { onDelete: 'cascade' }),
  productId: integer('product_id').references(() => products.id, { onDelete: 'set null' }),
  variantId: integer('variant_id').references(() => productVariants.id, { onDelete: 'set null' }),
  productName: varchar('product_name', { length: 200 }).notNull(),
  variantTitle: varchar('variant_title', { length: 200 }),
  sku: varchar('sku', { length: 80 }),
  unitPrice: integer('unit_price').notNull(),
  compareAtPrice: integer('compare_at_price'),
  quantity: integer('quantity').notNull(),
  subtotal: integer('subtotal').notNull(),
}, (t) => [index('order_items_order_idx').on(t.orderId)]);

export const orderStatusHistory = pgTable('order_status_history', {
  id: serial('id').primaryKey(),
  orderId: integer('order_id').notNull().references(() => orders.id, { onDelete: 'cascade' }),
  status: orderStatus('status').notNull(),
  note: text('note'),
  adminUserId: integer('admin_user_id').references(() => adminUsers.id, { onDelete: 'set null' }),
  createdAt: timestamp('created_at', { withTimezone: true }).notNull().defaultNow(),
}, (t) => [index('order_history_order_idx').on(t.orderId)]);

export const adminUsers = pgTable('admin_users', {
  id: serial('id').primaryKey(),
  email: varchar('email', { length: 200 }).notNull(),
  name: varchar('name', { length: 120 }).notNull(),
  passwordHash: text('password_hash').notNull(),
  role: adminRole('role').notNull().default('staff'),
  active: boolean('active').notNull().default(true),
  lastLoginAt: timestamp('last_login_at', { withTimezone: true }),
  createdAt: timestamp('created_at', { withTimezone: true }).notNull().defaultNow(),
}, (t) => [uniqueIndex('admin_users_email_idx').on(sql`lower(${t.email})`)]);

export const storeSettings = pgTable('store_settings', {
  id: integer('id').primaryKey().default(1),
  data: jsonb('data').notNull(),
  updatedAt: timestamp('updated_at', { withTimezone: true }).notNull().defaultNow(),
});

export type Category = typeof categories.$inferSelect;
export type Product = typeof products.$inferSelect;
export type ProductImage = typeof productImages.$inferSelect;
export type ProductVariant = typeof productVariants.$inferSelect;
export type Banner = typeof banners.$inferSelect;
export type Coupon = typeof coupons.$inferSelect;
export type Order = typeof orders.$inferSelect;
export type OrderItem = typeof orderItems.$inferSelect;
export type Customer = typeof customers.$inferSelect;
export type AdminUser = typeof adminUsers.$inferSelect;
export type OrderStatus = (typeof orderStatus.enumValues)[number];
