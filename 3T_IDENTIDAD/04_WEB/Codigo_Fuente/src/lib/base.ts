/** Prefijo de ruta cuando el sitio se publica en una subcarpeta (p. ej. GitHub Pages). */
export const BASE = process.env.NEXT_PUBLIC_BASE_PATH ?? "";

/** Ruta a un archivo de /public respetando el prefijo. */
export const asset = (ruta: string) => `${BASE}${ruta}`;

/** true en la versión estática (sin servidor): el formulario envía solo por WhatsApp. */
export const ESTATICO = process.env.NEXT_PUBLIC_STATIC === "1";
