# Foro de Tercer Tiempo: cómo subir una historia al muro

La web está online en https://nexostudios-admin.github.io/Branding-y-MKt/ y se publica desde la rama `gh-pages` del repositorio.

Atajo para editar las historias: https://github.com/nexostudios-admin/Branding-y-MKt/edit/gh-pages/historias.json

1. Llega una historia por WhatsApp (empieza con "HISTORIA PARA TERCER TIEMPO").
2. Si respeta las reglas (sin nombres reales de terceros, sin datos personales, sin agresiones), abrí el atajo de arriba (o `historias.json` en la rama `gh-pages`).
3. Agregá un bloque al principio de la lista, copiando este formato:

```json
  {
    "id": "algo-corto-y-unico",
    "cat": "partido",
    "titulo": "El titular que mandaron",
    "texto": "La historia, corregida si hace falta.",
    "apodo": "La firma, o vacío para Anónimo",
    "mesa": false,
    "fecha": "2026-12-03"
  },
```

- `cat`: `partido`, `laburo`, `juntada`, `reunion` u `otro`.
- `mesa: true` la marca en verde como "Contada en la mesa" (para las que se leyeron en el vivo).
- Cada bloque va separado por una coma; el último de la lista no lleva coma.

4. Guardá con "Commit changes". En uno o dos minutos aparece en la web.

Nunca copies el número de teléfono de quien la mandó.
