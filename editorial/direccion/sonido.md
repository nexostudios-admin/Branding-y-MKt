# Sonido de los reels

Cada reel de la semana tiene **música original compuesta para esa pieza**. No se usan canciones, samples ni bibliotecas de terceros: todos los sonidos (piano, cuerdas, guitarra, pads, percusión, ambientes) salen de un sintetizador escrito para el proyecto (`plantillas/sonido/`). Por eso la música es propia y se puede usar sin riesgo de copyright en las dos cuentas, también en contenido pago o con marcas.

## Por qué música original

- **Derechos.** La biblioteca de canciones de Instagram es para uso personal y no comercial; muchas cuentas de empresa no tienen acceso, y las canciones con licencia pueden silenciarse o no estar disponibles según el país. Para una marca, la vía segura es la música propia, una licencia comprada o la Sound Collection de Meta.
- **Alcance.** Al subir el reel con su música, Instagram la registra como «audio original» de la cuenta. Si otros la usan, cada uso lleva a tu perfil.
- **Identidad.** FABBenok suena luminoso y con impulso: piano con pulso, beats, guitarras abiertas. Huelga Afectiva suena íntimo: piano de sala, cuerdas lentas, guitarra criolla y nada de percusión cuando el texto pide silencio.

## Tendencias que toma

Toma tendencias sin copiar ningún tema puntual:

- **Golpe en el primer segundo.** En los reels sin voz hay un acento en los primeros 0,6 s.
- **Estructura que acompaña la edición.** Tensión, pausa y resolución. Los acordes cambian en los cortes del storyboard.
- **Piano cinematográfico con pulso grave** para lo motivacional.
- **Lo-fi y ambient de habitación** para lo reflexivo.
- **Silencio dramático antes de la frase clave** (por ejemplo, antes de «yo mismo» en Huelga 21 REEL_02).

## Cómo usar los archivos

1. Cada reel tiene su pista: `PROYECTO/<MARCA>/DICIEMBRE/SEMANA_01/REELS/<ID>_MUSICA.mp3`. Dura lo mismo que el guion y cada cambio de acorde coincide con un corte del storyboard.
2. En CapCut, Edits o Premiere, poné la pista desde el segundo 0 debajo del video.
   - Si el reel tiene voz en off, la pista ya viene mezclada más baja (−18 LUFS) para dejarle lugar a la voz.
   - Sin voz va a −14 LUFS, el nivel de referencia de Instagram.
   - Si el guion pide «muy bajo», va a −20 LUFS.
3. Al publicar, **no agregues una canción de la biblioteca de Instagram encima**. Dejá el audio del video: así queda como «audio original» de la cuenta y podés renombrarlo, por ejemplo «Ideas que mueven · FABBenok».
4. Los dos reels animados ya tienen la música mezclada en el MP4 y sincronizada cuadro a cuadro con la animación.
5. Los reels marcados «Sonido ambiente (sin música)» son una guía de diseño sonoro (reloj, golpes, sillas, lápiz, pájaros). Si se graba sonido directo en el rodaje, reemplaza a esta pista.

## Regenerar

```
python plantillas/sonido/componer.py semana-01            # las 42 pistas y los 2 reels animados
python plantillas/sonido/componer.py semana-01 18_REEL_02 # solo los que contengan ese texto
```

Cada reel tiene su receta en `RECETAS` (estilo, tempo, tonalidad, progresión y opciones). Para otra versión de un reel, cambiá la receta o la semilla y volvé a correr el script.

## Pistas de la semana 01

