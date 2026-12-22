# NEXO · Back office

Panel administrativo de NEXO Studios. Vive como artifact de Claude: https://claude.ai/artifact/YX6hnRwhcQNwhNP9VTPQ3e

## Archivos
- `fuente.html`, `estilo.css`, `app.js`: el código.
- `logos.json`: logos optimizados (el de NEXO y los de los programas).
- `build.py`: arma `index.html`, el archivo único que se publica.

## Perfiles
| Perfil | Ve | Colección | Compartir el link como |
|---|---|---|---|
| Dirección y producción general | Todo | `team` | Editor |
| Lectura | Programas al aire y en proyección | `guests` | Lector |

El usuario y la contraseña de la página son la puerta de entrada. Lo que de verdad separa los datos son las reglas de la base, según cómo se compartió el link:

```json
[{"path":"","read":"admin","write":"admin"},
 {"path":"programs","read":"view","write":"admin"},
 {"path":"guests","read":"view","write":"admin"}]
```

Por eso `programs` no lleva notas internas (van en `programs_notes`) ni programas en pausa o archivados (`programs_off`).

## Datos
`events`, `shifts` (jornadas), `budgets` (partidas por programa y mes), `projects` (clientes), `expenses`, `sponsors`, `ads`, `staff`, `equipment`, `config/rates`.

Este repositorio es público: no subir contraseñas, hashes, tarifas ni datos de la base.
