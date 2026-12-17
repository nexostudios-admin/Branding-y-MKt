export const pesos = (n: number | null | undefined) =>
  n == null ? '' : '$' + Math.round(n).toLocaleString('es-AR');

export const fecha = (d: Date | string | null | undefined, conHora = true) => {
  if (!d) return '';
  const f = new Date(d);
  return f.toLocaleString('es-AR', {
    day: '2-digit', month: '2-digit', year: 'numeric',
    ...(conHora ? { hour: '2-digit', minute: '2-digit' } : {}),
    timeZone: 'America/Argentina/Buenos_Aires',
  });
};

export const slugify = (t: string) =>
  t.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase()
    .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 200);

export const soloDigitos = (t: string) => t.replace(/\D/g, '');

export const porcentajeOff = (precio: number, antes?: number | null) =>
  antes && antes > precio ? Math.round((1 - precio / antes) * 100) : 0;
