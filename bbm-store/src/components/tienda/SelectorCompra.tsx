'use client';
import { useEffect, useMemo, useState } from 'react';
import { clsx } from 'clsx';
import { Icono } from '@/components/ui/Icono';
import { useCarrito } from '@/lib/carrito';
import { evento } from '@/lib/analitica';
import { Precio } from './Precio';
import { useMostrarPrecios } from './ModoPrecios';
import { precioVisible } from '@/lib/ajustes';
import { Cantidad } from './ContenidoCarrito';
import { BotonFavorito } from './BotonFavorito';

type Variante = { id: number; options: Record<string, string>; title: string; price: number | null; compareAtPrice: number | null; stock: number };
type Props = {
  producto: { id: number; slug: string; name: string; price: number; compareAtPrice: number | null; stock: number; trackStock: boolean; options: { name: string; values: string[] }[] };
  variantes: Variante[]; imagen: string | null; umbral: number;
};

export function SelectorCompra({ producto, variantes, imagen, umbral }: Props) {
  const agregar = useCarrito((s) => s.agregar);
  const mostrarPrecios = useMostrarPrecios();
  const opciones = producto.options.filter((o) => o.values.length);
  const conVariantes = variantes.length > 0;
  const hayStock = (v: Variante) => !producto.trackStock || v.stock > 0;
  const inicial = useMemo(() => {
    const v = variantes.find(hayStock) ?? variantes[0];
    return v ? { ...v.options } : {};
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);
  const [sel, setSel] = useState<Record<string, string>>(inicial);
  const [cant, setCant] = useState(1);
  const [agregado, setAgregado] = useState(false);

  const variante = conVariantes ? variantes.find((v) => opciones.every((o) => v.options[o.name] === sel[o.name])) ?? null : null;
  const precio = variante?.price || producto.price;
  const anterior = variante ? (variante.compareAtPrice ?? (variante.price == null ? producto.compareAtPrice : null)) : producto.compareAtPrice;
  const stock = !producto.trackStock ? null : conVariantes ? (variante?.stock ?? 0) : producto.stock;
  const disponible = stock == null || stock > 0;
  const completo = !conVariantes || variante != null;

  useEffect(() => { setCant((c) => Math.max(1, Math.min(c, stock ?? 99))); }, [stock]);
  useEffect(() => { evento('view_item', { value: producto.price, items: [{ item_id: producto.id, item_name: producto.name }] }); }, [producto.id, producto.name, producto.price]);

  /** ¿Existe alguna variante con stock si elijo este valor, manteniendo lo demás? */
  const valorDisponible = (nombre: string, valor: string) =>
    variantes.some((v) => v.options[nombre] === valor && hayStock(v) && opciones.every((o) => o.name === nombre || !sel[o.name] || v.options[o.name] === sel[o.name]));

  const agregarAlCarrito = () => {
    if (!completo || !disponible) return;
    agregar({ productId: producto.id, variantId: variante?.id ?? null, slug: producto.slug, nombre: producto.name, variante: variante?.title ?? null, imagen, precio, precioAnterior: anterior && anterior > precio ? anterior : null, stock }, cant);
    evento('add_to_cart', { value: precio * cant, items: [{ item_id: producto.id, item_name: producto.name, item_variant: variante?.title, price: precio, quantity: cant }] });
    setAgregado(true);
    setTimeout(() => setAgregado(false), 2200);
  };

  return (
    <div>
      <Precio precio={precio} anterior={anterior} grande />
      <div className="mt-6 space-y-5">
        {opciones.map((o) => (
          <fieldset key={o.name}>
            <legend className="mb-2.5 text-sm"><span className="font-semibold">{o.name}:</span> <span className="text-texto">{sel[o.name] ?? 'Elegí una opción'}</span></legend>
            <div className="flex flex-wrap gap-2">
              {o.values.map((v) => {
                const ok = valorDisponible(o.name, v);
                const activo = sel[o.name] === v;
                return (
                  <button key={v} type="button" onClick={() => setSel((s) => ({ ...s, [o.name]: v }))} aria-pressed={activo}
                    className={clsx('relative h-11 min-w-12 rounded-xl border px-4 text-sm font-medium transition',
                      activo ? 'border-marca-600 bg-marca-50 text-marca-800 ring-1 ring-marca-600' : 'border-linea bg-white hover:border-tinta/40',
                      !ok && 'text-suave/70 line-through decoration-suave/60')}>
                    {v}
                  </button>
                );
              })}
            </div>
          </fieldset>
        ))}
      </div>

      <div className="mt-6 text-sm">
        {!completo ? <p className="font-medium text-texto">Elegí las opciones para ver la disponibilidad.</p>
          : !disponible ? <p className="flex items-center gap-2 font-semibold text-oferta"><span className="size-2 rounded-full bg-oferta" />Sin stock en esta opción</p>
          : stock != null && stock <= umbral ? <p className="flex items-center gap-2 font-semibold text-amber-700"><span className="size-2 rounded-full bg-amber-500" />¡Últimas {stock} {stock === 1 ? 'unidad' : 'unidades'} disponibles!</p>
          : <p className="flex items-center gap-2 font-semibold text-emerald-700"><span className="size-2 rounded-full bg-emerald-500" />Disponible{stock != null ? ` · ${stock} en stock` : ''}</p>}
      </div>

      <div className="mt-5 flex gap-3">
        <Cantidad valor={cant} max={stock} onChange={(n) => setCant(Math.max(1, n))} />
        <button type="button" onClick={agregarAlCarrito} disabled={!completo || !disponible} className="btn-primario h-12 flex-1 text-[15px] uppercase">
          {agregado ? <><Icono nombre="check" grosor={2.4} />Agregado</> : <><Icono nombre="bolsa" />Agregar al carrito</>}
        </button>
      </div>
      <div className="mt-3"><BotonFavorito id={producto.id} nombre={producto.name} conTexto /></div>

      {/* Barra fija en celular */}
      <div className="fixed inset-x-0 bottom-[calc(57px+env(safe-area-inset-bottom))] z-30 flex items-center gap-3 border-t border-linea bg-white/95 px-4 py-3 backdrop-blur md:hidden">
        <div className="min-w-0 flex-1"><p className="truncate text-xs text-suave">{variante?.title ?? producto.name}</p><p className="font-bold">{precioVisible(mostrarPrecios, precio) ? '$' + precio.toLocaleString('es-AR') : 'Precio por WhatsApp'}</p></div>
        <button type="button" onClick={agregarAlCarrito} disabled={!completo || !disponible} className="btn-primario h-11 px-5">
          {agregado ? 'Agregado' : disponible ? 'Agregar' : 'Sin stock'}
        </button>
      </div>
    </div>
  );
}
