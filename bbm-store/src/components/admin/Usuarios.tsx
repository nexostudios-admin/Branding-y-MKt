'use client';
import { useTransition } from 'react';
import { useRouter } from 'next/navigation';
import { Campo, FormModal, BotonEliminar } from './Modal';
import { actualizarUsuario, cambiarClave, crearUsuario, eliminarUsuario } from '@/lib/servidor/acciones/ajustes';

export function NuevoUsuario() {
  return (
    <FormModal titulo="Nuevo usuario del panel" accion={crearUsuario} boton="Nuevo usuario">
      <Campo etiqueta="Nombre"><input name="name" required className="campo h-11" /></Campo>
      <Campo etiqueta="Email"><input name="email" type="email" required className="campo h-11" /></Campo>
      <Campo etiqueta="Rol" ayuda="Operador: productos, categorías, promociones, pedidos y clientes. Administrador: además configuración y usuarios.">
        <select name="role" defaultValue="staff" className="campo h-11"><option value="staff">Operador</option><option value="admin">Administrador</option></select>
      </Campo>
      <Campo etiqueta="Contraseña inicial" ayuda="Mínimo 10 caracteres. Compartila por un canal seguro."><input name="clave" type="password" minLength={10} required autoComplete="new-password" className="campo h-11" /></Campo>
    </FormModal>
  );
}

export function AccionesUsuario({ id, activo, rol, esYo }: { id: number; activo: boolean; rol: 'admin' | 'staff'; esYo: boolean }) {
  const [pend, iniciar] = useTransition();
  const router = useRouter();
  const hacer = (c: { active?: boolean; role?: 'admin' | 'staff' }) => iniciar(async () => { const r = await actualizarUsuario(id, c); if (r.error) alert(r.error); router.refresh(); });
  return (
    <span className="flex flex-wrap items-center justify-end gap-3 text-[13px] font-semibold">
      <FormModal titulo="Cambiar contraseña" accion={cambiarClave} boton="Contraseña" claseBoton="text-marca-700 hover:underline">
        <input type="hidden" name="id" value={id} />
        <Campo etiqueta="Nueva contraseña" ayuda="Mínimo 10 caracteres."><input name="clave" type="password" minLength={10} required autoComplete="new-password" className="campo h-11" /></Campo>
      </FormModal>
      {!esYo && (
        <>
          <button type="button" disabled={pend} onClick={() => hacer({ role: rol === 'admin' ? 'staff' : 'admin' })} className="text-marca-700 hover:underline">{rol === 'admin' ? 'Pasar a operador' : 'Hacer administrador'}</button>
          <button type="button" disabled={pend} onClick={() => hacer({ active: !activo })} className="text-texto hover:underline">{activo ? 'Desactivar' : 'Activar'}</button>
          <BotonEliminar accion={() => eliminarUsuario(id)} confirmar="¿Eliminar este usuario?" />
        </>
      )}
    </span>
  );
}
