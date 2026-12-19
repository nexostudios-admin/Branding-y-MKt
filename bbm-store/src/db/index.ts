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

function descartar() {
  const vieja = conexion;
  instancia = undefined;
  conexion = undefined;
  if (globalForDb.sql === vieja) globalForDb.sql = undefined;
  vieja?.end({ timeout: 5 }).catch(() => {});
}

/* Red de seguridad: si una lectura no responde en unos segundos (conexión muerta), se cancela,
   se descarta la conexión y se reintenta una vez con una nueva. Las escrituras no se reintentan. */
const ESPERA_MAX_MS = 9_000;
type Cliente = ReturnType<typeof postgres>;

function conLimite<T>(promesa: Promise<T> & { cancel?: () => unknown }): Promise<T> {
  let reloj: ReturnType<typeof setTimeout> | undefined;
  const limite = new Promise<never>((_, rechazar) => {
    reloj = setTimeout(() => {
      try { promesa.cancel?.(); } catch { /* sin efecto */ }
      rechazar(Object.assign(new Error('La base de datos no respondió a tiempo'), { codigo: 'TIEMPO' }));
    }, ESPERA_MAX_MS);
  });
  return Promise.race([promesa, limite]).finally(() => clearTimeout(reloj));
}

function envolver(cliente: Cliente): Cliente {
  const unsafe = (consulta: string, params?: unknown[], opciones?: unknown) => {
    const correr = async (valores: boolean) => {
      const ejecutar = (c: Cliente) => {
        const q = c.unsafe(consulta, params as never, opciones as never);
        return conLimite(valores ? q.values() : q);
      };
      try {
        return await ejecutar(cliente);
      } catch (e) {
        const esLectura = /^\s*(select|with)\b/i.test(consulta);
        if ((e as { codigo?: string }).codigo !== 'TIEMPO' || !esLectura) throw e;
        descartar();
        obtener();
        return ejecutar(conexion!);
      }
    };
    return {
      then: (ok?: (v: unknown) => unknown, error?: (e: unknown) => unknown) => correr(false).then(ok, error),
      catch: (error: (e: unknown) => unknown) => correr(false).catch(error),
      finally: (fin: () => void) => correr(false).finally(fin),
      values: () => correr(true),
    };
  };
  return new Proxy(cliente, {
    get(objetivo, prop) {
      if (prop === 'unsafe') return unsafe;
      const valor = Reflect.get(objetivo, prop, objetivo);
      return typeof valor === 'function' ? valor.bind(objetivo) : valor;
    },
  });
}

function obtener(): BaseDeDatos {
  const ahora = Date.now();
  if (instancia && process.env.NODE_ENV === 'production' && ahora - ultimoUso > QUIETA_MAX_MS) descartar();
  ultimoUso = ahora;
  if (!instancia) {
    conexion = globalForDb.sql ?? crearConexion();
    if (process.env.NODE_ENV !== 'production') globalForDb.sql = conexion;
    instancia = drizzle(envolver(conexion), { schema });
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
