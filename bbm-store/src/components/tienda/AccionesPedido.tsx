'use client';
import Link from 'next/link';
import { useState } from 'react';
import { Icono } from '@/components/ui/Icono';
import { useCarrito } from '@/lib/carrito';
import { useMontado } from '@/lib/useMontado';

export function AccionesPedido({ codigo, token, url, mensaje, numero, abierto }: { codigo: string; token: string; url: string; mensaje: string; numero: string; abierto: boolean }) {
  const montado = useMontado();
  const pendiente = useCarrito((s) => s.pendiente);
  const vaciar = useCarrito((s) => s.vaciar);
  const setPendiente = useCarrito((s) => s.setPendiente);
  const [estado, setEstado] = useState<'pregunta' | 'enviado' | 'ayuda'>('pregunta');
  const [copiado, setCopiado] = useState(false);
  const esteCarrito = montado && pendiente?.codigo === codigo;

  const marcar = () => fetch(`/api/pedidos/${codigo}/whatsapp`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ token }), keepalive: true }).catch(() => {});
  const copiar = async () => { try { await navigator.clipboard.writeText(mensaje); setCopiado(true); setTimeout(() => setCopiado(false), 2500); } catch { /* sin permiso */ } };

  if (estado === 'enviado' || (montado && !esteCarrito && !abierto)) {
    return (
      <div className="rounded-3xl bg-emerald-50 p-6 text-emerald-900 ring-1 ring-emerald-200">
        <p className="flex items-center gap-2 font-semibold"><Icono nombre="check" className="size-5" grosor={2.4} />{estado === 'enviado' ? '¡Gracias! Vamos a revisar tu pedido.' : 'Este pedido ya fue generado.'}</p>
        <p className="mt-1.5 text-sm">Te respondemos por WhatsApp para confirmar disponibilidad, pago y entrega. Podés volver a esta página para ver el estado.</p>
        <div className="mt-4 flex flex-wrap gap-3">
          <a href={url} onClick={marcar} target="_blank" rel="noopener noreferrer" className="btn h-11 bg-white text-emerald-800 ring-1 ring-emerald-200">Abrir el chat otra vez</a>
          <Link href="/" className="btn h-11 text-emerald-800">Volver a la tienda</Link>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      <a href={url} onClick={marcar} target="_blank" rel="noopener noreferrer" className="btn-whatsapp h-14 w-full text-[15px] uppercase">
        <Icono nombre="whatsapp" className="size-6" />{abierto ? 'Abrir WhatsApp de nuevo' : 'Abrir WhatsApp y enviar pedido'}
      </a>
      <div className="rounded-3xl bg-fondo p-5">
        {estado === 'pregunta' ? (
          <>
            <p className="font-semibold">¿Pudiste enviar el mensaje en WhatsApp?</p>
            <p className="mt-1 text-sm text-texto">Tu carrito queda guardado hasta que nos confirmes que el mensaje salió.</p>
            <div className="mt-4 grid gap-2 sm:grid-cols-2">
              <button type="button" onClick={() => { marcar(); if (esteCarrito) vaciar(); else setPendiente(null); setEstado('enviado'); }} className="btn-primario h-11">Sí, ya lo envié</button>
              <button type="button" onClick={() => setEstado('ayuda')} className="btn-secundario h-11">No se abrió WhatsApp</button>
            </div>
          </>
        ) : (
          <div className="space-y-3 text-sm text-texto">
            <p className="font-semibold text-tinta">Podés enviarlo manualmente:</p>
            <ol className="list-decimal space-y-1 pl-5">
              <li>Copiá el mensaje del pedido.</li>
              <li>Abrí WhatsApp y escribinos al <b className="text-tinta">+{numero}</b>.</li>
              <li>Pegá el mensaje y envialo.</li>
            </ol>
            <div className="flex flex-wrap gap-2 pt-1">
              <button type="button" onClick={copiar} className="btn-oscuro h-11"><Icono nombre="copiar" />{copiado ? '¡Copiado!' : 'Copiar mensaje'}</button>
              <a href={`https://web.whatsapp.com/send?phone=${numero}&text=${encodeURIComponent(mensaje)}`} target="_blank" rel="noopener noreferrer" onClick={marcar} className="btn-secundario h-11">Usar WhatsApp Web</a>
              <button type="button" onClick={() => setEstado('pregunta')} className="btn h-11 text-texto">Volver</button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
