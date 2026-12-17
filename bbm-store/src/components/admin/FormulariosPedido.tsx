'use client';
import { useActionState } from 'react';
import { actualizarDatosPedido, actualizarEstado } from '@/lib/servidor/acciones/pedidos';
import type { Order } from '@/db/schema';

const ESTADOS = [['nuevo', 'Nuevo'], ['pendiente', 'Pendiente de confirmación'], ['confirmado', 'Confirmado'], ['preparando', 'Preparando'], ['despachado', 'Despachado'], ['entregado', 'Entregado'], ['cancelado', 'Cancelado']];

function Aviso({ e }: { e: { ok?: boolean; error?: string } }) {
  if (e.error) return <p role="alert" className="text-[13px] font-medium text-oferta">{e.error}</p>;
  if (e.ok) return <p role="status" className="text-[13px] font-medium text-emerald-700">Cambios guardados.</p>;
  return null;
}

export function FormEstado({ id, estado }: { id: number; estado: string }) {
  const [e, accion, pend] = useActionState(actualizarEstado, {});
  return (
    <form action={accion} className="space-y-3 p-5">
      <input type="hidden" name="id" value={id} />
      <label className="etiqueta-campo" htmlFor="estado">Nuevo estado</label>
      <select id="estado" name="estado" defaultValue={estado} className="campo h-11">{ESTADOS.map(([v, t]) => <option key={v} value={v}>{t}</option>)}</select>
      <textarea name="nota" rows={2} maxLength={500} placeholder="Nota interna del cambio (opcional)" className="campo h-auto py-2.5" />
      <p className="text-xs text-suave">El stock se descuenta al pasar a “Confirmado” y se repone si un pedido confirmado se cancela.</p>
      <Aviso e={e} />
      <button className="btn-primario h-11 w-full" disabled={pend}>{pend ? 'Guardando…' : 'Actualizar estado'}</button>
    </form>
  );
}

export function FormDatos({ p }: { p: Order }) {
  const [e, accion, pend] = useActionState(actualizarDatosPedido, {});
  return (
    <form action={accion} className="grid gap-3 p-5 sm:grid-cols-2">
      <input type="hidden" name="id" value={p.id} />
      <label className="text-[13px] font-semibold text-texto">Costo de envío (vacío = a confirmar)<input name="shippingCost" defaultValue={p.shippingCost ?? ''} inputMode="numeric" pattern="\d*" className="campo mt-1.5 h-10" /></label>
      <label className="text-[13px] font-semibold text-texto">Forma de pago acordada<input name="paymentMethod" defaultValue={p.paymentMethod ?? ''} className="campo mt-1.5 h-10" /></label>
      <label className="text-[13px] font-semibold text-texto">Estado del pago
        <select name="paymentStatus" defaultValue={p.paymentStatus} className="campo mt-1.5 h-10"><option value="pendiente">Pendiente</option><option value="pagado">Pagado</option><option value="reembolsado">Reembolsado</option></select>
      </label>
      <label className="text-[13px] font-semibold text-texto">Transporte / operador<input name="shippingProvider" defaultValue={p.shippingProvider ?? ''} className="campo mt-1.5 h-10" /></label>
      <label className="text-[13px] font-semibold text-texto">Código de seguimiento<input name="trackingCode" defaultValue={p.trackingCode ?? ''} className="campo mt-1.5 h-10" /></label>
      <label className="text-[13px] font-semibold text-texto">Enlace de seguimiento<input name="trackingUrl" type="url" defaultValue={p.trackingUrl ?? ''} className="campo mt-1.5 h-10" /></label>
      <label className="text-[13px] font-semibold text-texto sm:col-span-2">Notas internas (no las ve el cliente)<textarea name="internalNotes" defaultValue={p.internalNotes ?? ''} rows={3} className="campo mt-1.5 h-auto py-2.5" /></label>
      <div className="flex items-center gap-3 sm:col-span-2"><button className="btn-oscuro h-10" disabled={pend}>{pend ? 'Guardando…' : 'Guardar datos'}</button><Aviso e={e} /></div>
    </form>
  );
}
