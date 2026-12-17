import 'server-only';
import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';
import * as schema from './schema';

const globalForDb = globalThis as unknown as { sql?: ReturnType<typeof postgres> };

function crearConexion() {
  const url = process.env.DATABASE_URL;
  if (!url) throw new Error('Falta la variable DATABASE_URL');
  // prepare:false es necesario con el pooler de Supabase (modo transacción).
  return postgres(url, { max: Number(process.env.DATABASE_POOL_MAX) || 5, prepare: false, idle_timeout: 20 });
}

const sql = globalForDb.sql ?? crearConexion();
if (process.env.NODE_ENV !== 'production') globalForDb.sql = sql;

export const db = drizzle(sql, { schema });
export { schema };
