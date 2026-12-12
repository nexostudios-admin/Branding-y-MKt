import localFont from "next/font/local";

/** Tipografías del manual de marca 4.1, servidas desde el propio sitio (sin Google Fonts). */
export const serif = localFont({
  src: [
    { path: "../fonts/cormorant-garamond-latin-500-normal.woff2", weight: "500", style: "normal" },
    { path: "../fonts/cormorant-garamond-latin-500-italic.woff2", weight: "500", style: "italic" },
    { path: "../fonts/cormorant-garamond-latin-600-normal.woff2", weight: "600", style: "normal" },
  ],
  variable: "--f-serif",
  display: "swap",
});

export const sans = localFont({
  src: [
    { path: "../fonts/montserrat-latin-400-normal.woff2", weight: "400", style: "normal" },
    { path: "../fonts/montserrat-latin-500-normal.woff2", weight: "500", style: "normal" },
    { path: "../fonts/montserrat-latin-600-normal.woff2", weight: "600", style: "normal" },
  ],
  variable: "--f-sans",
  display: "swap",
});

export const script = localFont({
  src: "../fonts/allura-latin-400-normal.woff2",
  variable: "--f-script",
  display: "swap",
  preload: false, // decorativa: no compite con la foto principal
});
