/* Catálogo de fotos reales con su punto focal (cara) y descripción.
   fx, fy: posición de la cara en la foto (0–1). w, h: tamaño original.
   El encuadre de cada pieza se calcula con encuadre() en render.html y reel.html:
   la cara queda en el lugar que pide el plano, en cualquier formato (4:5 o 9:16). */
(function(){
const C = {
  book_anden_subte:       { src:'book/book_anden_subte.jpg',       w:1800, h:1209, fx:.68, fy:.22, desc:'Andén de subte, de pie con anteojos negros, gente de espaldas a la izquierda (horizontal).' },
  book_avenida:           { src:'book/book_avenida.jpg',           w:1350, h:1800, fx:.50, fy:.17, desc:'De frente en el medio de una avenida, campera de cuero, mirada directa a cámara.' },
  book_avenida_2:         { src:'book/book_avenida_2.jpg',         w:1350, h:1800, fx:.50, fy:.17, desc:'Variante de la avenida: de frente, gesto sereno.' },
  book_camara:            { src:'book/book_camara.jpg',            w:1282, h:1800, fx:.52, fy:.08, desc:'Caminando hacia cámara por la vereda, cámara de fotos en la mano (cuerpo entero).' },
  book_cuclillas:         { src:'book/book_cuclillas.jpg',         w:1440, h:1800, fx:.52, fy:.23, desc:'En cuclillas en la calle con el bolso al lado, mirada a cámara.' },
  book_estacion_anteojos: { src:'book/book_estacion_anteojos.jpg', w:1440, h:1800, fx:.65, fy:.22, desc:'Estación con gente pasando detrás, anteojos negros, sonrisa leve.' },
  book_muro_torre:        { src:'book/book_muro_torre.jpg',        w:1441, h:1800, fx:.27, fy:.13, desc:'Sentado arriba de un muro de piedra, torre de vidrio detrás, mira a lo lejos.' },
  book_parada_colectivo:  { src:'book/book_parada_colectivo.jpg',  w:1200, h:1800, fx:.62, fy:.08, desc:'Parada de colectivo, hablando por teléfono, bolso al hombro (cuerpo entero).' },
  book_pared_calle:       { src:'book/book_pared_calle.jpg',       w:1350, h:1800, fx:.53, fy:.07, desc:'Apoyado en una columna de piedra con un pie contra la pared, calle detrás.' },
  book_pared_calle_2:     { src:'book/book_pared_calle_2.jpg',     w:1440, h:1800, fx:.53, fy:.06, desc:'Variante de la columna: mirada al costado, pensativo.' },
  book_reja:              { src:'book/book_reja.jpg',              w:1440, h:1800, fx:.45, fy:.27, desc:'Contra una reja de madera, mano en la cabeza, mirada intensa.' },
  book_silla_blanca:      { src:'book/book_silla_blanca.jpg',      w:1365, h:1706, fx:.48, fy:.10, desc:'Sentado en una silla blanca de diseño, piernas cruzadas, fondo amarillo y urbano.' },
  fabricio_atardecer:     { src:'fabricio_atardecer.jpg',          w:1537, h:1023, fx:.48, fy:.17, evitarX:.74, desc:'Sentado al atardecer con anteojos negros, luz cálida detrás (horizontal; a la derecha hay un cartel comercial que no debe verse).' },
  fabricio_palmera:       { src:'fabricio_palmera.jpg',            w:941,  h:1672, fx:.40, fy:.46, desc:'Sentado bajo una palmera enorme, cielo nublado, figura chica en el paisaje.' },
  fabricio_corbata:       { src:'fabricio_corbata.jpg',            w:1350, h:1800, fx:.53, fy:.22, desc:'Selfie en la vereda con saco negro, corbata roja y anteojos negros; pared blanca a la izquierda.' },
  fabricio_espejo:        { src:'fabricio_espejo.jpg',             w:1350, h:1800, fx:.41, fy:.31, desc:'Foto en el espejo de cuerpo entero, campera mostaza y anteojos negros, celular en la mano.' },
  fabricio_ventana:       { src:'fabricio_ventana.jpg',            w:1060, h:1800, fx:.25, fy:.47, desc:'Sentado en una silla junto a una ventana con plantas, mano en el mentón, mesa de madera adelante (editada con Meta AI; marca de agua recortada).' },
  ha_espera_bn:           { src:'ha_espera_bn.jpg',                w:820,  h:1020, fx:.65, fy:.55, desc:'Piernas y botas al borde del cordón, en blanco y negro (sin rostro): la espera.' },
};
window.CATALOGO = C;
})();
