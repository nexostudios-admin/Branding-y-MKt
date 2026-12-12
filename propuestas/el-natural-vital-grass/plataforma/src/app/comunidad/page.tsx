import JsonLd from "@/components/JsonLd";
import Comunidad from "@/components/Comunidad";
import { PaginaCabeza } from "@/components/Piezas";
import { meta, migas } from "@/lib/seo";

export const metadata = meta({
  titulo: "Comunidad",
  descripcion: "La comunidad de Vital Grass: rituales y recetas, cultivo en casa, preguntas y experiencias, con moderación del equipo de El Natural.",
  ruta: "/comunidad/",
});

export default function ComunidadPagina() {
  return (
    <>
      <JsonLd data={migas([{ nombre: "Comunidad", ruta: "/comunidad/" }])} />
      <PaginaCabeza migas={[{ texto: "Comunidad" }]} rotulo="Comunidad Vital" titulo={<>El ritual, <span className="it">entre todos.</span></>} lead="Un espacio para acompañarnos: rituales y recetas, cultivo en casa, preguntas y todo lo que pasa en los eventos." />
      <section className="banda"><div className="wrap"><Comunidad /></div></section>
    </>
  );
}
