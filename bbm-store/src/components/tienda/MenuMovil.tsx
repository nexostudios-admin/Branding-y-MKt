'use client';
import { useEffect, useState } from 'react';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { Icono } from '@/components/ui/Icono';
import { Logo } from './Logo';
import { useMostrarPrecios } from './ModoPrecios';

type Cat = { id: number; name: string; slug: string; hijos: { id: number; name: string; slug: string }[] };

export function MenuMovil({ categorias }: { categorias: Cat[] }) {
  const [abierto, setAbierto] = useState(false);
  const mostrarPrecios = useMostrarPrecios();
  const [expandida, setExpandida] = useState<number | null>(null);
  const ruta = usePathname();
  useEffect(() => setAbierto(false), [ruta]);
  useEffect(() => { document.body.style.overflow = abierto ? 'hidden' : ''; }, [abierto]);

  return (
    <>
      <button type="button" onClick={() => setAbierto(true)} className="rounded-xl p-2 text-tinta hover:bg-fondo lg:hidden" aria-label="Abrir menú de categorías">
        <Icono nombre="menu" className="size-6" />
      </button>
      {abierto && (
        <div className="fixed inset-0 z-[60] lg:hidden" role="dialog" aria-modal="true" aria-label="Categorías">
          <div className="absolute inset-0 bg-tinta/40 backdrop-blur-[2px]" onClick={() => setAbierto(false)} />
          <aside className="absolute inset-y-0 left-0 flex w-[86vw] max-w-sm flex-col bg-white animate-panel-izq">
            <div className="flex items-center justify-between border-b border-linea px-4 py-3">
              <Logo />
              <button type="button" onClick={() => setAbierto(false)} className="rounded-xl p-2 hover:bg-fondo" aria-label="Cerrar menú"><Icono nombre="x" /></button>
            </div>
            <nav className="flex-1 overflow-y-auto py-2">
              <Link href="/catalogo" className="flex items-center justify-between px-5 py-3.5 font-semibold">Todos los productos <Icono nombre="derecha" className="size-4 text-suave" /></Link>
              {mostrarPrecios && <Link href="/ofertas" className="flex items-center justify-between px-5 py-3.5 font-semibold text-oferta">Ofertas <Icono nombre="derecha" className="size-4" /></Link>}
              <Link href="/novedades" className="flex items-center justify-between px-5 py-3.5 font-semibold">Novedades <Icono nombre="derecha" className="size-4 text-suave" /></Link>
              <div className="my-2 border-t border-linea" />
              {categorias.map((c) => (
                <div key={c.id} className="border-b border-fondo">
                  <button type="button" onClick={() => setExpandida(expandida === c.id ? null : c.id)} aria-expanded={expandida === c.id}
                    className="flex w-full items-center justify-between px-5 py-3.5 text-left font-semibold">
                    {c.name}<Icono nombre="abajo" className={`size-4 text-suave transition ${expandida === c.id ? 'rotate-180' : ''}`} />
                  </button>
                  {expandida === c.id && (
                    <div className="grid gap-0.5 pb-3 pl-5">
                      <Link href={`/categoria/${c.slug}`} className="px-3 py-2 text-sm font-semibold text-marca-700">Ver todo {c.name}</Link>
                      {c.hijos.map((h) => <Link key={h.id} href={`/categoria/${h.slug}`} className="px-3 py-2 text-sm text-texto">{h.name}</Link>)}
                    </div>
                  )}
                </div>
              ))}
              <div className="my-2 border-t border-linea" />
              <Link href="/cuenta" className="flex items-center gap-3 px-5 py-3 text-sm"><Icono nombre="usuario" className="size-5 text-suave" />Mi cuenta y pedidos</Link>
              <Link href="/favoritos" className="flex items-center gap-3 px-5 py-3 text-sm"><Icono nombre="corazon" className="size-5 text-suave" />Favoritos</Link>
              <Link href="/ayuda/como-comprar" className="flex items-center gap-3 px-5 py-3 text-sm"><Icono nombre="info" className="size-5 text-suave" />Cómo comprar</Link>
            </nav>
          </aside>
        </div>
      )}
    </>
  );
}
