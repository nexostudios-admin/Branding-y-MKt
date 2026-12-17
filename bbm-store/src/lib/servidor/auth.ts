import 'server-only';
import { cookies } from 'next/headers';
import { redirect } from 'next/navigation';
import { and, eq } from 'drizzle-orm';
import { db, schema } from '@/db';
import { COOKIE_SESION, verificarSesion, type Rol, type Sesion } from '@/lib/sesion';

/** Devuelve la sesión válida y comprueba que el usuario siga activo en la base. */
export async function sesionActual(): Promise<Sesion | null> {
  const token = (await cookies()).get(COOKIE_SESION)?.value;
  const s = await verificarSesion(token);
  if (!s) return null;
  const u = await db.query.adminUsers.findFirst({
    where: and(eq(schema.adminUsers.id, s.uid), eq(schema.adminUsers.active, true)),
    columns: { id: true, role: true, name: true, email: true },
  });
  return u ? { uid: u.id, rol: u.role, nombre: u.name, email: u.email } : null;
}

/** Para páginas del panel: redirige al login si no hay sesión o faltan permisos. */
export async function exigirSesion(rol?: Rol): Promise<Sesion> {
  const s = await sesionActual();
  if (!s) redirect('/admin/login');
  if (rol === 'admin' && s.rol !== 'admin') redirect('/admin?error=permisos');
  return s;
}

export class ErrorPermisos extends Error {}

/** Para server actions: lanza error en lugar de redirigir. */
export async function autorizar(rol?: Rol): Promise<Sesion> {
  const s = await sesionActual();
  if (!s) throw new ErrorPermisos('Tu sesión venció. Volvé a ingresar.');
  if (rol === 'admin' && s.rol !== 'admin') throw new ErrorPermisos('No tenés permisos para esta acción.');
  return s;
}
