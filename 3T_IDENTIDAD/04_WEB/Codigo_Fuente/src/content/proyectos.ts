/**
 * Proyectos realizados por 3T.
 *
 * IMPORTANTE: cargar solo trabajos reales, documentados y con permiso del comitente
 * para su difusión. No usar fotos de stock ni imágenes generadas como si fueran obras propias.
 *
 * Fotos: /public/fotos/proyectos/<slug>/01.jpg, 02.jpg… (JPG o WebP, 1600 px de ancho).
 * Mientras la lista esté vacía, la página muestra un aviso de "en preparación".
 *
 * Ejemplo (descomentar y completar):
 * {
 *   slug: "plaza-barrio-ejemplo",
 *   nombre: "Puesta en valor de plaza",
 *   ubicacion: "San Justo, La Matanza",
 *   servicio: "espacios-verdes",
 *   fecha: "2026-03",
 *   descripcion: "Desmalezamiento, parquización y mantenimiento durante tres meses.",
 *   resultados: ["2.500 m² recuperados", "Mantenimiento quincenal"],
 *   comitente: "Opcional, solo con autorización",
 *   fotos: [{ src: "/fotos/proyectos/plaza-barrio-ejemplo/01.jpg", alt: "Plaza luego de la intervención" }],
 * },
 */
export type Proyecto = {
  slug: string;
  nombre: string;
  ubicacion: string;
  servicio: string; // slug de servicios.ts
  fecha: string; // AAAA-MM
  descripcion: string;
  resultados?: string[];
  comitente?: string;
  fotos: { src: string; alt: string }[];
};

export const proyectos: Proyecto[] = [];
