'use client';
import { useState, useTransition } from 'react';
import { Icono } from '@/components/ui/Icono';
import { guardarAjustes } from '@/lib/servidor/acciones/ajustes';
import { linkWhatsApp, type Ajustes, type MetodoEntrega } from '@/lib/ajustes';
import { slugify } from '@/lib/formato';

const ICONOS = ['camion', 'escudo', 'whatsapp', 'cambio', 'tarjeta', 'caja', 'candado', 'etiqueta', 'reloj'];

export function EditorAjustes({ inicial }: { inicial: Ajustes }) {
  const [a, setA] = useState(inicial);
  const [msj, setMsj] = useState<{ ok?: boolean; error?: string } | null>(null);
  const [pend, iniciar] = useTransition();
  const set = <K extends keyof Ajustes>(k: K, v: Ajustes[K]) => setA((x) => ({ ...x, [k]: v }));
  const setMetodo = (i: number, c: Partial<MetodoEntrega>) => set('metodosEntrega', a.metodosEntrega.map((m, n) => (n === i ? { ...m, ...c } : m)));
  const sec = 'rounded-2xl bg-white p-5 ring-1 ring-linea sm:p-6';
  const lbl = 'grid gap-1.5 text-[13px] font-semibold text-texto';
  const lista = (k: 'mensajesBarra' | 'mediosDePago', ph: string) => (
    <div className="grid gap-2">
      {a[k].map((v, i) => (
        <div key={i} className="flex gap-2">
          <input value={v} onChange={(e) => set(k, a[k].map((x, n) => (n === i ? e.target.value : x)))} className="campo h-10" placeholder={ph} />
          <button type="button" onClick={() => set(k, a[k].filter((_, n) => n !== i))} className="grid size-10 shrink-0 place-items-center rounded-xl ring-1 ring-linea text-suave hover:text-oferta" aria-label="Quitar"><Icono nombre="tacho" className="size-4" /></button>
        </div>
      ))}
      <button type="button" onClick={() => set(k, [...a[k], ''])} className="w-fit text-sm font-semibold text-marca-700">+ Agregar</button>
    </div>
  );
  return (
    <div className="space-y-6 pb-24">
      <section className={sec}>
        <h2 className="font-semibold">WhatsApp comercial</h2>
        <p className="mt-1 text-sm text-suave">A este número llegan todos los pedidos. Formato internacional, solo números, sin “+”, espacios ni guiones. Para Argentina: 549 + código de área sin 0 + número sin 15. Ej.: 5491123456789.</p>
        <div className="mt-4 grid gap-4 sm:grid-cols-2">
          <label className={lbl}>Número de WhatsApp<input value={a.whatsapp} onChange={(e) => set('whatsapp', e.target.value.replace(/\D/g, ''))} inputMode="numeric" placeholder="5491123456789" className="campo h-11 font-mono" /></label>
          <label className={lbl}>Cómo se muestra en la tienda<input value={a.telefonoVisible} onChange={(e) => set('telefonoVisible', e.target.value)} placeholder="11 2345-6789" className="campo h-11" /></label>
        </div>
        {a.whatsapp.length >= 10 && <a href={linkWhatsApp(a.whatsapp, 'Prueba de configuración de BBM STORE')} target="_blank" rel="noopener noreferrer" className="mt-3 inline-flex items-center gap-1.5 text-sm font-semibold text-whatsapp"><Icono nombre="whatsapp" className="size-4" />Probar el enlace</a>}
      </section>

      <section className={sec}>
        <h2 className="font-semibold">Precios en la tienda</h2>
        <label className="mt-3 flex cursor-pointer items-start gap-3 text-sm text-texto">
          <input type="checkbox" checked={a.mostrarPrecios} onChange={(e) => set('mostrarPrecios', e.target.checked)} className="mt-0.5 size-[18px] accent-marca-600" />
          <span><b className="block text-tinta">Mostrar precios</b>Desactivado: el catálogo no muestra precios, ofertas ni cupones, y cada pedido llega por WhatsApp para cotizarlo. Activado: se muestran los precios cargados (los productos sin precio siguen como “a consultar”).</span>
        </label>
      </section>

      <section className={sec}>
        <h2 className="font-semibold">Datos de la tienda</h2>
        <div className="mt-4 grid gap-4 sm:grid-cols-2">
          <label className={lbl}>Nombre<input value={a.nombreTienda} onChange={(e) => set('nombreTienda', e.target.value)} className="campo h-11" /></label>
          <label className={lbl}>Email de contacto<input type="email" value={a.email} onChange={(e) => set('email', e.target.value)} className="campo h-11" /></label>
          <label className={lbl}>Dirección del local (opcional)<input value={a.direccion} onChange={(e) => set('direccion', e.target.value)} className="campo h-11" /></label>
          <label className={lbl}>Horario de atención<input value={a.horario} onChange={(e) => set('horario', e.target.value)} placeholder="Lunes a viernes de 9 a 18 h" className="campo h-11" /></label>
          <label className={`${lbl} sm:col-span-2`}>Descripción breve (pie de página y buscadores)<textarea value={a.descripcion} onChange={(e) => set('descripcion', e.target.value)} rows={2} className="campo h-auto py-2.5" /></label>
          <label className={lbl}>Instagram<input value={a.instagram} onChange={(e) => set('instagram', e.target.value)} placeholder="https://instagram.com/…" className="campo h-11" /></label>
          <label className={lbl}>Facebook<input value={a.facebook} onChange={(e) => set('facebook', e.target.value)} placeholder="https://facebook.com/…" className="campo h-11" /></label>
          <label className={lbl}>TikTok<input value={a.tiktok} onChange={(e) => set('tiktok', e.target.value)} placeholder="https://tiktok.com/@…" className="campo h-11" /></label>
          <label className={lbl}>Aviso de stock bajo desde (unidades)<input type="number" min={0} value={a.umbralStockBajo} onChange={(e) => set('umbralStockBajo', Math.max(0, Number(e.target.value) || 0))} className="campo h-11" /></label>
        </div>
      </section>

      <section className={sec}>
        <h2 className="font-semibold">Entregas</h2>
        <p className="mt-1 text-sm text-suave">Modalidades que el cliente elige al finalizar la compra. Dejá el costo vacío si lo informás por WhatsApp según la zona.</p>
        <div className="mt-4 space-y-4">
          {a.metodosEntrega.map((m, i) => (
            <div key={i} className="grid gap-3 rounded-xl p-4 ring-1 ring-linea sm:grid-cols-2">
              <label className={lbl}>Nombre<input value={m.nombre} onChange={(e) => setMetodo(i, { nombre: e.target.value, ...(m.id.startsWith('nuevo') ? { id: slugify(e.target.value).slice(0, 40) || m.id } : {}) })} className="campo h-10" /></label>
              <label className={lbl}>Costo ($)<input inputMode="numeric" value={m.costo ?? ''} placeholder="A confirmar" onChange={(e) => setMetodo(i, { costo: e.target.value === '' ? null : Number(e.target.value.replace(/\D/g, '')) })} className="campo h-10" /></label>
              <label className={`${lbl} sm:col-span-2`}>Descripción<input value={m.descripcion} onChange={(e) => setMetodo(i, { descripcion: e.target.value })} className="campo h-10" /></label>
              <label className={lbl}>Gratis desde ($, opcional)<input inputMode="numeric" value={m.gratisDesde ?? ''} onChange={(e) => setMetodo(i, { gratisDesde: e.target.value === '' ? null : Number(e.target.value.replace(/\D/g, '')) })} className="campo h-10" /></label>
              <div className="flex flex-wrap items-end gap-4 text-sm">
                <label className="flex items-center gap-2"><input type="checkbox" checked={m.requiereDireccion} onChange={(e) => setMetodo(i, { requiereDireccion: e.target.checked })} className="accent-marca-600" />Pide dirección</label>
                <label className="flex items-center gap-2"><input type="checkbox" checked={m.activo} onChange={(e) => setMetodo(i, { activo: e.target.checked })} className="accent-marca-600" />Habilitada</label>
                <button type="button" onClick={() => set('metodosEntrega', a.metodosEntrega.filter((_, n) => n !== i))} className="ml-auto font-semibold text-oferta">Quitar</button>
              </div>
            </div>
          ))}
          <button type="button" onClick={() => set('metodosEntrega', [...a.metodosEntrega, { id: `nuevo-${Date.now().toString(36)}`, nombre: '', descripcion: '', costo: null, gratisDesde: null, requiereDireccion: true, activo: true }])} className="text-sm font-semibold text-marca-700">+ Agregar modalidad</button>
        </div>
      </section>

      <section className={sec}>
        <h2 className="font-semibold">Pagos y mensajes</h2>
        <div className="mt-4 grid gap-6 sm:grid-cols-2">
          <div><p className="mb-2 text-[13px] font-semibold text-texto">Medios de pago que aceptás</p>{lista('mediosDePago', 'Ej.: Transferencia bancaria')}</div>
          <div><p className="mb-2 text-[13px] font-semibold text-texto">Mensajes de la barra superior</p>{lista('mensajesBarra', 'Ej.: Envíos a todo el país')}</div>
        </div>
        <p className="mb-2 mt-6 text-[13px] font-semibold text-texto">Beneficios del inicio</p>
        <div className="grid gap-3">
          {a.beneficios.map((b, i) => (
            <div key={i} className="grid gap-2 sm:grid-cols-[130px_1fr_1.5fr_auto]">
              <select value={b.icono} onChange={(e) => set('beneficios', a.beneficios.map((x, n) => (n === i ? { ...x, icono: e.target.value } : x)))} className="campo h-10" aria-label="Ícono">{ICONOS.map((ic) => <option key={ic}>{ic}</option>)}</select>
              <input value={b.titulo} onChange={(e) => set('beneficios', a.beneficios.map((x, n) => (n === i ? { ...x, titulo: e.target.value } : x)))} placeholder="Título" className="campo h-10" />
              <input value={b.texto} onChange={(e) => set('beneficios', a.beneficios.map((x, n) => (n === i ? { ...x, texto: e.target.value } : x)))} placeholder="Texto" className="campo h-10" />
              <button type="button" onClick={() => set('beneficios', a.beneficios.filter((_, n) => n !== i))} className="grid size-10 place-items-center rounded-xl ring-1 ring-linea text-suave hover:text-oferta" aria-label="Quitar"><Icono nombre="tacho" className="size-4" /></button>
            </div>
          ))}
          {a.beneficios.length < 6 && <button type="button" onClick={() => set('beneficios', [...a.beneficios, { icono: 'escudo', titulo: '', texto: '' }])} className="w-fit text-sm font-semibold text-marca-700">+ Agregar beneficio</button>}
        </div>
      </section>

      <section className={sec}>
        <h2 className="font-semibold">Páginas de ayuda</h2>
        <p className="mt-1 text-sm text-suave">Si un texto queda vacío, su página no se publica.</p>
        <div className="mt-4 grid gap-4">
          <label className={lbl}>Envíos y entregas<textarea value={a.textoEnvios} onChange={(e) => set('textoEnvios', e.target.value)} rows={4} className="campo h-auto py-2.5" /></label>
          <label className={lbl}>Formas de pago<textarea value={a.textoPagos} onChange={(e) => set('textoPagos', e.target.value)} rows={4} className="campo h-auto py-2.5" /></label>
          <label className={lbl}>Cambios y devoluciones<textarea value={a.textoCambios} onChange={(e) => set('textoCambios', e.target.value)} rows={4} className="campo h-auto py-2.5" /></label>
        </div>
      </section>

      <section className={sec}>
        <h2 className="font-semibold">Medición</h2>
        <p className="mt-1 text-sm text-suave">Se activan cuando cargás los identificadores. Registran visitas, productos vistos, agregados al carrito, inicio de compra y pedidos generados.</p>
        <div className="mt-4 grid gap-4 sm:grid-cols-2">
          <label className={lbl}>Google Analytics 4 (ID de medición)<input value={a.googleAnalyticsId} onChange={(e) => set('googleAnalyticsId', e.target.value.trim().toUpperCase())} placeholder="G-XXXXXXXXXX" className="campo h-11 font-mono" /></label>
          <label className={lbl}>Meta Pixel (ID)<input value={a.metaPixelId} onChange={(e) => set('metaPixelId', e.target.value.replace(/\D/g, ''))} placeholder="123456789012345" className="campo h-11 font-mono" /></label>
        </div>
      </section>

      <div className="fixed inset-x-0 bottom-0 z-20 border-t border-linea bg-white/95 backdrop-blur lg:left-60">
        <div className="mx-auto flex max-w-[1400px] items-center justify-end gap-3 px-4 py-3 sm:px-6 lg:px-8">
          {msj?.error && <p role="alert" className="mr-auto text-sm font-medium text-oferta">{msj.error}</p>}
          {msj?.ok && <p role="status" className="mr-auto text-sm font-medium text-emerald-700">Configuración guardada.</p>}
          <button type="button" disabled={pend} onClick={() => iniciar(async () => setMsj(await guardarAjustes({ ...a, mensajesBarra: a.mensajesBarra.filter(Boolean), mediosDePago: a.mediosDePago.filter(Boolean), beneficios: a.beneficios.filter((b) => b.titulo) })))} className="btn-primario h-11">{pend ? 'Guardando…' : 'Guardar configuración'}</button>
        </div>
      </div>
    </div>
  );
}
