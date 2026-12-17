'use client';
import { usePathname } from 'next/navigation';
import { Icono } from '@/components/ui/Icono';
import { linkWhatsApp } from '@/lib/ajustes';

export function WhatsAppFlotante({ numero }: { numero: string }) {
  const ruta = usePathname();
  if (!numero || ruta.startsWith('/checkout') || ruta.startsWith('/pedido')) return null;
  const texto = ruta.startsWith('/producto/') ? `¡Hola BBM STORE! Tengo una consulta sobre este producto: ${typeof window !== 'undefined' ? window.location.href : ''}` : '¡Hola BBM STORE! Tengo una consulta.';
  return (
    <a href={linkWhatsApp(numero, texto)} target="_blank" rel="noopener noreferrer" aria-label="Consultar por WhatsApp"
      className={`group fixed ${ruta.startsWith('/producto/') ? 'bottom-[calc(140px+env(safe-area-inset-bottom))]' : 'bottom-[calc(76px+env(safe-area-inset-bottom))]'} right-4 z-30 flex items-center gap-2 rounded-full bg-whatsapp p-3.5 text-white shadow-[0_12px_30px_-8px_rgb(31_174_84/0.7)] transition hover:scale-105 md:bottom-6 md:right-6`}>
      <Icono nombre="whatsapp" className="size-7" />
      <span className="hidden pr-1 text-sm font-semibold md:group-hover:inline">Consultanos</span>
    </a>
  );
}
