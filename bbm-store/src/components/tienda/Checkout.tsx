'use client';
import Link from 'next/link';
import Image from 'next/image';
import { useEffect, useState } from 'react';
import { useRouter } from 'next/navigation';
import { clsx } from 'clsx';
import { Icono } from '@/components/ui/Icono';
import { useCarrito, useCliente } from '@/lib/carrito';
import { useCotizacion } from '@/lib/useCotizacion';
import { useMontado } from '@/lib/useMontado';
import { pesos, soloDigitos } from '@/lib/formato';
import { useMostrarPrecios } from '@/components/tienda/ModoPrecios';
import { evento } from '@/lib/analitica';
import type { MetodoEntrega } from '@/lib/ajustes';
import { CampoCupon, Resumen } from './ContenidoCarrito';

const PROVINCIAS = ['Buenos Aires', 'Ciudad Autónoma de Buenos Aires', 'Catamarca', 'Chaco', 'Chubut', 'Córdoba', 'Corrientes', 'Entre Ríos', 'Formosa', 'Jujuy', 'La Pampa', 'La Rioja', 'Mendoza', 'Misiones', 'Neuquén', 'Río Negro', 'Salta', 'San Juan', 'San Luis', 'Santa Cruz', 'Santa Fe', 'Santiago del Estero', 'Tierra del Fuego', 'Tucumán'];

type Datos = { nombre: string; telefono: string; provincia: string; localidad: string; direccion: string; codigoPostal: string; observaciones: string };
const VACIO: Datos = { nombre: '', telefono: '', provincia: '', localidad: '', direccion: '', codigoPostal: '', observaciones: '' };

function costoTexto(m: MetodoEntrega | undefined, base: number, conPrecios: boolean) {
  if (!m) return { texto: '—', monto: null as number | null };
  if (!conPrecios) return { texto: m.costo === 0 ? 'Sin costo' : 'A coordinar', monto: null };
  if (m.costo == null) return { texto: 'A confirmar', monto: null };
  const monto = m.gratisDesde != null && base >= m.gratisDesde ? 0 : m.costo;
  return { texto: monto === 0 ? 'Sin costo' : pesos(monto), monto };
}

