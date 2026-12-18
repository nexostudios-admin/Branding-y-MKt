/** Primera variable de entorno que exista entre los nombres dados, o que termine en alguno de ellos
    (la integración de Supabase en Vercel puede agregar un prefijo, ej. STORAGE_POSTGRES_URL). */
export function variableEntorno(...nombres: string[]): string | undefined {
  for (const n of nombres) if (process.env[n]) return process.env[n];
  for (const n of nombres) {
    const k = Object.keys(process.env).find((x) => x.endsWith(`_${n}`) && process.env[x]);
    if (k) return process.env[k];
  }
  return undefined;
}

/** Cadena de conexión: DATABASE_URL, o POSTGRES_URL (la que crea la integración de Supabase en Vercel).
    Se quitan los parámetros que no son de Postgres (ej. "supa=base-pooler.x") porque el servidor los rechaza. */
export function urlBaseDeDatos(): string | undefined {
  const crudo = process.env.DATABASE_URL || variableEntorno('POSTGRES_URL');
  if (!crudo) return undefined;
  try {
    const u = new URL(crudo);
    for (const k of [...u.searchParams.keys()]) if (k !== 'sslmode') u.searchParams.delete(k);
    return u.toString();
  } catch {
    return crudo;
  }
}

/** URL y clave de servicio de Supabase (para guardar fotos), con o sin prefijo. */
export const urlSupabase = () => variableEntorno('SUPABASE_URL', 'NEXT_PUBLIC_SUPABASE_URL');
export const claveSupabase = () => variableEntorno('SUPABASE_SERVICE_ROLE_KEY');
