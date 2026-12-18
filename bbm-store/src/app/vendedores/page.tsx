import type { Metadata } from 'next';
import datos from './datos.json';
import { PortalVendedores } from './PortalVendedores';

export const metadata: Metadata = {
  title: 'Material para vendedores',
  description: 'Imágenes y textos de BBM STORE listos para publicar en redes.',
  robots: { index: false, follow: false },
};

export default function PaginaVendedores() {
  return <PortalVendedores productos={datos.productos} campanas={datos.campanas} plan={datos.plan} />;
}
