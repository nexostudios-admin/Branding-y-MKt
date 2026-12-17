'use client';
import Link from 'next/link';
import { Icono } from '@/components/ui/Icono';
import { unidades, useCarrito, useCliente } from '@/lib/carrito';
import { useMontado } from '@/lib/useMontado';

function Burbuja({ n, clara }: { n: number; clara?: boolean }) {
  if (!n) return null;
  return <span className={`absolute -right-2 -top-1.5 grid h-[18px] min-w-[18px] place-items-center rounded-full px-1 text-[10.5px] font-bold ${clara ? 'bg-white text-marca-700' : 'bg-marca-600 text-white'}`}>{n > 99 ? '99+' : n}</span>;
}

export function BotonCarrito({ conTexto }: { conTexto?: boolean }) {
  const montado = useMontado();
  const items = useCarrito((s) => s.items);
  const abrir = useCarrito((s) => s.setAbierto);
  const n = montado ? unidades(items) : 0;
  return (
    <button type="button" onClick={() => abrir(true)} className="relative flex items-center gap-2.5 rounded-xl p-2 text-tinta hover:bg-fondo" aria-label={`Abrir carrito (${n} productos)`}>
      <span className="relative"><Icono nombre="bolsa" className="size-6" /><Burbuja n={n} /></span>
      {conTexto && <span className="hidden text-left text-[13px] leading-tight xl:block"><b className="block font-semibold">Carrito</b><span className="text-suave">{n} {n === 1 ? 'producto' : 'productos'}</span></span>}
    </button>
  );
}

export function EnlaceFavoritos() {
  const montado = useMontado();
  const n = useCliente((s) => s.favoritos.length);
  return (
    <Link href="/favoritos" className="relative rounded-xl p-2 text-tinta hover:bg-fondo" aria-label="Favoritos">
      <span className="relative block"><Icono nombre="corazon" className="size-6" /><Burbuja n={montado ? n : 0} /></span>
    </Link>
  );
}

export function NavegacionMovil() {
  const montado = useMontado();
  const items = useCarrito((s) => s.items);
  const abrir = useCarrito((s) => s.setAbierto);
  const favs = useCliente((s) => s.favoritos.length);
  const n = montado ? unidades(items) : 0;
  const cls = 'flex flex-col items-center gap-1 pt-2 pb-1 text-[10.5px] font-medium text-texto';
  return (
    <nav aria-label="Navegación principal" className="fixed inset-x-0 bottom-0 z-40 grid grid-cols-5 border-t border-linea bg-white/95 pb-[env(safe-area-inset-bottom)] backdrop-blur md:hidden">
      <Link href="/" className={cls}><Icono nombre="casa" className="size-[22px]" />Inicio</Link>
      <Link href="/catalogo" className={cls}><Icono nombre="grilla" className="size-[22px]" />Catálogo</Link>
      <Link href="/favoritos" className={cls}><span className="relative"><Icono nombre="corazon" className="size-[22px]" /><Burbuja n={montado ? favs : 0} /></span>Favoritos</Link>
      <button type="button" onClick={() => abrir(true)} className={cls}><span className="relative"><Icono nombre="bolsa" className="size-[22px]" /><Burbuja n={n} /></span>Carrito</button>
      <Link href="/cuenta" className={cls}><Icono nombre="usuario" className="size-[22px]" />Mi cuenta</Link>
    </nav>
  );
}
