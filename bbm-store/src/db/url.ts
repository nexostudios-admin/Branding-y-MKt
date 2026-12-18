/** Cadena de conexión: DATABASE_URL, o POSTGRES_URL (la que crea la integración de Supabase en Vercel).
    Se quitan los parámetros que no son de Postgres (ej. "supa=base-pooler.x") porque el servidor los rechaza. */
export function urlBaseDeDatos(): string | undefined {
  const crudo = process.env.DATABASE_URL || process.env.POSTGRES_URL;
  if (!crudo) return undefined;
  try {
    const u = new URL(crudo);
    for (const k of [...u.searchParams.keys()]) if (k !== 'sslmode') u.searchParams.delete(k);
    return u.toString();
  } catch {
    return crudo;
  }
}
