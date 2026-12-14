# Hablemos de Mecánica · Gráfica en vivo

Mosca, zócalos de panelistas, zócalos de sponsors, carteles de participación (trivia y mensajes por WhatsApp) y rotador de sponsors para vMix, en 1920×1080. Programa de Nexo Studios, **lunes 20 h**, en vivo por @vowstreaming.

![Vista previa](vista-previa.jpg)

> **Estado (dic. 2026): estructura armada con textos de prueba.** Faltan nombres y roles de panelistas, y nombres, logos y promos de los sponsors.

## Qué hay

| Pieza | Dónde | Cómo se usa |
| --- | --- | --- |
| Mosca | `Hablemos_de_Mecanica_grafica.html#mosca` | Siempre al aire, arriba a la derecha. Logo + cartel “En vivo · Lunes 20 h”. |
| Control | `Hablemos_de_Mecanica_grafica.html` (sin nada al final) | Panel para editar textos, cargar logos y sacar o poner cada capa con teclas o con el Stream Deck. |
| Salida | `Hablemos_de_Mecanica_grafica.html#salida` | La ventana que captura vMix. Se sincroniza con la de control. |
| PNG transparentes | `png/` o `Hablemos_de_Mecanica_PNG.zip` | Para cargar en vMix como imagen y usarlos como overlay. |

### Capas

- **Abajo a la izquierda, una a la vez:**
  - **Panelista:** nombre en cromo, rol en etiqueta roja y un extra opcional (ej. @usuario).
  - **Sponsor:** etiqueta (Auspicia / Acompaña), logo en caja blanca (o negra si el logo es claro) o el nombre si no hay logo, y una promo (entre asteriscos va en amarillo: `15% off con el código *HDM*`).
  - **Participá:** “¡Participá de la trivia!” y “Dejá tu mensaje”, con el WhatsApp de Nexo **+54 9 11 7343-4292**. Se pueden agregar más carteles.
- **Abajo a la derecha:** rotador de sponsors (“Acompañan”), cambia cada 8 segundos. Convive con los zócalos.

## Armado sugerido en vMix

1. **Mosca:** Add Input → Web Browser → `Hablemos_de_Mecanica_grafica.html#mosca`, 1920×1080.
2. **Zócalos, carteles y rotador:**
   - **Opción A (más simple):** los PNG de `png/` como inputs de imagen, prendidos como overlay desde vMix o el Stream Deck. (El rotador solo está en la opción B.)
   - **Opción B (textos editables y rotador):** Chrome con dos ventanas, una sin nada al final (control) y otra con `#salida`. En vMix, Web Browser con la salida en transparente, o Desktop Capture con fondo verde (tecla B) y Chroma Key.

Los logos de sponsors se cargan desde el panel de control y quedan guardados en ese navegador. Para pasarlos a otra compu: **Copiar textos** en una y **Cargar textos pegados** en la otra (incluye los logos).

## Teclas (ventana de control o de salida)

| Tecla | Qué hace |
| --- | --- |
| `1`–`9` | Zócalo de ese panelista (otra vez lo saca) |
| `Q` `W` `E` `R` `T` `Y` `U` `I` `O` | Zócalo de sponsor 1 a 9 |
| `A` `S` `D` `F` `G` | Cartel de participación 1 a 5 (A trivia, S mensaje) |
| `0` | Saca el zócalo |
| `J` | Rotador de sponsors |
| `L` | Saca zócalo y rotador |
| `M` | Mosca |
| `V` | Cartel “En vivo” debajo de la mosca |
| `B` | Fondo de la salida: transparente, verde o negro |
| `F` | Pantalla completa |

## Editar y volver a exportar

- Se edita `fuente.html` y se corre `python3 build.py` (arma la versión online y el archivo local con las imágenes de `assets/` adentro).
- `node exportar.js` vuelve a generar los PNG con los textos de fábrica (los que están en `FABRICA`, dentro de `fuente.html`).
- `assets/logo.png` es el logo achicado que va en la gráfica; `assets/logo-original.png` es el original en alta.
