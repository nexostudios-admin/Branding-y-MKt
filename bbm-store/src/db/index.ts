import 'server-only';
import { urlBaseDeDatos } from './url';
import { drizzle, type PostgresJsDatabase } from 'drizzle-orm/postgres-js';
import postgres from 'postgres';
import * as schema from './schema';

const globalForDb = globalThis as unknown as { sql?: ReturnType<typeof postgres> };

function crearConexion() {
  const url = urlBaseDeDatos();
  if (!url) throw new Error('Falta la variable DATABASE_URL (o POSTGRES_URL)');
  // prepare:false es necesario con el pooler de Supabase (modo transacción).
  return postgres(url, { max: Number(process.env.DATABASE_POOL_MAX) || 5, prepare: false, idle_timeout: 20 });
}

type BaseDeDatos = PostgresJsDatabase<typeof schema>;
let instancia: BaseDeDatos | undefined;

/* La conexión se abre recién en la primera consulta: así `next build` compila aunque todavía
   no haya base configurada (por ejemplo, el primer deploy en Vercel). */
function obtener(): BaseDeDatos {
  if (!instancia) {
    const sql = globalForDb.sql ?? crearConexion();
    if (process.env.NODE_ENV !== 'production') globalForDb.sql = sql;
    instancia = drizzle(sql, { schema });
  }
  return instancia;
}

export const db = new Proxy({} as BaseDeDatos, {
  get(_, prop) {
    const real = obtener();
    const valor = Reflect.get(real, prop, real);
    return typeof valor === 'function' ? valor.bind(real) : valor;
  },
});
export { schema };
