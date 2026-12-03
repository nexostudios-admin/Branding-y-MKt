# Foro de Tercer Tiempo: cómo subir una historia al muro

La web pública vive en la carpeta `docs/` y se sirve con GitHub Pages.

1. Llega una historia por WhatsApp (empieza con "HISTORIA PARA TERCER TIEMPO").
2. Si respeta las reglas (sin nombres reales de terceros, sin datos personales, sin agresiones), abrí `docs/historias.json` en GitHub y tocá el lápiz para editar.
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
