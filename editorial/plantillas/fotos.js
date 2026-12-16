/* Fotos reales asignadas a piezas. Clave: id (reels y posts) o id#n (diapositiva n de un carrusel).
   pos = background-position, para dejar al sujeto en cuadro (y fuera de cuadro marcas ajenas del fondo). */
(function(){
const ATARDECER = '../assets/fotos/fabricio_atardecer.jpg', PALMERA = '../assets/fotos/fabricio_palmera.jpg';
window.FOTOS = {
  'FABBENOK_2026-12-17_CARRUSEL_03#1': { src: ATARDECER, pos: '0% 30%' },
  'FABBENOK_2026-12-20_CARRUSEL_01#1': { src: PALMERA,   pos: '50% 60%' },
  'FABBENOK_2026-12-15_REEL_02':       { src: PALMERA,   pos: '50% 50%' },
  'FABBENOK_2026-12-17_REEL_01':       { src: ATARDECER, pos: '32% 50%' },
  'FABBENOK_2026-12-18_REEL_03':       { src: PALMERA,   pos: '50% 50%' },
  'FABBENOK_2026-12-20_REEL_03':       { src: ATARDECER, pos: '32% 50%' },
  'FABBENOK_2026-12-21_REEL_01':       { src: ATARDECER, pos: '32% 50%' },
};
})();
