// Prueba del servidor contra una base vacía de prueba. Uso: DATABASE_URL=postgres://.../prueba npm test
import http from 'node:http';
import { gzipSync } from 'node:zlib';
import { pbkdf2Sync } from 'node:crypto';
import postgres from 'postgres';
const u = new URL(process.env.DATABASE_URL);
if (!/prueba/.test(u.pathname)) throw new Error('Usá una base cuyo nombre contenga "prueba": esto borra las tablas.');
const sql = postgres(u.toString(), { onnotice() {} });
await sql`drop table if exists oficina_docs, oficina_estado, oficina_intentos, oficina_historial`;
const clave = (c) => ({ salt: 'aa', iter: 600000, passHash: pbkdf2Sync(c, 'aa', 600000, 32, 'sha256').toString('hex') });
process.env.SEMILLA = gzipSync(JSON.stringify({
  'team/dir': { name: 'Dora Dirección', alias: ['Dora'], ...clave('clave-dir-1') }, 'guests/lec': { name: 'Leo Lectura', ...clave('clave-lec-1') },
  'programs/a': { name: 'A', status: 'Al aire', crew: [{ id: 'q' }], createdBy: 'interno' }, 'programs/b': { name: 'B', status: 'Archivado' }, 'budgets/x': { amount: 5 },
  'events/e': { title: 'Cliente Secreto', who: 'Ana', notes: 'n', type: 'alquiler', date: '2026-12-01', start: '10:00', end: '12:00' }, 'events/r': { title: 'Charla', type: 'reunion', date: '2026-12-01', start: '15:00' },
  'projects/p': { title: 'Proyecto Secreto', client: 'X', date: '2026-12-02', start: '09:00' }, 'programs_rates/a': { list: [{ from: '2026-12', rate: 7 }] },
})).toString('base64');
const { default: h } = await import('../api/oficina.mjs');
const s = http.createServer((q, r) => { const x = new URL(q.url, 'http://x'); x.searchParams.set('accion', x.pathname.slice(1)); q.url = '/' + x.search; q.headers['x-real-ip'] = q.headers['x-ip'] || '1'; h(q, r); }).listen(0);
const base = 'http://localhost:' + s.address().port + '/';
const pedir = async (a, b, ck, mas = {}) => { const r = await fetch(base + a, { method: b ? 'POST' : 'GET', headers: { 'x-oficina': '1', cookie: ck || '', ...mas }, body: b && JSON.stringify(b) }); const t = await r.text(); return { e: r.status, d: t && JSON.parse(t), ck: (r.headers.get('set-cookie') || '').split(';')[0], t }; };
let mal = 0; const ok = (c, m) => { console.log(c ? 'ok   ' : 'FALLA', m); if (!c) mal++; };
try {
  const primeros = await Promise.all([1, 2, 3].map(() => pedir('sesion'))); ok(primeros.every((r) => r.e === 200 && r.d.me === null), 'arranques simultáneos y sin sesión');
  ok((await pedir('datos')).e === 401, 'datos sin sesión: 401');
  ok((await pedir('login', { usuario: 'Dora', clave: 'x' })).e === 401 && (await pedir('login', { usuario: 'nadie', clave: 'x' })).e === 401, 'clave o usuario malos: 401');
  const D = await pedir('login', { usuario: 'dora direccion', clave: 'clave-dir-1' }), L = await pedir('login', { usuario: 'Leo Lectura', clave: 'clave-lec-1' });
  ok(D.d.me.profile === 'direccion' && L.d.me.profile === 'lectura', 'ingresan los dos perfiles');
  const d = await pedir('datos', null, D.ck), l = await pedir('datos', null, L.ck);
  ok(d.d.data.budgets.length === 1 && !/passHash|salt/.test(d.t), 'dirección ve todo, sin claves');
  ok(JSON.stringify(l.d.data.programs) === '[{"name":"A","status":"Al aire","id":"a"}]' && Object.keys(l.d.data).join() === 'programs,events', 'lectura recibe solo programas visibles y sin datos internos');
  ok(l.d.data.events.length === 2 && l.d.data.events.every((x) => x.title === 'Ocupado') && !/Secreto|Ana|Charla|client|notes|who|rate/.test(l.t), 'lectura ve horarios tomados, sin saber de quién');
  ok((await pedir('datos?rev=' + d.d.rev, null, D.ck)).e === 204, 'sin cambios: 204');
  ok((await pedir('guardar', { op: 'set', col: 'programs', id: 'z', data: {} }, L.ck)).e === 403 && (await pedir('usuario', { col: 'team', name: 'Yo', clave: '12345678' }, L.ck)).e === 403, 'lectura no puede escribir ni crear usuarios');
  ok((await pedir('guardar', { op: 'set', col: 'team', id: 'z', data: {} }, D.ck)).e === 400, 'usuarios no se pisan por guardar');
  ok((await pedir('guardar', { op: 'set', col: 'expenses', id: 'g', data: { amount: 3 } }, D.ck)).e === 200 && (await pedir('guardar', { op: 'update', col: 'expenses', id: 'g', data: { n: 1 } }, D.ck)).e === 200, 'guardar y actualizar');
  ok(JSON.stringify((await pedir('datos', null, D.ck)).d.data.expenses) === '[{"n":1,"amount":3,"id":"g"}]', 'se combinan los campos');
  const au = await pedir('historial', null, D.ck);
  ok(au.d.items.length === 2 && au.d.items[0].quien === 'Dora Dirección' && JSON.stringify(au.d.items[0].cambios) === '[["n",null,1]]', 'auditoría: quién, y solo lo que cambió');
  ok((await pedir('historial', null, L.ck)).e === 403 && (await pedir('historial')).e === 401, 'auditoría solo para dirección');
  ok((await pedir('datos', null, D.ck, { 'x-oficina': '' })).e === 403, 'pedido de otro sitio: 403');
  const falsa = D.ck.replace('nexo_oficina=', ''); const [c, f] = L.ck.replace('nexo_oficina=', '').split('.');
  ok((await pedir('datos', null, 'nexo_oficina=' + falsa.split('.')[0] + '.' + f)).e === 401 && (await pedir('datos', null, 'nexo_oficina=' + c + '.')).e === 401, 'sesión adulterada: 401');
  ok((await pedir('usuario', { col: 'guests', id: 'lec', name: 'Leo Lectura', clave: 'otra-clave-2' }, D.ck)).e === 200 && (await pedir('datos', null, L.ck)).e === 401, 'cambiar la clave cierra sus sesiones');
  ok((await pedir('login', { usuario: 'Leo Lectura', clave: 'otra-clave-2' })).e === 200, 'entra con la nueva');
  const P = await pedir('usuario', { col: 'team', id: 'dir', name: 'Dora Dirección', clave: 'propia-clave-3' }, D.ck); ok(P.ck && (await pedir('datos', null, P.ck)).e === 200, 'cambiar la propia no te saca');
  ok((await pedir('usuario', { col: 'team', id: 'dir', borrar: 1 }, P.ck)).e === 400, 'no se puede quitar a uno mismo');
  ok((await pedir('usuario', { col: 'guests', name: 'dora', clave: '12345678' }, P.ck)).e === 400, 'nombres repetidos no');
  ok((await pedir('usuario', { col: 'guests', id: 'lec', borrar: 1 }, P.ck)).e === 200 && (await pedir('login', { usuario: 'Leo Lectura', clave: 'otra-clave-2' })).e === 401, 'usuario quitado no entra');
  const h2 = (await pedir('historial', null, P.ck)).t; ok(/passHash/.test(h2) && !/[0-9a-f]{64}|otra-clave|propia-clave/.test(h2), 'la auditoría anota el cambio de clave sin mostrarla');
  const r = await Promise.all(Array.from({ length: 14 }, () => pedir('login', { usuario: 'Dora', clave: 'mala' }, '', { 'x-ip': '9' }))); ok(r.filter((x) => x.e === 401).length <= 10 && r.some((x) => x.e === 429), 'freno a los intentos en serie');
  ok((await pedir('salir', {}, P.ck)).ck === 'nexo_oficina=', 'salir borra la sesión');
} finally { s.close(); await sql.end(); }
console.log(mal ? mal + ' fallas' : 'todo bien'); process.exit(mal ? 1 : 0);
