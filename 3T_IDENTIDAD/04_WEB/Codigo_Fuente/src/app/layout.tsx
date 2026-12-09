import type { Metadata, Viewport } from "next";
import localFont from "next/font/local";
import "./globals.css";
import { Header } from "@/components/Header";
import { Footer } from "@/components/Footer";
import { WhatsAppButton } from "@/components/WhatsAppButton";
import { site } from "@/content/site";

const montserrat = localFont({ src: "./fonts/Montserrat.woff2", variable: "--font-montserrat", weight: "100 900", display: "swap" });
const inter = localFont({ src: "./fonts/Inter.woff2", variable: "--font-inter", weight: "100 900", display: "swap" });

export const metadata: Metadata = {
  metadataBase: new URL(site.url),
  title: { default: "3T Cooperativa de Trabajo · Trabajo que transforma.", template: "%s · 3T Cooperativa de Trabajo" },
  description: site.descripcion,
  applicationName: "3T Cooperativa de Trabajo",
  keywords: ["cooperativa de trabajo", "La Matanza", "San Justo", "construcción", "mantenimiento vial", "espacios verdes", "bacheo", "parquización", "capacitación"],
  alternates: { canonical: "/" },
  openGraph: {
    type: "website",
    locale: "es_AR",
    siteName: "3T Cooperativa de Trabajo",
    title: "3T Cooperativa de Trabajo · Trabajo que transforma.",
    description: site.descripcion,
    images: [{ url: "/og.png", width: 1200, height: 630, alt: "3T Cooperativa de Trabajo — Trabajo que transforma." }],
  },
  twitter: { card: "summary_large_image", images: ["/og.png"] },
  robots: { index: true, follow: true },
  formatDetection: { telephone: false },
};

export const viewport: Viewport = { themeColor: "#172B27", width: "device-width", initialScale: 1 };

const jsonLd = {
  "@context": "https://schema.org",
  "@type": "Organization",
  name: site.legal.denominacion,
  alternateName: "3T Cooperativa de Trabajo",
  slogan: site.claim,
  url: site.url,
  logo: `${site.url}/brand/Isotipo.svg`,
  address: {
    "@type": "PostalAddress",
    streetAddress: "Gavilán 5125",
    addressLocality: "San Justo",
    addressRegion: "Provincia de Buenos Aires",
    addressCountry: "AR",
  },
  areaServed: "La Matanza, Provincia de Buenos Aires",
  ...(site.contacto.email ? { email: site.contacto.email } : {}),
  ...(site.contacto.telefono ? { telephone: site.contacto.telefono } : {}),
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="es-AR" className={`${montserrat.variable} ${inter.variable}`}>
      <body>
        <script type="application/ld+json" dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLd) }} />
        <Header />
        <main id="contenido">{children}</main>
        <Footer />
        <WhatsAppButton />
      </body>
    </html>
  );
}
