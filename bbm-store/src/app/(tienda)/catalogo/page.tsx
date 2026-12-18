import type { Metadata } from 'next';
import { VistaCatalogo } from '@/components/tienda/VistaCatalogo';
import { leerCategorias } from '@/lib/servidor/catalogo';
import type { Params } from '@/lib/parametros';

export async function generateMetadata({ searchParams }: { searchParams: Promise<Params> }): Promise<Metadata> {
  const sp = await searchParams;
  const q = typeof sp.q === 'string' ? sp.q : '';
  return q
    ? { title: `Resultados para “${q}”`, robots: { index: false, follow: true } }
    : { title: 'Catálogo completo', description: 'Todos los productos de BBM STORE: bazar, blanquería, mueblería, electrodomésticos, indumentaria y bicicletas.', alternates: { canonical: '/catalogo' } };
}

export default async function Catalogo({ searchParams }: { searchParams: Promise<Params> }) {
  const sp = await searchParams;
  const cats = await leerCategorias();
  const q = typeof sp.q === 'string' ? sp.q : '';
  return (
    <VistaCatalogo base="/catalogo" sp={sp} fijos={{}} titulo={q ? `Resultados para “${q}”` : 'Todos los productos'}
      migas={[{ nombre: q ? 'Búsqueda' : 'Catálogo' }]}
      subcategorias={cats.map((c) => ({ nombre: c.name, href: `/categoria/${c.slug}`, activa: false }))} />
  );
}
