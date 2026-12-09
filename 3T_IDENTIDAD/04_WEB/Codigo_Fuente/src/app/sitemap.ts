import type { MetadataRoute } from "next";
import { site } from "@/content/site";
import { servicios } from "@/content/servicios";

export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();
  const rutas = ["", "/nosotros", "/servicios", "/proyectos", "/modelo-cooperativo", "/institucional", "/contacto", "/novedades", "/privacidad"];
  return [
    ...rutas.map((r) => ({ url: `${site.url}${r}`, lastModified: now, changeFrequency: "monthly" as const, priority: r === "" ? 1 : r === "/contacto" || r === "/servicios" ? 0.9 : 0.6 })),
    ...servicios.map((s) => ({ url: `${site.url}/servicios/${s.slug}`, lastModified: now, changeFrequency: "monthly" as const, priority: 0.8 })),
  ];
}

export const dynamic = "force-static";
