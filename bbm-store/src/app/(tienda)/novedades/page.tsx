import type { Metadata } from 'next';
import { VistaCatalogo } from '@/components/tienda/VistaCatalogo';
import { leerCategorias } from '@/lib/servidor/catalogo';
import type { Params } from '@/lib/parametros';

export const metadata: Metadata = { title: 'Novedades', description: 'Lo último que llegó a BBM STORE.', alternates: { canonical: '/novedades' } };

export default async function Pagina({ searchParams }: { searchParams: Promise<Params> }) {
  const sp = await searchParams;
  const cats = await leerCategorias();
  return (
    <VistaCatalogo base="/novedades" sp={sp} fijos={{ novedades: true }} titulo="Novedades" descripcion="Lo último que llegó a BBM STORE." migas={[{ nombre: 'Novedades' }]}
      subcategorias={cats.map((c) => ({ nombre: c.name, href: `/categoria/${c.slug}`, activa: false }))} />
  );
}
