'use client';
import Image from 'next/image';
import { Icono } from '@/components/ui/Icono';
import { Campo, FormModal, BotonEliminar } from './Modal';
import { eliminarBanner, eliminarCategoria, eliminarCupon, guardarBanner, guardarCategoria, guardarCupon } from '@/lib/servidor/acciones/catalogo';
import type { Banner, Category, Coupon } from '@/db/schema';

const fechaLocal = (d: Date | null) => (d ? new Date(d.getTime() - d.getTimezoneOffset() * 60000).toISOString().slice(0, 16) : '');

function CampoImagen({ actual }: { actual: string | null }) {
  return (
    <div className="grid gap-2">
      <Campo etiqueta="Imagen" ayuda="JPG, PNG o WebP hasta 8 MB. Se optimiza automáticamente."><input type="file" name="imagen" accept="image/jpeg,image/png,image/webp,image/avif" className="text-sm font-normal file:mr-3 file:rounded-lg file:border-0 file:bg-fondo file:px-3 file:py-2 file:font-semibold" /></Campo>
      {actual && (
        <div className="flex items-center gap-3">
          <span className="relative h-14 w-20 overflow-hidden rounded-lg bg-fondo"><Image src={actual} alt="" fill sizes="80px" className="object-cover" /></span>
          <label className="flex items-center gap-2 text-sm"><input type="checkbox" name="quitarImagen" className="accent-marca-600" />Quitar imagen</label>
        </div>
      )}
    </div>
  );
}

export function FormCategoria({ c, raices, esAdmin }: { c?: Category; raices: Category[]; esAdmin: boolean }) {
  return (
    <span className="flex items-center gap-3">
      <FormModal titulo={c ? `Editar ${c.name}` : 'Nueva categoría'} accion={guardarCategoria}
        boton={c ? 'Editar' : <><Icono nombre="mas" className="size-4" grosor={2.4} />Nueva categoría</>} claseBoton={c ? 'text-[13px] font-semibold text-marca-700 hover:underline' : 'btn-primario h-10'}>
        {c && <input type="hidden" name="id" value={c.id} />}
        <Campo etiqueta="Nombre"><input name="name" defaultValue={c?.name} required className="campo h-11" /></Campo>
        <div className="grid gap-4 sm:grid-cols-2">
          <Campo etiqueta="Pertenece a"><select name="parentId" defaultValue={c?.parentId ?? ''} className="campo h-11"><option value="">Es una categoría principal</option>{raices.filter((r) => r.id !== c?.id).map((r) => <option key={r.id} value={r.id}>{r.name}</option>)}</select></Campo>
          <Campo etiqueta="Orden" ayuda="Menor número aparece primero"><input name="sortOrder" type="number" defaultValue={c?.sortOrder ?? 0} className="campo h-11" /></Campo>
        </div>
        <Campo etiqueta="URL" ayuda="Se genera sola a partir del nombre si la dejás vacía"><input name="slug" defaultValue={c?.slug} className="campo h-11" /></Campo>
        <Campo etiqueta="Descripción"><textarea name="description" defaultValue={c?.description ?? ''} rows={2} className="campo h-auto py-2.5" /></Campo>
        <CampoImagen actual={c?.imageUrl ?? null} />
        <Campo etiqueta="Título SEO"><input name="seoTitle" defaultValue={c?.seoTitle ?? ''} className="campo h-11" /></Campo>
        <Campo etiqueta="Descripción SEO"><textarea name="seoDescription" defaultValue={c?.seoDescription ?? ''} rows={2} className="campo h-auto py-2.5" /></Campo>
        <label className="flex items-center gap-2 text-sm"><input type="checkbox" name="active" defaultChecked={c?.active ?? true} className="size-4 accent-marca-600" />Visible en la tienda</label>
      </FormModal>
      {c && esAdmin && <BotonEliminar accion={() => eliminarCategoria(c.id)} confirmar={`¿Eliminar "${c.name}"? Sus productos quedan sin categoría y sus subcategorías pasan a ser principales.`} />}
    </span>
  );
}

