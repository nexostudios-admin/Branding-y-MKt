import type { Filtros, Orden } from '@/lib/servidor/catalogo';

export type Params = Record<string, string | string[] | undefined>;
const uno = (v: string | string[] | undefined) => (Array.isArray(v) ? v[0] : v);
const num = (v?: string) => (v && /^\d+$/.test(v) ? Number(v) : undefined);
const ORDENES: Orden[] = ['relevancia', 'precio-asc', 'precio-desc', 'populares', 'novedades'];

export function leerFiltros(sp: Params): Filtros {
  const atributos: Record<string, string[]> = {};
  for (const [k, v] of Object.entries(sp)) {
    if (k.startsWith('f_') && uno(v)) atributos[k.slice(2)] = uno(v)!.split(',').filter(Boolean).slice(0, 20);
  }
  const orden = uno(sp.orden) as Orden;
  return {
    q: uno(sp.q)?.slice(0, 80) || undefined,
    orden: ORDENES.includes(orden) ? orden : 'relevancia',
    pagina: num(uno(sp.pagina)) ?? 1,
    min: num(uno(sp.min)),
    max: num(uno(sp.max)),
    disponible: uno(sp.stock) === '1',
    atributos,
  };
}

export function conParametro(base: string, sp: Params, cambios: Record<string, string | null>) {
  const u = new URLSearchParams();
  for (const [k, v] of Object.entries(sp)) { const x = uno(v); if (x) u.set(k, x); }
  for (const [k, v] of Object.entries(cambios)) { if (v == null || v === '') u.delete(k); else u.set(k, v); }
  if (!('pagina' in cambios)) u.delete('pagina');
  const s = u.toString();
  return s ? `${base}?${s}` : base;
}
