/* Fotos reales asignadas a piezas. Clave: id (reels y posts) o id#n (diapositiva n de un carrusel).
   foto = clave de assets/fotos/catalogo.js: el encuadre sale del punto focal (cara) de cada foto. */
(function(){
const F = n => '../assets/fotos/' + n;
window.FOTOS = {
  'FABBENOK_2026-12-17_CARRUSEL_03#1': { foto:'book_camara' },
  'FABBENOK_2026-12-20_CARRUSEL_01#1': { foto:'book_muro_torre' },
  'FABBENOK_2026-12-15_REEL_02':       { foto:'book_parada_colectivo' },
  'FABBENOK_2026-12-17_REEL_01':       { foto:'fabricio_atardecer' },
  'FABBENOK_2026-12-18_REEL_03':       { foto:'fabricio_palmera' },
  'FABBENOK_2026-12-20_REEL_03':       { foto:'book_silla_blanca' },
  'FABBENOK_2026-12-21_REEL_01':       { foto:'book_avenida' },
};
})();
