/* Datos base reales de la estructura comercial: categorías, subcategorías y configuración inicial.
   No crea productos. Se puede ejecutar varias veces sin duplicar nada. */
import { db, schema, sql } from './conexion.mts';
import { AJUSTES_INICIALES } from '../src/lib/ajustes.ts';
import { slugify } from '../src/lib/formato.ts';

const ARBOL: Record<string, { descripcion: string; hijos: string[] }> = {
  Bazar: { descripcion: 'Cocina, vajilla, utensilios, organización y decoración para tu hogar.', hijos: ['Cocina', 'Vajilla', 'Utensilios', 'Organización', 'Decoración', 'Accesorios para el hogar'] },
  Blanquería: { descripcion: 'Sábanas, acolchados, toallas, cortinas y textiles para el hogar.', hijos: ['Sábanas', 'Acolchados', 'Cubrecamas', 'Toallas', 'Cortinas', 'Almohadas', 'Textiles para el hogar'] },
  Mueblería: { descripcion: 'Mesas, sillas, sillones y muebles para cada ambiente.', hijos: ['Mesas', 'Sillas', 'Sillones', 'Escritorios', 'Muebles para dormitorio', 'Muebles para living', 'Organizadores'] },
  Indumentaria: { descripcion: 'Ropa y accesorios para hombre, mujer y unisex.', hijos: ['Hombre', 'Mujer', 'Unisex', 'Remeras', 'Pantalones', 'Camperas', 'Buzos', 'Accesorios'] },
};

let orden = 0;
for (const [nombre, { descripcion, hijos }] of Object.entries(ARBOL)) {
  const slug = slugify(nombre);
  const [raiz] = await db.insert(schema.categories).values({ name: nombre, slug, description: descripcion, sortOrder: orden++ })
    .onConflictDoUpdate({ target: schema.categories.slug, set: { name: nombre } }).returning();
  let o = 0;
  for (const h of hijos) {
    await db.insert(schema.categories).values({ name: h, slug: `${slug}-${slugify(h)}`, parentId: raiz.id, sortOrder: o++ })
      .onConflictDoNothing({ target: schema.categories.slug });
  }
}
await db.insert(schema.storeSettings).values({ id: 1, data: AJUSTES_INICIALES }).onConflictDoNothing();
console.log('✓ Categorías y configuración inicial cargadas');
await sql.end();
