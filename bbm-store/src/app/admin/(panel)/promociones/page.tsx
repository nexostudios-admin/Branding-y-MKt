import Image from 'next/image';
import { asc, desc } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Encabezado, Tarjeta, Vacio, td, th } from '@/components/admin/ui';
import { FormBanner, FormCupon } from '@/components/admin/Formularios';
import { fecha, pesos } from '@/lib/formato';

export const metadata = { title: 'Promociones' };

export default async function Promociones() {
  const [banners, cupones] = await Promise.all([
    db.select().from(schema.banners).orderBy(asc(schema.banners.sortOrder), asc(schema.banners.id)),
    db.select().from(schema.coupons).orderBy(desc(schema.coupons.createdAt)),
  ]);
  const ahora = new Date();
  return (
    <>
      <Encabezado titulo="Promociones" bajada="Banners de campaña del inicio y cupones de descuento. Las ofertas por producto se cargan con el “precio anterior” en cada producto." />
      <Tarjeta titulo="Banners de campaña" accion={<FormBanner />}>
        {banners.length === 0 ? <Vacio texto="Sin banners: el inicio muestra la portada institucional de BBM STORE." /> : (
          <ul className="divide-y divide-linea">
            {banners.map((b) => {
              const vigente = b.active && (!b.startsAt || b.startsAt <= ahora) && (!b.endsAt || b.endsAt >= ahora);
              return (
                <li key={b.id} className="flex items-center gap-4 px-5 py-3.5">
                  <span className={`relative h-14 w-24 shrink-0 overflow-hidden rounded-lg ${b.theme === 'claro' ? 'bg-fondo' : 'bg-marca-700'}`}>{b.imageUrl && <Image src={b.imageUrl} alt="" fill sizes="96px" className="object-cover" />}</span>
                  <div className="min-w-0 flex-1 text-sm">
                    <p className="truncate font-semibold">{b.title}</p>
                    <p className="text-xs text-suave">{b.ctaHref ?? 'Sin botón'} · {b.startsAt || b.endsAt ? `${b.startsAt ? fecha(b.startsAt, false) : '…'} → ${b.endsAt ? fecha(b.endsAt, false) : '…'}` : 'Sin fechas'}</p>
                  </div>
                  <span className={`rounded-full px-2.5 py-0.5 text-xs font-semibold ${vigente ? 'bg-emerald-50 text-emerald-700' : 'bg-fondo text-suave'}`}>{vigente ? 'Visible' : 'No visible'}</span>
                  <FormBanner b={b} />
                </li>
              );
            })}
          </ul>
        )}
      </Tarjeta>
      <Tarjeta titulo="Cupones de descuento" accion={<FormCupon />} className="mt-6">
        {cupones.length === 0 ? <Vacio texto="Todavía no hay cupones." /> : (
          <div className="overflow-x-auto"><table className="w-full min-w-[720px] text-sm">
            <thead className="border-b border-linea"><tr><th className={th}>Código</th><th className={th}>Descuento</th><th className={th}>Condiciones</th><th className={th}>Usos</th><th className={th}>Estado</th><th className={th} /></tr></thead>
            <tbody className="divide-y divide-linea">
              {cupones.map((c) => {
                const vencido = c.endsAt && c.endsAt < ahora;
                const agotado = c.maxUses != null && c.usedCount >= c.maxUses;
                return (
                  <tr key={c.id}>
                    <td className={td}><b className="font-mono">{c.code}</b>{c.description && <span className="block text-xs text-suave">{c.description}</span>}</td>
                    <td className={td}>{c.type === 'porcentaje' ? `${c.value}%` : pesos(c.value)}</td>
                    <td className={`${td} text-xs text-suave`}>{c.minSubtotal ? `Desde ${pesos(c.minSubtotal)}` : 'Sin mínimo'}{c.endsAt ? ` · hasta ${fecha(c.endsAt, false)}` : ''}</td>
                    <td className={td}>{c.usedCount}{c.maxUses ? ` / ${c.maxUses}` : ''}</td>
                    <td className={td}><span className={`rounded-full px-2.5 py-0.5 text-xs font-semibold ${c.active && !vencido && !agotado ? 'bg-emerald-50 text-emerald-700' : 'bg-fondo text-suave'}`}>{!c.active ? 'Inactivo' : vencido ? 'Vencido' : agotado ? 'Agotado' : 'Activo'}</span></td>
                    <td className={`${td} text-right`}><FormCupon c={c} /></td>
                  </tr>
                );
              })}
            </tbody>
          </table></div>
        )}
      </Tarjeta>
    </>
  );
}
