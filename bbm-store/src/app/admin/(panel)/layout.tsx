import type { Metadata } from 'next';
import { inArray, sql } from 'drizzle-orm';
import { db, schema } from '@/db';
import { exigirSesion } from '@/lib/servidor/auth';
import { MenuAdmin } from '@/components/admin/MenuAdmin';

export const metadata: Metadata = { title: { default: 'Panel', template: '%s · Panel BBM STORE' }, robots: { index: false, follow: false } };
export const dynamic = 'force-dynamic';

export default async function LayoutPanel({ children }: { children: React.ReactNode }) {
  const s = await exigirSesion();
  const [{ n }] = await db.select({ n: sql<number>`count(*)::int` }).from(schema.orders).where(inArray(schema.orders.status, ['nuevo', 'pendiente']));
  return (
    <div className="min-h-dvh bg-fondo">
      <MenuAdmin nombre={s.nombre} rol={s.rol} pendientes={n} />
      <div className="lg:pl-60"><main className="mx-auto max-w-[1400px] p-4 sm:p-6 lg:p-8">{children}</main></div>
    </div>
  );
}
