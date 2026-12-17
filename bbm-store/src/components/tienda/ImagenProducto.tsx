import Image from 'next/image';
import { clsx } from 'clsx';

/** Foto del producto o, si todavía no tiene, un espacio neutro con el isotipo (nunca una foto inventada). */
export function ImagenProducto({ src, alt, sizes, prioridad, className }: { src: string | null; alt: string; sizes: string; prioridad?: boolean; className?: string }) {
  if (!src) {
    return (
      <div className={clsx('absolute inset-0 grid place-items-center bg-gradient-to-br from-fondo to-marca-50/60', className)} role="img" aria-label={`${alt} (sin foto)`}>
        <div className="flex flex-col items-center gap-2 text-marca-300">
          <Image src="/marca/isotipo-azul.png" alt="" width={56} height={68} className="w-10 opacity-20 sm:w-12" />
          <span className="text-[10px] font-semibold uppercase tracking-[.2em] text-suave/60">Foto próximamente</span>
        </div>
      </div>
    );
  }
  return <Image src={src} alt={alt} fill sizes={sizes} priority={prioridad} className={clsx('object-cover', className)} />;
}
