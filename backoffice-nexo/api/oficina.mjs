// Servidor de la oficina central. Acá se controlan las claves y los permisos: la página solo dibuja lo que esto entrega.
import { createHmac, pbkdf2 as _pbkdf2, randomBytes, randomUUID, timingSafeEqual } from 'node:crypto';
import { promisify } from 'node:util';
import { gunzipSync } from 'node:zlib';
import postgres from 'postgres';

const pbkdf2 = promisify(_pbkdf2);
const VUELTAS = 600_000, DIAS = 7, COOKIE = 'nexo_oficina';
const VISIBLES = ['Al aire', 'En proyección'];
const PRIVADAS = ['programs_off', 'programs_notes', 'programs_rates', 'invoices', 'moves', 'deliveries', 'events', 'shifts', 'budgets', 'projects', 'expenses', 'sponsors', 'ads', 'staff', 'equipment', 'config'];
const EDITABLES = ['programs', ...PRIVADAS];
// Lo único de cada programa que ve el perfil de lectura
const PUBLICO = ['name', 'order', 'status', 'accent', 'day', 'start', 'end', 'from', 'freq', 'dates', 'skip', 'launch'];

class Falla extends Error { constructor(estado, mensaje) { super(mensaje); this.estado = estado; } }
const norm = (s) => String(s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();

// ---------- base ----------
let sql, listo;
function conexion() {
  if (sql) return sql;
  const env = process.env, k = Object.keys(env).find((x) => /(^|_)(DATABASE_URL|POSTGRES_URL)$/.test(x) && env[x]);
  if (!k) throw new Falla(503, 'Falta conectar la base de datos en Vercel.');
  const u = new URL(env.DATABASE_URL || env.POSTGRES_URL || env[k]);
  for (const p of [...u.searchParams.keys()]) if (p !== 'sslmode') u.searchParams.delete(p);
  sql = postgres(u.toString(), { max: 3, prepare: false, idle_timeout: 5, max_lifetime: 120, connect_timeout: 10, onnotice() {} });
  return sql;
}
// Vercel congela el servidor cuando nadie lo usa y la conexión puede quedar muerta: se prueba y, si no contesta, se abre otra
let usada = 0;
async function viva() {
  for (let i = 0; Date.now() - usada > 3000; i++) {
    const db = conexion(); let reloj;
    try {
      await Promise.race([db`select 1`, new Promise((_, no) => { reloj = setTimeout(() => no(new Error('base sin respuesta')), 3000); })]);
      usada = Date.now();
    } catch (e) {
      if (sql === db) { sql = null; listo = null; }
      db.end({ timeout: 0 }).catch(() => {});
      if (i) throw e;
    } finally { clearTimeout(reloj); }
  }
}
function preparar() {
  return (listo ||= (async () => {
    const db = conexion();
    // Si ya está todo creado no se toca nada: así un arranque no espera ni frena a otros. Es la última tabla que se crea.
    if ((await db`select to_regclass('oficina_historial') is not null and exists (select 1 from pg_class where oid = to_regclass('oficina_historial') and relrowsecurity) ok`)[0].ok) return;
    await db.begin(async (t) => {
      await t`select pg_advisory_xact_lock(72027)`;
      await t`create table if not exists oficina_docs (col text not null, id text not null, data jsonb not null, primary key (col, id))`;
      await t`create table if not exists oficina_estado (id int primary key check (id = 1), secreto text not null, rev bigint not null)`;
      await t`create table if not exists oficina_intentos (quien text not null, cuando timestamptz not null default now())`;
      await t`create index if not exists oficina_intentos_i on oficina_intentos (quien, cuando)`;
      await t`create table if not exists oficina_historial (n bigint generated always as identity primary key, cuando timestamptz not null default now(), quien text not null, op text not null, col text not null, id text not null, nombre text not null, cambios jsonb not null)`;
      // En Supabase, sin esto las tablas quedarían a la vista por su API pública
      for (const n of ['oficina_docs', 'oficina_estado', 'oficina_intentos', 'oficina_historial']) await t`alter table ${t(n)} enable row level security`;
      await t`insert into oficina_estado values (1, ${randomBytes(32).toString('hex')}, 1) on conflict do nothing`;
      const [{ n }] = await t`select count(*)::int n from oficina_docs`;
      if (!n && process.env.SEMILLA) {
        const semilla = JSON.parse(gunzipSync(Buffer.from(process.env.SEMILLA.trim(), 'base64')).toString('utf8'));
        for (const [ruta, data] of Object.entries(semilla)) {
          const [col, id] = ruta.split('/');
          await t`insert into oficina_docs values (${col}, ${id}, ${t.json(data)})`;
        }
      }
    });
  })().catch((e) => { listo = null; throw e; }));
}

// ---------- sesión ----------
const derivar = async (clave, sal, vueltas) => pbkdf2(clave, sal, vueltas, 32, 'sha256');
async function nuevaClave(clave) {
  if (typeof clave !== 'string' || clave.length < 8 || clave.length > 200) throw new Falla(400, 'La contraseña necesita al menos 8 caracteres.');
  const salt = randomBytes(16).toString('hex');
  return { salt, iter: VUELTAS, passHash: (await derivar(clave, salt, VUELTAS)).toString('hex') };
}
async function coincide(u, clave) {
  // Si el usuario no existe se hace la misma cuenta, para no revelar por el tiempo qué nombres son válidos
  const h = await derivar(clave, u?.salt || 'x', u?.iter || VUELTAS);
  const g = Buffer.from(u?.passHash || '', 'hex');
  return g.length === h.length && timingSafeEqual(g, h);
}
const firmar = (secreto, texto) => createHmac('sha256', secreto).update(texto).digest('base64url');
const secreto = async () => (await sql`select secreto from oficina_estado`)[0].secreto;
const yo = (col, id, d) => ({ id, _c: col, name: d.name, title: d.title || '', profile: col === 'team' ? 'direccion' : 'lectura' });
const cookie = (valor, seg) => `${COOKIE}=${valor}; Path=/oficina; HttpOnly; Secure; SameSite=Strict; Max-Age=${seg}`;
// La firma incluye la clave guardada: al cambiarla o quitar el usuario, sus sesiones abiertas dejan de servir
async function abrir(col, id, d) {
  const cuerpo = Buffer.from(JSON.stringify([col, id, Date.now() + DIAS * 864e5])).toString('base64url');
  return cookie(cuerpo + '.' + firmar(await secreto(), cuerpo + d.passHash), DIAS * 86400);
}
async function sesion(req) {
  const c = (req.headers.cookie || '').split(/;\s*/).find((x) => x.startsWith(COOKIE + '='));
  if (!c) return null;
  const [cuerpo, firma = ''] = c.slice(COOKIE.length + 1).split('.');
  let col, id, vence;
  try { [col, id, vence] = JSON.parse(Buffer.from(cuerpo, 'base64url').toString()); } catch { return null; }
  if (!['team', 'guests'].includes(col) || typeof id !== 'string' || !(vence > Date.now())) return null;
  const [u] = await sql`select data from oficina_docs where col = ${col} and id = ${id}`;
  if (!u?.data.passHash) return null;
  const a = Buffer.from(firma), b = Buffer.from(firmar(await secreto(), cuerpo + u.data.passHash));
  return a.length === b.length && timingSafeEqual(a, b) ? yo(col, id, u.data) : null;
}
async function login(req, { usuario, clave }) {
  if (typeof usuario !== 'string' || typeof clave !== 'string' || clave.length > 200 || usuario.length > 200) throw new Falla(400, 'Completá usuario y contraseña.');
  const ip = 'ip:' + String(req.headers['x-real-ip'] || req.socket?.remoteAddress || ''), nombre = norm(usuario), us = 'u:' + nombre;
  await sql`delete from oficina_intentos where cuando < now() - interval '15 minutes'`;
  // Se anota antes de contar, para que muchos intentos a la vez no salteen el límite
  await sql`insert into oficina_intentos (quien) values (${ip}), (${us})`;
  const [f] = await sql`select count(*) filter (where quien = ${ip})::int ip, count(*) filter (where quien = ${us})::int us from oficina_intentos`;
  if (f.ip > 10 || f.us > 25) throw new Falla(429, 'Demasiados intentos. Esperá 15 minutos y probá de nuevo.');
  const todos = await sql`select col, id, data from oficina_docs where col in ('team', 'guests')`;
  if (!todos.length) throw new Falla(503, 'Todavía no hay usuarios cargados: falta la variable SEMILLA en Vercel.');
  const u = todos.find((x) => norm(x.data.name) === nombre) || todos.find((x) => (x.data.alias || []).some((a) => norm(a) === nombre));
  if (!(await coincide(u?.data, clave))) throw new Falla(401, 'Usuario o contraseña incorrectos.');
  await sql`delete from oficina_intentos where quien in (${ip}, ${us})`;
  return u;
}

// ---------- datos ----------
async function datos(me, rev) {
  const [{ rev: actual }] = await sql`select rev from oficina_estado`;
  if (rev === String(actual)) return null;
  const data = {};
  if (me.profile === 'direccion') {
    for (const f of await sql`select col, id, data from oficina_docs`) {
      if (f.col === 'team' || f.col === 'guests') { delete f.data.passHash; delete f.data.salt; delete f.data.iter; }
      (data[f.col] ||= []).push({ ...f.data, id: f.id });
    }
  } else {
    data.programs = (await sql`select id, data from oficina_docs where col = 'programs' and data->>'status' in ${sql(VISIBLES)}`)
      .map((f) => ({ ...Object.fromEntries(PUBLICO.filter((k) => k in f.data).map((k) => [k, f.data[k]])), id: f.id }));
    // Del resto de la agenda solo sale qué horario está tomado: sin título, cliente ni responsable
    data.events = (await sql`select col, data from oficina_docs where col in ('events', 'projects') and data->>'date' <> '' and data->>'start' <> ''`)
      .filter((f) => f.data.type !== 'reunion')
      .map(({ col, data: d }, i) => ({ id: 'o' + i, title: 'Ocupado', type: 'ocupado', date: d.date, start: d.start, end: d.end || '', ...(col === 'events' && { repeat: d.repeat, until: d.until }) }));
  }
  return { rev: String(actual), data };
}
const objeto = (x) => x && typeof x === 'object' && !Array.isArray(x);
const idOk = (x) => typeof x === 'string' && /^[\w-]{1,120}$/.test(x);
// Auditoría: la escribe el servidor junto con cada cambio, y ninguna acción de la web permite editarla ni borrarla
const SIN_AUDITAR = new Set(['updatedAt', 'updatedBy', 'createdAt', 'createdBy', 'approvedAt', 'order', 'salt', 'iter']);
const corto = (k, v) => (v === undefined || v === '' ? null : k === 'logo' || k === 'passHash' ? '•' : typeof v === 'string' ? v.slice(0, 300) : JSON.stringify(v).length > 2000 ? '…' : v);
async function anotar(t, me, op, col, id, antes, despues) {
  const a = antes || {}, d = despues || {}, cambios = [];
  for (const k of new Set([...Object.keys(a), ...Object.keys(d)])) {
    if (SIN_AUDITAR.has(k) || JSON.stringify(a[k] ?? '') === JSON.stringify(d[k] ?? '')) continue;
    cambios.push([k, corto(k, a[k]), corto(k, d[k])]);
  }
  if (!cambios.length) return;
  const x = despues || antes, nombre = String(x.name || x.title || x.brand || x.concept || x.what || '').slice(0, 200);
  await t`insert into oficina_historial (quien, op, col, id, nombre, cambios) values (${me.name}, ${op}, ${col}, ${id}, ${nombre}, ${t.json(cambios)})`;
}
const historial = async () => ({ items: await sql`select n::int, cuando, quien, op, col, id, nombre, cambios from oficina_historial order by n desc limit 500` });
async function guardar(me, { op, col, id, data }) {
  if (!EDITABLES.includes(col) || !idOk(id)) throw new Falla(400, 'Dato inválido.');
  if (op !== 'delete' && (!objeto(data) || JSON.stringify(data).length > 200_000)) throw new Falla(400, 'Dato inválido o demasiado grande.');
  await sql.begin(async (t) => {
    const antes = (await t`select data from oficina_docs where col = ${col} and id = ${id} for update`)[0]?.data;
    if (op === 'set') await t`insert into oficina_docs values (${col}, ${id}, ${t.json(data)}) on conflict (col, id) do update set data = excluded.data`;
    else if (op === 'update') {
      const r = await t`update oficina_docs set data = data || ${t.json(data)} where col = ${col} and id = ${id} returning id`;
      if (!r.length) throw new Falla(404, 'Ese dato ya no existe.');
    } else if (op === 'delete') await t`delete from oficina_docs where col = ${col} and id = ${id}`;
    else throw new Falla(400, 'Operación inválida.');
    await anotar(t, me, op === 'delete' ? 'baja' : antes ? 'cambio' : 'alta', col, id, antes, op === 'delete' ? null : op === 'update' ? { ...antes, ...data } : data);
    await t`update oficina_estado set rev = rev + 1`;
  });
}
async function usuario(me, { borrar, col, id, name, title, clave }) {
  if (!['team', 'guests'].includes(col) || (id && !idOk(id))) throw new Falla(400, 'Dato inválido.');
  const nuevo = clave ? await nuevaClave(clave) : {};
  let propio = null;
  await sql.begin(async (t) => {
    await t`select pg_advisory_xact_lock(72028)`;
    const todos = await t`select col, id, data from oficina_docs where col in ('team', 'guests')`;
    const actual = id && todos.find((x) => x.col === col && x.id === id);
    if (id && !actual) throw new Falla(404, 'Ese usuario ya no existe.');
    if (borrar) {
      if (!id || (col === me._c && id === me.id)) throw new Falla(400, 'No podés quitar tu propio usuario.');
      await t`delete from oficina_docs where col = ${col} and id = ${id}`;
      await anotar(t, me, 'baja', col, id, actual.data, null);
    } else {
      const n = String(name || '').trim().slice(0, 120);
      if (!norm(n)) throw new Falla(400, 'Falta el nombre.');
      if (!id && !clave) throw new Falla(400, 'Falta la contraseña.');
      if (todos.some((x) => x !== actual && [x.data.name, ...(x.data.alias || [])].some((a) => norm(a) === norm(n)))) throw new Falla(400, 'Ya hay un usuario con ese nombre.');
      const data = { order: 99, ...(actual?.data || {}), name: n, title: String(title || '').trim().slice(0, 160), ...nuevo };
      const ref = id || randomUUID();
      await anotar(t, me, actual ? 'cambio' : 'alta', col, ref, actual?.data, data);
      await t`insert into oficina_docs values (${col}, ${ref}, ${t.json(data)}) on conflict (col, id) do update set data = excluded.data`;
      if (col === me._c && id === me.id) propio = data;
    }
    await t`update oficina_estado set rev = rev + 1`;
  });
  return propio;
}

// ---------- entrada ----------
export default async function handler(req, res) {
  const url = new URL(req.url, 'http://x');
  const accion = url.searchParams.get('accion') || url.pathname.split('/').pop();
  const responder = (estado, cuerpo) => { res.statusCode = estado; if (cuerpo) res.setHeader('content-type', 'application/json; charset=utf-8'); res.end(cuerpo ? JSON.stringify(cuerpo) : undefined); };
  res.setHeader('cache-control', 'no-store');
  try {
    // Un sitio ajeno no puede mandar este encabezado: frena pedidos falsos en nombre del usuario
    if (req.headers['x-oficina'] !== '1') throw new Falla(403, 'Pedido no permitido.');
    const lectura = ['sesion', 'datos', 'historial'].includes(accion);
    if (req.method !== (lectura ? 'GET' : 'POST')) throw new Falla(405, 'Método no permitido.');
    let cuerpo = {};
    if (!lectura) {
      cuerpo = req.body;
      if (cuerpo === undefined) { let t = ''; for await (const p of req) { t += p; if (t.length > 300_000) throw new Falla(413, 'Demasiado grande.'); } cuerpo = t; }
      if (typeof cuerpo === 'string') try { cuerpo = JSON.parse(cuerpo || '{}'); } catch { throw new Falla(400, 'Pedido inválido.'); }
      if (!objeto(cuerpo)) throw new Falla(400, 'Pedido inválido.');
    }
    if (accion === 'salir') { res.setHeader('set-cookie', cookie('', 0)); return responder(200, { ok: 1 }); }
    await viva(); await preparar();
    if (accion === 'login') {
      const u = await login(req, cuerpo);
      res.setHeader('set-cookie', await abrir(u.col, u.id, u.data));
      return responder(200, { me: yo(u.col, u.id, u.data) });
    }
    const me = await sesion(req);
    if (accion === 'sesion') return responder(200, { me });
    if (!me) throw new Falla(401, 'Tu sesión venció. Volvé a entrar.');
    if (accion === 'datos') { const d = await datos(me, url.searchParams.get('rev')); return responder(d ? 200 : 204, d); }
    if (me.profile !== 'direccion') throw new Falla(403, 'Tu usuario es solo de lectura.');
    if (accion === 'guardar') await guardar(me, cuerpo);
    else if (accion === 'historial') return responder(200, await historial());
    else if (accion === 'usuario') { const p = await usuario(me, cuerpo); if (p) res.setHeader('set-cookie', await abrir(me._c, me.id, p)); }
    else throw new Falla(404, 'No existe.');
    return responder(200, { ok: 1 });
  } catch (e) {
    if (!(e instanceof Falla)) console.error(e);
    return responder(e instanceof Falla ? e.estado : 500, { error: e instanceof Falla ? e.message : 'Algo falló en el servidor. Probá de nuevo.' });
  }
}
