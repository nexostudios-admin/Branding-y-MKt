import Link from 'next/link';
import { clsx } from 'clsx';
import { ESTADOS } from '@/lib/servidor/pedidos';
import type { OrderStatus } from '@/db/schema';

export function Encabezado({ titulo, bajada, children }: { titulo: string; bajada?: string; children?: React.ReactNode }) {
  return (
    <div className="mb-6 flex flex-wrap items-end justify-between gap-4">
      <div><h1 className="font-display text-2xl font-extrabold tracking-tight">{titulo}</h1>{bajada && <p className="mt-1 text-sm text-suave">{bajada}</p>}</div>
      {children && <div className="flex flex-wrap gap-2">{children}</div>}
    </div>
  );
}

export function Tarjeta({ titulo, children, className, accion }: { titulo?: string; children: React.ReactNode; className?: string; accion?: React.ReactNode }) {
  return (
    <section className={clsx('rounded-2xl bg-white ring-1 ring-linea', className)}>
      {titulo && <header className="flex items-center justify-between border-b border-linea px-5 py-3.5"><h2 className="text-sm font-semibold">{titulo}</h2>{accion}</header>}
      {children}
    </section>
  );
}

export function EstadoPedido({ estado }: { estado: OrderStatus }) {
  const e = ESTADOS.find((x) => x.id === estado)!;
  return <span className={clsx('inline-flex whitespace-nowrap rounded-full px-2.5 py-0.5 text-[12px] font-semibold ring-1', e.color)}>{e.nombre}</span>;
}

export function Vacio({ texto, children }: { texto: string; children?: React.ReactNode }) {
  return <div className="px-6 py-14 text-center text-sm text-suave">{texto}{children && <div className="mt-4">{children}</div>}</div>;
}

export function Paginacion({ pagina, paginas, href }: { pagina: number; paginas: number; href: (n: number) => string }) {
  if (paginas <= 1) return null;
  return (
    <div className="flex items-center justify-between border-t border-linea px-5 py-3 text-sm">
      <span className="text-suave">Página {pagina} de {paginas}</span>
      <div className="flex gap-2">
        {pagina > 1 && <Link href={href(pagina - 1)} className="rounded-lg px-3 py-1.5 ring-1 ring-linea hover:bg-fondo">Anterior</Link>}
        {pagina < paginas && <Link href={href(pagina + 1)} className="rounded-lg px-3 py-1.5 ring-1 ring-linea hover:bg-fondo">Siguiente</Link>}
      </div>
    </div>
  );
}

export const th = 'px-4 py-3 text-left text-[11px] font-semibold uppercase tracking-wider text-suave';
export const td = 'px-4 py-3 align-middle';
