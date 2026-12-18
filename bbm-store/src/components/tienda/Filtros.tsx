'use client';
import Link from 'next/link';
import { useRouter, useSearchParams, usePathname } from 'next/navigation';
import { useEffect, useState } from 'react';
import { clsx } from 'clsx';
import { Icono } from '@/components/ui/Icono';
import { pesos } from '@/lib/formato';
import { useMostrarPrecios } from '@/components/tienda/ModoPrecios';

type Props = {
  subcategorias: { nombre: string; href: string; activa: boolean }[];
  atributos: { name: string; values: string[] }[];
  precioMin: number; precioMax: number; total: number;
};

const ORDEN = [
  ['relevancia', 'Destacados'], ['populares', 'Más vendidos'], ['novedades', 'Más nuevos'], ['precio-asc', 'Menor precio'], ['precio-desc', 'Mayor precio'],
] as const;

export function OrdenSelect() {
  const sp = useSearchParams(); const router = useRouter(); const ruta = usePathname();
  const mostrarPrecios = useMostrarPrecios();
  const opciones = mostrarPrecios ? ORDEN : ORDEN.filter(([v]) => !v.startsWith('precio'));
  return (
    <label className="flex items-center gap-2 text-sm text-suave">
      <span className="hidden sm:inline">Ordenar por</span>
      <select value={sp.get('orden') ?? 'relevancia'} aria-label="Ordenar productos"
        onChange={(e) => { const u = new URLSearchParams(sp); u.set('orden', e.target.value); u.delete('pagina'); router.push(`${ruta}?${u}`, { scroll: false }); }}
        className="h-10 rounded-xl border border-linea bg-white pl-3 pr-8 text-sm font-medium text-tinta">
        {opciones.map(([v, t]) => <option key={v} value={v}>{t}</option>)}
      </select>
    </label>
  );
}

