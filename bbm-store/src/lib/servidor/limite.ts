import 'server-only';

/* Limitador simple en memoria por clave (IP). En despliegues con varias instancias
   conviene reemplazarlo por uno compartido (por ejemplo, Upstash Redis). */
const golpes = new Map<string, number[]>();

export function permitir(clave: string, max: number, ventanaMs: number) {
  const ahora = Date.now();
  const lista = (golpes.get(clave) ?? []).filter((t) => ahora - t < ventanaMs);
  if (lista.length >= max) { golpes.set(clave, lista); return false; }
  lista.push(ahora);
  golpes.set(clave, lista);
  if (golpes.size > 5000) for (const [k, v] of golpes) if (!v.some((t) => ahora - t < ventanaMs)) golpes.delete(k);
  return true;
}

export function ipDe(h: Headers) {
  return h.get('x-forwarded-for')?.split(',')[0]?.trim() || h.get('x-real-ip') || 'local';
}
