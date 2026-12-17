'use client';
import { create } from 'zustand';
import { persist, createJSONStorage } from 'zustand/middleware';

export type LineaCarrito = {
  clave: string; productId: number; variantId: number | null; slug: string; nombre: string;
  variante: string | null; imagen: string | null; precio: number; precioAnterior: number | null; cantidad: number; stock: number | null;
};
export type PedidoPendiente = { codigo: string; token: string; url: string; creado: number };

type Estado = {
  items: LineaCarrito[];
  cupon: string | null;
  abierto: boolean;
  pendiente: PedidoPendiente | null;
  agregar: (l: Omit<LineaCarrito, 'clave' | 'cantidad'>, cantidad?: number) => void;
  cantidad: (clave: string, n: number) => void;
  quitar: (clave: string) => void;
  cambiarVariante: (clave: string, v: { variantId: number; variante: string; precio: number; precioAnterior: number | null; stock: number | null }) => void;
  actualizar: (clave: string, datos: Partial<LineaCarrito>) => void;
  setCupon: (c: string | null) => void;
  setAbierto: (a: boolean) => void;
  setPendiente: (p: PedidoPendiente | null) => void;
  vaciar: () => void;
};

const clave = (productId: number, variantId: number | null) => `${productId}:${variantId ?? 0}`;
const tope = (n: number, stock: number | null) => Math.max(1, Math.min(99, stock == null ? n : Math.min(n, Math.max(stock, 1))));

export const useCarrito = create<Estado>()(persist((set) => ({
  items: [], cupon: null, abierto: false, pendiente: null,
  agregar: (l, cantidad = 1) => set((s) => {
    const k = clave(l.productId, l.variantId);
    const existe = s.items.find((i) => i.clave === k);
    const items = existe
      ? s.items.map((i) => (i.clave === k ? { ...i, ...l, cantidad: tope(i.cantidad + cantidad, l.stock) } : i))
      : [...s.items, { ...l, clave: k, cantidad: tope(cantidad, l.stock) }];
    return { items, abierto: true };
  }),
  cantidad: (k, n) => set((s) => ({ items: s.items.map((i) => (i.clave === k ? { ...i, cantidad: tope(n, i.stock) } : i)) })),
  quitar: (k) => set((s) => ({ items: s.items.filter((i) => i.clave !== k) })),
  cambiarVariante: (k, v) => set((s) => {
    const actual = s.items.find((i) => i.clave === k);
    if (!actual) return s;
    const nueva = clave(actual.productId, v.variantId);
    const otra = s.items.find((i) => i.clave === nueva);
    const resto = s.items.filter((i) => i.clave !== k && i.clave !== nueva);
    const unida = { ...actual, ...v, clave: nueva, cantidad: tope(actual.cantidad + (otra?.cantidad ?? 0), v.stock) };
    const pos = s.items.findIndex((i) => i.clave === k);
    resto.splice(Math.min(pos, resto.length), 0, unida);
    return { items: resto };
  }),
  actualizar: (k, datos) => set((s) => ({ items: s.items.map((i) => (i.clave === k ? { ...i, ...datos } : i)) })),
  setCupon: (cupon) => set({ cupon }),
  setAbierto: (abierto) => set({ abierto }),
  setPendiente: (pendiente) => set({ pendiente }),
  vaciar: () => set({ items: [], cupon: null, pendiente: null }),
}), {
  name: 'bbm-carrito',
  version: 1,
  storage: createJSONStorage(() => localStorage),
  partialize: (s) => ({ items: s.items, cupon: s.cupon, pendiente: s.pendiente }),
}));

export const unidades = (items: LineaCarrito[]) => items.reduce((s, i) => s + i.cantidad, 0);

/* Favoritos y datos del cliente en este dispositivo */
type EstadoCliente = {
  favoritos: number[];
  datos: Record<string, string>;
  pedidos: { codigo: string; token: string; fecha: number; total: number }[];
  alternarFavorito: (id: number) => void;
  guardarDatos: (d: Record<string, string>) => void;
  registrarPedido: (p: { codigo: string; token: string; total: number }) => void;
  olvidar: () => void;
};

export const useCliente = create<EstadoCliente>()(persist((set) => ({
  favoritos: [], datos: {}, pedidos: [],
  alternarFavorito: (id) => set((s) => ({ favoritos: s.favoritos.includes(id) ? s.favoritos.filter((x) => x !== id) : [...s.favoritos, id] })),
  guardarDatos: (datos) => set({ datos }),
  registrarPedido: (p) => set((s) => ({ pedidos: [{ ...p, fecha: Date.now() }, ...s.pedidos.filter((x) => x.codigo !== p.codigo)].slice(0, 30) })),
  olvidar: () => set({ datos: {}, pedidos: [] }),
}), { name: 'bbm-cliente', version: 1, storage: createJSONStorage(() => localStorage) }));
