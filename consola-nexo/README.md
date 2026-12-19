# Nexo Studios · Consola de zócalos

La gráfica en vivo de Nexo para los programas que llegan **sin estructura de producción**: mosca, zócalos de equipo e invitados, sponsors, carteles de participación, redes, piezas propias del programa, contador y rotador de sponsors, en 1920×1080 para vMix. Es la misma consola que armamos para Hablemos de Mecánica, pero con **la marca de Nexo** (azul eléctrico, cromo y el rojo de la X, con franjas diagonales) y el **programa como dato**: cada programa pone su nombre y su logo, y todo lo demás es de Nexo.

![Vista previa](vista-previa.jpg)

> **Cargado de fábrica (sáb. 19/12/2026): especial de La Previa Tropical.** Logo del programa y las piezas que mandó su equipo (Drive): Dani Torres en vivo, “Lo pueden seguir en danieltorres_historias” y el banner de redes. Invitados: Los Chicos de la Vía, La Superkumbiamba de Fabio (LSKF) y Dani Torres. Redes: YouTube @lapreviatropical, Instagram @lapreviatropical2026, TikTok @lapreviatropical. Sponsors: LPT Stream (transmite) y Nexo Studios. WhatsApp: el de Nexo, +54 9 11 7343-4292.

## Para hoy, en 5 pasos

1. En la compu de vMix, abrir **`Nexo_consola_zocalos.html`** con Chrome (es un solo archivo, trae todo adentro). Esa ventana es el **panel**.
2. Copiar el **link de la salida** (sección “Sala para vMix”) y en vMix: *Add Input → Web Browser*, pegarlo, 1920×1080, título **Grafica**. Ponerlo en el Overlay 1.
3. Revisar en el panel: nombre del programa, “Al lado de En vivo” (· Sábado 22 h), invitados, carteles.
4. Para botones grandes, **Abrir la botonera** (`#botonera`): habla directo con vMix por su API (Settings → Web Controller → Enable, puerto 8088). No depende de internet.
5. Si algo falla: en `png/` (o `Nexo_consola_PNG.zip`) están todos los zócalos como PNG transparentes, para cargarlos en vMix como imagen.

## Para otro programa

En el panel, sección **Programa**: nombre, logo (si es JPG con fondo negro, el fondo se saca solo al cargarlo) y si va el logo chico de Nexo debajo de la mosca. Sin logo, la consola usa el de Nexo en todos lados. Después: equipo e invitados, piezas, sponsors, carteles y redes. Con **Copiar textos** se guarda todo el programa en un texto, y con **Cargar textos pegados** se vuelve a poner (sirve para tener un texto por programa). Para dejar otro programa “de fábrica”, se cambia `FABRICA` en `fuente.html` y se arma de nuevo.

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

Una sola capa abajo a la vez (persona, pieza, sponsor o cartel): la que entra saca a la anterior. En los textos, lo que va entre `*asteriscos*` sale en rojo en los títulos y en celeste en las bajadas y promos.

## Cómo se sincroniza

Igual que en Hablemos de Mecánica (`sala.js`): el panel manda cada cambio a una **sala** por internet (ntfy.sh, sin cuenta) y la salida de vMix lo recibe, aunque esté en otra compu o se maneje desde el celular. El código de sala es la llave: no se comparte fuera del equipo. Sin internet, la botonera le habla a vMix directo (BrowserNavigate, puerto 8088), y si panel y salida están en el mismo Chrome se sincronizan solos.

Las imágenes no viajan por la sala: las de fábrica van adentro del archivo y las que se cargan desde el panel quedan en esa compu. Si se carga un logo o una pieza nueva y la salida de vMix está en otra compu, hay que cargarla también ahí (o agregarla en `assets/` y volver a armar).

## Editar y volver a armar

- `fuente.html` es la consola; `python3 build.py` arma `Nexo_consola_zocalos.html` con las imágenes de `assets/` adentro.
- `python3 recortar.py` saca el fondo negro de lo que está en `assets/originales/` (las piezas tal como las manda el programa) y deja PNG transparentes en `assets/piezas/`.
- `node exportar.js` regenera los PNG de `png/` y la vista previa (después: `cd png && zip -r ../Nexo_consola_PNG.zip .`).
- La base es `hablemos-de-mecanica/fuente.html` (rama `claude/funny-noether-jt7fwo`); los cambios están marcados: paleta Nexo, programa con logo propio, piezas del programa, carteles con red a elección y TikTok en el zócalo de redes.
