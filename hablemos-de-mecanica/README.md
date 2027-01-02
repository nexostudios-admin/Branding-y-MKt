# Hablemos de Mecánica · Gráfica en vivo

Mosca, zócalos de panelistas, zócalos de sponsors, carteles de participación (trivia y mensajes por WhatsApp) y rotador de sponsors para vMix, en 1920×1080. Programa de Nexo Studios, **lunes 20 h**, en vivo desde Nexo Studios por el canal de YouTube de Hablemos de Mecánica (@HablemosDeMecanica06; Instagram @hablemosdemecanica06).

![Vista previa](vista-previa.jpg)

> **Estado (dic. 2026): los 11 sponsors ya están cargados** (Volks-Tootal, Mariano Climatización Automotriz, TurboGama, EPROM, Condistelec, Autodiagnóstico, Car Detailing, Red Eyes Gamestore, Ricos, AKPOT y Liqui Moly). El equipo ya está cargado: Alejandro Moyano, Cristian Adrián Sendra, Duca Mariano, Jorge Cejas y Yesica Miranda (todos conductores) y los invitados Cristian Gobernatore (EPROM), Alejandro Garay (Condistelec), Luciano Emanuel Garello y Leonel Hernán González (Instituto CEMA). Invitados del 21/12: Florencia (Nonos Autopartes), Pancho (Volks-Tootal) y Nicolás (Autodiagnóstico). Liqui Moly: placa, zócalo con QR y spot de verano con el link de Mercado Libre (mercadolibre.com.ar/pagina/dazsa) y el cupón HablemosDeMecanica, en `liqui-moly/` (`node liqui-moly/exportar-ml.js`).

## Botonera (lo que usa el mago)

**Consola del mago:** `Hablemos_de_Mecanica_grafica.html#botonera`. Pide usuario y contraseña (traba de la página, no seguridad real: la web es pública). Arriba, **Editar zócalos ✎** abre el editor al costado (equipo, sponsors, carteles, redes, contador de YouTube) sin salir de la botonera; lo editado se guarda solo y, si está al aire, se actualiza en vMix. **Salir** cierra la sesión en esa compu. **📱 Usar en el celular** muestra un QR con el link de la consola y el código de sala de esa compu: el celular manda todo por la sala (internet) y la consola de la compu de vMix lo ejecuta en vMix (zócalos y también los cortes a previa, tanda, ya volvemos y programa, con los inputs configurados en la compu). La compu tiene que quedar con la consola abierta. La salida para vMix (`#salida`) no pide contraseña.

`Hablemos_de_Mecanica_grafica.html#botonera`: botones grandes para todo (equipo 1–9, sponsors, zócalo libre, trivia, redes, mosca, rotador, contador, sacar) y, aparte, botones para cortar en vMix a la previa, “ya volvemos”, la tanda o la cámara.
Le habla a vMix **directo por su API** (puerto 8088, función `BrowserNavigate`): lleva el Web Browser input de la gráfica al link de la salida con todo el estado adentro (`#salida=…`). No depende de internet ni del código de sala (la sala queda de respaldo).

1. vMix: Settings → Web Controller → Enable (8088).
2. Abrir la botonera en la compu de vMix → “Conectar con vMix” → copiar el link de la gráfica.
3. vMix: Add Input → Web Browser, pegar el link, 1920×1080, título **Grafica** (o poner su número en la botonera). Tocar “Gráfica al Overlay 1”.
4. Arriba tiene que decir **vMix conectado** en verde. Si Chrome pregunta por dispositivos de la red local, Permitir.
Si vMix está en otra compu: poner su IP en la botonera y abrir el archivo descargado (desde la web https el navegador no deja hablar con otra compu de la red).

### Guion de hoy (editable en vivo)

Primera sección de la botonera: los zócalos del programa en orden, cada uno con etiqueta, título y bajada para escribir ahí mismo. Se guarda solo y, si está al aire, cambia en vMix mientras se tipea. **Al aire / Sacar**, **↑** (subir un lugar), **✕** (quitar, pide confirmar) y **+ Agregar zócalo**. Los textos de fábrica están en `FABRICA.guion` (`fuente.html`); hoy, el especial de cierre de año del 28/12/2026. Si se cambia la salida, subir `VERSION` para que vMix cargue la nueva.

## Web de producción (para el mago)

**`index.html`** es la web de producción del programa, con la marca de Hablemos de Mecánica y Nexo Studios: los dos paneles (gráfica y trivia), cómo conectar vMix, los zócalos de los sponsors, la tanda, los loops y todas las descargas. Está pensada para publicarse (GitHub Pages) y abrirse desde cualquier compu. Después de exportar algo nuevo se actualiza con `python3 build-centro.py`.

