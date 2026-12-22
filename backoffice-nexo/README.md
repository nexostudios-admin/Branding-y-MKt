# NEXO · Oficina central (back office)

Panel administrativo de NEXO Studios. La misma página sale en dos versiones:

- **Web propia** (`/oficina`): Vercel + Postgres, con ingreso por usuario y contraseña. Es la principal.
- **Artifact de Claude**: https://claude.ai/artifact/YX6hnRwhcQNwhNP9VTPQ3e. Tiene su propia base: los datos **no** se sincronizan con la web.

## Archivos
- `fuente.html`, `estilo.css`, `app.js`, `logos.json`: la página.
- `web.js`: conexión de la web con el servidor.
- `api/oficina.mjs`: el servidor. Claves, sesiones, permisos y base.
- `scripts/armar.mjs`: genera `public/oficina/index.html` (web) y `claude/index.html` (artifact).

## Perfiles
| Perfil | Ve | Colección |
|---|---|---|
| Dirección y producción general | Todo | `team` |
| Lectura | Programas al aire y en proyección | `guests` |

En la web, el servidor decide qué entrega a cada perfil. En el artifact lo deciden las reglas de la base según cómo se compartió el link (dirección como Editor, lectura como Lector).

## Publicar en Vercel
1. Proyecto nuevo con **Root Directory** `backoffice-nexo`.
2. **Storage**: conectar una base Postgres (Supabase o Neon). Carga sola `POSTGRES_URL` o `DATABASE_URL`.
3. Variable `SEMILLA`: los datos iniciales (JSON comprimido en base64). Solo se usa si la base está vacía; después se puede borrar.
4. Deploy. Las tablas se crean solas en la primera visita.

### Dominio
- **Subdominio**: agregar `oficina.nexostudios.com.ar` en *Settings → Domains*. La raíz lleva a `/oficina`.
- **`nexostudios.com.ar/oficina`**: además, el sitio principal tiene que reenviar `/oficina` y `/oficina/*` a este proyecto. Si está en Vercel, son dos `rewrites`.

## Probar
```bash
DATABASE_URL=postgres://.../prueba npm test      # servidor (borra las tablas de esa base)
DATABASE_URL=... SEMILLA=... npm run local       # http://localhost:3777/oficina
```

Este repositorio es público: no subir contraseñas, la `SEMILLA`, tarifas ni datos de la base.
