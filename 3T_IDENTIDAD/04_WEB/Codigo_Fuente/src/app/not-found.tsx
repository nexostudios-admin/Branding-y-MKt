import Link from "next/link";
import { PageHero } from "@/components/ui";

export default function NotFound() {
  return (
    <PageHero kicker="Error 404" title={<>Página <span className="text-ocre">no encontrada</span></>} lead="La dirección no existe o fue modificada.">
      <div className="mt-9 flex flex-wrap gap-4">
        <Link href="/" className="btn-primary">Volver al inicio</Link>
        <Link href="/servicios" className="btn-outline-light">Ver servicios</Link>
      </div>
    </PageHero>
  );
}
