'use client';
import Image from 'next/image';
import Link from 'next/link';
import { useMemo, useRef, useState, useTransition } from 'react';
import { useRouter } from 'next/navigation';
import { clsx } from 'clsx';
import { Icono } from '@/components/ui/Icono';
import { borrarFoto, eliminarProducto, guardarProducto, ordenarFotos, subirFotos, textoAlternativo, type ProductoEntrada } from '@/lib/servidor/acciones/productos';
import { porcentajeOff, slugify } from '@/lib/formato';

type Variante = ProductoEntrada['variants'][number];
type Opcion = { name: string; texto: string };
type Cat = { id: number; name: string; hijos: { id: number; name: string }[] };

const clave = (o: Record<string, string>, nombres: string[]) => nombres.map((n) => `${n}=${o[n]}`).join('|');

function combinar(opciones: { name: string; values: string[] }[]): Record<string, string>[] {
  return opciones.reduce<Record<string, string>[]>((acc, o) => acc.flatMap((a) => o.values.map((v) => ({ ...a, [o.name]: v }))), [{}]);
}

const numOVacio = (v: number | null) => (v == null ? '' : String(v));
const aNum = (s: string) => (s.trim() === '' ? null : Math.max(0, Math.round(Number(s.replace(/\D/g, '')) || 0)));

