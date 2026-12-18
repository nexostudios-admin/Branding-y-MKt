'use client';

import Link from 'next/link';
import { salirVendedor } from './ingresar/accion';
import { useMemo, useState } from 'react';

type Producto = { slug: string; nombre: string; categoria: string; sub: string; foto: string; texto: string };
type Campana = { clave: string; nombre: string; texto: string; vertical: string[]; cuadrado: string[] };

const POR_PAGINA = 24;
const PASOS = ['Gancho', 'Demostración', 'Cierre'];

async function copiar(texto: string) {
  try {
    await navigator.clipboard.writeText(texto);
  } catch {
    const t = document.createElement('textarea');
    t.value = texto; t.style.position = 'fixed'; t.style.opacity = '0';
    document.body.appendChild(t); t.select(); document.execCommand('copy'); t.remove();
  }
}

async function compartir(urls: string[], texto: string, nombre: string) {
  const archivos = await Promise.all(urls.map(async (u, i) => {
    const blob = await (await fetch(u)).blob();
    return new File([blob], `${nombre}${urls.length > 1 ? `-${i + 1}` : ''}.jpg`, { type: 'image/jpeg' });
  }));
  if (navigator.canShare?.({ files: archivos })) {
    await copiar(texto);
    await navigator.share({ files: archivos, text: texto }).catch(() => {});
    return true;
  }
  return false;
}

function Aviso({ texto }: { texto: string | null }) {
  if (!texto) return null;
  return (
    <div role="status" className="fixed inset-x-0 bottom-6 z-50 mx-auto w-fit rounded-full bg-tinta px-5 py-3 text-sm font-semibold text-white shadow-flotante">
      {texto}
    </div>
  );
}

function Boton({ children, onClick, href, descarga, variante = 'claro' }: {
  children: React.ReactNode; onClick?: () => void; href?: string; descarga?: string; variante?: 'claro' | 'marca' | 'whatsapp';
}) {
  const estilos = {
    claro: 'border border-linea bg-white text-tinta hover:border-marca-300',
    marca: 'bg-marca-600 text-white hover:bg-marca-700',
    whatsapp: 'bg-whatsapp text-white hover:brightness-95',
  }[variante];
  const clase = `inline-flex min-h-10 items-center justify-center gap-1.5 rounded-xl px-3 text-[13px] font-semibold transition ${estilos}`;
  if (href) return <a href={href} download={descarga} className={clase}>{children}</a>;
  return <button type="button" onClick={onClick} className={clase}>{children}</button>;
}

