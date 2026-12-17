'use client';
import { useActionState } from 'react';
import { ingresar } from '@/lib/servidor/acciones/sesion';

export function FormLogin() {
  const [estado, accion, pendiente] = useActionState(ingresar, {});
  return (
    <form action={accion} className="mt-8 space-y-4">
      <div><label htmlFor="email" className="etiqueta-campo">Email</label><input id="email" name="email" type="email" autoComplete="username" defaultValue={estado?.email} required className="campo" /></div>
      <div><label htmlFor="clave" className="etiqueta-campo">Contraseña</label><input id="clave" name="clave" type="password" autoComplete="current-password" required className="campo" /></div>
      {estado?.error && <p role="alert" className="rounded-xl bg-red-50 px-3 py-2 text-sm font-medium text-oferta">{estado.error}</p>}
      <button className="btn-primario w-full" disabled={pendiente}>{pendiente ? 'Ingresando…' : 'Ingresar'}</button>
    </form>
  );
}
