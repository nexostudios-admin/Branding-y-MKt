/* SOLO PARA PROBAR LA TIENDA. Carga productos de demostración marcados con is_demo = true.
   En la tienda se muestran con la etiqueta "DEMO" y se borran desde el panel
   (Inicio del panel → "Eliminar productos de demostración") o con: npm run db:demo -- --borrar */
import { eq, inArray } from 'drizzle-orm';
import { db, schema, sql } from './conexion.mts';
import { slugify } from '../src/lib/formato.ts';

if (process.argv.includes('--borrar')) {
  const r = await db.delete(schema.products).where(eq(schema.products.isDemo, true)).returning({ id: schema.products.id });
  console.log(`✓ ${r.length} productos de demostración eliminados`);
  await sql.end(); process.exit(0);
}

type V = { opciones: Record<string, string>; stock: number; precio?: number };
type D = { nombre: string; cat: string; precio: number; antes?: number; stock?: number; nuevo?: boolean; destacado?: boolean; opciones?: { name: string; values: string[] }[]; variantes?: V[]; corta: string };

const combos = (talles: string[], colores: string[], stock = 4): V[] =>
  colores.flatMap((c) => talles.map((t) => ({ opciones: { Color: c, Talle: t }, stock: (t.length + c.length) % 5 === 0 ? 0 : stock })));

