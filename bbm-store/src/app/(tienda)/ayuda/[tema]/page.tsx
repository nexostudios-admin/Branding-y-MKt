import type { Metadata } from 'next';
import { notFound } from 'next/navigation';
import { leerAjustes } from '@/lib/servidor/ajustes';

const TEMAS = {
  'como-comprar': 'Cómo comprar',
  envios: 'Envíos y entregas',
  pagos: 'Formas de pago',
  cambios: 'Cambios y devoluciones',
} as const;
type Tema = keyof typeof TEMAS;

export async function generateMetadata({ params }: { params: Promise<{ tema: string }> }): Promise<Metadata> {
  const t = (await params).tema as Tema;
  return TEMAS[t] ? { title: TEMAS[t] } : {};
}

export default async function Ayuda({ params }: { params: Promise<{ tema: string }> }) {
  const tema = (await params).tema as Tema;
  if (!TEMAS[tema]) notFound();
  const a = await leerAjustes();
  const textos: Record<Tema, string> = {
    'como-comprar': [
      '1. Elegí tus productos y agregalos al carrito. Si el producto tiene talles, colores o medidas, elegí la opción que querés.',
      '2. Revisá tu carrito: podés cambiar cantidades, variantes o quitar productos. Si tenés un cupón, aplicalo.',
      '3. Tocá “Finalizar compra” y completá tus datos y la modalidad de entrega.',
      '4. Revisá el resumen y tocá “Confirmar pedido por WhatsApp”. Guardamos tu pedido con un número único y se abre WhatsApp con el mensaje listo.',
      '5. Tocá “Enviar” en WhatsApp. Te respondemos para confirmar disponibilidad, forma de pago y entrega.',
      'Importante: el pedido queda confirmado cuando te respondemos. Podés ver su estado desde “Mi cuenta”.',
      a.mediosDePago.length ? `Medios de pago: ${a.mediosDePago.join(', ')}.` : '',
    ].filter(Boolean).join('\n\n'),
    envios: a.textoEnvios, pagos: a.textoPagos, cambios: a.textoCambios,
  };
  if (!textos[tema]) notFound();
  return (
    <div className="contenedor max-w-3xl pt-8 sm:pt-12">
      <h1 className="font-display text-[28px] font-extrabold tracking-tight sm:text-4xl">{TEMAS[tema]}</h1>
      <div className="mt-6 whitespace-pre-line text-[15px] leading-relaxed text-texto">{textos[tema]}</div>
    </div>
  );
}
