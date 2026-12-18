import Link from 'next/link';
import { Suspense } from 'react';
import { Icono } from '@/components/ui/Icono';
import type { CategoriaNodo } from '@/lib/servidor/catalogo';
import type { Ajustes } from '@/lib/ajustes';
import { Logo } from './Logo';
import { Buscador } from './Buscador';
import { BotonCarrito, EnlaceFavoritos } from './AccionesCabecera';
import { MenuMovil } from './MenuMovil';

export function BarraSuperior({ mensajes }: { mensajes: string[] }) {
  if (!mensajes.length) return null;
  return (
    <div className="bg-marca-900 text-white">
      <div className="contenedor flex h-9 items-center justify-center gap-10 overflow-hidden text-[12px] font-medium tracking-wide">
        {mensajes.map((m, i) => <span key={i} className={i > 0 ? 'hidden md:inline' : ''}>{m}</span>)}
      </div>
    </div>
  );
}

export function Cabecera({ categorias, ajustes }: { categorias: CategoriaNodo[]; ajustes: Ajustes }) {
  const cats = categorias.map((c) => ({ id: c.id, name: c.name, slug: c.slug, hijos: c.hijos.map((h) => ({ id: h.id, name: h.name, slug: h.slug })) }));
  return (
    <>
      <BarraSuperior mensajes={ajustes.mensajesBarra} />
      <header className="sticky top-0 z-40 border-b border-linea bg-white/95 backdrop-blur-md">
        <div className="contenedor flex h-16 items-center gap-2 sm:h-[76px] lg:gap-8">
          <MenuMovil categorias={cats} />
          <Logo className="max-lg:mx-auto" />
          <Suspense fallback={<div className="hidden h-12 flex-1 rounded-xl bg-fondo lg:block" />}>
            <Buscador className="hidden max-w-2xl flex-1 lg:block" />
          </Suspense>
          <div className="flex items-center gap-1 lg:ml-auto">
            <Link href="/cuenta" className="hidden items-center gap-2.5 rounded-xl p-2 hover:bg-fondo lg:flex" aria-label="Mi cuenta">
              <Icono nombre="usuario" className="size-6" />
              <span className="hidden text-left text-[13px] leading-tight xl:block"><b className="block font-semibold">Mi cuenta</b><span className="text-suave">Pedidos y datos</span></span>
            </Link>
            <span className="hidden lg:block"><EnlaceFavoritos /></span>
            <BotonCarrito conTexto />
          </div>
        </div>
        <div className="contenedor pb-3 lg:hidden">
          <Suspense fallback={<div className="h-11 rounded-xl bg-fondo" />}><Buscador /></Suspense>
        </div>
        <nav aria-label="Categorías" className="hidden border-t border-linea lg:block">
          <div className="contenedor flex h-12 items-stretch gap-1 text-[13px] font-semibold">
            <Link href="/catalogo" className="mr-3 flex items-center gap-2 rounded-lg px-1 text-marca-700"><Icono nombre="grilla" className="size-[18px]" />Todos los productos</Link>
            {categorias.map((c) => (
              <div key={c.id} className="group relative flex">
                <Link href={`/categoria/${c.slug}`} className="flex items-center gap-1 border-b-2 border-transparent px-3.5 uppercase tracking-wide text-tinta transition group-hover:border-marca-600 group-hover:text-marca-700">
                  {c.name}{c.hijos.length > 0 && <Icono nombre="abajo" className="size-3.5 opacity-50" />}
                </Link>
                {c.hijos.length > 0 && (
                  <div className="invisible absolute left-0 top-full z-50 w-[520px] translate-y-1 rounded-b-2xl bg-white p-6 opacity-0 shadow-flotante ring-1 ring-linea transition group-hover:visible group-hover:translate-y-0 group-hover:opacity-100 group-focus-within:visible group-focus-within:opacity-100">
                    <p className="font-display text-lg font-bold">{c.name}</p>
                    {c.description && <p className="mt-1 text-[13px] font-normal text-suave">{c.description}</p>}
                    <ul className="mt-4 grid grid-cols-2 gap-x-6 gap-y-1">
                      {c.hijos.map((h) => <li key={h.id}><Link href={`/categoria/${h.slug}`} className="block rounded-md py-1.5 text-[14px] font-medium text-texto hover:text-marca-700">{h.name}</Link></li>)}
                    </ul>
                    <Link href={`/categoria/${c.slug}`} className="mt-4 inline-flex items-center gap-1 text-[13px] text-marca-700">Ver todo {c.name}<Icono nombre="derecha" className="size-4" /></Link>
                  </div>
                )}
              </div>
            ))}
            {ajustes.mostrarPrecios && <Link href="/ofertas" className="flex items-center border-b-2 border-transparent px-3.5 uppercase tracking-wide text-oferta hover:border-oferta">Ofertas</Link>}
            <Link href="/novedades" className="flex items-center border-b-2 border-transparent px-3.5 uppercase tracking-wide hover:border-marca-600 hover:text-marca-700">Novedades</Link>
          </div>
        </nav>
      </header>
    </>
  );
}
