import type { Metadata } from 'next';
import { ListaFavoritos } from '@/components/tienda/ListaFavoritos';

export const metadata: Metadata = { title: 'Mis favoritos', robots: { index: false } };
export default function Favoritos() {
  return (
    <div className="contenedor pt-6 sm:pt-10">
      <h1 className="font-display text-[28px] font-extrabold tracking-tight sm:text-4xl">Mis favoritos</h1>
      <p className="mt-1 text-sm text-suave">Se guardan en este dispositivo.</p>
      <ListaFavoritos />
    </div>
  );
}