### Cómo se conecta con vMix (sala)

1. El mago abre el **panel de gráfica** (`Hablemos_de_Mecanica_grafica.html`). Arriba de todo aparece la **sala**: un código y el **link de la salida para vMix**.
2. En vMix: *Add Input → Web Browser*, se pega ese link, 1920×1080, y se usa como overlay (la salida es transparente). Para la trivia es igual, con el link que da su panel (usa el mismo código de sala).
3. Todo lo que se toca en el panel sale en vMix al instante, **aunque vMix esté en otra compu** y aunque el panel esté en un celular o una tablet (abriendo el panel con el mismo código).

Cómo funciona: el panel manda cada cambio a la sala por internet y la salida de vMix lo recibe. Usa [ntfy.sh](https://ntfy.sh), un servicio público de mensajes que no pide cuenta (`sala.js`). Notas:
- **El código de sala es la llave:** quien lo tenga puede manejar la gráfica. No se publica en la web; está solo en el panel. Con **Sala nueva** se genera otro.
- La salida, al abrirse, recupera lo último que se mandó (hasta 12 h atrás), así que se puede recargar el input de vMix en cualquier momento.
- Los logos no viajan por la sala: van adentro de la página. Si se carga un logo nuevo desde el panel, hay que agregarlo también en `assets/sponsors/` y volver a armar.
- El servicio gratuito tiene un límite de mensajes por día. El panel junta los cambios (lo que se tipea se manda cuando se deja de tipear), pero si alguna vez aparece “demasiados cambios”, se puede usar un servidor ntfy propio agregando `?relay=https://tu-servidor` al link del panel y de la salida.
- Sin internet, sigue funcionando como antes: panel y salida en dos ventanas del mismo Chrome, y vMix captura la ventana de salida (fondo verde con la tecla B).

### Zócalo libre (tecla X)

En el panel, “Zócalo libre”: etiqueta roja, título y bajada. Se pone al aire con **Al aire** o la tecla **X**, y si está al aire lo que se escribe se actualiza en pantalla mientras se tipea. Entre asteriscos: rojo en el título, amarillo en la bajada.

### Contador conectado al vivo de YouTube

En el panel, debajo del contador: se pega el **link del vivo** (o el ID del canal, `UC…`, o su `@`) y la **clave de la API de YouTube Data v3**, y se toca **Conectar contador al vivo**. El número se actualiza solo cada 15 segundos, en el panel y en la salida de vMix. **Pasar a manual** vuelve a los botones +10/+50/+100.

La clave se crea gratis en Google Cloud Console (*APIs y servicios → Credenciales → Crear clave de API*, con la *YouTube Data API v3* habilitada). Conviene restringirla a esa API. Con un link de video cada consulta gasta 1 unidad de las 10.000 diarias gratis; buscar el vivo a partir del canal gasta 100, una sola vez al conectar.

## Qué hay

| Pieza | Dónde | Cómo se usa |
| --- | --- | --- |
| Mosca | `Hablemos_de_Mecanica_grafica.html#mosca` | Siempre al aire, arriba a la derecha. Logo + cartel “En vivo · Lunes 20 h”. |
| Control | `Hablemos_de_Mecanica_grafica.html` (sin nada al final) | Panel para editar textos, cargar logos y sacar o poner cada capa con teclas o con el Stream Deck. |
| Salida | `Hablemos_de_Mecanica_grafica.html#salida` | La ventana que captura vMix. Se sincroniza con la de control. |
| PNG transparentes | `png/` o `Hablemos_de_Mecanica_PNG.zip` | Para cargar en vMix como imagen y usarlos como overlay. |
| Videos animados | `video/` | Las mismas piezas en movimiento, con transparencia. Ver abajo. |
| Trivia | `trivia/Hablemos_de_Mecanica_trivia.html` (control) y `#salida` | Pantalla completa premium: pregunta, opciones A a D, WhatsApp, cuenta regresiva y respuesta correcta revelada en dorado. |
| Trivia en video | `trivia/exportado/` | Para la pregunta de esta semana: entrada (4 s), loop (14 s) y respuesta (8 s), en 1080p60, más los PNG de pregunta y respuesta. |
| Loop de previa | `loops/Hablemos_de_Mecanica_loop_previa.mp4` | Pantalla completa con sonido de motor, para antes de salir al aire. |
| Loop de tanda | `loops/Hablemos_de_Mecanica_loop_ya_volvemos.mp4` | “Ya volvemos · No te desconectes”, con sonido de motor. |
| Tanda publicitaria | `tanda/exportado/Hablemos_de_Mecanica_tanda_publicitaria.mp4` | Pantalla completa, 4 min 44 s, **en loop**, todo en grande: primero los videos de las marcas uno detrás del otro, con su sonido (Volks-Tootal, Condistelec, Nonno Autopartes, los tres de Liqui Moly y el flyer mayorista de El Desborde, `tanda/flyer.html`; si un video vino mudo lleva el ambiente de boxes; los verticales en el marco del programa); después los demás sponsors, uno por vez (Condistelec y Nonno van solo con su video: `soloVideo` en `tanda/sponsors.js`), con el logo en alta (`assets/sponsors/hd/`), nombre, dato e Instagram o WhatsApp, sobre un ambiente de boxes sintetizado (dos autos en ralentí, pistola neumática, criquet, herramientas y aire comprimido; libre de derechos). Se rearma con `node tanda/exportar-tanda.js` y después `node tanda/exportar-tanda-loop.js`; los datos de cada sponsor están en `tanda/sponsors.js` y el sonido en `tanda/boxes.py`. |
| Resumen del año | `cierre/exportado/Hablemos_de_Mecanica_resumen_primera_temporada.mp4` | Cierre de la primera temporada, pantalla completa, 1 min 12 s, sin loop. Se rearma con `python3 cierre/fotos.py` y `node cierre/exportar-cierre.js`. En la consola: botón **Resumen del año** (Restart + corte + Play del input configurado). |
| Saludos de sponsors | `saludos/exportado/Hablemos_de_Mecanica_saludos_sponsors.mp4` | Saludos de fin de año de las marcas, 2 min 40 s, sin loop (también de a uno). Se rearma con `node saludos/exportar-saludos.js`. En la consola: botón **Saludos de sponsors** |
| Ruleta del sorteo | `ruleta/Hablemos_de_Mecanica_ruleta.html` | Panel con lista editable, premio, QR de WhatsApp y botón Girar; en vMix va como Web Browser input llamado **Ruleta** (link `#salida`). Se edita `ruleta/fuente-ruleta.html` y se arma con `python3 ruleta/build-ruleta.py`. |
| Videos de sponsors | `tanda/exportado/` | Los videos verticales de los sponsors pasados a 1920×1080 con el marco del programa (el de Liqui Moly que ya es horizontal va a pantalla completa) (logo, “Espacio publicitario” y el logo del sponsor o “Ya volvemos”). |
| Muestra | `muestra-animaciones.mp4` y `video/muestras/` | Las animaciones sobre fondo gris, para mirarlas en el celular. |

### Capas

- **Abajo a la izquierda, una a la vez:**
  - **Panelista:** nombre en cromo, rol en etiqueta roja y un extra opcional (ej. @usuario).
  - **Sponsor:** etiqueta (Auspicia / Acompaña), logo en una caja del color de fondo del propio logo (se toma solo al cargarlo y se puede cambiar en el panel) o el nombre si no hay logo, y una promo (entre asteriscos va en amarillo: `15% off con el código *HDM*`).
  - **Participá:** “¡Participá de la trivia!” y “Dejá tu mensaje”, con el WhatsApp de Nexo **+54 9 11 7343-4292**. Se pueden agregar más carteles.
- **Arriba a la izquierda:** contador de personas viendo el vivo. Ojo rojo, número en cromo y “Personas · Viendo ahora”. El número se carga a mano en el panel (o con los botones +10, +50, +100, −10) copiando lo que marca la plataforma, y los dígitos ruedan como un odómetro hasta el valor nuevo. Las dos líneas de texto se pueden cambiar.
  - **Redes:** “Sumate a la comunidad”. Un cursor toca *Me gusta* (el pulgar se llena de rojo), pasa por *Seguinos @instagram* y aprieta *Suscribite*, que pasa a *Suscripto* y suena la campanita. Se anima solo con la tecla `N` y se repite cada 12 s mientras esté al aire (también está como `video/redes-loop`).
- **Abajo a la derecha:** rotador de sponsors (“Acompañan”), cambia cada 6 segundos. Convive con los zócalos.

## Videos animados

Todas las piezas entran, quedan y salen con la misma animación que la salida en vivo del HTML: el logo entra girando, la barra se abre de izquierda a derecha arrastrando la bandera a cuadros, los textos entran escalonados, la línea roja se dibuja y pasa un brillo por la barra y por el logo.

| Video | Duración | Qué tiene |
| --- | --- | --- |
| `panelista-N-…`, `sponsor-N-…`, `cartel-N-…` | 8 s | Entra (1 s), queda, y sale a los 7 s. |
| `redes-me-gusta-seguinos-suscribite` | 10 s | Entra, el cursor hace las tres acciones y sale a los 9,2 s. |
| `mosca-loop` | 8 s, en loop | La mosca quieta con un brillo que la barre y el punto de “En vivo” latiendo. |
| `mosca-entrada-y-salida` | 8 s | La mosca entrando y saliendo. |
| `rotador-sponsors-loop` | 6 s por sponsor, en loop | Los sponsors del rotador, uno detrás de otro. |

Formatos (1920×1080, 30 cuadros por segundo, con canal alfa):

- **`.webm` (VP9 con alfa):** pesan menos de 0,5 MB y están en el repo. Sirven en OBS y en navegadores.
- **`.mov` (ProRes 4444 con alfa):** el formato más seguro para vMix, Premiere o Resolve. Pesan unos 40 MB cada uno, así que no se suben al repo: se generan con `node exportar-video.js` (hace falta Node con Playwright y ffmpeg).

El contador no tiene video porque su número cambia en vivo: va siempre por el HTML (opción B de abajo). En `png/` hay un ejemplo con 1.234 solo para ver el diseño.

En vMix: Add Input → Video, tildar **Loop** en los que dicen loop, y prenderlos como overlay. Los de 8 s entran y salen solos.

## Loops de pantalla completa (previa y tanda)

En `loops/`, 1920×1080 a 60 cuadros, H.264 de alta calidad (CRF 14, unos 11 Mbps) con audio AAC 320 kbps a -16 LUFS (lo estándar para streaming). Empalman sin corte: en vMix se cargan como Video con **Loop** tildado.

| Loop | Duración | Qué tiene |
| --- | --- | --- |
| `Hablemos_de_Mecanica_loop_previa.mp4` | 30 s | Logo grande, “En vivo · Lunes 20 h” y tres frases que van rotando (Arrancamos en instantes · Mecánica, autos y cultura taller · Invitados, debates y comunidad). |
| `Hablemos_de_Mecanica_loop_ya_volvemos.mp4` | 20 s | Logo, “Ya volvemos” y “No te desconectes · Seguimos con más Hablemos de Mecánica”. |

Los dos llevan abajo la barra de redes (Instagram y YouTube), engranajes que giran, banderas a cuadros, brasas, rayas de velocidad y una onda como la del logo.

**El sonido del motor** es un V8 sintetizado desde cero (`loops/motor.py`), sin samples: es propio y libre de derechos. Ralentí con el “lope” de un V8, aceleradas y petardeos al soltar, con un poco de eco de taller. La imagen sigue al motor: en cada acelerada el logo vibra más, se agranda y brilla, el fondo se pone rojo, saltan chispas y la onda sube. Las aceleradas están en `loops/eventos.json`.

Para cambiar redes o textos: editar `REDES` y `FRASES` en `loops/fuente-loops.html` y correr `python3 loops/build-loops.py && node loops/exportar-loops.js` (unos 9 minutos; hace falta Python con numpy y scipy). `loops/Hablemos_de_Mecanica_loops.html#previa` o `#volvemos` también se pueden abrir en el navegador para ver el loop en vivo (sin sonido).

## Trivia

`trivia/Hablemos_de_Mecanica_trivia.html`: control con panel; con `#salida` al final, la pantalla para vMix (Web Browser, 1920×1080).

- **Preguntas:** se cargan en el panel (2 a 4 opciones), con la correcta marcada. Entre asteriscos va en amarillo. Viene cargada la del lunes: *¿Cuál es la función de la bieleta en el vehículo?* (correcta: A).
- **Teclas:** `T` mostrar o sacar · `R` revelar la respuesta (la correcta pasa a dorado con “Respuesta correcta” y la otra se apaga) · `C` cuenta regresiva (arranca, pausa, sigue; los segundos se eligen en el panel) · `←` `→` cambiar de pregunta · `B` fondo (taller, transparente sobre cámaras o verde).
- **Video:** `python3 trivia/build-trivia.py && node trivia/exportar-trivia.js` exporta cada pregunta en `trivia/exportado/` (unos 5 minutos por pregunta).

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
| `Q` `W` `E` `R` `T` `Y` `U` `I` `O` `P` | Zócalo de sponsor 1 a 10 (del 11 en adelante, con los botones del panel) |
| `A` `S` `D` `F` `G` | Cartel de participación 1 a 5 (A trivia, S mensaje) |
| `N` | Me gusta · Seguinos · Suscribite |
| `X` | Zócalo libre (el que escribe el mago) |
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
- Los logos de sponsors de fábrica están en `assets/sponsors/` (recortados de los originales).
- `node tanda/exportar-tanda.js` rearma los videos de la tanda a partir de `tanda/originales/`; los sponsors y textos de cada uno están al principio del script.
- `assets/logo.png` es el logo achicado que va en la gráfica; `assets/logo-original.png` es el original en alta.
