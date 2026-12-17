import Image from 'next/image';
import Link from 'next/link';
import { clsx } from 'clsx';

export function Logo({ blanco, className }: { blanco?: boolean; className?: string }) {
  return (
    <Link href="/" className={clsx('flex shrink-0 items-center gap-2.5', className)} aria-label="BBM STORE, ir al inicio">
      <Image src={blanco ? '/marca/isotipo-blanco.png' : '/marca/isotipo-azul.png'} alt="" width={240} height={291} priority className="h-9 w-auto sm:h-11" />
      <span className={clsx('font-display text-[17px] font-black leading-[.92] tracking-tight sm:text-[20px]', blanco ? 'text-white' : 'text-marca-800')}>BBM<br />STORE</span>
    </Link>
  );
}
