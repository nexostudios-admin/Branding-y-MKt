import { SignJWT, jwtVerify } from 'jose';

/* Acceso a /vendedores: usuario y contraseña compartidos por el equipo de ventas.
   En el código sólo se guarda el hash SHA-256 de "usuario:contraseña" (el usuario en minúsculas).
   Para cambiar la clave sin tocar el código: variable de entorno VENDEDORES_HASH con el nuevo hash. */

export const COOKIE_VENDEDORES = 'bbm_vendedores';
export const DURACION_VENDEDORES_S = 60 * 60 * 24 * 30; // 30 días

const HASH_POR_DEFECTO = '745b281deb6e96ee727cf77c4e889444235524af52ed02c9840c0b09092acd6a';

const clave = () => {
  const s = process.env.AUTH_SECRET;
  if (!s || s.length < 32) throw new Error('AUTH_SECRET debe tener al menos 32 caracteres');
  return new TextEncoder().encode(s);
};

async function sha256(texto: string) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(texto));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('');
}

export async function credencialesValidas(usuario: string, contrasena: string) {
  const esperado = process.env.VENDEDORES_HASH || HASH_POR_DEFECTO;
  const recibido = await sha256(`${usuario.trim().toLowerCase()}:${contrasena}`);
  let dif = esperado.length ^ recibido.length;
  for (let i = 0; i < Math.min(esperado.length, recibido.length); i++) dif |= esperado.charCodeAt(i) ^ recibido.charCodeAt(i);
  return dif === 0;
}

export async function firmarVendedor() {
  return new SignJWT({ rol: 'vendedor' })
    .setProtectedHeader({ alg: 'HS256' })
    .setIssuedAt()
    .setExpirationTime(`${DURACION_VENDEDORES_S}s`)
    .sign(clave());
}

export async function verificarVendedor(token?: string | null) {
  if (!token) return false;
  try {
    const { payload } = await jwtVerify(token, clave(), { algorithms: ['HS256'] });
    return payload.rol === 'vendedor';
  } catch {
    return false;
  }
}
