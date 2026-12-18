'use client';
import Image from 'next/image';
import Link from 'next/link';
import { useEffect, useRef, useState } from 'react';
import { clsx } from 'clsx';
import { Icono } from '@/components/ui/Icono';

export type BannerVista = { id: number; eyebrow: string | null; title: string; subtitle: string | null; ctaLabel: string | null; ctaHref: string | null; imageUrl: string | null; theme: string };

const INSTITUCIONAL: BannerVista = {
  id: 0, eyebrow: 'Bazar · Blanquería · Mueblería · Electro · Indumentaria · Bicicletas', title: 'Todo para tu casa y tu estilo, en un solo lugar',
  subtitle: 'Elegí tus productos, armá tu pedido y confirmalo por WhatsApp con atención personalizada.', ctaLabel: 'Ver catálogo', ctaHref: '/catalogo', imageUrl: null, theme: 'azul',
};

export function Portada({ banners }: { banners: BannerVista[] }) {
  const lista = banners.length ? banners : [INSTITUCIONAL];
  const [i, setI] = useState(0);
  const pausa = useRef(false);
  useEffect(() => {
    if (lista.length < 2) return;
    const t = setInterval(() => { if (!pausa.current) setI((x) => (x + 1) % lista.length); }, 6500);
    return () => clearInterval(t);
  }, [lista.length]);
  const toque = useRef<number | null>(null);

  return (
    <section aria-roledescription="carrusel" aria-label="Campañas" className="relative overflow-hidden bg-marca-800"
      onMouseEnter={() => (pausa.current = true)} onMouseLeave={() => (pausa.current = false)}
      onTouchStart={(e) => (toque.current = e.touches[0].clientX)}
      onTouchEnd={(e) => {
        if (toque.current == null) return;
        const d = e.changedTouches[0].clientX - toque.current;
        if (Math.abs(d) > 50) setI((x) => (x + (d < 0 ? 1 : -1) + lista.length) % lista.length);
        toque.current = null;
      }}>
      <div className="flex transition-transform duration-700 ease-[cubic-bezier(.2,.8,.2,1)]" style={{ transform: `translateX(-${i * 100}%)` }}>
        {lista.map((b, n) => <Diapositiva key={b.id} b={b} activa={n === i} prioridad={n === 0} />)}
      </div>
      {lista.length > 1 && (
        <>
          <div className="absolute inset-x-0 bottom-4 flex justify-center gap-2">
            {lista.map((b, n) => <button key={b.id} type="button" onClick={() => setI(n)} aria-label={`Ver campaña ${n + 1}`} aria-current={n === i} className={clsx('h-1.5 rounded-full transition-all', n === i ? 'w-7 bg-white' : 'w-1.5 bg-white/45')} />)}
          </div>
          <button type="button" onClick={() => setI((i - 1 + lista.length) % lista.length)} className="absolute left-4 top-1/2 hidden size-11 -translate-y-1/2 place-items-center rounded-full bg-white/15 text-white backdrop-blur hover:bg-white/25 lg:grid" aria-label="Anterior"><Icono nombre="izquierda" /></button>
          <button type="button" onClick={() => setI((i + 1) % lista.length)} className="absolute right-4 top-1/2 hidden size-11 -translate-y-1/2 place-items-center rounded-full bg-white/15 text-white backdrop-blur hover:bg-white/25 lg:grid" aria-label="Siguiente"><Icono nombre="derecha" /></button>
        </>
      )}
    </section>
  );
}

function Diapositiva({ b, activa, prioridad }: { b: BannerVista; activa: boolean; prioridad: boolean }) {
  const claro = b.theme === 'claro';
  const conFoto = Boolean(b.imageUrl);
  return (
    <div className={clsx('relative w-full shrink-0', claro ? 'bg-fondo text-tinta' : 'text-white')} aria-hidden={!activa}>
      {!claro && <div className="absolute inset-0 bg-[radial-gradient(120%_120%_at_85%_30%,#3a55ea_0%,#1534c8_38%,#0c1f80_100%)]" />}
      {!claro && <div className="absolute inset-0 opacity-[.07] [background:repeating-linear-gradient(115deg,#fff_0_1px,transparent_1px_80px)]" />}
      <div className="contenedor relative grid min-h-[380px] items-center gap-6 py-10 sm:min-h-[440px] md:grid-cols-[1.1fr_1fr] lg:min-h-[480px]">
        <div className={clsx('max-w-xl', activa && 'animate-entrar')}>
          {b.eyebrow && <span className={clsx('inline-block rounded-full px-3 py-1 text-[11px] font-semibold uppercase tracking-[.14em]', claro ? 'bg-marca-600 text-white' : 'bg-white/12 ring-1 ring-white/25')}>{b.eyebrow}</span>}
          <h1 className="mt-4 font-display text-[32px] font-extrabold leading-[1.05] tracking-tight sm:text-5xl lg:text-[56px]">{b.title}</h1>
          {b.subtitle && <p className={clsx('mt-4 max-w-md text-[15px] leading-relaxed sm:text-lg', claro ? 'text-texto' : 'text-white/80')}>{b.subtitle}</p>}
          {b.ctaLabel && b.ctaHref && (
            <Link href={b.ctaHref} tabIndex={activa ? 0 : -1} className={clsx('btn mt-7 h-[52px] px-7 text-[15px]', claro ? 'bg-marca-600 text-white hover:bg-marca-700' : 'bg-white text-marca-700 hover:bg-marca-50')}>
              {b.ctaLabel}<Icono nombre="derecha" className="size-4" grosor={2.4} />
            </Link>
          )}
        </div>
        <div className="relative hidden h-full min-h-[300px] md:block">
          {conFoto ? (
            <Image src={b.imageUrl!} alt="" fill priority={prioridad} sizes="(min-width:1280px) 600px, 50vw" className="rounded-3xl object-cover shadow-flotante" />
          ) : (
            <div className="absolute inset-0 grid place-items-center">
              <div className="absolute size-[380px] rounded-full bg-[radial-gradient(circle,rgb(255_255_255/.22),transparent_68%)]" />
              <Image src="/marca/logo-blanco-3d.png" alt="" width={720} height={1012} priority={prioridad} className="relative w-[250px] drop-shadow-[0_30px_40px_rgb(3_10_70/.5)] lg:w-[280px]" />
            </div>
          )}
        </div>
        {conFoto && (
          <div className="relative -mx-4 aspect-[16/10] overflow-hidden sm:mx-0 sm:rounded-2xl md:hidden">
            <Image src={b.imageUrl!} alt="" fill sizes="100vw" className="object-cover" />
          </div>
        )}
      </div>
    </div>
  );
}
