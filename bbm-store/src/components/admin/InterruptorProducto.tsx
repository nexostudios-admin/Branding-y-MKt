'use client';
import { useState, useTransition } from 'react';
import { cambiarRapido } from '@/lib/servidor/acciones/productos';

export function Interruptor({ id, campo, valor, etiqueta }: { id: number; campo: 'active' | 'featured'; valor: boolean; etiqueta: string }) {
  const [v, setV] = useState(valor);
  const [pend, iniciar] = useTransition();
  return (
    <button type="button" role="switch" aria-checked={v} aria-label={etiqueta} disabled={pend}
      onClick={() => { const n = !v; setV(n); iniciar(async () => { const r = await cambiarRapido(id, campo, n); if (r.error) setV(!n); }); }}
      className={`relative h-6 w-10 rounded-full transition ${v ? 'bg-marca-600' : 'bg-linea'}`}>
      <span className={`absolute top-0.5 size-5 rounded-full bg-white shadow transition-all ${v ? 'left-[18px]' : 'left-0.5'}`} />
    </button>
  );
}
