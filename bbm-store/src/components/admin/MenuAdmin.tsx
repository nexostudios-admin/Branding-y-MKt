'use client';
import Link from 'next/link';
import Image from 'next/image';
import { usePathname } from 'next/navigation';
import { useState } from 'react';
import { clsx } from 'clsx';
import { Icono, type NombreIcono } from '@/components/ui/Icono';
import { salir } from '@/lib/servidor/acciones/sesion';

const ITEMS: { href: string; nombre: string; icono: NombreIcono; soloAdmin?: boolean }[] = [
  { href: '/admin', nombre: 'Inicio', icono: 'grafico' },
  { href: '/admin/pedidos', nombre: 'Pedidos', icono: 'pedidos' },
  { href: '/admin/productos', nombre: 'Productos', icono: 'caja' },
  { href: '/admin/categorias', nombre: 'Categorías', icono: 'grilla' },
  { href: '/admin/promociones', nombre: 'Promociones', icono: 'etiqueta' },
  { href: '/admin/clientes', nombre: 'Clientes', icono: 'usuarios' },
  { href: '/admin/configuracion', nombre: 'Configuración', icono: 'ajustes', soloAdmin: true },
  { href: '/admin/usuarios', nombre: 'Usuarios', icono: 'usuario', soloAdmin: true },
];

export function MenuAdmin({ nombre, rol, pendientes }: { nombre: string; rol: 'admin' | 'staff'; pendientes: number }) {
  const ruta = usePathname();
  const [abierto, setAbierto] = useState(false);
  const nav = (
    <nav className="flex flex-1 flex-col gap-0.5 p-3">
      {ITEMS.filter((i) => !i.soloAdmin || rol === 'admin').map((i) => {
        const activo = i.href === '/admin' ? ruta === '/admin' : ruta.startsWith(i.href);
        return (
          <Link key={i.href} href={i.href} onClick={() => setAbierto(false)} className={clsx('flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-medium transition', activo ? 'bg-white/12 text-white' : 'text-white/65 hover:bg-white/6 hover:text-white')}>
            <Icono nombre={i.icono} className="size-[19px]" />{i.nombre}
            {i.href === '/admin/pedidos' && pendientes > 0 && <span className="ml-auto rounded-full bg-amber-400 px-2 py-0.5 text-[11px] font-bold text-amber-950">{pendientes}</span>}
          </Link>
        );
      })}
      <div className="mt-auto space-y-0.5 border-t border-white/10 pt-3">
        <a href="/" target="_blank" className="flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm text-white/65 hover:text-white"><Icono nombre="externo" className="size-[19px]" />Ver tienda</a>
        <div className="px-3 py-2 text-xs text-white/50">{nombre} · {rol === 'admin' ? 'Administrador' : 'Operador'}</div>
        <form action={salir}><button className="flex w-full items-center gap-3 rounded-xl px-3 py-2.5 text-sm text-white/65 hover:text-white"><Icono nombre="salir" className="size-[19px]" />Cerrar sesión</button></form>
      </div>
    </nav>
  );
  const marca = (
    <Link href="/admin" className="flex items-center gap-2.5 px-5 py-5">
      <Image src="/marca/isotipo-blanco.png" alt="" width={240} height={291} className="h-8 w-auto" />
      <span className="font-display text-[15px] font-black leading-none text-white">BBM STORE<span className="block text-[10px] font-semibold tracking-[.2em] text-white/50">PANEL</span></span>
    </Link>
  );
  return (
    <>
      <aside className="fixed inset-y-0 left-0 hidden w-60 flex-col bg-marca-900 lg:flex">{marca}{nav}</aside>
      <div className="sticky top-0 z-30 flex items-center justify-between bg-marca-900 px-2 lg:hidden">
        {marca}
        <button type="button" onClick={() => setAbierto(true)} className="rounded-xl p-3 text-white" aria-label="Abrir menú"><Icono nombre="menu" /></button>
      </div>
      {abierto && (
        <div className="fixed inset-0 z-50 lg:hidden">
          <div className="absolute inset-0 bg-black/40" onClick={() => setAbierto(false)} />
          <aside className="absolute inset-y-0 left-0 flex w-64 flex-col bg-marca-900 animate-panel-izq">{marca}{nav}</aside>
        </div>
      )}
    </>
  );
}
