import Legal from "@/components/Legal";
import { meta } from "@/lib/seo";

export const metadata = meta({ titulo: "Política de cookies", descripcion: "El sitio de El Natural no usa cookies publicitarias ni de seguimiento.", ruta: "/cookies/" });

export default function Cookies() {
  return (
    <Legal titulo="Política de cookies" actualizado="12 de diciembre de 2026">
      <p>Este sitio <strong>no usa cookies publicitarias ni de seguimiento</strong>, y no incluye herramientas de analítica de terceros.</p>
      <h2>Almacenamiento técnico</h2>
      <p>Si creás una cuenta en la comunidad, tu navegador guarda la sesión (almacenamiento local) para que no tengas que ingresar en cada visita. Se borra al salir de la cuenta.</p>
      <h2>Enlaces externos</h2>
      <p>Al seguir un enlace a Instagram, WhatsApp o Liberty, salís de este sitio y se aplican las políticas de cada plataforma.</p>
      <h2>Cambios</h2>
      <p>Si en el futuro sumamos analítica, va a ser sin cookies y lo vamos a informar en esta página antes de activarla.</p>
    </Legal>
  );
}
