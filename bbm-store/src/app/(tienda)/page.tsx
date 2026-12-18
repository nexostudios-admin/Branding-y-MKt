import Link from 'next/link';
import Image from 'next/image';
import { Icono, type NombreIcono } from '@/components/ui/Icono';
import { Portada } from '@/components/tienda/Portada';
import { Seccion } from '@/components/tienda/Seccion';
import { bannersActivos, leerCategorias, seccionesInicio } from '@/lib/servidor/catalogo';
import { leerAjustes } from '@/lib/servidor/ajustes';
import { linkWhatsApp } from '@/lib/ajustes';

export default async function Inicio() {
  const [banners, categorias, secciones, ajustes] = await Promise.all([bannersActivos(), leerCategorias(), seccionesInicio(), leerAjustes()]);
  const umbral = ajustes.umbralStockBajo;
  const { porCategoria, ...listas } = secciones;
  const vacio = !porCategoria.length && !Object.values(listas).some((s) => s.length);
  return (
    <>
      <Portada banners={banners.map(({ id, eyebrow, title, subtitle, ctaLabel, ctaHref, imageUrl, theme }) => ({ id, eyebrow, title, subtitle, ctaLabel, ctaHref, imageUrl, theme }))} />

      {ajustes.beneficios.length > 0 && (
        <section aria-label="Beneficios" className="border-b border-linea">
          <div className="contenedor sin-barra flex gap-6 overflow-x-auto py-5 lg:grid lg:grid-cols-4 lg:gap-0">
            {ajustes.beneficios.map((b, i) => (
              <div key={i} className="flex shrink-0 items-center gap-3 lg:border-l lg:border-linea lg:px-6 lg:first:border-0 lg:first:pl-0">
                <span className="grid size-11 shrink-0 place-items-center rounded-full bg-marca-50 text-marca-600"><Icono nombre={b.icono as NombreIcono} className="size-[22px]" /></span>
                <p className="text-[13px] leading-snug"><b className="block font-semibold text-tinta">{b.titulo}</b><span className="text-suave">{b.texto}</span></p>
              </div>
            ))}
          </div>
        </section>
      )}

      <section className="contenedor mt-12 sm:mt-16" aria-labelledby="t-categorias">
        <div className="mb-6 flex items-end justify-between">
          <h2 id="t-categorias" className="titulo-seccion">Comprá por categoría</h2>
          <Link href="/catalogo" className="flex items-center gap-1 text-sm font-semibold text-marca-700">Ver todo<Icono nombre="derecha" className="size-4" /></Link>
        </div>
        <div className="grid grid-cols-2 gap-3 sm:gap-5 lg:grid-cols-5">
          {categorias.map((c, i) => (
            <Link key={c.id} href={`/categoria/${c.slug}`} className={`group relative flex flex-col justify-end overflow-hidden rounded-2xl bg-fondo p-4 sm:p-6 ${i === categorias.length - 1 && categorias.length % 2 ? 'col-span-2 aspect-[2/1] lg:col-span-1 lg:aspect-[5/6]' : 'aspect-[4/5] sm:aspect-[5/6]'}`}>
              {c.imageUrl ? (
                <>
                  <Image src={c.imageUrl} alt="" fill sizes="(min-width:1024px) 25vw, 50vw" className="object-cover transition duration-700 group-hover:scale-105" />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/65 via-black/10 to-transparent" />
                </>
              ) : (
                <>
                  <div className={`absolute inset-0 ${['bg-marca-700', 'bg-marca-600', 'bg-marca-800', 'bg-marca-500'][i % 4]}`} />
                  <Image src="/marca/isotipo-blanco.png" alt="" width={240} height={291} className="absolute -right-6 -top-4 w-36 opacity-[.12] transition duration-700 group-hover:rotate-6 group-hover:scale-110 sm:w-48" />
                </>
              )}
              <div className="relative text-white">
                <h3 lang="es" className="hyphens-auto break-words font-display text-xl font-extrabold uppercase tracking-tight sm:text-2xl lg:text-xl xl:text-2xl">{c.name}</h3>
                <p className="mt-1 hidden text-[13px] text-white/80 sm:line-clamp-2">{c.hijos.slice(0, 4).map((h) => h.name).join(' · ')}</p>
                <span className="mt-3 inline-flex items-center gap-1.5 text-[13px] font-semibold">Ver productos<Icono nombre="derecha" className="size-4 transition group-hover:translate-x-1" /></span>
              </div>
            </Link>
          ))}
        </div>
      </section>

      {vacio ? (
        <section className="contenedor mt-16">
          <div className="rounded-3xl bg-fondo px-6 py-14 text-center">
            <p className="font-display text-2xl font-bold">Estamos cargando nuestro catálogo</p>
            <p className="mx-auto mt-2 max-w-md text-texto">Muy pronto vas a ver acá todos nuestros productos. Mientras tanto, consultanos lo que necesites.</p>
            {ajustes.whatsapp && <a href={linkWhatsApp(ajustes.whatsapp, '¡Hola BBM STORE! Quiero hacer una consulta.')} target="_blank" rel="noopener noreferrer" className="btn-whatsapp mt-6"><Icono nombre="whatsapp" />Consultar por WhatsApp</a>}
          </div>
        </section>
      ) : (
        <>
          <Seccion titulo="Los más vendidos" bajada="Lo que más eligen nuestros clientes" href="/catalogo?orden=populares" items={secciones.masVendidos} umbral={umbral} />
          {ajustes.mostrarPrecios && secciones.ofertas.length > 0 && (
            <section className="contenedor mt-14 sm:mt-20">
              <Link href="/ofertas" className="group relative flex items-center justify-between overflow-hidden rounded-3xl bg-[linear-gradient(110deg,#0c1f80,#1534c8_60%,#3a55ea)] px-6 py-8 text-white sm:px-12 sm:py-12">
                <div className="relative">
                  <p className="text-sm font-semibold uppercase tracking-[.16em] text-white/70">Ofertas especiales</p>
                  <p className="mt-2 font-display text-3xl font-extrabold tracking-tight sm:text-5xl">Hasta {Math.max(...secciones.ofertas.map((o) => Math.round((1 - o.price / (o.compareAtPrice || o.price)) * 100)))}% OFF</p>
                  <span className="mt-5 inline-flex items-center gap-2 rounded-xl bg-white px-5 py-3 text-sm font-semibold text-marca-700 transition group-hover:gap-3">Ver todas las ofertas<Icono nombre="derecha" className="size-4" /></span>
                </div>
                <span aria-hidden className="relative hidden font-display text-[160px] font-black leading-none text-white/10 sm:block">%</span>
              </Link>
            </section>
          )}
          {ajustes.mostrarPrecios && <Seccion titulo="Ofertas imperdibles" bajada="Precios especiales por tiempo limitado" href="/ofertas" items={secciones.ofertas} umbral={umbral} />}
          <Seccion titulo="Novedades" bajada="Lo último que llegó a BBM STORE" href="/novedades" items={secciones.novedades} umbral={umbral} />
          <Seccion titulo="Recomendados para vos" bajada="Una selección de nuestro equipo" href="/catalogo" items={secciones.recomendados} umbral={umbral} />
          {porCategoria.map((g) => (
            <Seccion key={g.slug} titulo={g.nombre} bajada="Elegí, sumá al carrito y consultanos por WhatsApp" href={`/categoria/${g.slug}`} items={g.items} umbral={umbral} />
          ))}
        </>
      )}

      <section className="contenedor mt-16 sm:mt-24" aria-labelledby="t-como">
        <div className="rounded-3xl bg-fondo px-5 py-10 sm:px-10 sm:py-14">
          <div className="text-center">
            <h2 id="t-como" className="titulo-seccion">¿Cómo comprar en BBM STORE?</h2>
            <p className="mt-2 text-sm text-suave">Simple, rápido y con atención personalizada.</p>
          </div>
          <ol className="mt-10 grid grid-cols-2 gap-x-4 gap-y-8 sm:grid-cols-3 lg:grid-cols-6">
            {([
              ['bolsa', 'Elegí tus productos', 'Agregalos al carrito'],
              ['pedidos', 'Revisá tu carrito', 'Cantidades, talles y colores'],
              ['usuario', 'Completá tus datos', 'Entrega o retiro'],
              ['check', 'Confirmá el resumen', 'Generamos tu pedido'],
              ['whatsapp', 'Envialo por WhatsApp', 'El mensaje ya va armado'],
              ['escudo', 'Te confirmamos', 'Coordinamos pago y entrega'],
            ] as [NombreIcono, string, string][]).map(([ic, t, d], n) => (
              <li key={t} className="flex flex-col items-center text-center">
                <span className={`relative grid size-16 place-items-center rounded-2xl bg-white shadow-suave ${ic === 'whatsapp' ? 'text-whatsapp' : 'text-marca-600'}`}>
                  <Icono nombre={ic} className="size-7" />
                  <span className="absolute -right-1.5 -top-1.5 grid size-6 place-items-center rounded-full bg-marca-600 text-[11px] font-bold text-white">{n + 1}</span>
                </span>
                <b className="mt-3 text-sm font-semibold">{t}</b>
                <span className="mt-0.5 text-[12.5px] text-suave">{d}</span>
              </li>
            ))}
          </ol>
        </div>
      </section>
    </>
  );
}
