# Mantenimiento

## Desde el panel (/admin)

1. Entrar a `https://<dominio>/admin/`.
2. Ingresar con GitHub. Opción simple: **Sign in with Token** con un token personal de GitHub (fine-grained, acceso de escritura solo a este repositorio).
3. Editar y guardar. Cada guardado es un commit; el sitio se actualiza cuando Netlify vuelve a construir.

> Para que los cambios del panel se publiquen solos, el sitio de Netlify tiene que estar conectado al repositorio (base `propuestas/el-natural-vital-grass/plataforma`, comando y salida en `netlify.toml`). Hoy el sitio actual se sube manualmente; conectar el repo es parte de la fase de publicación.

### Tareas frecuentes

| Tarea | Dónde |
| --- | --- |
| Cargar o cambiar un precio | Productos → producto → Precio (vacío = "a confirmar") |
| Activar el botón de Liberty | Productos → producto → Enlace a Liberty (`https://libertyclub.io/product?p=…`) |
| Cargar el WhatsApp de pedidos | Ajustes → Datos del sitio → WhatsApp → Número |
| Publicar una nota | Centro de conocimiento → Nueva nota. Elegir nivel de evidencia y cargar fuentes. |
| Datos legales del pie | Ajustes → Datos del sitio → Datos legales |
| Preguntas frecuentes | Ajustes → Preguntas frecuentes |

### Fotos

Las fotos se optimizan antes de subir: `npm run imagenes -- ruta/foto.jpg` genera WebP en `public/img/fotos`. Luego se agrega la proporción en `src/components/Foto.tsx` y se usa el nombre base en el campo "Foto" del producto. Las imágenes actuales son maquetas de la identidad; se reemplazan por las fotos reales de la sesión en Nordelta.

## Antes de publicar un cambio de código

```bash
npm run build && NODE_PATH=/opt/node-tools/node_modules npm run verificar
```

Tiene que terminar con `0 problemas`.

## Checklist de contenido

- [ ] ¿Alguna frase promete un efecto en la salud? → reescribir como dato o quitar.
- [ ] ¿La nota científica tiene fuentes con enlace?
- [ ] ¿El nivel de evidencia es el correcto?
- [ ] ¿Precios y stock están confirmados por El Natural?
- [ ] ¿Hay alguna certificación mencionada? Solo con documento.

Palabras a evitar: cura, previene, trata, desintoxica, alcaliniza, oxigena la sangre, refuerza las defensas, superalimento, milagroso.

## Dependencias

Actualizar una vez por trimestre: `npm outdated`, subir versiones menores, `npm run build && npm run verificar`. Next.js trae su documentación en `node_modules/next/dist/docs/` (leerla antes de cambios de versión mayor).
