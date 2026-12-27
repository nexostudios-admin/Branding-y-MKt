# Nexo Studios · Consola de zócalos

> Es la **consola del mago para todos los programas** (entrada: `estudio/` → "Consola del mago · todos los programas"). Las fuentes viven en la rama `claude/funny-noether-jt7fwo` (carpeta `consola-nexo/`); antes estaban en `claude/sweet-albattani-rj1ksl`.

La consola de gráfica en vivo de Nexo para los programas que llegan **sin estructura de producción**: mosca, zócalos, piezas, sponsors, carteles, redes, contador y rotador, en 1920×1080 para vMix. La consola es de Nexo, pero **cada programa sale con su propio branding** (tema, logo, textos de fábrica). Se elige el programa en el panel y la salida de vMix cambia sola.

![Vista previa](vista-previa.jpg)

## La web (para el mago)

- **Panel:** https://nexostudios-admin.github.io/Branding-y-MKt/consola-nexo/ · usuario `Mago`, contraseña `Mago23`. El panel viaja cifrado (AES-GCM, clave PBKDF2 a partir de usuario y contraseña): sin la contraseña no se ve nada. El navegador recuerda la sesión; **Cerrar sesión** está abajo de todo en el panel.
- **Salida para vMix:** `aire.html?sala=…&programa=…#salida`. No se arma a mano: se copia de “Sala para vMix” en el panel. En vMix: *Add Input → Web Browser*, pegar, 1920×1080, Overlay 1. La salida no pide contraseña, pero sin el código de sala no recibe nada.
- **Solo la mosca** (opcional, otro input): el segundo link de la misma sección.
- **Botonera:** el link “Abrir la botonera” en el panel. Habla directo con la API de vMix (Settings → Web Controller → Enable, puerto 8088).
- **Si algo falla:** en `png/` (o `Nexo_consola_PNG.zip`) están todos los zócalos como PNG transparentes. `Nexo_consola_zocalos.html` es la consola entera en un solo archivo, sin contraseña, para abrir sin internet.

## Programas

| Programa | Tema | Qué trae de fábrica |
| --- | --- | --- |
| **La Previa Tropical** (`lpt`) · especial sáb. 19/12/2026 | Neón magenta y cian, cromo con extrusión, ecualizador | Mosca grande (330 px) con el logo animado: vaivén, halo al pulso, aros de neón que giran, destellos y ecualizador. Zócalos de las bandas en vivo: Los Chicos de la Vía, La Superkumbiamba de Fabio (LSKF) y Dani Torres, con insignia que late, líneas de neón que corren y ecualizador. Piezas del Drive (Dani Torres en vivo, “Seguilo”, banner de redes). Carteles: Saludos (WhatsApp de Nexo), Instagram, TikTok, Dani Torres. Sin sponsors. |
| **Hablemos de Mecánica** (`hdm`) · lunes 20 h | Rojo, amarillo y bandera a cuadros | Los 5 conductores e invitados, los 11 sponsors con logo, pieza de Liqui Moly con cupón y QR de Mercado Libre, carteles de trivia, WhatsApp, Instagram y YouTube. |
| **Tercer Tiempo** (`tt`) · domingos 21 h | Verde neón | Fede, Guido, Nico, Diego, Juan y Eze con su Instagram; invitados del 27/12; sponsors Tostado, Birras León, Masherr, Rica y Tragos El Negro; los 14 zócalos Summer como piezas; carteles de WhatsApp, Instagram, YouTube y Kick/Twitch. |
| **Crearte** (`crearte`) · lunes 18 h | Violeta, rosa y celeste | Damián Pagano, Rober Chiussi, Diego Di Marco, Jorge Ortiz, música en vivo; placas originales como piezas; carteles de crearte.ar e Instagram. |
| **Cauveé** (`cauvee`) | Cian sobre azul noche | Cauveé (The Inspiration Engineer®), los tres zócalos de la propuesta como piezas, cartel de inspirationengineer.com. |
| **Nexo genérico** (`nexo`) | Marca Nexo (azul eléctrico, cromo, rojo de la X) | Base vacía para un programa nuevo. |

