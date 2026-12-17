import Link from 'next/link';

export default function NoEncontrado() {
  return (
    <div className="contenedor py-24 text-center">
      <p className="font-display text-6xl font-black text-marca-600">404</p>
      <h1 className="mt-4 font-display text-2xl font-bold">No encontramos esta página</h1>
      <p className="mt-2 text-texto">Puede que el producto ya no esté disponible o que el enlace haya cambiado.</p>
      <div className="mt-8 flex justify-center gap-3"><Link href="/catalogo" className="btn-primario">Ver catálogo</Link><Link href="/" className="btn-secundario">Ir al inicio</Link></div>
    </div>
  );
}