export function EditorProducto({ inicial, categorias, imagenes: imgsIniciales }: {
  inicial: ProductoEntrada; categorias: Cat[]; imagenes: { id: number; url: string; alt: string | null }[];
}) {
  const router = useRouter();
  const [d, setD] = useState(inicial);
  const [opciones, setOpciones] = useState<Opcion[]>(inicial.options.map((o) => ({ name: o.name, texto: o.values.join(', ') })));
  const [mensaje, setMensaje] = useState<{ ok?: boolean; error?: string } | null>(null);
  const [pendiente, iniciar] = useTransition();
  const set = <K extends keyof ProductoEntrada>(k: K, v: ProductoEntrada[K]) => setD((x) => ({ ...x, [k]: v }));

  const opcionesLimpias = useMemo(() => opciones
    .map((o) => ({ name: o.name.trim(), values: [...new Set(o.texto.split(',').map((v) => v.trim()).filter(Boolean))] }))
    .filter((o) => o.name && o.values.length), [opciones]);
  const nombres = opcionesLimpias.map((o) => o.name);

  // Las variantes se regeneran a partir de las opciones, conservando stock/precio de las que ya existían.
  const variantes: Variante[] = useMemo(() => {
    if (!opcionesLimpias.length) return [];
    const previas = new Map(d.variants.map((v) => [clave(v.options, nombres), v]));
    return combinar(opcionesLimpias).map((o) => previas.get(clave(o, nombres)) ?? { id: null, options: o, sku: '', price: null, compareAtPrice: null, stock: 0, active: true });
  }, [opcionesLimpias, d.variants]); // eslint-disable-line react-hooks/exhaustive-deps

  const setVar = (i: number, cambios: Partial<Variante>) => {
    const nuevas = variantes.map((v, n) => (n === i ? { ...v, ...cambios } : v));
    set('variants', nuevas);
  };

  const guardar = () => {
    setMensaje(null);
    iniciar(async () => {
      const r = await guardarProducto({ ...d, options: opcionesLimpias, variants: variantes });
      if (r.error) { setMensaje({ error: r.error }); return; }
      setMensaje({ ok: true });
      if (!d.id && r.id) router.replace(`/admin/productos/${r.id}?creado=1`);
      else router.refresh();
    });
  };

  const off = porcentajeOff(d.price, d.compareAtPrice);
  const seccion = 'rounded-2xl bg-white p-5 ring-1 ring-linea sm:p-6';
  const lbl = 'mb-1.5 block text-[13px] font-semibold text-texto';

  return (
    <div className="pb-24">
      <div className="grid gap-6 xl:grid-cols-[1fr_340px]">
        <div className="space-y-6">
          <section className={seccion}>
            <h2 className="mb-4 font-semibold">Información</h2>
            <div className="grid gap-4">
              <div><label className={lbl} htmlFor="p-nombre">Nombre</label><input id="p-nombre" value={d.name} onChange={(e) => set('name', e.target.value)} className="campo" /></div>
              <div className="grid gap-4 sm:grid-cols-2">
                <div><label className={lbl} htmlFor="p-slug">URL</label>
                  <div className="flex items-center rounded-xl border border-linea pl-3 text-sm text-suave focus-within:border-marca-500">/producto/<input id="p-slug" value={d.slug} onChange={(e) => set('slug', e.target.value)} placeholder={slugify(d.name)} className="h-12 min-w-0 flex-1 bg-transparent px-1 text-tinta outline-none" /></div>
                </div>
                <div><label className={lbl} htmlFor="p-cat">Categoría</label>
                  <select id="p-cat" value={d.categoryId ?? ''} onChange={(e) => set('categoryId', e.target.value ? Number(e.target.value) : null)} className="campo">
                    <option value="">Sin categoría</option>
                    {categorias.map((c) => (
                      <optgroup key={c.id} label={c.name}>
                        <option value={c.id}>{c.name} (general)</option>
                        {c.hijos.map((h) => <option key={h.id} value={h.id}>{h.name}</option>)}
                      </optgroup>
                    ))}
                  </select>
                </div>
                <div><label className={lbl} htmlFor="p-marca">Marca (opcional)</label><input id="p-marca" value={d.brand} onChange={(e) => set('brand', e.target.value)} className="campo" /></div>
                <div><label className={lbl} htmlFor="p-sku">SKU / código interno</label><input id="p-sku" value={d.sku} onChange={(e) => set('sku', e.target.value)} className="campo" /></div>
              </div>
              <div><label className={lbl} htmlFor="p-corta">Descripción corta <span className="font-normal text-suave">(se ve junto al precio)</span></label><input id="p-corta" value={d.shortDescription} maxLength={300} onChange={(e) => set('shortDescription', e.target.value)} className="campo" /></div>
              <div><label className={lbl} htmlFor="p-desc">Descripción completa</label><textarea id="p-desc" value={d.description} onChange={(e) => set('description', e.target.value)} rows={8} placeholder="Materiales, medidas, cuidados, contenido del paquete…" className="campo h-auto py-3" /></div>
            </div>
          </section>

          {d.id ? <GestorFotos productId={d.id} iniciales={imgsIniciales} /> : (
            <section className={seccion}><h2 className="font-semibold">Fotos</h2><p className="mt-2 text-sm text-suave">Guardá el producto para poder subir sus fotos.</p></section>
          )}

          <section className={seccion}>
            <h2 className="font-semibold">Variantes</h2>
            <p className="mt-1 text-sm text-suave">Ej.: Talle con “S, M, L, XL” o Color con “Negro, Azul”. Hasta 3 opciones. Si el producto no tiene variantes, dejalo vacío.</p>
            <div className="mt-4 space-y-3">
              {opciones.map((o, i) => (
                <div key={i} className="grid gap-2 sm:grid-cols-[180px_1fr_auto]">
                  <input value={o.name} onChange={(e) => setOpciones(opciones.map((x, n) => (n === i ? { ...x, name: e.target.value } : x)))} placeholder="Opción (ej.: Talle)" aria-label="Nombre de la opción" className="campo h-11" />
                  <input value={o.texto} onChange={(e) => setOpciones(opciones.map((x, n) => (n === i ? { ...x, texto: e.target.value } : x)))} placeholder="Valores separados por coma" aria-label="Valores" className="campo h-11" />
                  <button type="button" onClick={() => setOpciones(opciones.filter((_, n) => n !== i))} className="grid h-11 w-11 place-items-center rounded-xl text-suave ring-1 ring-linea hover:text-oferta" aria-label="Quitar opción"><Icono nombre="tacho" className="size-[18px]" /></button>
                </div>
              ))}
              {opciones.length < 3 && <button type="button" onClick={() => setOpciones([...opciones, { name: '', texto: '' }])} className="inline-flex items-center gap-1.5 text-sm font-semibold text-marca-700"><Icono nombre="mas" className="size-4" />Agregar opción</button>}
            </div>
            {variantes.length > 0 && (
              <div className="mt-5 overflow-x-auto rounded-xl ring-1 ring-linea">
                <table className="w-full min-w-[640px] text-sm">
                  <thead className="bg-fondo text-[11px] uppercase tracking-wider text-suave">
                    <tr><th className="px-3 py-2.5 text-left">Variante</th><th className="px-3 py-2.5 text-left">Stock</th><th className="px-3 py-2.5 text-left">Precio propio</th><th className="px-3 py-2.5 text-left">Precio anterior</th><th className="px-3 py-2.5 text-left">SKU</th><th className="px-3 py-2.5">Activa</th></tr>
                  </thead>
                  <tbody className="divide-y divide-linea">
                    {variantes.map((v, i) => (
                      <tr key={clave(v.options, nombres)} className={v.active ? '' : 'opacity-50'}>
                        <td className="px-3 py-2 font-medium">{nombres.map((n) => v.options[n]).join(' / ')}</td>
                        <td className="px-3 py-2"><input inputMode="numeric" value={v.stock} onChange={(e) => setVar(i, { stock: aNum(e.target.value) ?? 0 })} className="campo h-9 w-20 px-2" aria-label="Stock" /></td>
                        <td className="px-3 py-2"><input inputMode="numeric" value={numOVacio(v.price)} onChange={(e) => setVar(i, { price: aNum(e.target.value) })} placeholder={String(d.price || '')} className="campo h-9 w-28 px-2" aria-label="Precio" /></td>
                        <td className="px-3 py-2"><input inputMode="numeric" value={numOVacio(v.compareAtPrice)} onChange={(e) => setVar(i, { compareAtPrice: aNum(e.target.value) })} className="campo h-9 w-28 px-2" aria-label="Precio anterior" /></td>
                        <td className="px-3 py-2"><input value={v.sku} onChange={(e) => setVar(i, { sku: e.target.value })} className="campo h-9 w-28 px-2" aria-label="SKU" /></td>
                        <td className="px-3 py-2 text-center"><input type="checkbox" checked={v.active} onChange={(e) => setVar(i, { active: e.target.checked })} className="size-4 accent-marca-600" aria-label="Activa" /></td>
                      </tr>
                    ))}
                  </tbody>
                </table>
                <p className="border-t border-linea px-3 py-2 text-xs text-suave">Si el precio propio queda vacío, se usa el precio general del producto.</p>
              </div>
            )}
          </section>

          <section className={seccion}>
            <h2 className="font-semibold">SEO</h2>
            <div className="mt-4 grid gap-4">
              <div><label className={lbl} htmlFor="p-st">Título para buscadores</label><input id="p-st" value={d.seoTitle} maxLength={160} onChange={(e) => set('seoTitle', e.target.value)} placeholder={d.name} className="campo" /></div>
              <div><label className={lbl} htmlFor="p-sd">Descripción para buscadores</label><textarea id="p-sd" value={d.seoDescription} maxLength={320} onChange={(e) => set('seoDescription', e.target.value)} placeholder={d.shortDescription} rows={2} className="campo h-auto py-3" /></div>
              <div className="rounded-xl bg-fondo p-4 text-sm">
                <p className="text-[13px] text-emerald-800">tutienda.com.ar › producto › {d.slug || slugify(d.name)}</p>
                <p className="mt-0.5 text-lg text-[#1a0dab]">{d.seoTitle || d.name || 'Nombre del producto'} · BBM STORE</p>
                <p className="line-clamp-2 text-texto">{d.seoDescription || d.shortDescription || 'Descripción del producto.'}</p>
              </div>
            </div>
          </section>
        </div>

        <aside className="space-y-6">
          <section className={seccion}>
            <h2 className="mb-4 font-semibold">Precio</h2>
            <div className="grid gap-4">
              <div><label className={lbl} htmlFor="p-precio">Precio de venta ($) <span className="font-normal text-suave">vacío = a consultar</span></label><input id="p-precio" inputMode="numeric" value={d.price || ''} onChange={(e) => set('price', aNum(e.target.value) ?? 0)} placeholder="A consultar" className="campo text-lg font-semibold" /></div>
              <div><label className={lbl} htmlFor="p-antes">Precio anterior ($) <span className="font-normal text-suave">para mostrar oferta</span></label><input id="p-antes" inputMode="numeric" value={numOVacio(d.compareAtPrice)} onChange={(e) => set('compareAtPrice', aNum(e.target.value))} className="campo" /></div>
              {off > 0 ? <p className="rounded-lg bg-red-50 px-3 py-2 text-sm font-semibold text-oferta">Se muestra con {off}% OFF y aparece en Ofertas</p>
                : d.compareAtPrice ? <p className="text-xs text-suave">El precio anterior debe ser mayor al de venta para mostrar la oferta.</p> : null}
            </div>
          </section>
          <section className={seccion}>
            <h2 className="mb-4 font-semibold">Inventario</h2>
            <label className="flex items-center gap-2.5 text-sm"><input type="checkbox" checked={d.trackStock} onChange={(e) => set('trackStock', e.target.checked)} className="size-4 accent-marca-600" />Controlar stock</label>
            {d.trackStock && !variantes.length && <div className="mt-4"><label className={lbl} htmlFor="p-stock">Stock disponible</label><input id="p-stock" inputMode="numeric" value={d.stock} onChange={(e) => set('stock', aNum(e.target.value) ?? 0)} className="campo" /></div>}
            {d.trackStock && variantes.length > 0 && <p className="mt-3 text-sm text-suave">Stock total: <b className="text-tinta">{variantes.filter((v) => v.active).reduce((s, v) => s + v.stock, 0)}</b> (se carga por variante).</p>}
            {!d.trackStock && <p className="mt-3 text-sm text-suave">Se puede pedir siempre; confirmás la disponibilidad por WhatsApp.</p>}
          </section>
          <section className={seccion}>
            <h2 className="mb-4 font-semibold">Visibilidad</h2>
            <div className="space-y-3 text-sm">
              <label className="flex items-start gap-2.5"><input type="checkbox" checked={d.active} onChange={(e) => set('active', e.target.checked)} className="mt-0.5 size-4 accent-marca-600" /><span><b className="font-medium">Publicado</b><span className="block text-suave">Visible en la tienda</span></span></label>
              <label className="flex items-start gap-2.5"><input type="checkbox" checked={d.featured} onChange={(e) => set('featured', e.target.checked)} className="mt-0.5 size-4 accent-marca-600" /><span><b className="font-medium">Destacado</b><span className="block text-suave">Aparece en “Recomendados” del inicio</span></span></label>
              <label className="flex items-start gap-2.5"><input type="checkbox" checked={d.isNew} onChange={(e) => set('isNew', e.target.checked)} className="mt-0.5 size-4 accent-marca-600" /><span><b className="font-medium">Novedad</b><span className="block text-suave">Etiqueta “Nuevo” y sección Novedades</span></span></label>
            </div>
          </section>
          {d.id && (
            <section className={seccion}>
              <h2 className="font-semibold">Zona de riesgo</h2>
              <button type="button" onClick={() => {
                if (!confirm('¿Eliminar este producto? Los pedidos existentes conservan su detalle.')) return;
                iniciar(async () => { const r = await eliminarProducto(d.id!); if (r.error) setMensaje(r); else router.replace('/admin/productos'); });
              }} className="mt-3 text-sm font-semibold text-oferta hover:underline">Eliminar producto</button>
            </section>
          )}
        </aside>
      </div>

      <div className="fixed inset-x-0 bottom-0 z-20 border-t border-linea bg-white/95 backdrop-blur lg:left-60">
        <div className="mx-auto flex max-w-[1400px] items-center justify-end gap-3 px-4 py-3 sm:px-6 lg:px-8">
          {mensaje?.error && <p role="alert" className="mr-auto text-sm font-medium text-oferta">{mensaje.error}</p>}
          {mensaje?.ok && <p role="status" className="mr-auto text-sm font-medium text-emerald-700">Producto guardado.</p>}
          {d.id && d.slug && <Link href={`/producto/${d.slug}`} target="_blank" className="btn-secundario h-11">Ver en la tienda</Link>}
          <button type="button" onClick={guardar} disabled={pendiente} className="btn-primario h-11">{pendiente ? 'Guardando…' : d.id ? 'Guardar cambios' : 'Crear producto'}</button>
        </div>
      </div>
    </div>
  );
}

