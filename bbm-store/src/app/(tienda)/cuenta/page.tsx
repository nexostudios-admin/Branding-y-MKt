import type { Metadata } from 'next';
import { MiCuenta } from '@/components/tienda/MiCuenta';

export const metadata: Metadata = { title: 'Mi cuenta', robots: { index: false } };
export default function Cuenta() {
  return (
    <div className="contenedor pt-6 sm:pt-10">
      <h1 className="font-display text-[28px] font-extrabold tracking-tight sm:text-4xl">Mi cuenta</h1>
      <p className="mt-1 max-w-xl text-sm text-suave">Para comprar no necesitás registrarte. Acá ves los pedidos y datos guardados en este dispositivo, con su estado actualizado.</p>
      <MiCuenta />
    </div>
  );
}
