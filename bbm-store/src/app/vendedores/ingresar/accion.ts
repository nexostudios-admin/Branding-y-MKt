'use server';

import { cookies } from 'next/headers';
import { redirect } from 'next/navigation';
import { COOKIE_VENDEDORES, DURACION_VENDEDORES_S, credencialesValidas, firmarVendedor } from '@/lib/vendedores';

export type EstadoIngreso = { error?: string; usuario?: string };

export async function ingresarVendedor(_: EstadoIngreso, datos: FormData): Promise<EstadoIngreso> {
  const usuario = String(datos.get('usuario') ?? '');
  const contrasena = String(datos.get('contrasena') ?? '');
  if (!(await credencialesValidas(usuario, contrasena))) {
    await new Promise((r) => setTimeout(r, 800));
    return { error: 'Usuario o contraseña incorrectos.', usuario };
  }
  (await cookies()).set(COOKIE_VENDEDORES, await firmarVendedor(), {
    httpOnly: true, secure: process.env.NODE_ENV === 'production', sameSite: 'lax', path: '/', maxAge: DURACION_VENDEDORES_S,
  });
  redirect('/vendedores');
}

export async function salirVendedor() {
  (await cookies()).delete(COOKIE_VENDEDORES);
  redirect('/vendedores/ingresar');
}
