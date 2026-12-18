import { urlBaseDeDatos } from '../src/db/url.ts';
import { drizzle } from 'drizzle-orm/postgres-js';
import { migrate } from 'drizzle-orm/postgres-js/migrator';
import postgres from 'postgres';

const url = urlBaseDeDatos();
if (!url) throw new Error('Falta DATABASE_URL');
const sql = postgres(url, { max: 1, prepare: false });
await migrate(drizzle(sql), { migrationsFolder: './drizzle' });
console.log('✓ Migraciones aplicadas');
await sql.end();
