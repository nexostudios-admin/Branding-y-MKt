import type { Metadata, Viewport } from "next";
import "./globals.css";
import { serif, sans, script } from "@/lib/fuentes";
import { URL_SITIO, organizacion } from "@/lib/seo";
import Cabecera from "@/components/Cabecera";
import Pie from "@/components/Pie";
import JsonLd from "@/components/JsonLd";

export const metadata: Metadata = {
  metadataBase: new URL(URL_SITIO),
  title: { default: "El Natural · Vital Grass, jugo de pasto de trigo en Nordelta", template: "%s · El Natural" },
  description: "Cultivamos nuestro propio pasto de trigo en Nordelta y lo prensamos en frío. Vital Grass: jugo de brotes jóvenes de trigo, rico en clorofila.",
  icons: { icon: "/img/favicon-64.png", apple: "/img/apple-touch-icon.png" },
  formatDetection: { telephone: false },
};

export const viewport: Viewport = { themeColor: "#123F2B", width: "device-width", initialScale: 1 };

export default function RootLayout({ children }: LayoutProps<"/">) {
  return (
    <html lang="es-AR" className={`${serif.variable} ${sans.variable} ${script.variable}`}>
      <body>
        <a href="#contenido" className="saltar">Saltar al contenido</a>
        <JsonLd data={{ ...organizacion, "@type": "Organization" }} />
        <JsonLd data={{ "@context": "https://schema.org", "@type": "WebSite", name: "El Natural", url: URL_SITIO, inLanguage: "es-AR" }} />
        <Cabecera />
        <main id="contenido">{children}</main>
        <Pie />
      </body>
    </html>
  );
}
