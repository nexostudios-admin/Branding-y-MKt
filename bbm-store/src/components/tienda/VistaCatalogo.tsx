import Link from 'next/link';
import { Suspense } from 'react';
import { Icono } from '@/components/ui/Icono';
import { facetas, listarProductos, type Filtros } from '@/lib/servidor/catalogo';
import { leerAjustes } from '@/lib/servidor/ajustes';
import { conParametro, leerFiltros, type Params } from '@/lib/parametros';
import { GrillaProductos } from './TarjetaProducto';
import { Filtros as PanelFiltros, OrdenSelect } from './Filtros';

export type Miga = { nombre: string; href?: string };

export async function VistaCatalogo({ base, sp, fijos, titulo, descripcion, migas, subcategorias }: {
  base: string; sp: Params; fijos: Filtros; titulo: string; descripcion?: string | null; migas: Miga[];
  subcategorias: { nombre: string; href: string; activa: boolean }[];
}) {
  const f = { ...leerFiltros(sp), ...fijos };
  const [res, fac, ajustes] = await Promise.all([listarProductos(f), facetas(f), leerAjustes()]);
  const sitio = process.env.NEXT_PUBLIC_SITE_URL || 'http://localhost:3000';
  const jsonMigas = {
    '@context': 'https://schema.org', '@type': 'BreadcrumbList',
    itemListElement: [{ nombre: 'Inicio', href: '/' }, ...migas].map((m, i) => ({ '@type': 'ListItem', position: i + 1, name: m.nombre, ...(m.href ? { item: sitio + m.href } : {}) })),
  };
  const desde = (res.pagina - 1) * res.porPagina + 1;
  return (
    <div className="contenedor pt-5 sm:pt-8">
      <nav aria-label="Ruta" className="flex flex-wrap items-center gap-1.5 text-[13px] text-suave">
        <Link href="/" className="hover:text-tinta">Inicio</Link>
        {migas.map((m) => (
          <span key={m.nombre} className="flex items-center gap-1.5"><Icono nombre="derecha" className="size-3.5" />{m.href ? <Link href={m.href} className="hover:text-tinta">{m.nombre}</Link> : <span className="text-tinta">{m.nombre}</span>}</span>
        ))}
      </nav>
      <header className="mt-4 sm:mt-6">
        <h1 className="font-display text-[28px] font-extrabold tracking-tight sm:text-4xl">{titulo}</h1>
        {descripcion && <p className="mt-2 max-w-2xl text-texto">{descripcion}</p>}
      </header>
      {subcategorias.length > 0 && (
        <div className="sin-barra -mx-4 mt-5 flex gap-2 overflow-x-auto px-4 lg:hidden">
          {subcategorias.map((s) => <Link key={s.href} href={s.href} className={s.activa ? 'chip chip-activo shrink-0' : 'chip shrink-0'}>{s.nombre}</Link>)}
        </div>
      )}
      <div className="mt-6 grid gap-8 lg:mt-8 lg:grid-cols-[240px_1fr]">
        <Suspense><PanelFiltros subcategorias={subcategorias} atributos={fac.atributos} precioMin={fac.precioMin} precioMax={fac.precioMax} total={res.total} /></Suspense>
        <div className="max-lg:-mt-[72px]">
          <div className="mb-5 flex items-center justify-end gap-3 lg:justify-between">
            <p className="hidden text-sm text-suave lg:block">{res.total === 0 ? 'Sin resultados' : `${res.total} ${res.total === 1 ? 'producto' : 'productos'}`}</p>
            <Suspense><OrdenSelect /></Suspense>
          </div>
          {res.items.length === 0 ? (
            <div className="rounded-3xl bg-fondo px-6 py-16 text-center">
              <Icono nombre="lupa" className="mx-auto size-10 text-suave" />
              <p className="mt-4 font-display text-xl font-bold">No encontramos productos</p>
              <p className="mt-1 text-sm text-texto">{f.q ? `No hay resultados para “${f.q}”. Probá con otra palabra o revisá la ortografía.` : 'Probá quitando algunos filtros.'}</p>
              <Link href={base} className="btn-secundario mt-6">Quitar filtros</Link>
            </div>
          ) : (
            <>
              <GrillaProductos items={res.items} umbral={ajustes.umbralStockBajo} prioridad={4} />
              {res.paginas > 1 && (
                <nav aria-label="Paginación" className="mt-12 flex flex-col items-center gap-4">
                  <p className="text-[13px] text-suave">Mostrando {desde}–{desde + res.items.length - 1} de {res.total}</p>
                  <div className="flex items-center gap-1.5">
                    {res.pagina > 1 && <Link href={conParametro(base, sp, { pagina: String(res.pagina - 1) })} rel="prev" className="grid size-10 place-items-center rounded-xl ring-1 ring-linea hover:bg-fondo" aria-label="Página anterior"><Icono nombre="izquierda" className="size-4" /></Link>}
                    {Array.from({ length: res.paginas }, (_, i) => i + 1).filter((n) => n === 1 || n === res.paginas || Math.abs(n - res.pagina) <= 1).map((n, i, arr) => (
                      <span key={n} className="flex items-center gap-1.5">
                        {i > 0 && n - arr[i - 1] > 1 && <span className="px-1 text-suave">…</span>}
                        <Link href={conParametro(base, sp, { pagina: n === 1 ? null : String(n) })} aria-current={n === res.pagina ? 'page' : undefined}
                          className={`grid size-10 place-items-center rounded-xl text-sm font-semibold ${n === res.pagina ? 'bg-marca-600 text-white' : 'ring-1 ring-linea hover:bg-fondo'}`}>{n}</Link>
                      </span>
                    ))}
                    {res.pagina < res.paginas && <Link href={conParametro(base, sp, { pagina: String(res.pagina + 1) })} rel="next" className="grid size-10 place-items-center rounded-xl ring-1 ring-linea hover:bg-fondo" aria-label="Página siguiente"><Icono nombre="derecha" className="size-4" /></Link>}
                  </div>
                </nav>
              )}
            </>
          )}
        </div>
      </div>
      <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonMigas) }} />
    </div>
  );
}
