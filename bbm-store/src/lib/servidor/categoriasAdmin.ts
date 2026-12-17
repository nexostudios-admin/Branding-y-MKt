import 'server-only';
import { asc } from 'drizzle-orm';
import { db, schema } from '@/db';

export async function arbolCategoriasAdmin() {
  const todas = await db.select().from(schema.categories).orderBy(asc(schema.categories.sortOrder), asc(schema.categories.name));
  return todas.filter((c) => !c.parentId).map((c) => ({ ...c, hijos: todas.filter((h) => h.parentId === c.id) }));
}