function Contenido({ subcategorias, atributos, precioMin, precioMax, alAplicar }: Props & { alAplicar?: () => void }) {
  const sp = useSearchParams(); const router = useRouter(); const ruta = usePathname();
  const [min, setMin] = useState(sp.get('min') ?? '');
  const [max, setMax] = useState(sp.get('max') ?? '');
  const mostrarPrecios = useMostrarPrecios();
  useEffect(() => { setMin(sp.get('min') ?? ''); setMax(sp.get('max') ?? ''); }, [sp]);
  const ir = (cambios: Record<string, string | null>) => {
    const u = new URLSearchParams(sp);
    for (const [k, v] of Object.entries(cambios)) { if (v) u.set(k, v); else u.delete(k); }
    u.delete('pagina');
    router.push(u.size ? `${ruta}?${u}` : ruta, { scroll: false });
  };
  const alternarAtributo = (nombre: string, valor: string) => {
    const act = (sp.get(`f_${nombre}`) ?? '').split(',').filter(Boolean);
    const nuevo = act.includes(valor) ? act.filter((x) => x !== valor) : [...act, valor];
    ir({ [`f_${nombre}`]: nuevo.join(',') || null });
  };
  const titulo = 'text-xs font-bold uppercase tracking-[.12em] text-tinta';
  return (
    <div className="space-y-7">
      {subcategorias.length > 0 && (
        <div>
          <h3 className={titulo}>Categoría</h3>
          <ul className="mt-3 space-y-1">
            {subcategorias.map((s) => (
              <li key={s.href}><Link href={s.href} onClick={alAplicar} className={clsx('block rounded-lg px-2.5 py-1.5 text-sm transition', s.activa ? 'bg-marca-50 font-semibold text-marca-700' : 'text-texto hover:bg-fondo')}>{s.nombre}</Link></li>
            ))}
          </ul>
        </div>
      )}
      {mostrarPrecios && <div>
        <h3 className={titulo}>Precio</h3>
        {precioMax > 0 && <p className="mt-1 text-xs text-suave">Entre {pesos(precioMin)} y {pesos(precioMax)}</p>}
        <form className="mt-3 flex items-center gap-2" onSubmit={(e) => { e.preventDefault(); ir({ min: min || null, max: max || null }); alAplicar?.(); }}>
          <input value={min} onChange={(e) => setMin(e.target.value.replace(/\D/g, ''))} inputMode="numeric" placeholder="Mínimo" aria-label="Precio mínimo" className="campo h-10 px-3" />
          <span className="text-suave">–</span>
          <input value={max} onChange={(e) => setMax(e.target.value.replace(/\D/g, ''))} inputMode="numeric" placeholder="Máximo" aria-label="Precio máximo" className="campo h-10 px-3" />
          <button className="grid size-10 shrink-0 place-items-center rounded-xl bg-tinta text-white" aria-label="Aplicar precio"><Icono nombre="derecha" className="size-4" grosor={2.4} /></button>
        </form>
      </div>}
      <div>
        <h3 className={titulo}>Disponibilidad</h3>
        <label className="mt-3 flex cursor-pointer items-center gap-2.5 text-sm text-texto">
          <input type="checkbox" checked={sp.get('stock') === '1'} onChange={(e) => ir({ stock: e.target.checked ? '1' : null })} className="size-[18px] accent-marca-600" />
          Solo productos con stock
        </label>
      </div>
      {atributos.map((a) => {
        const act = (sp.get(`f_${a.name}`) ?? '').split(',');
        return (
          <div key={a.name}>
            <h3 className={titulo}>{a.name}</h3>
            <div className="mt-3 flex flex-wrap gap-2">
              {a.values.map((v) => (
                <button key={v} type="button" onClick={() => alternarAtributo(a.name, v)} aria-pressed={act.includes(v)}
                  className={clsx('h-9 min-w-10 rounded-lg border px-3 text-[13px] font-medium transition', act.includes(v) ? 'border-marca-600 bg-marca-600 text-white' : 'border-linea bg-white text-texto hover:border-tinta/40')}>{v}</button>
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
}

export function Filtros(props: Props) {
  const [abierto, setAbierto] = useState(false);
  const sp = useSearchParams(); const ruta = usePathname();
  const activos = [...sp.keys()].filter((k) => k.startsWith('f_') || ['min', 'max', 'stock'].includes(k)).length;
  return (
    <>
      <aside className="hidden lg:block"><Contenido {...props} /></aside>
      <div className="flex items-center gap-2 lg:hidden">
        <button type="button" onClick={() => setAbierto(true)} className="flex h-10 items-center gap-2 rounded-xl border border-linea bg-white px-4 text-sm font-semibold">
          <Icono nombre="filtro" className="size-[18px]" />Filtrar{activos > 0 && <span className="grid size-5 place-items-center rounded-full bg-marca-600 text-[11px] text-white">{activos}</span>}
        </button>
      </div>
      {abierto && (
        <div className="fixed inset-0 z-[70] lg:hidden" role="dialog" aria-modal="true" aria-label="Filtros">
          <div className="absolute inset-0 bg-tinta/40" onClick={() => setAbierto(false)} />
          <div className="absolute inset-x-0 bottom-0 flex max-h-[88vh] flex-col rounded-t-3xl bg-white animate-entrar">
            <div className="flex items-center justify-between border-b border-linea px-5 py-4">
              <p className="font-display text-lg font-bold">Filtrar</p>
              <button type="button" onClick={() => setAbierto(false)} className="rounded-xl p-2 hover:bg-fondo" aria-label="Cerrar filtros"><Icono nombre="x" /></button>
            </div>
            <div className="flex-1 overflow-y-auto px-5 py-5"><Contenido {...props} alAplicar={() => setAbierto(false)} /></div>
            <div className="grid grid-cols-2 gap-3 border-t border-linea px-5 pb-[calc(1rem+env(safe-area-inset-bottom))] pt-4">
              <Link href={sp.get('q') ? `${ruta}?q=${encodeURIComponent(sp.get('q')!)}` : ruta} onClick={() => setAbierto(false)} className="btn-secundario">Limpiar</Link>
              <button type="button" onClick={() => setAbierto(false)} className="btn-primario">Ver {props.total} productos</button>
            </div>
          </div>
        </div>
      )}
    </>
  );
}
