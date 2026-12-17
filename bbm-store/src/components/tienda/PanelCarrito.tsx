'use client';
import Link from 'next/link';
import { useEffect } from 'react';
import { usePathname } from 'next/navigation';
import { Icono } from '@/components/ui/Icono';
import { unidades, useCarrito } from '@/lib/carrito';
import { useCotizacion } from '@/lib/useCotizacion';
import { useMontado } from '@/lib/useMontado';
import { CampoCupon, LineaItem, Resumen } from './ContenidoCarrito';

export function PanelCarrito() {
  const montado = useMontado();
  const abierto = useCarrito((s) => s.abierto);
  const setAbierto = useCarrito((s) => s.setAbierto);
  const items = useCarrito((s) => s.items);
  const pendiente = useCarrito((s) => s.pendiente);
  const { datos } = useCotizacion(abierto);
  const ruta = usePathname();

  useEffect(() => { setAbierto(false); }, [ruta, setAbierto]);
  useEffect(() => {
    document.body.style.overflow = abierto ? 'hidden' : '';
    const esc = (e: KeyboardEvent) => e.key === 'Escape' && setAbierto(false);
    window.addEventListener('keydown', esc);
    return () => window.removeEventListener('keydown', esc);
  }, [abierto, setAbierto]);

  if (!montado || !abierto) return null;
  const hayProblemas = datos?.lineas.some((l) => !l.disponible);
  return (
    <div className="fixed inset-0 z-[70]" role="dialog" aria-modal="true" aria-label="Carrito">
      <div className="absolute inset-0 bg-tinta/40 backdrop-blur-[2px]" onClick={() => setAbierto(false)} />
      <aside className="absolute inset-y-0 right-0 flex w-full max-w-[440px] flex-col bg-white shadow-flotante animate-panel">
        <div className="flex items-center justify-between border-b border-linea px-5 py-4">
          <h2 className="font-display text-lg font-bold">Mi carrito <span className="text-sm font-medium text-suave">({unidades(items)})</span></h2>
          <button type="button" onClick={() => setAbierto(false)} className="rounded-xl p-2 hover:bg-fondo" aria-label="Cerrar carrito"><Icono nombre="x" /></button>
        </div>
        {pendiente && (
          <Link href={`/pedido/${pendiente.codigo}?t=${pendiente.token}`} className="mx-5 mt-4 flex items-center gap-3 rounded-xl bg-amber-50 p-3 text-[13px] text-amber-900 ring-1 ring-amber-200">
            <Icono nombre="whatsapp" className="size-5 shrink-0" />
            <span className="flex-1">Tenés el pedido <b>{pendiente.codigo}</b> preparado. ¿Ya lo enviaste por WhatsApp?</span>
            <Icono nombre="derecha" className="size-4" />
          </Link>
        )}
        {items.length === 0 ? (
          <div className="flex flex-1 flex-col items-center justify-center gap-4 p-8 text-center">
            <span className="grid size-20 place-items-center rounded-full bg-fondo text-suave"><Icono nombre="bolsa" className="size-9" /></span>
            <div><p className="font-display text-lg font-bold">Tu carrito está vacío</p><p className="mt-1 text-sm text-suave">Explorá el catálogo y agregá lo que te guste.</p></div>
            <Link href="/catalogo" className="btn-primario" onClick={() => setAbierto(false)}>Ver productos</Link>
          </div>
        ) : (
          <>
            <ul className="flex-1 divide-y divide-linea overflow-y-auto px-5">
              {items.map((l) => <LineaItem key={l.clave} l={l} cot={datos} />)}
            </ul>
            <div className="space-y-4 border-t border-linea bg-white px-5 pb-[calc(1.25rem+env(safe-area-inset-bottom))] pt-4">
              <CampoCupon />
              <Resumen cot={datos} />
              {hayProblemas && <p className="text-[13px] font-medium text-oferta">Ajustá los productos marcados para poder continuar.</p>}
              <div className="grid gap-2">
                <Link href="/checkout" aria-disabled={hayProblemas} onClick={(e) => { if (hayProblemas) e.preventDefault(); }}
                  className={`btn-primario h-[52px] text-[15px] ${hayProblemas ? 'pointer-events-none opacity-50' : ''}`}>Finalizar compra</Link>
                <Link href="/carrito" className="text-center text-[13px] font-semibold text-texto underline-offset-4 hover:underline">Ver carrito completo</Link>
              </div>
            </div>
          </>
        )}
      </aside>
    </div>
  );
}
