'use client';
import { useSyncExternalStore } from 'react';

/** true solo en el cliente: evita diferencias de hidratación con datos de localStorage. */
export function useMontado() {
  return useSyncExternalStore(() => () => {}, () => true, () => false);
}
