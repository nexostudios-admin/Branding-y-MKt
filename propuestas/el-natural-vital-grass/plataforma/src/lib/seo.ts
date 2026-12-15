import type { Metadata } from "next";
import { sitio } from "./contenido";

export const URL_SITIO = process.env.NEXT_PUBLIC_SITE_URL || sitio.url;

/** Metadatos por página: título, descripción, canónica, Open Graph y alternativa en inglés cuando existe. */
export function meta({ titulo, descripcion, ruta, imagen, en }: {
  titulo?: string; descripcion: string; ruta: string; imagen?: string; en?: string;
}): Metadata {
  const img = imagen ?? "/img/og-elnatural-v4.jpg";
  return {
    ...(titulo ? { title: titulo } : {}),
    description: descripcion,
    alternates: { canonical: ruta, languages: { "es-AR": ruta, ...(en ? { en } : {}) } },
    openGraph: {
      title: titulo ? `${titulo} · El Natural` : "El Natural · Vital Grass",
      description: descripcion,
      url: ruta,
      siteName: "El Natural",
      locale: "es_AR",
      type: "website",
      images: [{ url: img, width: 1200, height: 630, alt: "El Natural · Vital Grass" }],
    },
    twitter: { card: "summary_large_image" },
  };
}

export const organizacion = {
  "@context": "https://schema.org",
  "@type": "Organization",
  name: "El Natural",
  url: URL_SITIO,
  logo: `${URL_SITIO}/img/marca/el-natural-apilado.png`,
  slogan: sitio.lemaPrincipal,
  sameAs: [sitio.instagram.url],
  ...(sitio.whatsapp.numero ? { telephone: `+${sitio.whatsapp.numero.replace(/\D/g, "")}` } : {}),
  ...(sitio.email ? { email: sitio.email } : {}),
  address: { "@type": "PostalAddress", addressLocality: "Nordelta", addressRegion: "Buenos Aires", addressCountry: "AR" },
  brand: { "@type": "Brand", name: "Vital Grass", slogan: sitio.lemaProducto },
};

export function migas(items: { nombre: string; ruta: string }[]) {
  return {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [{ nombre: "Inicio", ruta: "/" }, ...items].map((it, i) => ({
      "@type": "ListItem", position: i + 1, name: it.nombre, item: `${URL_SITIO}${it.ruta}`,
    })),
  };
}
