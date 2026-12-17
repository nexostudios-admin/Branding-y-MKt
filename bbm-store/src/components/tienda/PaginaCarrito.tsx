'use client';
import Link from 'next/link';
import { Icono } from '@/components/ui/Icono';
import { unidades, useCarrito } from '@/lib/carrito';
import { useCotizacion } from '@/lib/useCotizacion';
import { useMontado } from '@/lib/useMontado';
import { CampoCupon, LineaItem, Resumen } from './ContenidoCarrito';

export function PaginaCarrito() {
  const montado = useMontado();
  const items = useCarrito((s) => s.items);
  const vaciar = useCarrito((s) => s.vaciar);
  const { datos } = useCotizacion(true);
  if (!montado) return <div className="contenedor min-h-[50vh] pt-10" />;
  const problemas = datos?.lineas.some((l) => !l.disponible);
  return (
    <div className="contenedor pt-6 sm:pt-10">
      <h1 className="font-display text-[28px] font-extrabold tracking-tight sm:text-4xl">Mi carrito</h1>
      {items.length === 0 ? (
        <div className="mt-8 rounded-3xl bg-fondo px-6 py-16 text-center">
          <Icono nombre="bolsa" className="mx-auto size-12 text-suave" />
          <p className="mt-4 font-display text-xl font-bold">Tu carrito está vacío</p>
          <Link href="/catalogo" className="btn-primario mt-6">Explorar productos</Link>
        </div>
      ) : (
        <div className="mt-8 grid gap-8 lg:grid-cols-[1fr_400px] lg:gap-12">
          <div>
            <div className="flex items-center justify-between border-b border-linea pb-3 text-sm text-suave">
              <span>{unidades(items)} {unidades(items) === 1 ? 'producto' : 'productos'}</span>
              <button type="button" onClick={() => { if (confirm('¿Vaciar el carrito?')) vaciar(); }} className="font-medium hover:text-oferta">Vaciar carrito</button>
            </div>
            <ul className="divide-y divide-linea">{items.map((l) => <LineaItem key={l.clave} l={l} cot={datos} />)}</ul>
            <Link href="/catalogo" className="mt-6 inline-flex items-center gap-1.5 text-sm font-semibold text-marca-700"><Icono nombre="izquierda" className="size-4" />Seguir comprando</Link>
          </div>
          <aside className="h-fit space-y-5 rounded-3xl bg-fondo p-6 lg:sticky lg:top-[150px]">
            <h2 className="font-display text-lg font-bold">Resumen</h2>
            <CampoCupon />
            <Resumen cot={datos} />
            {problemas && <p className="text-[13px] font-medium text-oferta">Ajustá los productos marcados para continuar.</p>}
            <Link href="/checkout" aria-disabled={problemas} className={`btn-primario h-[52px] w-full text-[15px] uppercase ${problemas ? 'pointer-events-none opacity-50' : ''}`}>Finalizar compra</Link>
            <p className="flex items-start gap-2 text-xs text-suave"><Icono nombre="whatsapp" className="size-4 shrink-0 text-whatsapp" />No pagás ahora: confirmás tu pedido por WhatsApp y coordinamos el pago y la entrega.</p>
          </aside>
        </div>
      )}
    </div>
  );
}
