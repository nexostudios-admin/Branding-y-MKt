// Servidor local que imita las rutas de vercel.json. Uso: DATABASE_URL=... SEMILLA=... npm run local
import http from 'node:http';
import { readFileSync } from 'node:fs';
import handler from '../api/oficina.mjs';
const puerto = Number(process.env.PORT || 3777);
http.createServer((req, res) => {
  const u = new URL(req.url, 'http://x');
  if (u.pathname.startsWith('/oficina/api/')) { u.searchParams.set('accion', u.pathname.split('/').pop()); req.url = '/api/oficina' + u.search; return handler(req, res); }
  if (u.pathname === '/oficina') { res.setHeader('content-type', 'text/html; charset=utf-8'); return res.end(readFileSync(new URL('../public/oficina/index.html', import.meta.url))); }
  res.writeHead(302, { location: '/oficina' }).end();
}).listen(puerto, () => console.log('http://localhost:' + puerto + '/oficina'));
