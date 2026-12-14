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
| Videos animados | `video/` | Las mismas piezas en movimiento, con transparencia. Ver abajo. |
| Muestra | `muestra-animaciones.mp4` y `video/muestras/` | Las animaciones sobre fondo gris, para mirarlas en el celular. |

### Capas

- **Abajo a la izquierda, una a la vez:**
  - **Panelista:** nombre en cromo, rol en etiqueta roja y un extra opcional (ej. @usuario).
  - **Sponsor:** etiqueta (Auspicia / Acompaña), logo en caja blanca (o negra si el logo es claro) o el nombre si no hay logo, y una promo (entre asteriscos va en amarillo: `15% off con el código *HDM*`).
  - **Participá:** “¡Participá de la trivia!” y “Dejá tu mensaje”, con el WhatsApp de Nexo **+54 9 11 7343-4292**. Se pueden agregar más carteles.
- **Arriba a la izquierda:** contador de personas viendo el vivo. Ojo rojo, número en cromo y “Personas · Viendo ahora”. El número se carga a mano en el panel (o con los botones +10, +50, +100, −10) copiando lo que marca la plataforma, y los dígitos ruedan como un odómetro hasta el valor nuevo. Las dos líneas de texto se pueden cambiar.
- **Abajo a la derecha:** rotador de sponsors (“Acompañan”), cambia cada 8 segundos. Convive con los zócalos.

## Videos animados

Todas las piezas entran, quedan y salen con la misma animación que la salida en vivo del HTML: el logo entra girando, la barra se abre de izquierda a derecha arrastrando la bandera a cuadros, los textos entran escalonados, la línea roja se dibuja y pasa un brillo por la barra y por el logo.

| Video | Duración | Qué tiene |
| --- | --- | --- |
| `panelista-N-…`, `sponsor-N-…`, `cartel-N-…` | 8 s | Entra (1 s), queda, y sale a los 7 s. |
| `mosca-loop` | 8 s, en loop | La mosca quieta con un brillo que la barre y el punto de “En vivo” latiendo. |
| `mosca-entrada-y-salida` | 8 s | La mosca entrando y saliendo. |
| `rotador-sponsors-loop` | 8 s por sponsor, en loop | Los sponsors del rotador, uno detrás de otro. |

Formatos (1920×1080, 30 cuadros por segundo, con canal alfa):

- **`.webm` (VP9 con alfa):** pesan menos de 0,5 MB y están en el repo. Sirven en OBS y en navegadores.
- **`.mov` (ProRes 4444 con alfa):** el formato más seguro para vMix, Premiere o Resolve. Pesan unos 40 MB cada uno, así que no se suben al repo: se generan con `node exportar-video.js` (hace falta Node con Playwright y ffmpeg).

El contador no tiene video porque su número cambia en vivo: va siempre por el HTML (opción B de abajo). En `png/` hay un ejemplo con 1.234 solo para ver el diseño.

En vMix: Add Input → Video, tildar **Loop** en los que dicen loop, y prenderlos como overlay. Los de 8 s entran y salen solos.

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
| `C` | Contador de personas viendo |
| `L` | Saca zócalo y rotador |
| `M` | Mosca |
| `V` | Cartel “En vivo” debajo de la mosca |
| `B` | Fondo de la salida: transparente, verde o negro |
| `F` | Pantalla completa |

## Editar y volver a exportar

- Se edita `fuente.html` y se corre `python3 build.py` (arma la versión online y el archivo local con las imágenes de `assets/` adentro).
- `node exportar-video.js` vuelve a generar los videos (`node exportar-video.js panelista-1` genera solo ese; `FPS=60 node exportar-video.js` los hace a 60 cuadros).
- `node exportar.js` vuelve a generar los PNG con los textos de fábrica (los que están en `FABRICA`, dentro de `fuente.html`).
- `assets/logo.png` es el logo achicado que va en la gráfica; `assets/logo-original.png` es el original en alta.
