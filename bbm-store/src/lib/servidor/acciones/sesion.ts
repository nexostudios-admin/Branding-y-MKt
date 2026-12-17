'use server';
import bcrypt from 'bcryptjs';
import { cookies, headers } from 'next/headers';
import { redirect } from 'next/navigation';
import { eq, sql } from 'drizzle-orm';
import { db, schema } from '@/db';
import { COOKIE_SESION, DURACION_SESION_S, firmarSesion } from '@/lib/sesion';
import { ipDe, permitir } from '@/lib/servidor/limite';

// Hash fijo para comparar aunque el usuario no exista (evita revelar qué emails existen por el tiempo de respuesta).
let hashFalso: string | null = null;
const HASH_FALSO = () => (hashFalso ??= bcrypt.hashSync('no-existe', 12));

export async function ingresar(_: unknown, form: FormData): Promise<{ error?: string; email?: string }> {
  const email = String(form.get('email') ?? '').trim().toLowerCase();
  const clave = String(form.get('clave') ?? '');
  const ip = ipDe(await headers());
  if (!permitir(`login:${ip}`, 10, 15 * 60_000) || !permitir(`login:${email}`, 6, 15 * 60_000)) {
    return { error: 'Demasiados intentos. Esperá 15 minutos.', email };
  }
  if (!email || !clave) return { error: 'Completá email y contraseña.', email };
  const u = await db.query.adminUsers.findFirst({ where: eq(sql`lower(${schema.adminUsers.email})`, email) });
  const ok = await bcrypt.compare(clave, u?.passwordHash ?? HASH_FALSO());
  if (!u || !ok || !u.active) return { error: 'Email o contraseña incorrectos.', email };
  await db.update(schema.adminUsers).set({ lastLoginAt: new Date() }).where(eq(schema.adminUsers.id, u.id));
  const token = await firmarSesion({ uid: u.id, rol: u.role, nombre: u.name, email: u.email });
  (await cookies()).set(COOKIE_SESION, token, {
    httpOnly: true, secure: process.env.NODE_ENV === 'production', sameSite: 'lax', path: '/', maxAge: DURACION_SESION_S,
  });
  redirect('/admin');
}

export async function salir() {
  (await cookies()).delete(COOKIE_SESION);
  redirect('/admin/login');
}
