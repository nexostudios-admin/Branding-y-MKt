import { enlaceWhatsApp } from "@/lib/contenido";
import Link from "next/link";
import { meta } from "@/lib/seo";

export const metadata = {
  ...meta({ titulo: "El Natural · Wheatgrass juice from Nordelta", descripcion: "El Natural grows its own wheatgrass in Nordelta, Argentina, and cold-presses it into Vital Grass juice.", ruta: "/en/" }),
  alternates: { canonical: "/en/", languages: { "es-AR": "/", en: "/en/" } },
};

/** Versión en inglés: solo contenido institucional. Lo científico se publica en inglés después de una revisión humana. */
export default function English() {
  return (
    <div lang="en">
      <section className="hero">
        <div className="wrap" style={{ paddingBlock: "clamp(64px,9vw,128px)", maxWidth: 980 }}>
          <p className="lema" style={{ color: "var(--color-brote)", marginBottom: 24 }}>El Natural · Nordelta, Argentina</p>
          <h1 className="display">Back to the earth, <em>back to you.</em></h1>
          <p className="lead" style={{ marginTop: 26 }}>We grow our own wheatgrass in Nordelta, Buenos Aires, and cold-press it into Vital Grass: a single-ingredient juice made from young wheat shoots, harvested at 8 to 10 days.</p>
          <div className="acciones" style={{ marginTop: 32 }}>
            <a className="btn" href={enlaceWhatsApp("Hi! I would like to know more about Vital Grass")} target="_blank" rel="noopener">Message us on WhatsApp</a>
            <a className="btn btn-sec" href="https://www.instagram.com/elnaturalvitalgrass/" target="_blank" rel="noopener">Follow us on Instagram</a>
            <Link className="btn btn-sec" href="/" hrefLang="es-AR">Versión en español</Link>
          </div>
        </div>
      </section>
      <section className="banda">
        <div className="wrap" style={{ maxWidth: 900 }}>
          <h2 style={{ marginBottom: 18 }}>The full English site is on its way.</h2>
          <p className="lead suave">Our knowledge center is published in Spanish first. Each scientific article will be translated and reviewed by a person before it appears here.</p>
          <p className="chico suave" style={{ marginTop: 24 }}>Vital Grass is a food. The information on this site is educational and does not replace advice from a health professional.</p>
        </div>
      </section>
    </div>
  );
}
