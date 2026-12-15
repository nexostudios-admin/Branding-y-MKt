import type { MetadataRoute } from "next";
import { productos, notas } from "@/lib/contenido";
import { URL_SITIO } from "@/lib/seo";

export const dynamic = "force-static";

export default function sitemap(): MetadataRoute.Sitemap {
  const fijas = ["/", "/nuestra-historia/", "/pasto-de-trigo/", "/productos/", "/comprar/", "/conocimiento/", "/preguntas-frecuentes/", "/comunidad/", "/la-isla/", "/contacto/", "/privacidad/", "/cookies/", "/terminos/", "/en/"];
  return [
    ...fijas.map((r) => ({ url: `${URL_SITIO}${r}`, changeFrequency: "monthly" as const, priority: r === "/" ? 1 : 0.7 })),
    ...productos().map((p) => ({ url: `${URL_SITIO}/productos/${p.slug}/`, changeFrequency: "weekly" as const, priority: 0.8 })),
    ...notas().map((n) => ({ url: `${URL_SITIO}/conocimiento/${n.slug}/`, lastModified: n.revisado, changeFrequency: "monthly" as const, priority: 0.6 })),
  ];
}
