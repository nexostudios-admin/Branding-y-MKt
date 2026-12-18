'use client';
import { useEffect, useId, useRef, useState } from 'react';
import { useRouter, useSearchParams } from 'next/navigation';
import Link from 'next/link';
import Image from 'next/image';
import { Icono } from '@/components/ui/Icono';
import { pesos } from '@/lib/formato';
import { evento } from '@/lib/analitica';
import { useMostrarPrecios } from './ModoPrecios';
import { precioVisible } from '@/lib/ajustes';

type Sug = { slug: string; nombre: string; precio: number; imagen: string | null; categoria: string | null };

export function Buscador({ className }: { className?: string }) {
  const router = useRouter();
  const mostrarPrecios = useMostrarPrecios();
  const params = useSearchParams();
  const [q, setQ] = useState(params.get('q') ?? '');
  const [sug, setSug] = useState<Sug[]>([]);
  const [abierto, setAbierto] = useState(false);
  const [activo, setActivo] = useState(-1);
  const id = useId();
  const caja = useRef<HTMLFormElement>(null);

  useEffect(() => {
    const t = q.trim();
    if (t.length < 2) { setSug([]); return; }
    const ctrl = new AbortController();
    const h = setTimeout(() => {
      fetch(`/api/buscar?q=${encodeURIComponent(t)}`, { signal: ctrl.signal }).then((r) => r.json()).then((d) => { setSug(d.items); setActivo(-1); }).catch(() => {});
    }, 180);
    return () => { clearTimeout(h); ctrl.abort(); };
  }, [q]);

  useEffect(() => {
    const fuera = (e: MouseEvent) => { if (!caja.current?.contains(e.target as Node)) setAbierto(false); };
    document.addEventListener('mousedown', fuera);
    return () => document.removeEventListener('mousedown', fuera);
  }, []);

  const buscar = (e: React.FormEvent) => {
    e.preventDefault();
    if (activo >= 0 && sug[activo]) { router.push(`/producto/${sug[activo].slug}`); setAbierto(false); return; }
    const t = q.trim();
    setAbierto(false);
    if (t) evento('search', { search_term: t });
    router.push(t ? `/catalogo?q=${encodeURIComponent(t)}` : '/catalogo');
    (document.activeElement as HTMLElement)?.blur();
  };

  const mostrar = abierto && q.trim().length >= 2;
  return (
    <form ref={caja} role="search" onSubmit={buscar} className={`relative ${className ?? ''}`}>
      <div className="flex h-11 items-center rounded-xl bg-fondo ring-1 ring-transparent transition focus-within:bg-white focus-within:ring-marca-500 sm:h-12">
        <Icono nombre="lupa" className="ml-3.5 size-5 shrink-0 text-suave" />
        <input
          type="search" value={q} onChange={(e) => { setQ(e.target.value); setAbierto(true); }} onFocus={() => setAbierto(true)}
          onKeyDown={(e) => {
            if (e.key === 'ArrowDown') { e.preventDefault(); setActivo((a) => Math.min(a + 1, sug.length - 1)); }
            if (e.key === 'ArrowUp') { e.preventDefault(); setActivo((a) => Math.max(a - 1, -1)); }
            if (e.key === 'Escape') setAbierto(false);
          }}
          placeholder="¿Qué estás buscando?" aria-label="Buscar productos" autoComplete="off"
          role="combobox" aria-expanded={mostrar} aria-controls={id} aria-autocomplete="list"
          className="h-full w-full min-w-0 bg-transparent px-3 text-tinta outline-none placeholder:text-suave [&::-webkit-search-cancel-button]:hidden"
        />
        <button type="submit" className="mr-1.5 hidden h-9 rounded-lg bg-marca-600 px-4 text-sm font-semibold text-white hover:bg-marca-700 sm:block">Buscar</button>
      </div>
      {mostrar && (
        <div id={id} role="listbox" className="absolute inset-x-0 top-full z-50 mt-2 overflow-hidden rounded-2xl bg-white shadow-flotante ring-1 ring-linea animate-entrar">
          {sug.length === 0 ? (
            <p className="px-4 py-4 text-sm text-suave">Sin coincidencias para “{q.trim()}”. Probá con otra palabra.</p>
          ) : (
            <ul className="py-1.5">
              {sug.map((s, i) => (
                <li key={s.slug} role="option" aria-selected={i === activo}>
                  <Link href={`/producto/${s.slug}`} onClick={() => setAbierto(false)} className={`flex items-center gap-3 px-3 py-2 ${i === activo ? 'bg-marca-50' : 'hover:bg-fondo'}`}>
                    <span className="relative size-11 shrink-0 overflow-hidden rounded-lg bg-fondo">
                      {s.imagen ? <Image src={s.imagen} alt="" fill sizes="44px" className="object-cover" /> : <Image src="/marca/isotipo-azul.png" alt="" width={20} height={24} className="absolute inset-0 m-auto w-4 opacity-25" />}
                    </span>
                    <span className="min-w-0 flex-1">
                      <span className="block truncate text-sm font-medium text-tinta">{s.nombre}</span>
                      {s.categoria && <span className="block text-xs text-suave">{s.categoria}</span>}
                    </span>
                    {precioVisible(mostrarPrecios, s.precio) && <span className="text-sm font-semibold">{pesos(s.precio)}</span>}
                  </Link>
                </li>
              ))}
              <li><button type="submit" className="w-full border-t border-linea px-4 py-3 text-left text-sm font-semibold text-marca-700 hover:bg-fondo">Ver todos los resultados para “{q.trim()}”</button></li>
            </ul>
          )}
        </div>
      )}
    </form>
  );
}
