import { pesos, porcentajeOff } from '@/lib/formato';
import { clsx } from 'clsx';

export function Precio({ precio, anterior, desde, grande, className }: { precio: number; anterior?: number | null; desde?: boolean; grande?: boolean; className?: string }) {
  const off = porcentajeOff(precio, anterior);
  return (
    <div className={clsx('flex flex-wrap items-baseline gap-x-2 gap-y-0.5', className)}>
      {desde && <span className="text-xs font-medium text-suave">Desde</span>}
      <span className={clsx('font-bold tracking-tight text-tinta', grande ? 'text-3xl sm:text-[34px]' : 'text-lg')}>{pesos(precio)}</span>
      {off > 0 && (
        <>
          <span className={clsx('text-suave line-through', grande ? 'text-base' : 'text-[13px]')}>{pesos(anterior)}</span>
          <span className={clsx('font-semibold text-oferta', grande ? 'text-base' : 'text-[13px]')}>{off}% OFF</span>
        </>
      )}
    </div>
  );
}
