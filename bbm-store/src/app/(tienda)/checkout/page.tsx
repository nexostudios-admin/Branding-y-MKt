import type { Metadata } from 'next';
import { Checkout } from '@/components/tienda/Checkout';
import { leerAjustes } from '@/lib/servidor/ajustes';

export const metadata: Metadata = { title: 'Finalizar compra', robots: { index: false } };

export default async function PaginaCheckout() {
  const a = await leerAjustes();
  return <Checkout metodos={a.metodosEntrega.filter((m) => m.activo)} whatsappConfigurado={Boolean(a.whatsapp)} />;
}
