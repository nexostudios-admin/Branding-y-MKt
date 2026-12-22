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
| Lectura | Grilla del mes y horarios libres (lo demás figura como "Ocupado") | `guests` |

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

## Números, altas y bajas y reportes
- **Pagos y tarifas**: lo que cobra cada persona (`staff`) y lo que paga cada programa por hora (`programs_rates`, con el mes desde el que rige cada valor).
- **Facturación** (`invoices`): "Preparar" crea una por programa con las horas de aire del mes por su valor. Es seguimiento interno, no emite comprobantes fiscales.
- **Altas y bajas** (`moves`): cada movimiento guarda una copia de los datos para volver a emitir su constancia. Un programa dado de baja conserva en `to` su último día, así los meses anteriores no cambian.
- **Reportes**: diario, semanal o mensual; contable, administrativo o de control general. Se dibujan en el navegador (`drawDoc`) y salen en PDF o imagen, sin servicios externos.

## Publicación actual
La web está en `oficina.nexostudios.com.ar` (proyecto `nexo-oficina` de Vercel, CNAME en Cloudflare sin proxy). Se sube con `vercel deploy --prod` desde esta carpeta: no se publica sola al hacer push.

## Sponsors y auditoría
- **Sponsors**: el acuerdo va en `sponsors`; sus pagos son facturas con `sponsor` (entran solos en Facturación y reportes) y los productos van en `deliveries`.
- **Auditoría**: el servidor anota cada cambio en `oficina_historial` (quién, cuándo, antes y después). La web no puede editarla ni borrarla. Solo la ve dirección.

## Fechas de los programas
La frecuencia (`freq`: semanal, quincenal, mensual o fechas puntuales) se cuenta desde la primera emisión (`from`). `dates` guarda fechas agregadas o con otro horario y `skip` las que no salen. Todo pasa por `slotOn()` en `app.js`.
El costo del servicio puede ser por hora, por programa o por mes; un cambio rige desde su mes y no toca los anteriores.
