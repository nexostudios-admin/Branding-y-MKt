'use client';
import Image from 'next/image';
import { useRef, useState } from 'react';
import { clsx } from 'clsx';
import { ImagenProducto } from './ImagenProducto';

export function Galeria({ imagenes, nombre }: { imagenes: { url: string; alt: string | null }[]; nombre: string }) {
  const [i, setI] = useState(0);
  const tira = useRef<HTMLDivElement>(null);
  if (!imagenes.length) {
    return <div className="relative aspect-square overflow-hidden rounded-3xl bg-fondo"><ImagenProducto src={null} alt={nombre} sizes="50vw" /></div>;
  }
  const ir = (n: number) => { setI(n); tira.current?.children[n]?.scrollIntoView({ behavior: 'smooth', block: 'nearest', inline: 'start' }); };
  return (
    <div className="flex flex-col-reverse gap-3 lg:flex-row">
      {imagenes.length > 1 && (
        <div className="sin-barra hidden gap-2.5 lg:flex lg:max-h-[640px] lg:w-[84px] lg:flex-col lg:overflow-y-auto">
          {imagenes.map((im, n) => (
            <button key={im.url} type="button" onClick={() => ir(n)} aria-label={`Ver foto ${n + 1}`} aria-current={n === i}
              className={clsx('relative aspect-square w-[84px] shrink-0 overflow-hidden rounded-xl bg-fondo ring-2 transition', n === i ? 'ring-marca-600' : 'ring-transparent hover:ring-linea')}>
              <Image src={im.url} alt="" fill sizes="84px" className="object-cover" />
            </button>
          ))}
        </div>
      )}
      <div className="relative flex-1">
        <div ref={tira} onScroll={(e) => { const el = e.currentTarget; setI(Math.round(el.scrollLeft / el.clientWidth)); }}
          className="sin-barra flex aspect-square snap-x snap-mandatory overflow-x-auto rounded-3xl bg-fondo lg:aspect-[4/5] lg:max-h-[640px] lg:w-full">
          {imagenes.map((im, n) => (
            <div key={im.url} className="relative h-full w-full shrink-0 snap-start">
              <Image src={im.url} alt={im.alt || `${nombre} - foto ${n + 1}`} fill priority={n === 0} sizes="(min-width:1024px) 50vw, 100vw" className="object-cover" />
            </div>
          ))}
        </div>
        {imagenes.length > 1 && (
          <div className="absolute inset-x-0 bottom-3 flex justify-center gap-1.5 lg:hidden">
            {imagenes.map((im, n) => <span key={im.url} className={clsx('h-1.5 rounded-full transition-all', n === i ? 'w-5 bg-marca-600' : 'w-1.5 bg-tinta/25')} />)}
          </div>
        )}
      </div>
    </div>
  );
}
