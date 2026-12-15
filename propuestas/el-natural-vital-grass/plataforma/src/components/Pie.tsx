import Link from "next/link";
import { sitio, enlaceWhatsApp, telefono } from "@/lib/contenido";

export default function Pie() {
  const l = sitio.legal;
  return (
    <footer className="pie">
      <div className="wrap">
        <div className="pie-grid">
          <div className="pie-marca">
            <div className="pie-logo"><img src="/img/marca/el-natural-apilado-crema-480.webp" alt="El Natural" width={480} height={305} loading="lazy" /></div>
            <p className="lema" style={{ marginTop: 24, color: "var(--color-arena)" }}>{sitio.lemaPrincipal}</p>
          </div>
          <div>
            <h2>Sitio</h2>
            <ul>
              <li><Link href="/nuestra-historia/">Nuestra historia</Link></li>
              <li><Link href="/pasto-de-trigo/">El pasto de trigo</Link></li>
              <li><Link href="/productos/">Productos Vital Grass</Link></li>
              <li><Link href="/conocimiento/">Centro de conocimiento</Link></li>
              <li><Link href="/preguntas-frecuentes/">Preguntas frecuentes</Link></li>
            </ul>
          </div>
          <div>
            <h2>Comprar y contacto</h2>
            <ul>
              <li><Link href="/comprar/">Cómo comprar</Link></li>
              <li><Link href="/contacto/">Contacto</Link></li>
              <li><Link href="/contacto/#distribuidores">Distribuidores</Link></li>
              <li><Link href="/comunidad/">Comunidad</Link></li>
              <li><Link href="/la-isla/">La Isla del Natural (próximamente)</Link></li>
              <li><a href={sitio.instagram.url} rel="noopener" target="_blank">Instagram @{sitio.instagram.usuario}</a></li>
              {telefono() && <li><a href={enlaceWhatsApp()} rel="noopener" target="_blank">WhatsApp {telefono()}</a></li>}
              {sitio.email && <li><a href={`mailto:${sitio.email}`} style={{ overflowWrap: "anywhere" }}>{sitio.email}</a></li>}
            </ul>
          </div>
          <div>
            <h2>Legales</h2>
            <ul>
              <li><Link href="/privacidad/">Privacidad</Link></li>
              <li><Link href="/cookies/">Cookies</Link></li>
              <li><Link href="/terminos/">Términos</Link></li>
              <li><Link href="/en/" hrefLang="en">English</Link></li>
            </ul>
          </div>
        </div>
        <div className="pie-legal">
          <span>{sitio.aviso}</span>
          <span>
            © {new Date().getFullYear()} El Natural · Vital Grass · Nordelta
            {l.razonSocial && ` · ${l.razonSocial}`}{l.rne && ` · RNE ${l.rne}`}{l.rnpa && ` · RNPA ${l.rnpa}`}
          </span>
        </div>
      </div>
    </footer>
  );
}
