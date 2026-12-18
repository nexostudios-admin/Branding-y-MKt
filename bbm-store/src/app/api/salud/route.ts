import { NextResponse } from 'next/server';
import postgres from 'postgres';
import { claveSupabase, urlBaseDeDatos, urlSupabase } from '@/db/url';

export const dynamic = 'force-dynamic';

/** Diagnóstico de la instalación: dice QUÉ falta configurar, nunca muestra valores ni claves. */
export async function GET() {
  const url = urlBaseDeDatos();
  const r: Record<string, unknown> = {
    base_configurada: Boolean(url),
    variable_base: process.env.DATABASE_URL ? 'DATABASE_URL' : (Object.keys(process.env).find((k) => k === 'POSTGRES_URL' || k.endsWith('_POSTGRES_URL')) ?? null),
    auth_secret_ok: (process.env.AUTH_SECRET?.length ?? 0) >= 32,
    supabase_storage: Boolean(urlSupabase() && claveSupabase()),
  };
  if (url) {
    const sql = postgres(url, { max: 1, prepare: false, connect_timeout: 8, onnotice: () => {} });
    try {
      const [{ existe }] = await sql`select to_regclass('public.products') is not null as existe`;
      r.conexion = 'ok';
      r.tablas_creadas = existe;
      if (existe) {
        const [c] = await sql`select (select count(*) from products)::int as productos, (select count(*) from categories)::int as categorias,
          (select count(*) from admin_users)::int as usuarios_panel, (select coalesce(data->>'whatsapp','') <> '' from store_settings where id = 1) as whatsapp`;
        Object.assign(r, c);
      }
    } catch (e) {
      const err = e as { code?: string; message?: string };
      r.conexion = 'error';
      r.error = `${err.code ?? ''} ${(err.message ?? '').replace(/\/\/[^@\s]*@/g, '//***@')}`.trim().slice(0, 200);
    } finally {
      await sql.end({ timeout: 2 }).catch(() => {});
    }
  }
  return NextResponse.json(r, { headers: { 'Cache-Control': 'no-store' } });
}
