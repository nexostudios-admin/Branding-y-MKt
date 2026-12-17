import Link from 'next/link';
import { Icono } from '@/components/ui/Icono';
import { Encabezado } from '@/components/admin/ui';
import { EditorProducto } from '@/components/admin/EditorProducto';
import { arbolCategoriasAdmin } from '@/lib/servidor/categoriasAdmin';

export const metadata = { title: 'Nuevo producto' };

export default async function Nuevo() {
  const cats = await arbolCategoriasAdmin();
  return (
    <>
      <Link href="/admin/productos" className="mb-3 inline-flex items-center gap-1 text-sm text-suave hover:text-tinta"><Icono nombre="izquierda" className="size-4" />Productos</Link>
      <Encabezado titulo="Nuevo producto" />
      <EditorProducto categorias={cats} imagenes={[]} inicial={{
        id: null, name: '', slug: '', shortDescription: '', description: '', categoryId: null, brand: '', sku: '', price: 0, compareAtPrice: null,
        stock: 0, trackStock: true, active: true, featured: false, isNew: true, seoTitle: '', seoDescription: '', options: [], variants: [],
      }} />
    </>
  );
}
