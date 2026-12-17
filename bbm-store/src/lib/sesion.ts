import { SignJWT, jwtVerify } from 'jose';

/* Sesión del panel: JWT firmado (HS256) en cookie httpOnly. Compatible con middleware (edge). */

export const COOKIE_SESION = 'bbm_admin';
export const DURACION_SESION_S = 60 * 60 * 12; // 12 horas

export type Rol = 'admin' | 'staff';
export type Sesion = { uid: number; rol: Rol; nombre: string; email: string };

const clave = () => {
  const s = process.env.AUTH_SECRET;
  if (!s || s.length < 32) throw new Error('AUTH_SECRET debe tener al menos 32 caracteres');
  return new TextEncoder().encode(s);
};

export async function firmarSesion(s: Sesion) {
  return new SignJWT({ ...s })
    .setProtectedHeader({ alg: 'HS256' })
    .setIssuedAt()
    .setExpirationTime(`${DURACION_SESION_S}s`)
    .sign(clave());
}

export async function verificarSesion(token?: string | null): Promise<Sesion | null> {
  if (!token) return null;
  try {
    const { payload } = await jwtVerify(token, clave(), { algorithms: ['HS256'] });
    if (typeof payload.uid !== 'number' || (payload.rol !== 'admin' && payload.rol !== 'staff')) return null;
    return { uid: payload.uid, rol: payload.rol, nombre: String(payload.nombre ?? ''), email: String(payload.email ?? '') };
  } catch {
    return null;
  }
}
