import { sql } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Encabezado, Tarjeta } from '@/components/admin/ui';
import { FormCategoria } from '@/components/admin/Formularios';
import { arbolCategoriasAdmin } from '@/lib/servidor/categoriasAdmin';
import { exigirSesion } from '@/lib/servidor/auth';

export const metadata = { title: 'Categorías' };

export default async function Categorias() {
  const s = await exigirSesion();
  const [arbol, conteo] = await Promise.all([
    arbolCategoriasAdmin(),
    db.select({ id: schema.products.categoryId, n: sql<number>`count(*)::int` }).from(schema.products).groupBy(schema.products.categoryId),
  ]);
  const n = (id: number) => conteo.find((c) => c.id === id)?.n ?? 0;
  const raices = arbol.map(({ hijos: _h, ...r }) => r);
  return (
    <>
      <Encabezado titulo="Categorías" bajada="Categorías principales y subcategorías. Se pueden agregar sin tocar el código."><FormCategoria raices={raices} esAdmin={s.rol === 'admin'} /></Encabezado>
      <div className="grid gap-5 lg:grid-cols-2">
        {arbol.map(({ hijos, ...c }) => (
          <Tarjeta key={c.id}>
            <div className="flex items-center justify-between gap-3 border-b border-linea px-5 py-4">
              <div><p className="font-semibold">{c.name} {!c.active && <span className="ml-1 rounded bg-fondo px-1.5 py-0.5 text-[11px] text-suave">Oculta</span>}</p><p className="text-xs text-suave">/categoria/{c.slug} · {n(c.id)} productos directos</p></div>
              <FormCategoria c={c} raices={raices} esAdmin={s.rol === 'admin'} />
            </div>
            <ul className="divide-y divide-linea">
              {hijos.map((h) => (
                <li key={h.id} className="flex items-center justify-between gap-3 px-5 py-2.5 text-sm">
                  <span>{h.name} {!h.active && <span className="ml-1 rounded bg-fondo px-1.5 py-0.5 text-[11px] text-suave">Oculta</span>}<span className="ml-2 text-xs text-suave">{n(h.id)} productos</span></span>
                  <FormCategoria c={h} raices={raices} esAdmin={s.rol === 'admin'} />
                </li>
              ))}
              {hijos.length === 0 && <li className="px-5 py-3 text-sm text-suave">Sin subcategorías</li>}
            </ul>
          </Tarjeta>
        ))}
      </div>
    </>
  );
}
