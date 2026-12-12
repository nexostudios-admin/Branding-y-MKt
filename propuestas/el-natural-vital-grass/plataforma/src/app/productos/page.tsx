import { PaginaCabeza, TarjetaProducto } from "@/components/Piezas";
import JsonLd from "@/components/JsonLd";
import { productos, categorias } from "@/lib/contenido";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "Productos Vital Grass",
  descripcion: "Jugo de pasto de trigo Vital Grass en shot en botella, sachet, caja y caja regalo. Cultivado y prensado en frío en Nordelta.",
  ruta: "/productos/",
});

export default function Productos() {
  const todos = productos();
  return (
    <>
      <JsonLd data={migas([{ nombre: "Productos", ruta: "/productos/" }])} />
      <PaginaCabeza
        migas={[{ texto: "Productos" }]}
        rotulo="Productos Vital Grass"
        titulo={<>Un solo ingrediente, <span className="it">cuatro formas.</span></>}
        lead="Jugo de brotes jóvenes de trigo, cultivados y prensados en frío por El Natural. Precio, stock y entrega se confirman al pedir."
      />
      {categorias.map((c) => {
        const lista = todos.filter((p) => p.categoria === c.slug);
        if (!lista.length) return null;
        return (
          <section className="banda" key={c.slug} style={{ paddingBottom: 0 }}>
            <div className="wrap">
              <div className="cabeza" style={{ marginBottom: 32 }}>
                <h2 style={{ fontSize: "clamp(1.8rem,3vw,2.4rem)" }}>{c.nombre}</h2>
                <p className="suave" style={{ margin: 0 }}>{c.descripcion}</p>
              </div>
              <div className="productos">{lista.map((p) => <TarjetaProducto key={p.slug} p={p} />)}</div>
            </div>
          </section>
        );
      })}
      <section className="banda">
        <div className="wrap">
          <p className="aviso">Los valores nutricionales que mostramos son de referencia bibliográfica para el jugo de pasto de trigo, no un análisis de Vital Grass. {`Vital Grass es un alimento.`}</p>
        </div>
      </section>
    </>
  );
}
