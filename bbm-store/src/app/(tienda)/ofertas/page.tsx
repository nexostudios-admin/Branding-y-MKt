import type { Metadata } from 'next';
import { VistaCatalogo } from '@/components/tienda/VistaCatalogo';
import { leerCategorias } from '@/lib/servidor/catalogo';
import type { Params } from '@/lib/parametros';
import { redirect } from 'next/navigation';
import { leerAjustes } from '@/lib/servidor/ajustes';

export const metadata: Metadata = { title: 'Ofertas', description: 'Productos con precio especial por tiempo limitado.', alternates: { canonical: '/ofertas' } };

export default async function Pagina({ searchParams }: { searchParams: Promise<Params> }) {
  const sp = await searchParams;
  if (!(await leerAjustes()).mostrarPrecios) redirect('/catalogo');
  const cats = await leerCategorias();
  return (
    <VistaCatalogo base="/ofertas" sp={sp} fijos={{ ofertas: true }} titulo="Ofertas" descripcion="Productos con precio especial por tiempo limitado." migas={[{ nombre: 'Ofertas' }]}
      subcategorias={cats.map((c) => ({ nombre: c.name, href: `/categoria/${c.slug}`, activa: false }))} />
  );
}
