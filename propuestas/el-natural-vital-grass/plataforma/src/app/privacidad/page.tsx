import Legal from "@/components/Legal";
import { meta } from "@/lib/seo";

export const metadata = meta({ titulo: "Política de privacidad", descripcion: "Cómo El Natural trata los datos personales que recibe por el sitio.", ruta: "/privacidad/" });

export default function Privacidad() {
  return (
    <Legal titulo="Política de privacidad" actualizado="12 de diciembre de 2026">
      <p>Esta política explica qué datos personales recibe El Natural a través de este sitio y para qué los usa, de acuerdo con la Ley 25.326 de Protección de los Datos Personales de la República Argentina.</p>
      <h2>Qué datos recibimos</h2>
      <ul>
        <li><strong>Formulario de contacto:</strong> nombre, e-mail, teléfono (opcional), motivo y mensaje.</li>
        <li><strong>Comunidad:</strong> e-mail y contraseña para la cuenta (la contraseña la guarda cifrada el proveedor de autenticación), nombre visible y lo que publiques.</li>
        <li><strong>Pedidos por mensaje:</strong> los datos que nos compartas por WhatsApp o Instagram para coordinar la entrega.</li>
      </ul>
      <h2>Para qué los usamos</h2>
      <p>Solo para responder tu consulta, coordinar tu pedido y hacer funcionar la comunidad. No vendemos ni cedemos tus datos a terceros con fines comerciales.</p>
      <h2>Quién los procesa</h2>
      <p>El sitio se aloja en Netlify, que también recibe los mensajes del formulario. La comunidad usa Supabase para cuentas y publicaciones. Ambos actúan como proveedores de El Natural.</p>
      <h2>Tus derechos</h2>
      <p>Podés pedir acceso, rectificación o eliminación de tus datos escribiéndonos por el formulario de contacto. La Agencia de Acceso a la Información Pública es el órgano de control de la Ley 25.326.</p>
    </Legal>
  );
}
