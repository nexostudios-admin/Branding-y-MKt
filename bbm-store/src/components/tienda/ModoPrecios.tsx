'use client';
import { createContext, useContext } from 'react';

/* La configuración "Mostrar precios" llega del servidor y la leen los componentes de cliente. */
const Contexto = createContext(false);

export function ProveedorPrecios({ mostrar, children }: { mostrar: boolean; children: React.ReactNode }) {
  return <Contexto.Provider value={mostrar}>{children}</Contexto.Provider>;
}

export const useMostrarPrecios = () => useContext(Contexto);
