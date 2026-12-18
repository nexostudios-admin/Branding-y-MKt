import type { Metadata } from 'next';
import Image from 'next/image';
import { FormIngreso } from './FormIngreso';

export const metadata: Metadata = { title: 'Ingresar · Material para vendedores', robots: { index: false, follow: false } };

export default function IngresoVendedores() {
  return (
    <main className="grid min-h-dvh place-items-center bg-[radial-gradient(120%_120%_at_80%_0%,#3a55ea,#1534c8_40%,#08165c)] p-4">
      <div className="w-full max-w-sm rounded-3xl bg-white p-8 shadow-flotante">
        <div className="flex items-center gap-3">
          <Image src="/marca/isotipo-azul.png" alt="" width={240} height={291} className="h-11 w-auto" />
          <div>
            <p className="font-display text-lg font-black leading-none text-marca-800">BBM STORE</p>
            <p className="text-xs text-suave">Material para vendedores</p>
          </div>
        </div>
        <FormIngreso />
      </div>
    </main>
  );
}
