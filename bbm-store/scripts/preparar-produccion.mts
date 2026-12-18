/* Se ejecuta en cada deploy de Vercel (script "vercel-build"), antes de compilar.
   Deja la base lista sin tener que correr nada a mano:
   1. Migraciones (tablas, índices, extensiones).
   2. Categorías y configuración inicial (no pisa lo que se haya editado en el panel).
   3. Catálogo de catalogo/productos.json: sólo cuando el archivo cambió desde el último deploy,
      así un producto borrado desde el panel no vuelve a aparecer en cada publicación.
   4. Primer usuario del panel (ADMIN_EMAIL + ADMIN_PASSWORD), sólo si todavía no hay ninguno.
   5. WhatsApp inicial (WHATSAPP_NUMERO), sólo si en la configuración todavía está vacío.
   6. Bucket público de fotos en Supabase Storage, si hay credenciales y no existe.
   Sin DATABASE_URL no hace nada (permite compilar igual). En las vistas previas (VERCEL_ENV=preview) tampoco. */
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import postgres from 'postgres';
import { claveSupabase, urlBaseDeDatos, urlSupabase } from '../src/db/url.ts';

const url = urlBaseDeDatos();
if (process.env.VERCEL_ENV === 'preview') {
  // Las vistas previas de cada rama usan la misma base que producción: sólo el deploy de producción la modifica,
  // así dos compilaciones simultáneas no cargan el catálogo a la vez.
  console.log('· Vista previa: la base la prepara sólo el deploy de producción.');
  process.exit(0);
}
if (!url) {
  console.log('· Sin DATABASE_URL ni POSTGRES_URL: se omite la preparación de la base.');
  process.exit(0);
}
const correr = (script: string, args: string[] = []) =>
  execFileSync(process.execPath, ['--import', 'tsx', `scripts/${script}`, ...args], { stdio: 'inherit', env: process.env });

correr('migrar.mts');
correr('semilla.mts');

const sql = postgres(url, { max: 1, prepare: false, onnotice: () => {} });
await sql`create table if not exists app_meta (key text primary key, value text not null)`;
await sql`alter table app_meta enable row level security`; // como el resto: fuera de la API pública de Supabase

const hash = createHash('sha256').update(readFileSync('catalogo/productos.json')).digest('hex');
const [previo] = await sql`select value from app_meta where key = 'catalogo_hash'`;
if (previo?.value !== hash) {
  correr('importar-catalogo.mts', ['--borrar-demo']);
  await sql`insert into app_meta (key, value) values ('catalogo_hash', ${hash}) on conflict (key) do update set value = excluded.value`;
} else console.log('· Catálogo sin cambios desde el último deploy.');

const [{ n: admins }] = await sql`select count(*)::int as n from admin_users`;
if (!admins) {
  if (process.env.ADMIN_EMAIL && process.env.ADMIN_PASSWORD) correr('crear-admin.mts', [process.env.ADMIN_EMAIL, 'Administrador', 'admin']);
  else console.warn('! No hay usuarios del panel: cargá ADMIN_EMAIL y ADMIN_PASSWORD en Vercel y volvé a publicar.');
}

const wa = (process.env.WHATSAPP_NUMERO || '').replace(/\D/g, '');
if (wa.length >= 10) {
  const r = await sql`update store_settings set data = jsonb_set(data, '{whatsapp}', to_jsonb(${wa}::text))
    where id = 1 and coalesce(data->>'whatsapp', '') = '' returning id`;
  if (r.length) console.log(`✓ WhatsApp del comercio: ${wa}`);
}
await sql.end();

const sb = urlSupabase()?.replace(/\/$/, '');
const clave = claveSupabase();
if (sb && clave) {
  const bucket = process.env.SUPABASE_STORAGE_BUCKET || 'bbm-store';
  const r = await fetch(`${sb}/storage/v1/bucket`, {
    method: 'POST',
    headers: { Authorization: `Bearer ${clave}`, apikey: clave, 'Content-Type': 'application/json' },
    body: JSON.stringify({ id: bucket, name: bucket, public: true, file_size_limit: 10 * 1024 * 1024, allowed_mime_types: ['image/*'] }),
  });
  const txt = await r.text();
  if (r.ok) console.log(`✓ Bucket de fotos "${bucket}" creado`);
  else if (/already exists|Duplicate/i.test(txt)) console.log(`· Bucket "${bucket}" ya existía`);
  else console.warn(`! No se pudo crear el bucket de fotos (${r.status}): ${txt.slice(0, 200)}`);
}
console.log('✓ Base lista para producción');
