/** Validación compartida entre el formulario (cliente) y la API (servidor). */

export const TIPOS_SERVICIO = [
  "3T Construcción",
  "3T Infraestructura",
  "3T Espacios Verdes",
  "3T Producción y Reciclado",
  "3T Capacitación",
  "Otra consulta",
] as const;

export type Consulta = {
  nombre: string;
  organizacion: string;
  email: string;
  telefono: string;
  servicio: string;
  mensaje: string;
  consentimiento: boolean;
};

export type Errores = Partial<Record<keyof Consulta, string>>;

export const LIMITES = { nombre: 100, organizacion: 120, email: 160, telefono: 40, mensaje: 3000 } as const;

const EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
const TEL_RE = /^[+\d][\d\s().-]{5,}$/;

export function validar(c: Consulta): Errores {
  const e: Errores = {};
  if (c.nombre.trim().length < 2) e.nombre = "Ingresá tu nombre y apellido.";
  else if (c.nombre.length > LIMITES.nombre) e.nombre = "El nombre es demasiado largo.";
  if (c.organizacion.length > LIMITES.organizacion) e.organizacion = "El texto es demasiado largo.";
  if (!EMAIL_RE.test(c.email.trim())) e.email = "Ingresá un correo electrónico válido.";
  else if (c.email.length > LIMITES.email) e.email = "El correo es demasiado largo.";
  if (c.telefono.trim() && !TEL_RE.test(c.telefono.trim())) e.telefono = "Revisá el número: solo números, espacios y +.";
  if (!TIPOS_SERVICIO.includes(c.servicio as (typeof TIPOS_SERVICIO)[number])) e.servicio = "Elegí el tipo de servicio.";
  if (c.mensaje.trim().length < 15) e.mensaje = "Contanos un poco más sobre tu consulta (mínimo 15 caracteres).";
  else if (c.mensaje.length > LIMITES.mensaje) e.mensaje = `El mensaje supera los ${LIMITES.mensaje} caracteres.`;
  if (!c.consentimiento) e.consentimiento = "Necesitamos tu conformidad para responder la consulta.";
  return e;
}

export function normalizar(raw: Record<string, unknown>): Consulta {
  const s = (k: string) => (typeof raw[k] === "string" ? (raw[k] as string) : "").slice(0, 4000);
  return {
    nombre: s("nombre").trim(),
    organizacion: s("organizacion").trim(),
    email: s("email").trim(),
    telefono: s("telefono").trim(),
    servicio: s("servicio"),
    mensaje: s("mensaje").trim(),
    consentimiento: raw.consentimiento === true || raw.consentimiento === "on",
  };
}