**Agregar un programa:** en `fuente.html`, sumar una entrada a `PROGRAMAS` (`nom`, `tema`, `fabrica` con logo, personas, piezas, sponsors, ctas y redes), poner sus imágenes en `assets/` y, si tiene branding propio, un bloque CSS `.tema-<id>` (ver `.tema-lpt` como modelo). Después `python3 build.py` y publicar `web/`. Cada programa guarda lo suyo por separado en el navegador (`nexo-consola-v2-<id>`).

## Qué hay en pantalla

| Capa | Dónde | Teclas |
| --- | --- | --- |
| Mosca: logo del programa, “En vivo · …” y Nexo Studios chico | Arriba a la derecha | `M` mosca, `V` cartel En vivo |
| Equipo e invitados: nombre en cromo, rol en etiqueta azul y un extra (ej. @usuario). Los nombres largos se achican solos | Abajo a la izquierda | `1`–`9` |
| **Piezas del programa**: las placas que ya trae diseñadas el programa, solas, sin la gráfica de Nexo alrededor | Abajo (o arriba) al centro | `H` `K` `Z` |
| Sponsors: etiqueta, logo en su caja de color y una promo | Abajo a la izquierda | `Q`…`P` |
| Carteles de participación: cada uno elige su red (**WhatsApp, Instagram, TikTok o YouTube**) y su dato | Abajo a la izquierda | `A` `S` `D` `F` `G` |
| Redes: Me gusta · Instagram · TikTok · Suscribite, con cursor animado | Abajo a la izquierda | `N` |
| Zócalo libre (lo escribe el mago, se actualiza mientras tipea) | Abajo a la izquierda | `X` |
| Contador de personas viendo (a mano o conectado al vivo de YouTube) | Arriba a la izquierda | `C` |
| Rotador de sponsors | Abajo a la derecha | `J` |
| Sacar zócalo · sacar zócalo y rotador · fondo de la salida · pantalla completa | | `0` · `L` · `B` · `F` |

Una sola capa abajo a la vez (persona, pieza, sponsor o cartel): la que entra saca a la anterior. En los textos, lo que va entre `*asteriscos*` sale resaltado (rojo en el tema Nexo, magenta en La Previa Tropical).

## Cómo se sincroniza

Igual que en Hablemos de Mecánica (`sala.js`): el panel manda cada cambio a una **sala** por internet (ntfy.sh, sin cuenta) y la salida de vMix lo recibe, aunque esté en otra compu o se maneje desde el celular. El código de sala es la llave: no se comparte fuera del equipo. Sin internet, la botonera le habla a vMix directo (BrowserNavigate, puerto 8088), y si panel y salida están en el mismo Chrome se sincronizan solos.

Las imágenes no viajan por la sala: las de fábrica van adentro del archivo y las que se cargan desde el panel quedan en esa compu. Si se carga un logo o una pieza nueva y la salida de vMix está en otra compu, hay que cargarla también ahí (o agregarla en `assets/` y volver a armar).

## Editar, armar y publicar

- `fuente.html` es la consola. `python3 build.py` arma tres cosas: `Nexo_consola_zocalos.html` (un solo archivo con todo adentro), `web/index.html` (login + consola cifrada) y `web/aire.html` (la salida), con las imágenes en `web/img/`. Usuario y contraseña: `CONSOLA_USUARIO` / `CONSOLA_CLAVE` (por defecto Mago / Mago23).
- Publicar: copiar el contenido de `web/` a la carpeta `consola-nexo/` de la rama `gh-pages`.
- `python3 recortar.py` saca el fondo negro de `assets/originales/` y deja PNG transparentes en `assets/piezas/`.
- `node exportar.js` regenera `png/` y la vista previa (después: `cd png && zip -r ../Nexo_consola_PNG.zip .`).
- La base es `hablemos-de-mecanica/fuente.html` (rama `claude/funny-noether-jt7fwo`); el login copia el esquema de la consola de Tercer Tiempo.
