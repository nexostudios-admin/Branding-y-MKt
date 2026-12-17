import { asc } from 'drizzle-orm';
import { db, schema } from '@/db';
import { Encabezado, Tarjeta, td, th } from '@/components/admin/ui';
import { AccionesUsuario, NuevoUsuario } from '@/components/admin/Usuarios';
import { exigirSesion } from '@/lib/servidor/auth';
import { fecha } from '@/lib/formato';

export const metadata = { title: 'Usuarios' };

export default async function Usuarios() {
  const s = await exigirSesion('admin');
  const us = await db.select({ id: schema.adminUsers.id, name: schema.adminUsers.name, email: schema.adminUsers.email, role: schema.adminUsers.role, active: schema.adminUsers.active, lastLoginAt: schema.adminUsers.lastLoginAt })
    .from(schema.adminUsers).orderBy(asc(schema.adminUsers.createdAt));
  return (
    <>
      <Encabezado titulo="Usuarios del panel" bajada="Personas con acceso a la administración de BBM STORE."><NuevoUsuario /></Encabezado>
      <Tarjeta>
        <div className="overflow-x-auto"><table className="w-full min-w-[720px] text-sm">
          <thead className="border-b border-linea"><tr><th className={th}>Usuario</th><th className={th}>Rol</th><th className={th}>Último ingreso</th><th className={th} /></tr></thead>
          <tbody className="divide-y divide-linea">
            {us.map((u) => (
              <tr key={u.id} className={u.active ? '' : 'opacity-50'}>
                <td className={td}><b className="font-medium">{u.name}</b>{u.id === s.uid && <span className="ml-2 text-xs text-suave">(vos)</span>}<span className="block text-xs text-suave">{u.email}</span></td>
                <td className={td}>{u.role === 'admin' ? 'Administrador' : 'Operador'}{!u.active && ' · inactivo'}</td>
                <td className={td}>{u.lastLoginAt ? fecha(u.lastLoginAt) : 'Nunca'}</td>
                <td className={`${td} text-right`}><AccionesUsuario id={u.id} activo={u.active} rol={u.role} esYo={u.id === s.uid} /></td>
              </tr>
            ))}
          </tbody>
        </table></div>
      </Tarjeta>
    </>
  );
}