| Reel | Música | Tempo | Tonalidad | Nivel |
|---|---|---|---|---|
| FABBENOK 15 REEL 01 | Piano cinematográfico con pulso | 84 bpm | Re mayor | -18 LUFS · con voz |
| FABBENOK 15 REEL 02 | Ambient electrónico cálido | 100 bpm | La menor | -18 LUFS · con voz |
| FABBENOK 15 REEL 03 | Sonido ambiente (sin música) | 120 bpm | — | -20 LUFS |
| FABBENOK 16 REEL 01 | Pizzicato y marimba | 116 bpm | Fa mayor | -18 LUFS · con voz |
| FABBENOK 16 REEL 02 | Ambient electrónico cálido | 80 bpm | Re mayor | -18 LUFS · con voz |
| FABBENOK 16 REEL 03 | Suspenso irónico | 100 bpm | Mi menor | -18 LUFS · con voz |
| FABBENOK 17 REEL 01 | Piano de sala, íntimo | 76 bpm | Do mayor | -18 LUFS · con voz |
| FABBENOK 17 REEL 02 | Guitarra | 88 bpm | Sol mayor | -18 LUFS · con voz |
| FABBENOK 17 REEL 03 | Beat instrumental | 92 bpm | La menor | -14 LUFS |
| FABBENOK 18 REEL 01 | Percusión que crece | 96 bpm | Re mayor | -18 LUFS · con voz |
| FABBENOK 18 REEL 02 | Piano de sala, íntimo | 72 bpm | Mi mayor | -18 LUFS · con voz |
| FABBENOK 18 REEL 03 | Lo-fi | 78 bpm | Fa mayor | -20 LUFS · con voz |
| FABBENOK 19 REEL 01 | Pizzicato y marimba | 120 bpm | Do mayor | -14 LUFS |
| FABBENOK 19 REEL 02 | Beat instrumental | 118 bpm | Re menor | -14 LUFS |
| FABBENOK 19 REEL 03 | Ambient electrónico cálido | 74 bpm | Mi mayor | -18 LUFS · con voz |
| FABBENOK 20 REEL 01 | Sonido ambiente (sin música) | 100 bpm | — | -20 LUFS |
| FABBENOK 20 REEL 02 | Guitarra | 96 bpm | La mayor | -18 LUFS · con voz |
| FABBENOK 20 REEL 03 | Guitarra | 92 bpm | Re mayor | -20 LUFS · con voz |
| FABBENOK 21 REEL 01 | Cuerdas y piano | 70 bpm | Re mayor | -18 LUFS · con voz |
| FABBENOK 21 REEL 02 | Piano cinematográfico con pulso | 90 bpm | Mi mayor | -18 LUFS · con voz |
| FABBENOK 21 REEL 03 | Sonido ambiente (sin música) | 100 bpm | — | -20 LUFS |
| HUELGA AFECTIVA 15 REEL 01 | Piano de sala, íntimo | 66 bpm | La menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 15 REEL 02 | Cuerdas y piano | 60 bpm | Re menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 15 REEL 03 | Glockenspiel de cuna | 72 bpm | Fa mayor | -18 LUFS · con voz |
| HUELGA AFECTIVA 16 REEL 01 | Ambient electrónico cálido | 84 bpm | La menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 16 REEL 02 | Guitarra | 76 bpm | Mi menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 16 REEL 03 | Piano de sala, íntimo | 64 bpm | La menor | -21 LUFS · con voz |
| HUELGA AFECTIVA 17 REEL 01 | Cuerdas y piano | 92 bpm | Re menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 17 REEL 02 | Piano minimalista | 120 bpm | La menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 17 REEL 03 | Guitarra | 70 bpm | Mi menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 18 REEL 01 | Piano de sala, íntimo | 68 bpm | Re menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 18 REEL 02 | Guitarra | 84 bpm | Sol mayor | -18 LUFS · con voz |
| HUELGA AFECTIVA 18 REEL 03 | Sonido ambiente (sin música) | 80 bpm | — | -20 LUFS · con voz |
| HUELGA AFECTIVA 19 REEL 01 | Ambient electrónico cálido | 64 bpm | Do mayor | -18 LUFS · con voz |
| HUELGA AFECTIVA 19 REEL 02 | Jazz lento | 64 bpm | Fa mayor | -18 LUFS · con voz |
| HUELGA AFECTIVA 19 REEL 03 | Lo-fi | 72 bpm | Si♭ mayor | -18 LUFS · con voz |
| HUELGA AFECTIVA 20 REEL 01 | Cuerdas y piano | 62 bpm | La menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 20 REEL 02 | Guitarra | 70 bpm | Re menor | -18 LUFS · con voz |
| HUELGA AFECTIVA 20 REEL 03 | Piano de sala, íntimo | 70 bpm | Fa mayor | -18 LUFS · con voz |
| HUELGA AFECTIVA 21 REEL 01 | Ambient electrónico cálido | 82 bpm | Do mayor | -18 LUFS · con voz |
| HUELGA AFECTIVA 21 REEL 02 | Cuerdas y piano | 66 bpm | Re mayor | -18 LUFS · con voz |
| HUELGA AFECTIVA 21 REEL 03 | Piano de sala, íntimo | 76 bpm | Mi mayor | -18 LUFS · con voz |