export function Checkout({ metodos, whatsappConfigurado }: { metodos: MetodoEntrega[]; whatsappConfigurado: boolean }) {
  const montado = useMontado();
  const router = useRouter();
  const items = useCarrito((s) => s.items);
  const cupon = useCarrito((s) => s.cupon);
  const setPendiente = useCarrito((s) => s.setPendiente);
  const guardados = useCliente((s) => s.datos);
  const guardarDatos = useCliente((s) => s.guardarDatos);
  const registrarPedido = useCliente((s) => s.registrarPedido);
  const { datos: cot } = useCotizacion(true);
  const mostrarPrecios = useMostrarPrecios();

  const [paso, setPaso] = useState<'datos' | 'resumen'>('datos');
  const [d, setD] = useState<Datos>(VACIO);
  const [entregaId, setEntregaId] = useState(metodos[0]?.id ?? '');
  const [errores, setErrores] = useState<Record<string, string>>({});
  const [error, setError] = useState<string | null>(null);
  const [enviando, setEnviando] = useState(false);
  const [trampa, setTrampa] = useState('');

  useEffect(() => { if (montado) { setD((x) => ({ ...x, ...VACIO, ...guardados, observaciones: '' })); if (guardados.entregaId && metodos.some((m) => m.id === guardados.entregaId)) setEntregaId(guardados.entregaId); } }, [montado]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { if (montado && items.length) evento('begin_checkout', { value: items.reduce((s, i) => s + i.precio * i.cantidad, 0) }); }, [montado]); // eslint-disable-line react-hooks/exhaustive-deps
  useEffect(() => { window.scrollTo({ top: 0 }); }, [paso]);

  if (!montado) return <div className="contenedor min-h-[60vh] pt-10" />;
  if (!items.length) {
    return (
      <div className="contenedor pt-10">
        <div className="rounded-3xl bg-fondo px-6 py-16 text-center">
          <p className="font-display text-xl font-bold">Tu carrito está vacío</p>
          <Link href="/catalogo" className="btn-primario mt-6">Ver productos</Link>
        </div>
      </div>
    );
  }

  const metodo = metodos.find((m) => m.id === entregaId);
  const descuento = cot?.cupon && !cot.cupon.error ? cot.cupon.descuento : 0;
  const subtotal = cot?.subtotal ?? items.reduce((s, i) => s + i.precio * i.cantidad, 0);
  const conPrecios = mostrarPrecios && items.every((i) => i.precio > 0);
  const envio = costoTexto(metodo, subtotal - descuento, conPrecios);
  const problemas = cot?.lineas.some((l) => !l.disponible);
  const set = (k: keyof Datos) => (e: React.ChangeEvent<HTMLInputElement | HTMLSelectElement | HTMLTextAreaElement>) => {
    setD((x) => ({ ...x, [k]: e.target.value }));
    setErrores((x) => ({ ...x, [k]: '' }));
  };

  const validar = () => {
    const e: Record<string, string> = {};
    if (d.nombre.trim().length < 3) e.nombre = 'Ingresá tu nombre y apellido';
    const tel = soloDigitos(d.telefono);
    if (tel.length < 8 || tel.length > 15) e.telefono = 'Ingresá un teléfono válido, con código de área';
    if (!d.provincia) e.provincia = 'Elegí tu provincia';
    if (d.localidad.trim().length < 2) e.localidad = 'Ingresá tu localidad';
    if (metodo?.requiereDireccion && d.direccion.trim().length < 4) e.direccion = 'Ingresá la dirección de entrega';
    if (!metodo) e.entrega = 'Elegí cómo querés recibir tu pedido';
    setErrores(e);
    if (Object.keys(e).length) {
      document.getElementById(`campo-${Object.keys(e)[0]}`)?.focus();
      return false;
    }
    return true;
  };

  const continuar = (e: React.FormEvent) => {
    e.preventDefault();
    if (!validar()) return;
    const { observaciones: _o, ...persistir } = d;
    guardarDatos({ ...persistir, entregaId });
    setPaso('resumen');
  };

  const confirmar = async () => {
    if (enviando) return;
    setEnviando(true); setError(null);
    // Se abre la ventana en el mismo gesto del usuario para que el navegador no la bloquee;
    // recién se dirige a WhatsApp cuando el pedido quedó guardado.
    const ventana = window.open('', '_blank');
    try {
      const r = await fetch('/api/pedidos', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          items: items.map((i) => ({ productId: i.productId, variantId: i.variantId, cantidad: i.cantidad })),
          cliente: d, entregaId, cupon, sitio: trampa || undefined,
        }),
      });
      const res = await r.json();
      if (!r.ok) {
        ventana?.close();
        if (res.campos) {
          const campos: Record<string, string> = {};
          for (const [k, v] of Object.entries(res.campos as Record<string, string>)) campos[k.replace('cliente.', '')] = v;
          setErrores(campos); setPaso('datos');
        }
        setError(res.error ?? 'No pudimos generar el pedido.');
        setEnviando(false);
        return;
      }
      setPendiente({ codigo: res.codigo, token: res.token, url: res.url, creado: Date.now() });
      registrarPedido({ codigo: res.codigo, token: res.token, total: res.total });
      evento('generate_lead', { value: res.total, transaction_id: res.codigo });
      let abierta = false;
      if (ventana && !ventana.closed) {
        try { ventana.location.href = res.url; abierta = true; } catch { abierta = false; }
      }
      if (abierta) fetch(`/api/pedidos/${res.codigo}/whatsapp`, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ token: res.token }), keepalive: true }).catch(() => {});
      router.push(`/pedido/${res.codigo}?t=${res.token}&nuevo=1${abierta ? '&abierto=1' : ''}`);
    } catch {
      ventana?.close();
      setError('No hay conexión. Revisá tu internet y volvé a intentar. Tu carrito sigue guardado.');
      setEnviando(false);
    }
  };

  const campo = (k: keyof Datos, etiqueta: string, props: React.InputHTMLAttributes<HTMLInputElement> = {}) => (
    <div>
      <label htmlFor={`campo-${k}`} className="etiqueta-campo">{etiqueta}</label>
      <input id={`campo-${k}`} value={d[k]} onChange={set(k)} aria-invalid={Boolean(errores[k])} aria-describedby={errores[k] ? `err-${k}` : undefined} className="campo" {...props} />
      {errores[k] && <p id={`err-${k}`} className="mt-1.5 text-[13px] font-medium text-oferta">{errores[k]}</p>}
    </div>
  );

  return (
    <div className="contenedor pt-6 sm:pt-10">
      <div className="flex items-center gap-3 text-[13px] font-semibold">
        <Link href="/carrito" className="text-suave hover:text-tinta">Carrito</Link>
        <Icono nombre="derecha" className="size-3.5 text-suave" />
        <button type="button" onClick={() => setPaso('datos')} className={paso === 'datos' ? 'text-marca-700' : 'text-suave hover:text-tinta'}>Tus datos</button>
        <Icono nombre="derecha" className="size-3.5 text-suave" />
        <span className={paso === 'resumen' ? 'text-marca-700' : 'text-suave'}>Confirmación</span>
      </div>
      <h1 className="mt-3 font-display text-[28px] font-extrabold tracking-tight sm:text-4xl">{paso === 'datos' ? 'Finalizar compra' : 'Revisá tu pedido'}</h1>

      {!whatsappConfigurado && (
        <p className="mt-5 flex items-center gap-2 rounded-xl bg-amber-50 px-4 py-3 text-sm text-amber-900 ring-1 ring-amber-200"><Icono nombre="alerta" className="size-5" />La tienda todavía no configuró su WhatsApp comercial, por eso no se pueden enviar pedidos por el momento.</p>
      )}
      {error && <p role="alert" className="mt-5 flex items-center gap-2 rounded-xl bg-red-50 px-4 py-3 text-sm font-medium text-oferta ring-1 ring-red-200"><Icono nombre="alerta" className="size-5 shrink-0" />{error}</p>}

      <div className="mt-7 grid grid-cols-1 gap-8 lg:grid-cols-[minmax(0,1fr)_400px] lg:gap-12">
        {paso === 'datos' ? (
          <form id="form-datos" onSubmit={continuar} noValidate className="min-w-0 space-y-8">
            <input type="text" name="sitio" value={trampa} onChange={(e) => setTrampa(e.target.value)} tabIndex={-1} autoComplete="off" aria-hidden className="absolute -left-[9999px] h-0 w-0 opacity-0" />
            <fieldset className="space-y-4">
              <legend className="mb-4 flex items-center gap-2.5 font-display text-lg font-bold"><span className="grid size-7 place-items-center rounded-full bg-marca-600 text-sm text-white">1</span>Tus datos</legend>
              <div className="grid gap-4 sm:grid-cols-2">
                {campo('nombre', 'Nombre y apellido', { autoComplete: 'name', required: true })}
                {campo('telefono', 'Teléfono (WhatsApp)', { type: 'tel', autoComplete: 'tel', inputMode: 'tel', placeholder: 'Ej.: 11 2345 6789', required: true })}
              </div>
            </fieldset>

            <fieldset>
              <legend className="mb-4 flex items-center gap-2.5 font-display text-lg font-bold"><span className="grid size-7 place-items-center rounded-full bg-marca-600 text-sm text-white">2</span>Entrega</legend>
              {metodos.length === 0 ? <p className="text-sm text-oferta">No hay modalidades de entrega habilitadas.</p> : (
                <div className="grid gap-3" role="radiogroup" id="campo-entrega" tabIndex={-1}>
                  {metodos.map((m) => {
                    const c = costoTexto(m, subtotal - descuento, conPrecios);
                    return (
                      <label key={m.id} className={clsx('flex cursor-pointer items-start gap-3 rounded-2xl p-4 ring-1 transition', entregaId === m.id ? 'bg-marca-50/60 ring-2 ring-marca-600' : 'ring-linea hover:ring-tinta/30')}>
                        <input type="radio" name="entrega" value={m.id} checked={entregaId === m.id} onChange={() => { setEntregaId(m.id); setErrores((x) => ({ ...x, entrega: '', direccion: '' })); }} className="mt-1 size-[18px] accent-marca-600" />
                        <span className="flex-1">
                          <span className="flex justify-between gap-3 font-semibold"><span>{m.nombre}</span><span className="text-sm">{c.texto}</span></span>
                          {m.descripcion && <span className="mt-0.5 block text-[13px] text-suave">{m.descripcion}</span>}
                          {conPrecios && m.gratisDesde != null && m.costo ? <span className="mt-1 block text-[12px] font-medium text-emerald-700">Sin costo en compras desde {pesos(m.gratisDesde)}</span> : null}
                        </span>
                      </label>
                    );
                  })}
                  {errores.entrega && <p className="text-[13px] font-medium text-oferta">{errores.entrega}</p>}
                </div>
              )}
              <div className="mt-5 grid gap-4 sm:grid-cols-2">
                <div>
                  <label htmlFor="campo-provincia" className="etiqueta-campo">Provincia</label>
                  <select id="campo-provincia" value={d.provincia} onChange={set('provincia')} aria-invalid={Boolean(errores.provincia)} className="campo" autoComplete="address-level1">
                    <option value="">Elegí tu provincia</option>
                    {PROVINCIAS.map((p) => <option key={p}>{p}</option>)}
                  </select>
                  {errores.provincia && <p className="mt-1.5 text-[13px] font-medium text-oferta">{errores.provincia}</p>}
                </div>
                {campo('localidad', 'Localidad', { autoComplete: 'address-level2' })}
                {metodo?.requiereDireccion !== false && (
                  <>
                    {campo('direccion', 'Dirección de entrega', { autoComplete: 'street-address', placeholder: 'Calle, número, piso y depto.' })}
                    {campo('codigoPostal', 'Código postal', { autoComplete: 'postal-code', inputMode: 'numeric', maxLength: 12 })}
                  </>
                )}
              </div>
              <div className="mt-4">
                <label htmlFor="campo-observaciones" className="etiqueta-campo">Observaciones (opcional)</label>
                <textarea id="campo-observaciones" value={d.observaciones} onChange={set('observaciones')} rows={3} maxLength={1000} placeholder="Horarios para recibir, referencias, aclaraciones sobre el pedido…" className="campo h-auto py-3" />
              </div>
            </fieldset>
            <button className="btn-primario h-[52px] w-full text-[15px] uppercase lg:hidden" disabled={problemas || !metodos.length}>Continuar</button>
          </form>
        ) : (
          <div className="space-y-6">
            <section className="rounded-3xl ring-1 ring-linea">
              <header className="flex items-center justify-between border-b border-linea px-5 py-4"><h2 className="font-semibold">Productos</h2><Link href="/carrito" className="text-[13px] font-semibold text-marca-700">Editar</Link></header>
              <ul className="divide-y divide-linea px-5">
                {items.map((i) => (
                  <li key={i.clave} className="flex items-center gap-3 py-3.5">
                    <span className="relative size-14 shrink-0 overflow-hidden rounded-xl bg-fondo">
                      {i.imagen ? <Image src={i.imagen} alt="" fill sizes="56px" className="object-cover" /> : <Image src="/marca/isotipo-azul.png" alt="" width={20} height={24} className="absolute inset-0 m-auto w-4 opacity-20" />}
                    </span>
                    <span className="min-w-0 flex-1 text-sm"><b className="block truncate font-medium">{i.nombre}</b><span className="text-suave">{i.variante ? `${i.variante} · ` : ''}{i.cantidad} {conPrecios ? `× ${pesos(i.precio)}` : i.cantidad === 1 ? 'unidad' : 'unidades'}</span></span>
                    {conPrecios && <span className="font-semibold tabular-nums">{pesos(i.precio * i.cantidad)}</span>}
                  </li>
                ))}
              </ul>
            </section>
            <section className="rounded-3xl ring-1 ring-linea">
              <header className="flex items-center justify-between border-b border-linea px-5 py-4"><h2 className="font-semibold">Datos y entrega</h2><button type="button" onClick={() => setPaso('datos')} className="text-[13px] font-semibold text-marca-700">Editar</button></header>
              <dl className="grid gap-x-6 gap-y-3 px-5 py-4 text-sm sm:grid-cols-2">
                {[
                  ['Nombre', d.nombre], ['Teléfono', d.telefono], ['Localidad', d.localidad], ['Provincia', d.provincia],
                  ['Modalidad', metodo?.nombre ?? ''], ...(metodo?.requiereDireccion ? [['Dirección', `${d.direccion}${d.codigoPostal ? ` (CP ${d.codigoPostal})` : ''}`]] : []),
                  ['Observaciones', d.observaciones || 'Sin observaciones'],
                ].map(([k, v]) => <div key={k}><dt className="text-[12px] font-semibold uppercase tracking-wider text-suave">{k}</dt><dd className="mt-0.5 text-tinta">{v}</dd></div>)}
              </dl>
            </section>
            <div className="flex gap-3 rounded-2xl bg-marca-50 p-4 text-[13px] text-marca-900">
              <Icono nombre="info" className="size-5 shrink-0 text-marca-600" />
              <p>Al confirmar, guardamos tu pedido y abrimos WhatsApp con el mensaje listo. <b>Tenés que tocar “Enviar” en WhatsApp</b> para que lo recibamos. Después te confirmamos precios, disponibilidad, pago y entrega.</p>
            </div>
          </div>
        )}

        <aside className="h-fit space-y-5 rounded-3xl bg-fondo p-6 lg:sticky lg:top-[150px]">
          <h2 className="font-display text-lg font-bold">Resumen del pedido</h2>
          {paso === 'datos' && (
            <ul className="space-y-2 text-sm">
              {items.map((i) => <li key={i.clave} className="flex justify-between gap-3"><span className="min-w-0 truncate text-texto">{i.cantidad} × {i.nombre}{i.variante ? ` (${i.variante})` : ''}</span>{conPrecios && <span className="tabular-nums">{pesos(i.precio * i.cantidad)}</span>}</li>)}
            </ul>
          )}
          <CampoCupon />
          <Resumen cot={cot} envio={envio} />
          {problemas && <p className="text-[13px] font-medium text-oferta">Hay productos sin stock suficiente. <Link href="/carrito" className="underline">Revisá tu carrito</Link>.</p>}
          {paso === 'datos' ? (
            <button form="form-datos" className="btn-primario hidden h-[52px] w-full text-[15px] uppercase lg:flex" disabled={problemas || !metodos.length}>Continuar</button>
          ) : (
            <button type="button" onClick={confirmar} disabled={enviando || problemas || !whatsappConfigurado} className="btn-whatsapp h-14 w-full text-[15px] uppercase">
              {enviando ? 'Generando pedido…' : <><Icono nombre="whatsapp" className="size-6" />Confirmar pedido por WhatsApp</>}
            </button>
          )}
          <p className="flex items-start gap-2 text-xs text-suave"><Icono nombre="candado" className="size-4 shrink-0" />Tus datos se usan solo para gestionar este pedido.</p>
        </aside>
      </div>
    </div>
  );
}
