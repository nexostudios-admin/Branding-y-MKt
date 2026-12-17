import { drizzle } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';
import * as schema from '../src/db/schema.ts';

const url = process.env.DATABASE_URL;
if (!url) throw new Error('Falta DATABASE_URL');
export const sql = postgres(url, { max: 1, prepare: false });
export const db = drizzle(sql, { schema });
export { schema };
