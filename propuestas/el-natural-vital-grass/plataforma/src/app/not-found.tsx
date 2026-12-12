import Link from "next/link";

export default function NoEncontrada() {
  return (
    <section className="banda">
      <div className="wrap" style={{ maxWidth: 820, textAlign: "left" }}>
        <p className="rotulo">Error 404</p>
        <h1>Esta página <span className="it">no brotó.</span></h1>
        <p className="lead suave" style={{ marginTop: 20 }}>Puede que el enlace haya cambiado. Volvé al inicio o mirá los productos.</p>
        <div className="acciones" style={{ marginTop: 28 }}><Link className="btn" href="/">Ir al inicio</Link><Link className="btn btn-sec" href="/productos/">Ver productos</Link></div>
      </div>
    </section>
  );
}
