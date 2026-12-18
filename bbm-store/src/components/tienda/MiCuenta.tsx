'use client';
import Link from 'next/link';
import { useEffect, useState } from 'react';
import { Icono } from '@/components/ui/Icono';
import { useCliente } from '@/lib/carrito';
import { useMontado } from '@/lib/useMontado';
import { fecha, pesos } from '@/lib/formato';

const NOMBRES: Record<string, string> = { nuevo: 'Nuevo', pendiente: 'Pendiente de confirmación', confirmado: 'Confirmado', preparando: 'Preparando', despachado: 'Despachado', entregado: 'Entregado', cancelado: 'Cancelado' };

export function MiCuenta() {
  const montado = useMontado();
  const { pedidos, datos, favoritos, olvidar } = useCliente();
  const [estados, setEstados] = useState<Record<string, string>>({});
  useEffect(() => {
    if (!montado || !pedidos.length) return;
    fetch('/api/pedido-estado', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ pedidos: pedidos.map(({ codigo, token }) => ({ codigo, token })) }) })
      .then((r) => r.json()).then((d) => setEstados(Object.fromEntries(d.pedidos.map((p: { codigo: string; estado: string }) => [p.codigo, p.estado])))).catch(() => {});
  }, [montado, pedidos]);
  if (!montado) return null;
  return (
    <div className="mt-8 grid gap-6 lg:grid-cols-[1fr_340px]">
      <section className="rounded-3xl ring-1 ring-linea">
        <h2 className="border-b border-linea px-5 py-4 font-semibold">Mis pedidos</h2>
        {pedidos.length === 0 ? (
          <div className="px-5 py-10 text-center text-sm text-texto">Todavía no hiciste pedidos desde este dispositivo. <Link href="/catalogo" className="font-semibold text-marca-700">Ver productos</Link></div>
        ) : (
          <ul className="divide-y divide-linea">
            {pedidos.map((p) => (
              <li key={p.codigo}>
                <Link href={`/pedido/${p.codigo}?t=${p.token}`} className="flex items-center gap-4 px-5 py-4 hover:bg-fondo">
                  <span className="min-w-0 flex-1"><b className="block text-sm font-semibold">{p.codigo}</b><span className="text-xs text-suave">{fecha(new Date(p.fecha))}{p.total > 0 ? ` · ${pesos(p.total)}` : ''}</span></span>
                  <span className="rounded-full bg-marca-50 px-2.5 py-1 text-xs font-semibold text-marca-700">{NOMBRES[estados[p.codigo]] ?? '…'}</span>
                  <Icono nombre="derecha" className="size-4 text-suave" />
                </Link>
              </li>
            ))}
          </ul>
        )}
      </section>
      <aside className="space-y-6">
        <section className="rounded-3xl bg-fondo p-5 text-sm">
          <h2 className="font-semibold">Mis datos de entrega</h2>
          {datos.nombre ? (
            <div className="mt-3 space-y-0.5 text-texto">
              <p className="font-medium text-tinta">{datos.nombre}</p><p>{datos.telefono}</p>
              <p>{[datos.direccion, datos.localidad, datos.provincia].filter(Boolean).join(', ')}</p>
            </div>
          ) : <p className="mt-2 text-texto">Se completan automáticamente en tu primera compra.</p>}
        </section>
        <Link href="/favoritos" className="flex items-center justify-between rounded-3xl bg-fondo p-5 text-sm font-semibold"><span className="flex items-center gap-2"><Icono nombre="corazon" />Favoritos ({favoritos.length})</span><Icono nombre="derecha" className="size-4" /></Link>
        {(pedidos.length > 0 || datos.nombre) && (
          <button type="button" onClick={() => { if (confirm('¿Borrar tus datos y el historial de pedidos de este dispositivo?')) olvidar(); }} className="text-xs font-medium text-suave underline">Borrar mis datos de este dispositivo</button>
        )}
      </aside>
    </div>
  );
}
