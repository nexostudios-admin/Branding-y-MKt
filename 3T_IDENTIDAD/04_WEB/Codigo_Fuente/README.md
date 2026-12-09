# Sitio institucional 3T

Next.js 16 · React 19 · TypeScript · Tailwind CSS 4 · Lucide.

## Instalación local

```bash
npm install
cp .env.example .env.local   # completar lo que esté confirmado
npm run dev                  # http://localhost:3000
npm run build && npm start   # versión de producción
npm run typecheck
```

Requiere Node.js 20.9 o superior.

## Estructura

```
src/
├── app/                    páginas (App Router)
│   ├── page.tsx            Inicio
│   ├── nosotros/  servicios/  servicios/[slug]/  proyectos/
│   ├── modelo-cooperativo/  institucional/  contacto/  novedades/  privacidad/
│   ├── api/contacto/       envío del formulario (Resend)
│   ├── sitemap.ts robots.ts manifest.ts   SEO técnico
│   ├── fonts/              Montserrat e Inter (WOFF2, servidas localmente)
│   └── globals.css         tokens de marca
├── components/             Header, Footer, ContactForm, WhatsAppButton, ui
├── content/                ← CONTENIDO EDITABLE
│   ├── site.ts             datos legales y contacto
│   ├── servicios.ts        líneas de trabajo
│   ├── proyectos.ts        galería de trabajos
│   └── novedades.ts        noticias
└── lib/contacto.ts         validación del formulario
public/brand/               logotipos oficiales · public/og.png  imagen para redes
```

## Funcionalidades

- Responsive (celular, tablet, escritorio) y menú móvil accesible.
- Formulario con validación en cliente y servidor, honeypot anti-spam y límite de envíos.
  **No simula envíos:** si el correo no está configurado, avisa y ofrece los canales alternativos.
- WhatsApp flotante y canales de contacto que aparecen solo si están configurados.
- SEO: metadatos por página, Open Graph, datos estructurados (schema.org), sitemap, robots, canonical.
- Accesibilidad: un `h1` por página, foco visible, salto al contenido, etiquetas en todos los campos, contraste AA, `prefers-reduced-motion`.
- Cabeceras de seguridad (HSTS, nosniff, frame-deny, referrer, permissions).
- Fuentes autoalojadas: sin llamadas a servicios externos salvo el mapa de la página de contacto.

Guía para actualizar contenidos: `../Documentacion/`. Despliegue: `../Instrucciones_Despliegue/`.
