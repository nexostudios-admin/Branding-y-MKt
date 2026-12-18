'use client';
import Link from 'next/link';
import Image from 'next/image';
import { useState } from 'react';
import { clsx } from 'clsx';
import { Icono } from '@/components/ui/Icono';
import { useCarrito, type LineaCarrito } from '@/lib/carrito';
import { pesos } from '@/lib/formato';
import type { Cotizacion } from '@/lib/useCotizacion';
import { useMostrarPrecios } from '@/components/tienda/ModoPrecios';
import { precioVisible } from '@/lib/ajustes';

export function Cantidad({ valor, max, onChange, chico }: { valor: number; max: number | null; onChange: (n: number) => void; chico?: boolean }) {
  const tope = Math.min(99, max ?? 99);
  return (
    <div className={clsx('inline-flex items-center rounded-xl ring-1 ring-linea', chico ? 'h-9' : 'h-12')}>
      <button type="button" onClick={() => onChange(valor - 1)} disabled={valor <= 1} className={clsx('grid h-full place-items-center text-tinta disabled:opacity-30', chico ? 'w-8' : 'w-11')} aria-label="Restar uno"><Icono nombre="menos" className="size-4" grosor={2.2} /></button>
      <span className={clsx('text-center font-semibold tabular-nums', chico ? 'w-6 text-sm' : 'w-8')} aria-live="polite">{valor}</span>
      <button type="button" onClick={() => onChange(valor + 1)} disabled={valor >= tope} className={clsx('grid h-full place-items-center text-tinta disabled:opacity-30', chico ? 'w-8' : 'w-11')} aria-label="Sumar uno"><Icono nombre="mas" className="size-4" grosor={2.2} /></button>
    </div>
  );
}

export function LineaItem({ l, cot }: { l: LineaCarrito; cot: Cotizacion | null }) {
  const { cantidad, quitar, cambiarVariante, setAbierto } = useCarrito.getState();
  const mostrarPrecios = useMostrarPrecios();
  const info = cot?.lineas.find((x) => x.productId === l.productId && x.variantId === l.variantId);
  const variantes = cot?.variantes[l.productId] ?? [];
  const precioBase = l.precio;
  return (
    <li className="flex gap-3.5 py-4">
      <Link href={`/producto/${l.slug}`} onClick={() => setAbierto(false)} className="relative size-[88px] shrink-0 overflow-hidden rounded-xl bg-fondo">
        {l.imagen ? <Image src={l.imagen} alt={l.nombre} fill sizes="88px" className="object-cover" /> : <Image src="/marca/isotipo-azul.png" alt="" width={30} height={36} className="absolute inset-0 m-auto w-6 opacity-20" />}
      </Link>
      <div className="min-w-0 flex-1">
        <div className="flex items-start gap-2">
          <Link href={`/producto/${l.slug}`} onClick={() => setAbierto(false)} className="line-clamp-2 flex-1 text-sm font-medium leading-snug hover:text-marca-700">{l.nombre}</Link>
          <button type="button" onClick={() => quitar(l.clave)} className="-mr-1 -mt-1 rounded-lg p-1.5 text-suave hover:bg-fondo hover:text-oferta" aria-label={`Quitar ${l.nombre}`}><Icono nombre="tacho" className="size-[18px]" /></button>
        </div>
        {variantes.length > 0 ? (
          <select
            value={l.variantId ?? ''} aria-label="Cambiar variante"
            onChange={(e) => {
              const v = variantes.find((x) => x.id === Number(e.target.value));
              if (v) cambiarVariante(l.clave, { variantId: v.id, variante: v.titulo, precio: v.precio || precioBase, precioAnterior: v.precioAnterior, stock: v.stock });
            }}
            className="mt-1.5 h-8 max-w-full rounded-lg border border-linea bg-white pl-2 pr-7 text-[13px] text-texto"
          >
            {variantes.map((v) => <option key={v.id} value={v.id} disabled={v.stock <= 0 && v.id !== l.variantId}>{v.titulo}{v.stock <= 0 ? ' (sin stock)' : ''}</option>)}
          </select>
        ) : l.variante ? <p className="mt-1 text-[13px] text-suave">{l.variante}</p> : null}
        <div className="mt-2.5 flex items-end justify-between gap-2">
          <Cantidad chico valor={l.cantidad} max={l.stock} onChange={(n) => cantidad(l.clave, n)} />
          {precioVisible(mostrarPrecios, l.precio) && (
            <div className="text-right">
              <p className="text-[12px] text-suave">{pesos(l.precio)} c/u</p>
              <p className="font-semibold">{pesos(l.precio * l.cantidad)}</p>
            </div>
          )}
        </div>
        {info && !info.disponible && <p className="mt-2 flex items-center gap-1.5 rounded-lg bg-red-50 px-2.5 py-1.5 text-[12px] font-medium text-oferta"><Icono nombre="alerta" className="size-4" />{info.mensaje}</p>}
      </div>
    </li>
  );
}

