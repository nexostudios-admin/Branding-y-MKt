# Esquema de datos de las piezas

Un archivo JSON por marca y formato en `datos/`: `fab_posts.json`, `fab_carruseles.json`, `fab_reels.json`, `ha_posts.json`, `ha_carruseles.json`, `ha_reels.json`. Cada uno es un array de 21 objetos ordenados por fecha y número.

Campos comunes:

```json
{
  "id": "FABBENOK_2026-12-15_POST_01",          // MARCA_FECHA_FORMATO_NUMERO (HUELGA_AFECTIVA_..., CARRUSEL, REEL)
  "marca": "FABBenok",                           // o "Huelga Afectiva"
  "fecha": "2026-12-15",
  "hora": "09:00",                               // FAB: 09:00 posts, 14:00 carruseles, 21:00 reels · HA: 10:00, 16:00, 22:00
  "formato": "post",                             // post | carrusel | reel
  "numero": 1,                                   // 1, 2 o 3 dentro del día
  "plano": "FB-01",
  "eje": "Ocupado no es construir",
  "estado": "aprobado",                          // aprobado = texto de la biblioteca de la dirección · borrador = escrito por Claude, a aprobar
  "fuente": "Biblioteca FABBenok, frase 01",     // o "Nuevo"
  "titulo": "…",                                 // nombre interno de la pieza
  "caption": "…",                                // texto del posteo, con saltos \n
  "hashtags": ["#…"]                             // 5 a 8, pertinentes
}
```

Post (`formato: "post"`):

```json
"texto": "Frase exacta tal como va en la pieza",
"destacado": "palabras",            // fragmento literal de "texto" que va intervenido en amarillo (opcional)
"titulo_poema": "Amar sin pertenecer", // solo poemas HA-02
"arte": {
  "composicion": "…", "fondo": "…", "tipografia": "…", "paleta": "…",
  "ilustracion": "…",               // FB-03, HA-05: qué se dibuja (simple, una idea)
  "foto": "…"                       // FB-02, HA-03: qué foto hay que producir o elegir
}
```

Carrusel (`formato: "carrusel"`): 5 a 8 diapositivas.

```json
"slides": [
  { "n": 1, "rol": "portada", "titular": "…", "texto": "…", "destacado": "…", "visual": "…" },
  { "n": 2, "rol": "desarrollo", … },
  …,
  { "n": 7, "rol": "firma", "titular": "…", "texto": "…" }
]
```

Reel (`formato: "reel"`):

```json
"concepto": "…",
"duracion_s": 24,
"voz_en_off": "Texto completo de la voz en off (o null si no hay)",
"storyboard": [
  { "tiempo": "0–3 s", "plano": "Primer plano…", "camara": "…", "luz": "…", "texto_pantalla": "…", "vo": "…" }
],
"direccion_fotografia": "…",
"ritmo_edicion": "…",
"musica": "Género y clima (sin canciones con derechos específicos)",
"portada": { "texto": "…", "visual": "…" }
```

Firmas, siempre en el cierre (y en la pieza cuando el plano la lleva):
- FABBenok: `Fabricio Benjamín Ortega · @fabbenok`
- Huelga Afectiva: `Benjamín Ortega` / `@huelga.afectiva · @fabbenok`
