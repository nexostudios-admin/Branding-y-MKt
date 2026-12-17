'use client';
import { useActionState, useEffect, useState, useTransition } from 'react';
import { useRouter } from 'next/navigation';
import { Icono } from '@/components/ui/Icono';

type Res = { ok?: boolean; error?: string };

/** Botón que abre un formulario en un diálogo y lo envía a una server action. */
export function FormModal({ boton, titulo, accion, children, claseBoton = 'btn-primario h-10' }: {
  boton: React.ReactNode; titulo: string; accion: (prev: Res, f: FormData) => Promise<Res>; children: React.ReactNode; claseBoton?: string;
}) {
  const [abierto, setAbierto] = useState(false);
  const [estado, enviar, pendiente] = useActionState(accion, {});
  const router = useRouter();
  const [vuelta, setVuelta] = useState(0);
  useEffect(() => { if (estado.ok) { setAbierto(false); router.refresh(); } }, [estado, router]);
  return (
    <>
      <button type="button" onClick={() => { setVuelta((v) => v + 1); setAbierto(true); }} className={claseBoton}>{boton}</button>
      {abierto && (
        <div className="fixed inset-0 z-50 grid place-items-end sm:place-items-center" role="dialog" aria-modal="true" aria-label={titulo}>
          <div className="absolute inset-0 bg-tinta/40" onClick={() => setAbierto(false)} />
          <form key={vuelta} action={enviar} className="relative flex max-h-[92dvh] w-full flex-col rounded-t-3xl bg-white shadow-flotante sm:max-w-xl sm:rounded-3xl">
            <div className="flex items-center justify-between border-b border-linea px-6 py-4"><h2 className="font-display text-lg font-bold">{titulo}</h2><button type="button" onClick={() => setAbierto(false)} className="rounded-xl p-2 hover:bg-fondo" aria-label="Cerrar"><Icono nombre="x" /></button></div>
            <div className="grid flex-1 gap-4 overflow-y-auto px-6 py-5">{children}</div>
            <div className="flex items-center justify-end gap-3 border-t border-linea px-6 py-4">
              {estado.error && <p role="alert" className="mr-auto text-sm font-medium text-oferta">{estado.error}</p>}
              <button type="button" onClick={() => setAbierto(false)} className="btn-secundario h-10">Cancelar</button>
              <button className="btn-primario h-10" disabled={pendiente}>{pendiente ? 'Guardando…' : 'Guardar'}</button>
            </div>
          </form>
        </div>
      )}
    </>
  );
}

export function BotonEliminar({ accion, confirmar, etiqueta = 'Eliminar' }: { accion: () => Promise<Res>; confirmar: string; etiqueta?: string }) {
  const [pend, iniciar] = useTransition();
  const router = useRouter();
  return (
    <button type="button" disabled={pend} onClick={() => { if (confirm(confirmar)) iniciar(async () => { const r = await accion(); if (r.error) alert(r.error); router.refresh(); }); }}
      className="text-[13px] font-semibold text-oferta hover:underline disabled:opacity-50">{pend ? '…' : etiqueta}</button>
  );
}

export const Campo = ({ etiqueta, children, ayuda }: { etiqueta: string; children: React.ReactNode; ayuda?: string }) => (
  <label className="grid gap-1.5 text-[13px] font-semibold text-texto">{etiqueta}{children}{ayuda && <span className="text-xs font-normal text-suave">{ayuda}</span>}</label>
);
