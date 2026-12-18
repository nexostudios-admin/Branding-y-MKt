import { NextResponse, type NextRequest } from 'next/server';
import { COOKIE_SESION, verificarSesion } from '@/lib/sesion';
import { COOKIE_VENDEDORES, verificarVendedor } from '@/lib/vendedores';

export async function middleware(req: NextRequest) {
  const { pathname } = req.nextUrl;

  if (pathname === '/vendedores' || pathname.startsWith('/vendedores/')) {
    if (pathname === '/vendedores/ingresar') return NextResponse.next();
    const ok = (await verificarVendedor(req.cookies.get(COOKIE_VENDEDORES)?.value))
      || !!(await verificarSesion(req.cookies.get(COOKIE_SESION)?.value));
    if (ok) {
      const res = NextResponse.next();
      res.headers.set('Cache-Control', 'private, max-age=3600');
      return res;
    }
    const url = req.nextUrl.clone();
    url.pathname = '/vendedores/ingresar';
    url.search = '';
    return NextResponse.redirect(url);
  }

  if (pathname === '/admin/login') return NextResponse.next();
  const sesion = await verificarSesion(req.cookies.get(COOKIE_SESION)?.value);
  if (!sesion) {
    if (pathname.startsWith('/api/')) return NextResponse.json({ error: 'No autorizado' }, { status: 401 });
    const url = req.nextUrl.clone();
    url.pathname = '/admin/login';
    url.search = '';
    return NextResponse.redirect(url);
  }
  return NextResponse.next();
}

export const config = { matcher: ['/admin/:path*', '/api/admin/:path*', '/vendedores', '/vendedores/:path*'] };
