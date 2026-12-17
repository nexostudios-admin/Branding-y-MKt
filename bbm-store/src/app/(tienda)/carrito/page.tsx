import type { Metadata } from 'next';
import { PaginaCarrito } from '@/components/tienda/PaginaCarrito';

export const metadata: Metadata = { title: 'Mi carrito', robots: { index: false } };
export default function Carrito() { return <PaginaCarrito />; }
