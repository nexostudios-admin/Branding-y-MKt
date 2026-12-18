import 'server-only';
import { unstable_cache } from 'next/cache';
import { eq } from 'drizzle-orm';
import { db, schema } from '@/db';
import { AJUSTES_INICIALES, ajustesSchema, type Ajustes } from '@/lib/ajustes';

export const leerAjustes = unstable_cache(async (): Promise<Ajustes> => {
  const fila = await db.query.storeSettings.findFirst({ where: eq(schema.storeSettings.id, 1) });
  const r = ajustesSchema.safeParse({ ...AJUSTES_INICIALES, ...((fila?.data as object) ?? {}) });
  return r.success ? r.data : AJUSTES_INICIALES;
}, ['ajustes'], { tags: ['ajustes'], revalidate: 300 });