export function CampoCupon() {
  const cupon = useCarrito((s) => s.cupon);
  const setCupon = useCarrito((s) => s.setCupon);
  const [valor, setValor] = useState('');
  const [abierto, setAbierto] = useState(false);
  const mostrarPrecios = useMostrarPrecios();
  if (cupon || !mostrarPrecios) return null;
  if (!abierto) return <button type="button" onClick={() => setAbierto(true)} className="flex items-center gap-1.5 text-[13px] font-semibold text-marca-700"><Icono nombre="etiqueta" className="size-4" />¿Tenés un cupón de descuento?</button>;
  return (
    <form onSubmit={(e) => { e.preventDefault(); if (valor.trim()) setCupon(valor.trim().toUpperCase()); }} className="flex gap-2">
      <input value={valor} onChange={(e) => setValor(e.target.value)} placeholder="Código del cupón" aria-label="Código del cupón" className="campo h-10 uppercase" autoFocus />
      <button className="btn-oscuro h-10 px-4">Aplicar</button>
    </form>
  );
}

export function Resumen({ cot, envio }: { cot: Cotizacion | null; envio?: { texto: string; monto: number | null } }) {
  const items = useCarrito((s) => s.items);
  const setCupon = useCarrito((s) => s.setCupon);
  const subtotal = cot?.subtotal ?? items.reduce((s, i) => s + i.precio * i.cantidad, 0);
  const ahorro = cot?.ahorro ?? items.reduce((s, i) => s + (i.precioAnterior ? (i.precioAnterior - i.precio) * i.cantidad : 0), 0);
  const desc = cot?.cupon && !cot.cupon.error ? cot.cupon.descuento : 0;
  const total = subtotal - desc + (envio?.monto ?? 0);
  const mostrarPrecios = useMostrarPrecios();
  if (!mostrarPrecios || items.some((i) => !(i.precio > 0))) {
    const unidades = items.reduce((s, i) => s + i.cantidad, 0);
    return (
      <div className="space-y-2 text-sm">
        <div className="flex justify-between text-texto"><span>Productos</span><span className="tabular-nums">{unidades} {unidades === 1 ? 'unidad' : 'unidades'}</span></div>
        {envio && <div className="flex justify-between text-texto"><span>Entrega</span><span>{envio.texto}</span></div>}
        <p className="rounded-xl bg-marca-50 px-3 py-2.5 text-[13px] text-marca-800">Te confirmamos precios, disponibilidad y total por WhatsApp antes de cerrar la compra.</p>
      </div>
    );
  }
  return (
    <div className="space-y-2 text-sm">
      {cot?.cupon && (
        <div className={clsx('flex items-center justify-between gap-2 rounded-xl px-3 py-2 text-[13px]', cot.cupon.error ? 'bg-red-50 text-oferta' : 'bg-emerald-50 text-emerald-800')}>
          <span className="flex items-center gap-1.5"><Icono nombre="etiqueta" className="size-4" /><b>{cot.cupon.codigo}</b>{cot.cupon.error ? ` · ${cot.cupon.error}` : cot.cupon.descripcion ? ` · ${cot.cupon.descripcion}` : ' aplicado'}</span>
          <button type="button" onClick={() => setCupon(null)} className="font-semibold underline">Quitar</button>
        </div>
      )}
      <div className="flex justify-between text-texto"><span>Subtotal</span><span className="tabular-nums">{pesos(subtotal)}</span></div>
      {ahorro > 0 && <div className="flex justify-between text-emerald-700"><span>Ahorro en ofertas (incluido)</span><span className="tabular-nums">{pesos(ahorro)}</span></div>}
      <div className="flex justify-between text-texto"><span>Descuentos</span><span className="tabular-nums">{desc ? `-${pesos(desc)}` : '$0'}</span></div>
      {envio && <div className="flex justify-between text-texto"><span>Envío</span><span>{envio.texto}</span></div>}
      <div className="flex items-baseline justify-between border-t border-linea pt-3">
        <span className="font-semibold">Total estimado</span>
        <span className="text-xl font-bold tabular-nums text-tinta">{pesos(total)}{envio && envio.monto == null ? <span className="text-xs font-medium text-suave"> + envío</span> : null}</span>
      </div>
    </div>
  );
}
