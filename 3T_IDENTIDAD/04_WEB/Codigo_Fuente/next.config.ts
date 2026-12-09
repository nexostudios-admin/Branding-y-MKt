import type { NextConfig } from "next";

const securityHeaders = [
  { key: "X-Content-Type-Options", value: "nosniff" },
  { key: "X-Frame-Options", value: "DENY" },
  { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
  { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
  { key: "Strict-Transport-Security", value: "max-age=63072000; includeSubDomains; preload" },
];

/**
 * NEXT_PUBLIC_STATIC=1 genera un sitio estático (carpeta out/) para hostings sin servidor,
 * como GitHub Pages. En ese modo no hay API: el formulario envía por WhatsApp.
 * Ver scripts/build-estatico.sh.
 */
const estatico = process.env.NEXT_PUBLIC_STATIC === "1";

const nextConfig: NextConfig = estatico
  ? {
      output: "export",
      basePath: process.env.NEXT_PUBLIC_BASE_PATH || undefined,
      trailingSlash: true,
      images: { unoptimized: true },
    }
  : {
      poweredByHeader: false,
      images: { formats: ["image/avif", "image/webp"] },
      async headers() {
        return [{ source: "/:path*", headers: securityHeaders }];
      },
    };

export default nextConfig;
