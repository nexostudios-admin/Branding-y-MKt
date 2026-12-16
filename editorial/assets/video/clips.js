/* Tramos de video real de Fabricio para las escenas «clip» de los reels.
   src: archivo en assets/video. ini/fin: segundos del tramo. vel: velocidad (menos de 1 = cámara lenta).
   fx, fy: dónde está la cara (0–1) para encuadrar en 9:16; zoom: acercamiento extra (deja la cara por encima del texto). Los cuadros en blanco y negro los prepara
   plantillas/clips.js en assets/video/cuadros/<clave>/ (no se suben al repo; se regeneran solos). */
(function(){
const C = {
  fabricio_traje_a: { src:'fabricio_traje.mp4', ini:0.0, fin:1.3, vel:.55, fx:.55, fy:.22, desc:'De traje y corbata negra, hablándole a cámara en una calle arbolada (selfie).' },
  fabricio_traje_b: { src:'fabricio_traje.mp4', ini:4.25, fin:5.4, vel:.55, fx:.80, fy:.30, desc:'De traje, gira hacia cámara y sonríe, calle con casas bajas detrás.' },
  fabricio_golf:    { src:'fabricio_golf.mp4',  ini:0.0, fin:3.4, vel:.8,  fx:.72, fy:.20, desc:'En una cancha de golf a pleno sol, palo al hombro, gorra y anteojos (selfie en movimiento).' },
  fabricio_auto_a:  { src:'fabricio_auto.mp4',  ini:5.0, fin:12.0, vel:1, zoom:1.5, fx:.60, fy:.56, desc:'Manejando, mano en el volante, mirada adelante; luz de sol por el techo.' },
  fabricio_auto_b:  { src:'fabricio_auto.mp4',  ini:13.5, fin:19.2, vel:1, zoom:1.5, fx:.60, fy:.56, desc:'Manejando, pensativo, cinturón puesto; plano fijo desde el tablero.' },
};
if (typeof window !== 'undefined') window.CLIPS = C;
if (typeof module !== 'undefined') module.exports = C;
})();
