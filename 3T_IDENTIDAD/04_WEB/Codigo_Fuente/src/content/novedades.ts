/**
 * Novedades institucionales (capacitaciones, asambleas, convenios firmados, trabajos finalizados).
 * Publicar solo información confirmada. Ordenar de la más reciente a la más antigua.
 *
 * Ejemplo:
 * { fecha: "2026-11-20", titulo: "Jornada de capacitación en seguridad", texto: "…", imagen: { src: "/fotos/novedades/2026-11.jpg", alt: "…" } },
 */
export type Novedad = {
  fecha: string; // AAAA-MM-DD
  titulo: string;
  texto: string;
  imagen?: { src: string; alt: string };
};

export const novedades: Novedad[] = [];
