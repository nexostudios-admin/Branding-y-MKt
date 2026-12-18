'use client';

import { useActionState } from 'react';
import { ingresarVendedor } from './accion';

export function FormIngreso() {
  const [estado, accion, pendiente] = useActionState(ingresarVendedor, {});
  return (
    <form action={accion} className="mt-8 space-y-4">
      <div>
        <label htmlFor="usuario" className="etiqueta-campo">Usuario</label>
        <input id="usuario" name="usuario" autoComplete="username" autoCapitalize="none" defaultValue={estado?.usuario} required className="campo" />
      </div>
      <div>
        <label htmlFor="contrasena" className="etiqueta-campo">Contraseña</label>
        <input id="contrasena" name="contrasena" type="password" autoComplete="current-password" required className="campo" />
      </div>
      {estado?.error && <p role="alert" className="rounded-xl bg-red-50 px-3 py-2 text-sm font-medium text-oferta">{estado.error}</p>}
      <button className="btn-primario w-full" disabled={pendiente}>{pendiente ? 'Ingresando…' : 'Ingresar'}</button>
    </form>
  );
}
