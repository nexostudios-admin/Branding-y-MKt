'use client';
import { useEffect } from 'react';

export function ContadorVista({ id }: { id: number }) {
  useEffect(() => {
    const body = JSON.stringify({ id });
    if (navigator.sendBeacon) navigator.sendBeacon('/api/vista', new Blob([body], { type: 'application/json' }));
    else fetch('/api/vista', { method: 'POST', body, headers: { 'Content-Type': 'application/json' }, keepalive: true });
  }, [id]);
  return null;
}
