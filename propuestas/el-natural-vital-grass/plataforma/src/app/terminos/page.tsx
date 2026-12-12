import Legal from "@/components/Legal";
import { meta } from "@/lib/seo";

export const metadata = meta({ titulo: "Términos y condiciones", descripcion: "Condiciones de uso del sitio y de la comunidad de El Natural.", ruta: "/terminos/" });

export default function Terminos() {
  return (
    <Legal titulo="Términos y condiciones" actualizado="12 de diciembre de 2026">
      <h2>Contenido del sitio</h2>
      <p>La información del sitio es educativa y no reemplaza la consulta con un profesional de la salud. Vital Grass es un alimento: no cura, no trata ni previene enfermedades.</p>
      <h2>Precios y pedidos</h2>
      <p>Precios, stock y condiciones de entrega se confirman en cada pedido. Las compras realizadas en Liberty se rigen además por los términos de esa plataforma.</p>
      <h2>Comunidad</h2>
      <ul>
        <li>Compartí experiencias y recetas con respeto. No publiques indicaciones médicas ni promesas de curación.</li>
        <li>No se permite publicidad, spam, datos personales de terceros ni contenido ofensivo.</li>
        <li>El equipo de El Natural puede ocultar publicaciones o comentarios que no cumplan estas reglas.</li>
        <li>Sos responsable de lo que publicás y nos autorizás a mostrarlo en el sitio.</li>
      </ul>
      <h2>Propiedad intelectual</h2>
      <p>Las marcas El Natural y Vital Grass, sus logos, textos e imágenes pertenecen a sus titulares y no pueden usarse sin autorización.</p>
    </Legal>
  );
}