export function FormBanner({ b }: { b?: Banner }) {
  return (
    <span className="flex items-center gap-3">
      <FormModal titulo={b ? 'Editar banner' : 'Nuevo banner'} accion={guardarBanner}
        boton={b ? 'Editar' : <><Icono nombre="mas" className="size-4" grosor={2.4} />Nuevo banner</>} claseBoton={b ? 'text-[13px] font-semibold text-marca-700 hover:underline' : 'btn-primario h-10'}>
        {b && <input type="hidden" name="id" value={b.id} />}
        <Campo etiqueta="Etiqueta superior (opcional)"><input name="eyebrow" defaultValue={b?.eyebrow ?? ''} placeholder="Ej.: Semana del hogar" className="campo h-11" /></Campo>
        <Campo etiqueta="Título"><input name="title" defaultValue={b?.title} required className="campo h-11" /></Campo>
        <Campo etiqueta="Texto"><textarea name="subtitle" defaultValue={b?.subtitle ?? ''} rows={2} className="campo h-auto py-2.5" /></Campo>
        <div className="grid gap-4 sm:grid-cols-2">
          <Campo etiqueta="Texto del botón"><input name="ctaLabel" defaultValue={b?.ctaLabel ?? ''} placeholder="Ver ofertas" className="campo h-11" /></Campo>
          <Campo etiqueta="Enlace del botón"><input name="ctaHref" defaultValue={b?.ctaHref ?? ''} placeholder="/ofertas" className="campo h-11" /></Campo>
          <Campo etiqueta="Estilo"><select name="theme" defaultValue={b?.theme ?? 'azul'} className="campo h-11"><option value="azul">Fondo azul institucional</option><option value="claro">Fondo claro</option></select></Campo>
          <Campo etiqueta="Orden"><input name="sortOrder" type="number" defaultValue={b?.sortOrder ?? 0} className="campo h-11" /></Campo>
          <Campo etiqueta="Desde (opcional)"><input name="startsAt" type="datetime-local" defaultValue={fechaLocal(b?.startsAt ?? null)} className="campo h-11" /></Campo>
          <Campo etiqueta="Hasta (opcional)"><input name="endsAt" type="datetime-local" defaultValue={fechaLocal(b?.endsAt ?? null)} className="campo h-11" /></Campo>
        </div>
        <CampoImagen actual={b?.imageUrl ?? null} />
        <label className="flex items-center gap-2 text-sm"><input type="checkbox" name="active" defaultChecked={b?.active ?? true} className="size-4 accent-marca-600" />Activo</label>
      </FormModal>
      {b && <BotonEliminar accion={() => eliminarBanner(b.id)} confirmar="¿Eliminar este banner?" />}
    </span>
  );
}

export function FormCupon({ c }: { c?: Coupon }) {
  return (
    <span className="flex items-center gap-3">
      <FormModal titulo={c ? `Editar cupón ${c.code}` : 'Nuevo cupón'} accion={guardarCupon}
        boton={c ? 'Editar' : <><Icono nombre="mas" className="size-4" grosor={2.4} />Nuevo cupón</>} claseBoton={c ? 'text-[13px] font-semibold text-marca-700 hover:underline' : 'btn-primario h-10'}>
        {c && <input type="hidden" name="id" value={c.id} />}
        <div className="grid gap-4 sm:grid-cols-2">
          <Campo etiqueta="Código"><input name="code" defaultValue={c?.code} required placeholder="BIENVENIDA10" className="campo h-11 uppercase" /></Campo>
          <Campo etiqueta="Tipo"><select name="type" defaultValue={c?.type ?? 'porcentaje'} className="campo h-11"><option value="porcentaje">Porcentaje (%)</option><option value="monto">Monto fijo ($)</option></select></Campo>
          <Campo etiqueta="Valor"><input name="value" type="number" min={1} defaultValue={c?.value} required className="campo h-11" /></Campo>
          <Campo etiqueta="Compra mínima ($)"><input name="minSubtotal" type="number" min={0} defaultValue={c?.minSubtotal ?? 0} className="campo h-11" /></Campo>
          <Campo etiqueta="Usos máximos" ayuda="Vacío = sin límite"><input name="maxUses" type="number" min={1} defaultValue={c?.maxUses ?? ''} className="campo h-11" /></Campo>
          <div />
          <Campo etiqueta="Desde (opcional)"><input name="startsAt" type="datetime-local" defaultValue={fechaLocal(c?.startsAt ?? null)} className="campo h-11" /></Campo>
          <Campo etiqueta="Hasta (opcional)"><input name="endsAt" type="datetime-local" defaultValue={fechaLocal(c?.endsAt ?? null)} className="campo h-11" /></Campo>
        </div>
        <Campo etiqueta="Descripción (la ve el cliente)"><input name="description" defaultValue={c?.description ?? ''} placeholder="10% de descuento en tu primera compra" className="campo h-11" /></Campo>
        <label className="flex items-center gap-2 text-sm"><input type="checkbox" name="active" defaultChecked={c?.active ?? true} className="size-4 accent-marca-600" />Activo</label>
      </FormModal>
      {c && <BotonEliminar accion={() => eliminarCupon(c.id)} confirmar={`¿Eliminar el cupón ${c.code}?`} />}
    </span>
  );
}
