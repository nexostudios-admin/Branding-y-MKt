/* Fotos reales asignadas a piezas. Clave: id (reels y posts) o id#n (diapositiva n de un carrusel).
   pos = background-position, para dejar al sujeto en cuadro (y fuera de cuadro marcas ajenas del fondo). */
(function(){
const F = n => '../assets/fotos/' + n;
window.FOTOS = {
  'FABBENOK_2026-12-17_CARRUSEL_03#1': { src: F('book/book_camara.jpg'),          pos: '50% 20%' },
  'FABBENOK_2026-12-20_CARRUSEL_01#1': { src: F('book/book_muro_torre.jpg'),      pos: '30% 40%' },
  'FABBENOK_2026-12-15_REEL_02':       { src: F('book/book_parada_colectivo.jpg'), pos: '55% 30%' },
  'FABBENOK_2026-12-17_REEL_01':       { src: F('fabricio_atardecer.jpg'),        pos: '32% 50%' },
  'FABBENOK_2026-12-18_REEL_03':       { src: F('fabricio_palmera.jpg'),          pos: '50% 50%' },
  'FABBENOK_2026-12-20_REEL_03':       { src: F('book/book_silla_blanca.jpg'),    pos: '70% 50%' },
  'FABBENOK_2026-12-21_REEL_01':       { src: F('book/book_avenida.jpg'),         pos: '50% 30%' },
};
})();