function GestorFotos({ productId, iniciales }: { productId: number; iniciales: { id: number; url: string; alt: string | null }[] }) {
  const [imgs, setImgs] = useState(iniciales);
  const [error, setError] = useState<string | null>(null);
  const [subiendo, iniciar] = useTransition();
  const input = useRef<HTMLInputElement>(null);
  const subir = (files: FileList | null) => {
    if (!files?.length) return;
    const fd = new FormData();
    [...files].forEach((f) => fd.append('fotos', f));
    setError(null);
    iniciar(async () => {
      const r = await subirFotos(productId, fd);
      if (r.error) setError(r.error); else if (r.imagenes) setImgs(r.imagenes);
      if (input.current) input.current.value = '';
    });
  };
  const mover = (i: number, d: -1 | 1) => {
    const n = [...imgs]; const j = i + d;
    if (j < 0 || j >= n.length) return;
    [n[i], n[j]] = [n[j], n[i]];
    setImgs(n);
    ordenarFotos(productId, n.map((x) => x.id)).then((r) => r.error && setError(r.error));
  };
  return (
    <section className="rounded-2xl bg-white p-5 ring-1 ring-linea sm:p-6">
      <div className="flex items-center justify-between"><h2 className="font-semibold">Fotos</h2><span className="text-xs text-suave">La primera es la principal · JPG, PNG o WebP hasta 8 MB</span></div>
      <div className="mt-4 grid grid-cols-3 gap-3 sm:grid-cols-4 lg:grid-cols-5">
        {imgs.map((im, i) => (
          <figure key={im.id} className={clsx('group relative aspect-square overflow-hidden rounded-xl bg-fondo ring-1', i === 0 ? 'ring-2 ring-marca-600' : 'ring-linea')}>
            <Image src={im.url} alt={im.alt ?? ''} fill sizes="160px" className="object-cover" />
            {i === 0 && <span className="absolute left-1.5 top-1.5 rounded bg-marca-600 px-1.5 py-0.5 text-[10px] font-bold text-white">Principal</span>}
            <div className="absolute inset-x-1.5 bottom-1.5 flex justify-between gap-1 opacity-100 transition sm:opacity-0 sm:group-hover:opacity-100">
              <span className="flex gap-1">
                <button type="button" onClick={() => mover(i, -1)} disabled={i === 0} className="grid size-7 place-items-center rounded-lg bg-white/95 shadow disabled:opacity-40" aria-label="Mover antes"><Icono nombre="izquierda" className="size-4" /></button>
                <button type="button" onClick={() => mover(i, 1)} disabled={i === imgs.length - 1} className="grid size-7 place-items-center rounded-lg bg-white/95 shadow disabled:opacity-40" aria-label="Mover después"><Icono nombre="derecha" className="size-4" /></button>
              </span>
              <span className="flex gap-1">
                <button type="button" onClick={() => { const alt = prompt('Texto alternativo (describe la foto para accesibilidad y SEO):', im.alt ?? ''); if (alt != null) { textoAlternativo(productId, im.id, alt); setImgs(imgs.map((x) => (x.id === im.id ? { ...x, alt } : x))); } }} className="grid size-7 place-items-center rounded-lg bg-white/95 text-[10px] font-bold shadow" aria-label="Editar texto alternativo">ALT</button>
                <button type="button" onClick={() => { if (confirm('¿Borrar esta foto?')) { setImgs(imgs.filter((x) => x.id !== im.id)); borrarFoto(productId, im.id); } }} className="grid size-7 place-items-center rounded-lg bg-white/95 text-oferta shadow" aria-label="Borrar foto"><Icono nombre="tacho" className="size-4" /></button>
              </span>
            </div>
          </figure>
        ))}
        <button type="button" onClick={() => input.current?.click()} disabled={subiendo}
          onDragOver={(e) => e.preventDefault()} onDrop={(e) => { e.preventDefault(); subir(e.dataTransfer.files); }}
          className="grid aspect-square place-items-center rounded-xl border-2 border-dashed border-linea text-center text-xs font-semibold text-suave hover:border-marca-400 hover:text-marca-700">
          <span><Icono nombre="imagen" className="mx-auto mb-1 size-6" />{subiendo ? 'Subiendo…' : 'Agregar fotos'}</span>
        </button>
      </div>
      <input ref={input} type="file" accept="image/jpeg,image/png,image/webp,image/avif" multiple hidden onChange={(e) => subir(e.target.files)} />
      {error && <p className="mt-3 text-sm font-medium text-oferta">{error}</p>}
    </section>
  );
}
