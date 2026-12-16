/* Encuadre por punto focal: ubica la cara de la foto (fx, fy) en (cx, cy) del lienzo W×H.
   Si la cara está muy arriba en la foto, la foto puede bajar hasta `baja` px (arriba queda el color de fondo).
   Respeta evitarX: no deja ver la foto a la derecha de ese punto (p. ej. un cartel comercial). */
(function(){
window.encuadre = function(f, W, H, cx, cy, baja){
  if (!f.w) return { css:`background-image:url('${f.src}');background-size:cover;background-position:${f.pos||'50% 30%'}`, oy:0 };
  let s = Math.max(W / f.w, H / f.h) * (f.zoom || 1);
  if (f.evitarX) s = Math.max(s, W / (f.evitarX * f.w));
  const iw = f.w * s, ih = f.h * s;
  let ox = cx * W - f.fx * iw;
  if (f.evitarX) ox = Math.max(ox, W - f.evitarX * iw);
  ox = Math.min(0, Math.max(W - iw, ox));
  let oy = cy * H - f.fy * ih;
  oy = Math.min(baja || 0, Math.max(H - ih, oy));
  return { css:`background-image:url('${f.src}');background-size:${iw.toFixed(1)}px ${ih.toFixed(1)}px;background-position:${ox.toFixed(1)}px ${oy.toFixed(1)}px`, oy:Math.max(0, oy), ox, s };
};
})();
