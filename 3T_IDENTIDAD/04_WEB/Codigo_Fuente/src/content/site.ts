/**
 * Datos institucionales y de contacto.
 *
 * - `legal`: datos documentados provistos por la cooperativa (verificar contra el acta).
 * - `contacto`: se toma de variables de entorno. Si una variable está vacía,
 *   ese canal NO se muestra en el sitio. No inventar teléfonos ni correos.
 */

const env = (v: string | undefined) => (v && v.trim() !== "" ? v.trim() : null);

export const site = {
  nombre: "3T",
  nombreCorto: "3T Cooperativa de Trabajo",
  claim: "Trabajo que transforma.",
  descripcion:
    "Cooperativa de trabajo de La Matanza orientada al desarrollo de soluciones para la construcción, el mantenimiento, la infraestructura y el cuidado de los espacios.",
  url: (env(process.env.NEXT_PUBLIC_SITE_URL) ?? "http://localhost:3000").replace(/\/$/, ""),

  legal: {
    denominacion: "Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada",
    matriculaInaes: "66345",
    actaInscripcion: "53290",
    resolucion: "RESFC-2023-232-APN-DI#INAES",
    constitucion: "28 de octubre de 2022",
    domicilio: "Gavilán 5125, San Justo, La Matanza, Provincia de Buenos Aires, Argentina",
    domicilioCorto: "Gavilán 5125, San Justo, La Matanza",
  },

  contacto: {
    whatsapp: env(process.env.NEXT_PUBLIC_WHATSAPP_NUMBER),
    email: env(process.env.NEXT_PUBLIC_CONTACT_EMAIL),
    telefono: env(process.env.NEXT_PUBLIC_PHONE),
    horario: env(process.env.NEXT_PUBLIC_HORARIO),
  },

  redes: {
    instagram: env(process.env.NEXT_PUBLIC_INSTAGRAM_URL),
    facebook: env(process.env.NEXT_PUBLIC_FACEBOOK_URL),
    linkedin: env(process.env.NEXT_PUBLIC_LINKEDIN_URL),
  },

  mapa: {
    consulta: "Gavilán 5125, San Justo, Buenos Aires, Argentina",
  },

  /**
   * Documentación descargable. Agregar archivos en /public/documentos y listarlos aquí
   * SOLO si la cooperativa autorizó su publicación.
   */
  documentos: [] as { titulo: string; archivo: string; peso?: string }[],
} as const;

export function whatsappUrl(mensaje = "Hola, quiero hacer una consulta a 3T Cooperativa de Trabajo.") {
  if (!site.contacto.whatsapp) return null;
  return `https://wa.me/${site.contacto.whatsapp.replace(/\D/g, "")}?text=${encodeURIComponent(mensaje)}`;
}

export const nav = [
  { href: "/", label: "Inicio" },
  { href: "/nosotros", label: "Nosotros" },
  { href: "/servicios", label: "Servicios" },
  { href: "/proyectos", label: "Proyectos" },
  { href: "/modelo-cooperativo", label: "Modelo cooperativo" },
  { href: "/institucional", label: "Institucional" },
  { href: "/contacto", label: "Contacto" },
] as const;