export function PortalVendedores({ productos, campanas, plan }: { productos: Producto[]; campanas: Campana[]; plan: string }) {
  const [pestana, setPestana] = useState<'campanas' | 'productos' | 'guia'>('campanas');
  const [busqueda, setBusqueda] = useState('');
  const [categoria, setCategoria] = useState('');
  const [sub, setSub] = useState('');
  const [limite, setLimite] = useState(POR_PAGINA);
  const [aviso, setAviso] = useState<string | null>(null);

  const avisar = (t: string) => { setAviso(t); setTimeout(() => setAviso(null), 2200); };

  const categorias = useMemo(() => [...new Set(productos.map((p) => p.categoria))], [productos]);
  const subs = useMemo(() => [...new Set(productos.filter((p) => p.categoria === categoria && p.sub).map((p) => p.sub))], [productos, categoria]);

  const filtrados = useMemo(() => {
    const q = busqueda.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
    return productos.filter((p) =>
      (!categoria || p.categoria === categoria) && (!sub || p.sub === sub) &&
      (!q || `${p.nombre} ${p.categoria} ${p.sub}`.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().includes(q)));
  }, [productos, busqueda, categoria, sub]);

  const elegirCategoria = (c: string) => { setCategoria(c === categoria ? '' : c); setSub(''); setLimite(POR_PAGINA); };

  async function enviar(urls: string[], texto: string, nombre: string) {
    try {
      if (await compartir(urls, texto, nombre)) return;
    } catch { /* sigue abajo */ }
    await copiar(texto);
    avisar('Tu celular no permite compartir directo: descargá la imagen. El texto ya está copiado.');
  }

  return (
    <div className="min-h-screen bg-fondo">
      <header className="bg-gradient-to-b from-marca-600 to-marca-800 text-white">
        <div className="mx-auto max-w-6xl px-4 pb-6 pt-6 sm:px-6">
          <div className="flex items-center gap-3">
            {/* eslint-disable-next-line @next/next/no-img-element */}
            <img src="/marca/isotipo-blanco.png" alt="" className="h-11 w-auto" />
            <div>
              <p className="font-display text-xl font-extrabold leading-none">BBM STORE</p>
              <p className="text-sm text-marca-100">Material para vendedores</p>
            </div>
          </div>
          <h1 className="mt-6 font-display text-2xl font-extrabold sm:text-3xl">Imágenes y textos listos para publicar</h1>
          <p className="mt-2 max-w-2xl text-sm text-marca-100 sm:text-base">
            Descargá la imagen, copiá el texto y publicalo en historias, estados o el feed.
            Desde el celular, el botón <b className="text-white">Compartir</b> manda la imagen y el texto directo a WhatsApp o Instagram.
            Nunca publiques precios: siempre derivá a WhatsApp.
          </p>
          <nav className="mt-6 flex gap-2 overflow-x-auto" aria-label="Secciones">
            {([['campanas', 'Campañas'], ['productos', `Productos (${productos.length})`], ['guia', 'Guía para publicar']] as const).map(([id, t]) => (
              <button key={id} type="button" onClick={() => setPestana(id)} aria-current={pestana === id ? 'page' : undefined}
                className={`whitespace-nowrap rounded-full px-4 py-2 text-sm font-semibold transition ${pestana === id ? 'bg-white text-marca-700' : 'bg-white/10 text-white hover:bg-white/20'}`}>
                {t}
              </button>
            ))}
          </nav>
        </div>
      </header>

      <main className="mx-auto max-w-6xl px-4 py-6 sm:px-6">
        {pestana === 'campanas' && (
          <div className="space-y-8">
            <p className="text-sm text-texto">
              Cada campaña tiene 3 imágenes en orden: <b>gancho → demostración → cierre</b>.
              Las <b>historias</b> (verticales) van en estados e historias; el <b>carrusel</b> (cuadrado) va en el feed de Instagram o Facebook.
            </p>
            {campanas.map((c) => (
              <section key={c.clave} className="rounded-tarjeta bg-white p-4 shadow-suave sm:p-6">
                <h2 className="font-display text-xl font-extrabold text-tinta">{c.nombre}</h2>
                {(['vertical', 'cuadrado'] as const).map((f) => (
                  <div key={f} className="mt-4">
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <h3 className="text-sm font-bold uppercase tracking-wide text-suave">{f === 'vertical' ? 'Historias' : 'Carrusel'}</h3>
                      <Boton variante="whatsapp" onClick={() => enviar(c[f], c.texto, `${c.clave}-${f}`)}>Compartir las 3</Boton>
                    </div>
                    <div className={`mt-3 grid grid-cols-3 gap-2 sm:gap-4 ${f === 'cuadrado' ? 'sm:max-w-3xl' : 'sm:max-w-2xl'}`}>
                      {c[f].map((u, i) => (
                        <figure key={u} className="space-y-2">
                          <a href={u} target="_blank" rel="noreferrer" className="block overflow-hidden rounded-xl border border-linea">
                            {/* eslint-disable-next-line @next/next/no-img-element */}
                            <img src={u} alt={`${c.nombre}: ${PASOS[i]}`} loading="lazy" className={`w-full object-cover ${f === 'vertical' ? 'aspect-[9/16]' : 'aspect-square'}`} />
                          </a>
                          <figcaption className="text-center text-xs font-semibold text-suave">{i + 1}. {PASOS[i]}</figcaption>
                          <Boton href={u} descarga={`BBM-${c.clave}-${f}-${i + 1}.jpg`}>Descargar</Boton>
                        </figure>
                      ))}
                    </div>
                  </div>
                ))}
                <div className="mt-5 rounded-xl bg-fondo p-4">
                  <p className="whitespace-pre-line text-sm text-texto">{c.texto}</p>
                  <div className="mt-3"><Boton variante="marca" onClick={() => copiar(c.texto).then(() => avisar('Texto copiado'))}>Copiar texto</Boton></div>
                </div>
              </section>
            ))}
          </div>
        )}

        {pestana === 'productos' && (
          <div>
            <div className="sticky top-0 z-10 -mx-4 bg-fondo/95 px-4 pb-3 pt-1 backdrop-blur sm:-mx-6 sm:px-6">
              <input type="search" value={busqueda} onChange={(e) => { setBusqueda(e.target.value); setLimite(POR_PAGINA); }}
                placeholder="Buscar producto (ej.: termo, sábanas, bicicleta)" aria-label="Buscar producto"
                className="h-12 w-full rounded-xl border border-linea bg-white px-4 text-[15px] outline-none focus:border-marca-400" />
              <div className="mt-3 flex gap-2 overflow-x-auto pb-1">
                {categorias.map((c) => (
                  <button key={c} type="button" onClick={() => elegirCategoria(c)}
                    className={`whitespace-nowrap rounded-full border px-3 py-1.5 text-sm font-semibold ${categoria === c ? 'border-marca-600 bg-marca-600 text-white' : 'border-linea bg-white text-tinta'}`}>
                    {c}
                  </button>
                ))}
              </div>
              {subs.length > 1 && (
                <div className="mt-2 flex gap-2 overflow-x-auto pb-1">
                  {subs.map((s) => (
                    <button key={s} type="button" onClick={() => { setSub(s === sub ? '' : s); setLimite(POR_PAGINA); }}
                      className={`whitespace-nowrap rounded-full px-3 py-1 text-xs font-semibold ${sub === s ? 'bg-marca-100 text-marca-800' : 'bg-white text-suave'}`}>
                      {s}
                    </button>
                  ))}
                </div>
              )}
              <p className="mt-2 text-xs text-suave">{filtrados.length} productos</p>
            </div>

            <ul className="mt-2 grid gap-3 sm:grid-cols-2 lg:grid-cols-3">
              {filtrados.slice(0, limite).map((p) => {
                const v = `/vendedores/vertical/${p.slug}.jpg`, q = `/vendedores/cuadrado/${p.slug}.jpg`;
                return (
                  <li key={p.slug} className="flex flex-col rounded-tarjeta bg-white p-3 shadow-suave">
                    <div className="flex gap-3">
                      <a href={v} target="_blank" rel="noreferrer" className="shrink-0 overflow-hidden rounded-lg border border-linea">
                        {/* eslint-disable-next-line @next/next/no-img-element */}
                        <img src={p.foto} alt="" loading="lazy" className="h-24 w-20 object-cover" />
                      </a>
                      <div className="min-w-0">
                        <p className="text-[11px] font-semibold uppercase tracking-wide text-marca-600">{p.categoria}{p.sub ? ` · ${p.sub}` : ''}</p>
                        <p className="mt-0.5 line-clamp-3 text-sm font-bold leading-snug text-tinta">{p.nombre}</p>
                        <a href={v} target="_blank" rel="noreferrer" className="mt-1 inline-block text-xs font-semibold text-marca-600 underline">Ver diseño</a>
                      </div>
                    </div>
                    <div className="mt-3 grid grid-cols-2 gap-2">
                      <Boton href={v} descarga={`BBM-${p.slug}-historia.jpg`}>⬇ Historia</Boton>
                      <Boton href={q} descarga={`BBM-${p.slug}-cuadrado.jpg`}>⬇ Cuadrado</Boton>
                      <Boton onClick={() => copiar(p.texto).then(() => avisar('Texto copiado'))}>Copiar texto</Boton>
                      <Boton variante="whatsapp" onClick={() => enviar([v], p.texto, `BBM-${p.slug}`)}>Compartir</Boton>
                    </div>
                  </li>
                );
              })}
            </ul>
            {filtrados.length > limite && (
              <div className="mt-6 text-center">
                <Boton variante="marca" onClick={() => setLimite((l) => l + POR_PAGINA)}>Ver más productos</Boton>
              </div>
            )}
            {filtrados.length === 0 && <p className="mt-10 text-center text-suave">No hay productos con esa búsqueda.</p>}
          </div>
        )}

        {pestana === 'guia' && (
          <article className="rounded-tarjeta bg-white p-5 shadow-suave sm:p-8">
            <pre className="whitespace-pre-wrap font-sans text-[15px] leading-relaxed text-texto">{plan}</pre>
          </article>
        )}
      </main>

      <footer className="pb-10 text-center text-xs text-suave">
        BBM STORE · <Link href="/" className="underline">Ir a la tienda</Link> ·{' '}
        <form action={salirVendedor} className="inline"><button className="underline">Cerrar sesión</button></form>
      </footer>
      <Aviso texto={aviso} />
    </div>
  );
}
