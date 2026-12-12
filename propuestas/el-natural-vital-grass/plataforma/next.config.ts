import type { NextConfig } from "next";

/**
 * Exportación estática: `next build` genera HTML/CSS/JS en /out,
 * que se sube a Netlify (u otro hosting estático). Sin servidor.
 * cacheComponents y partialPrefetching no son compatibles con `output: 'export'`.
 */
const nextConfig: NextConfig = {
  output: "export",
  trailingSlash: true,
  images: { unoptimized: true }, // las imágenes se optimizan antes (scripts/imagenes.py) en WebP
  turbopack: {
    rules: {
      "*.css": { loaders: ["@tailwindcss/turbopack"], as: "*.css" },
    },
  },
};

export default nextConfig;
