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
  return postgres(url, {
    max: Number(process.env.DATABASE_POOL_MAX) || 5,
    prepare: false,
    idle_timeout: 10,
    max_lifetime: 60 * 5,
    connect_timeout: 10,
  });
}

/* En Vercel la función se congela entre visitas y el pooler de Supabase corta las conexiones
   quietas: si al volver se reusa una conexión muerta, la consulta queda colgada sin respuesta.
   Por eso, si la conexión estuvo quieta más de unos segundos, se descarta y se abre una nueva. */
const QUIETA_MAX_MS = 8_000;
let ultimoUso = 0;

type BaseDeDatos = PostgresJsDatabase<typeof schema>;
let instancia: BaseDeDatos | undefined;

/* La conexión se abre recién en la primera consulta: así `next build` compila aunque todavía
   no haya base configurada (por ejemplo, el primer deploy en Vercel). */
let conexion: ReturnType<typeof postgres> | undefined;

function obtener(): BaseDeDatos {
  const ahora = Date.now();
  if (instancia && process.env.NODE_ENV === 'production' && ahora - ultimoUso > QUIETA_MAX_MS) {
    const vieja = conexion;
    instancia = undefined;
    conexion = undefined;
    vieja?.end({ timeout: 5 }).catch(() => {});
  }
  ultimoUso = ahora;
  if (!instancia) {
    conexion = globalForDb.sql ?? crearConexion();
    if (process.env.NODE_ENV !== 'production') globalForDb.sql = conexion;
    instancia = drizzle(conexion, { schema });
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
