# 3T — Identidad institucional y sitio web

**Cooperativa de Trabajo 3T de Limpieza y Reciclado Limitada** · *Trabajo que transforma.*
Versión 1.0 · Diciembre 2026

## Contenido de la entrega

```
3T_IDENTIDAD/
├── 01_MANUAL/
│   ├── Manual_de_Marca_3T.pdf          ← manual final, A4, 35 páginas
│   └── Archivo_Editable/               ← fuente HTML/CSS editable del manual
│       ├── Manual_de_Marca_3T.html
│       ├── manual.css
│       ├── diagramas/                  ← construcción y área de seguridad (SVG)
│       └── capturas/                   ← capturas del sitio usadas en el manual
├── 02_LOGOTIPOS/                       ← 29 SVG vectoriales (sin dependencia de fuentes)
│   └── Versiones_PNG/                  ← PNG con fondo transparente (600 y 1600 px; favicon y avatar en sus medidas)
├── 03_RECURSOS/
│   ├── Paleta/                         ← paleta.json, paleta.css, Paleta_3T.md (HEX, RGB, CMYK, contrastes WCAG)
│   ├── Tipografias/                    ← Montserrat e Inter (archivos oficiales + licencia OFL)
│   ├── Redes/                          ← foto de perfil de WhatsApp de Juan Pablo Cucci (SVG + PNG 1080/640, oscura y clara)
│   ├── Iconografia/                    ← 22 íconos en verde, ocre y blanco (Lucide, licencia ISC)
│   └── Fotografias/                    ← brief de producción fotográfica
├── 05_DOSSIER_SERVICIOS/
│   ├── Dossier_Servicios_3T.pdf        ← dossier corporativo de servicios (A4, 12 páginas, para imprimir)
│   ├── Dossier_Servicios_3T_Vertical.pdf   ← versión celular 9:16 (1080×1920, 20 páginas, letra grande)
│   ├── Dossier_Servicios_3T_Horizontal.pdf ← versión pantalla 16:9 (1920×1080, 20 páginas, presentación)
│   └── Archivo_Editable/               ← fuente HTML
├── 04_WEB/
│   ├── Codigo_Fuente/                  ← sitio Next.js listo para desplegar
│   ├── Assets/                         ← dónde están los recursos del sitio
│   ├── Documentacion/                  ← cómo actualizar servicios, proyectos, novedades y contacto
│   └── Instrucciones_Despliegue/       ← Vercel / Netlify, dominio, DNS y envío de formularios
└── _fuentes/                           ← scripts que regeneran logos, manual, PDF y controles de calidad
```

## Etapa 1 — Auditoría de lo recibido

| Recurso | Estado | Decisión |
|---|---|---|
| Acta constitutiva | **No adjuntada.** Solo se recibieron los datos transcriptos en el pedido. | Se usan matrícula, acta, resolución, fecha y domicilio tal como fueron provistos, marcados como *a verificar contra el original*. |
| Logotipo | Solo imágenes de referencia generadas (con artefactos de color y bordes). No hay archivo vectorial aprobado. | Se **reconstruyó** en vector respetando la dirección: 3 verde, T ocre, geometría Montserrat, descriptor debajo. **Requiere aprobación.** |
| Paleta y tipografía | Definidas en el pedido. | Se respetan sin cambios. Se agregó una paleta secundaria de apoyo y se documentaron contrastes. |
| Isotipo | Las referencias muestran dos ideas (cuadrado y hexágono). | Se eligió el hexágono-refugio con franjas (la referencia más completa). |
| Datos de contacto | Las referencias muestran un teléfono y un correo de ejemplo, sin confirmación. | **No se usan.** El sitio muestra cada canal solo cuando se configura. |
| Fotografías | No hay fotos propias. El entorno de trabajo no tiene acceso a bancos de imágenes. | Espacios rotulados “para fotografía propia” en web y manual, con brief de producción. No se usa ninguna imagen como si fuera una obra de 3T. |
| Alcance de servicios | El objeto social está documentado; lo operativo, no. | Se presenta lo contemplado en el objeto social. *Producción y Reciclado* figura como “alcance en definición”. |

## Pendientes de validación (antes de imprimir o publicar)

1. **Aprobar el logotipo vectorial** (02_LOGOTIPOS) frente al diseño original.
2. **Verificar datos legales** contra el acta: matrícula 66345, acta 53290, resolución RESFC-2023-232-APN-DI#INAES, constitución 28/10/2022.
3. **Confirmar el alcance operativo** de cada servicio, especialmente limpieza, producción y reciclado (`04_WEB/Codigo_Fuente/src/content/servicios.ts`).
4. **Aprobar propósito, misión, visión y valores** (son propuestas; se usan en el manual y en la página *Nosotros*).
5. **Datos de contacto**: correo, horarios y redes. El contacto publicado es Juan Pablo Cucci (secretario), +54 9 11 6381-1773; confirmar que ese número recibe WhatsApp. La dirección de la sede no se publica.
6. **Fotografías propias** y **proyectos documentados** con permiso del comitente.
7. **Dominio** y cuenta de **Resend** para el envío del formulario.
8. **Pruebas de color** con la imprenta (los CMYK son aproximados).
9. **Política de privacidad**: revisión legal del texto base.

## Regenerar los archivos

Requisitos: Python 3 con `fonttools` y `brotli`; Node 20+ con Playwright.

```bash
cd 3T_IDENTIDAD/_fuentes
python3 logos.py          # 02_LOGOTIPOS/*.svg + diagramas del manual
node png.js               # 02_LOGOTIPOS/Versiones_PNG/*.png
python3 manual.py         # 01_MANUAL/Archivo_Editable/Manual_de_Marca_3T.html
node render_pdf.js        # 01_MANUAL/Manual_de_Marca_3T.pdf
python3 dossier.py && node render_pdf.js --src ../05_DOSSIER_SERVICIOS/Archivo_Editable/Dossier_Servicios_3T.html --out ../05_DOSSIER_SERVICIOS/Dossier_Servicios_3T.pdf
python3 dossier_movil.py && for f in Vertical Horizontal; do node render_pdf.js --src ../05_DOSSIER_SERVICIOS/Archivo_Editable/Dossier_Servicios_3T_$f.html --out ../05_DOSSIER_SERVICIOS/Dossier_Servicios_3T_$f.pdf; done
python3 perfil_whatsapp.py && node perfil_png.js      # foto de perfil de WhatsApp
# con el sitio corriendo en :3100
node og_y_capturas.js http://localhost:3100   # og.png y capturas del manual
node qa_web.js http://localhost:3100 ./qa     # control de calidad del sitio
```

Para editar textos del manual: modificar `_fuentes/manual.py` (contenido) o `01_MANUAL/Archivo_Editable/manual.css` (estilo) y volver a exportar.
