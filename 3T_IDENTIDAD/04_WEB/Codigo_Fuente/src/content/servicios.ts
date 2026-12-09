/**
 * Líneas de trabajo de 3T.
 *
 * Fuente: objeto social de la cooperativa. Cada ítem de `alcance` corresponde a una
 * actividad contemplada en el objeto social. Antes de publicar:
 *   1. Confirmar con la cooperativa qué ítems están operativos.
 *   2. Quitar los que no se ofrezcan hoy.
 *   3. Si una línea completa no está lista, poner `enValidacion: true`
 *      (el sitio muestra un aviso y no la presenta como servicio disponible).
 *
 * Imágenes: agregar fotografías PROPIAS en /public/fotos/servicios/ y completar `imagen`.
 * Si se usa una imagen ilustrativa (stock o generada), marcar `ilustrativa: true`:
 * el sitio la rotula automáticamente como tal.
 */

export type Icono = "construccion" | "infraestructura" | "espacios-verdes" | "reciclado" | "capacitacion";

export type Servicio = {
  slug: string;
  nombre: string; // "3T Construcción"
  area: string; // "Construcción"
  icono: Icono;
  resumen: string;
  descripcion: string[];
  alcance: string[];
  aplicaciones: string[];
  enValidacion?: boolean;
  avisoValidacion?: string;
  imagen?: { src: string; alt: string; ilustrativa: boolean; credito?: string };
};

export const servicios: Servicio[] = [
  {
    slug: "construccion",
    nombre: "3T Construcción",
    area: "Construcción",
    icono: "construccion",
    resumen: "Obras, reparaciones y mantenimiento edilicio en espacios públicos y privados.",
    descripcion: [
      "Realizamos trabajos de construcción, reparación y mantenimiento de obras públicas y privadas, organizados por especialidad y con planificación previa.",
      "Cada intervención se define en una propuesta que detalla el alcance, los plazos y las condiciones de trabajo.",
    ],
    alcance: [
      "Albañilería",
      "Pintura",
      "Instalaciones eléctricas",
      "Herrería",
      "Carpintería",
      "Plomería e instalaciones sanitarias",
      "Reparación y mantenimiento de edificios",
    ],
    aplicaciones: ["Edificios públicos y escuelas", "Espacios comunitarios", "Locales y oficinas", "Viviendas"],
  },
  {
    slug: "infraestructura",
    nombre: "3T Infraestructura",
    area: "Infraestructura",
    icono: "infraestructura",
    resumen: "Mantenimiento vial, señalización, bacheo y trabajos de infraestructura urbana.",
    descripcion: [
      "Acompañamos el mantenimiento de la infraestructura urbana con tareas viales y de señalización contempladas en nuestro objeto social.",
      "Trabajamos con señalización de obra y elementos de seguridad adecuados para intervenir en la vía pública.",
    ],
    alcance: ["Mantenimiento vial", "Bacheo", "Señalización", "Zanjeo"],
    aplicaciones: ["Calles y accesos barriales", "Veredas y espacios peatonales", "Predios institucionales"],
  },
  {
    slug: "espacios-verdes",
    nombre: "3T Espacios Verdes",
    area: "Espacios verdes",
    icono: "espacios-verdes",
    resumen: "Creación y mantenimiento de espacios verdes, parquización y desmalezamiento.",
    descripcion: [
      "Creamos y mantenemos espacios verdes para que plazas, predios y áreas comunes estén cuidados y en condiciones de uso.",
      "Planificamos frecuencias de mantenimiento de acuerdo con cada espacio y su temporada.",
    ],
    alcance: ["Creación de espacios verdes", "Mantenimiento de espacios verdes", "Parquización", "Desmalezamiento", "Zanjeo"],
    aplicaciones: ["Plazas y paseos", "Predios municipales", "Escuelas y clubes", "Terrenos privados"],
  },
  {
    slug: "produccion-y-reciclado",
    nombre: "3T Producción y Reciclado",
    area: "Producción y reciclado",
    icono: "reciclado",
    resumen: "Fabricación de elementos para la construcción. Otras prestaciones de la línea, en definición.",
    descripcion: [
      "Nuestro objeto social contempla la fabricación de elementos para la construcción. La denominación de la cooperativa incluye además actividades de limpieza y reciclado.",
      "Estamos definiendo el alcance operativo de esta línea. Si tu proyecto requiere alguna de estas prestaciones, consultanos y te responderemos con información concreta.",
    ],
    alcance: ["Fabricación de elementos para la construcción"],
    aplicaciones: ["Consultar disponibilidad y alcance"],
    enValidacion: true,
    avisoValidacion:
      "El alcance de esta línea está en definición. La información se actualizará cuando la cooperativa confirme las prestaciones disponibles.",
  },
  {
    slug: "capacitacion",
    nombre: "3T Capacitación",
    area: "Capacitación",
    icono: "capacitacion",
    resumen: "Formación teórica y práctica vinculada a nuestras áreas de trabajo.",
    descripcion: [
      "La capacitación es parte de nuestro objeto social: formación teórica y práctica vinculada a los oficios y actividades que desarrollamos.",
      "Fortalece el trabajo de nuestras asociadas y asociados y puede articularse con programas de instituciones y organismos.",
    ],
    alcance: ["Capacitación teórica", "Capacitación práctica en oficios de la construcción", "Formación en mantenimiento y espacios verdes"],
    aplicaciones: ["Formación interna de la cooperativa", "Programas con municipios e instituciones", "Actividades comunitarias"],
  },
];

export const getServicio = (slug: string) => servicios.find((s) => s.slug === slug);