const DEMO: D[] = [
  { nombre: 'Set de ollas antiadherentes 7 piezas', cat: 'bazar-cocina', precio: 35490, antes: 49990, stock: 6, destacado: true, corta: 'Ollas y cacerolas con tapa de vidrio templado.' },
  { nombre: 'Sartén antiadherente 28 cm', cat: 'bazar-cocina', precio: 14990, stock: 12, corta: 'Mango soft touch y base apta inducción.' },
  { nombre: 'Vajilla de cerámica 18 piezas', cat: 'bazar-vajilla', precio: 29990, stock: 2, nuevo: true, corta: 'Platos playos, hondos y de postre para 6 personas.' },
  { nombre: 'Organizador de cajones x3', cat: 'bazar-organizacion', precio: 8990, antes: 11990, stock: 20, corta: 'Módulos combinables para cocina o placard.' },
  { nombre: 'Juego de sábanas 180 hilos', cat: 'blanqueria-sabanas', precio: 18990, destacado: true, corta: 'Algodón y poliéster, ajustable con elástico.',
    opciones: [{ name: 'Medida', values: ['2 plazas', 'Queen', 'King'] }, { name: 'Color', values: ['Gris', 'Blanco'] }],
    variantes: [
      { opciones: { Medida: '2 plazas', Color: 'Gris' }, stock: 5 }, { opciones: { Medida: '2 plazas', Color: 'Blanco' }, stock: 3 },
      { opciones: { Medida: 'Queen', Color: 'Gris' }, stock: 4, precio: 21990 }, { opciones: { Medida: 'Queen', Color: 'Blanco' }, stock: 0, precio: 21990 },
      { opciones: { Medida: 'King', Color: 'Gris' }, stock: 2, precio: 25990 }, { opciones: { Medida: 'King', Color: 'Blanco' }, stock: 1, precio: 25990 },
    ] },
  { nombre: 'Acolchado reversible microfibra', cat: 'blanqueria-acolchados', precio: 32990, antes: 39990, nuevo: true, corta: 'Relleno siliconado, lavable en lavarropas.',
    opciones: [{ name: 'Medida', values: ['2 plazas', '2½ plazas'] }],
    variantes: [{ opciones: { Medida: '2 plazas' }, stock: 4 }, { opciones: { Medida: '2½ plazas' }, stock: 3, precio: 36990 }] },
  { nombre: 'Toallón de algodón 500 g', cat: 'blanqueria-toallas', precio: 12490, corta: '100% algodón, 70 × 140 cm.',
    opciones: [{ name: 'Color', values: ['Gris', 'Azul', 'Blanco'] }],
    variantes: [{ opciones: { Color: 'Gris' }, stock: 8 }, { opciones: { Color: 'Azul' }, stock: 2 }, { opciones: { Color: 'Blanco' }, stock: 10 }] },
  { nombre: 'Mesa nórdica redonda 90 cm', cat: 'muebleria-mesas', precio: 59990, stock: 3, destacado: true, corta: 'Tapa laqueada blanca y patas de madera maciza.' },
  { nombre: 'Silla nórdica', cat: 'muebleria-sillas', precio: 24990, antes: 34990, corta: 'Asiento de polipropileno y patas de haya.',
    opciones: [{ name: 'Color', values: ['Blanca', 'Gris', 'Negra'] }],
    variantes: [{ opciones: { Color: 'Blanca' }, stock: 12 }, { opciones: { Color: 'Gris' }, stock: 6 }, { opciones: { Color: 'Negra' }, stock: 0 }] },
  { nombre: 'Sillón individual tapizado', cat: 'muebleria-sillones', precio: 129990, stock: 1, nuevo: true, corta: 'Tapizado tusor gris claro, estructura de madera.' },
  { nombre: 'Escritorio con cajonera 120 cm', cat: 'muebleria-escritorios', precio: 84990, stock: 4, corta: 'Melamina 18 mm, roble claro.' },
  { nombre: 'Buzo canguro frizado', cat: 'indumentaria-buzos', precio: 24990, destacado: true, corta: 'Unisex, algodón frizado con capucha.',
    opciones: [{ name: 'Color', values: ['Azul', 'Negro'] }, { name: 'Talle', values: ['S', 'M', 'L', 'XL'] }], variantes: combos(['S', 'M', 'L', 'XL'], ['Azul', 'Negro']) },
  { nombre: 'Remera básica de algodón', cat: 'indumentaria-remeras', precio: 9990, nuevo: true, corta: 'Algodón peinado 24/1.',
    opciones: [{ name: 'Color', values: ['Blanco', 'Negro', 'Gris'] }, { name: 'Talle', values: ['S', 'M', 'L', 'XL'] }], variantes: combos(['S', 'M', 'L', 'XL'], ['Blanco', 'Negro', 'Gris'], 6) },
  { nombre: 'Jogger frizado', cat: 'indumentaria-pantalones', precio: 19990, antes: 26990, corta: 'Puño elastizado y bolsillos laterales.',
    opciones: [{ name: 'Talle', values: ['S', 'M', 'L', 'XL'] }],
    variantes: [{ opciones: { Talle: 'S' }, stock: 3 }, { opciones: { Talle: 'M' }, stock: 5 }, { opciones: { Talle: 'L' }, stock: 0 }, { opciones: { Talle: 'XL' }, stock: 2 }] },
  { nombre: 'Campera rompeviento', cat: 'indumentaria-camperas', precio: 45990, nuevo: true, corta: 'Impermeable, con capucha guardable.',
    opciones: [{ name: 'Talle', values: ['M', 'L', 'XL'] }], variantes: [{ opciones: { Talle: 'M' }, stock: 2 }, { opciones: { Talle: 'L' }, stock: 4 }, { opciones: { Talle: 'XL' }, stock: 1 }] },
  { nombre: 'Gorra de gabardina', cat: 'indumentaria-accesorios', precio: 7990, stock: 15, corta: 'Talle único, regulable.' },
];

const cats = await db.select().from(schema.categories);
await db.delete(schema.products).where(eq(schema.products.isDemo, true));
for (const d of DEMO) {
  const cat = cats.find((c) => c.slug === d.cat);
  if (!cat) throw new Error('Categoría inexistente: ' + d.cat);
  const [pr] = await db.insert(schema.products).values({
    name: d.nombre, slug: 'demo-' + slugify(d.nombre), categoryId: cat.id, price: d.precio, compareAtPrice: d.antes ?? null,
    stock: d.stock ?? 0, options: d.opciones ?? [], featured: !!d.destacado, isNew: !!d.nuevo, isDemo: true,
    shortDescription: d.corta,
    description: `${d.corta}\n\nProducto de demostración cargado para probar la tienda. No está a la venta.`,
  }).returning();
  if (d.variantes) {
    await db.insert(schema.productVariants).values(d.variantes.map((v, i) => ({
      productId: pr.id, options: v.opciones, title: Object.values(v.opciones).join(' / '), stock: v.stock, price: v.precio ?? null, sortOrder: i,
    })));
  }
}
console.log(`✓ ${DEMO.length} productos de demostración cargados (marcados como DEMO)`);
await sql.end();
