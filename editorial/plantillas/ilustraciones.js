/* Ilustraciones de línea para FB-03 (Metáfora) y HA-05 (Metáforas).
   Clave: id de la pieza (o id#n para una diapositiva). Sin clave, se usa la ilustración genérica. */
(function(){
const AZ = '#1E3BFF', AM = '#FFD21F', AMH = '#F6D11A', N = '#111', G = '#9a9a9a';
const svg = (inner, w=800, h=600) => `<svg viewBox="0 0 ${w} ${h}" xmlns="http://www.w3.org/2000/svg" fill="none" stroke-linecap="round" stroke-linejoin="round">${inner}</svg>`;
// figura de línea: x,y = pies; pose: 'camina' | 'corre' | 'martillo'
function figura(x, y, pose='camina', c=N, s=1){
  const k = v => v*s;
  const cab = `<circle cx="${x}" cy="${y-k(150)}" r="${k(17)}" stroke="${c}" stroke-width="5"/>`;
  const tronco = `<path d="M${x} ${y-k(132)} L${x-k(4)} ${y-k(70)}" stroke="${c}" stroke-width="5"/>`;
  let pier, braz;
  if (pose==='corre'){
    pier = `<path d="M${x-k(4)} ${y-k(70)} L${x+k(26)} ${y-k(38)} L${x+k(16)} ${y} M${x-k(4)} ${y-k(70)} L${x-k(22)} ${y-k(36)} L${x-k(46)} ${y-k(24)}" stroke="${c}" stroke-width="5"/>`;
    braz = `<path d="M${x-k(2)} ${y-k(118)} L${x+k(24)} ${y-k(98)} L${x+k(38)} ${y-k(116)} M${x-k(2)} ${y-k(118)} L${x-k(26)} ${y-k(96)} L${x-k(40)} ${y-k(78)}" stroke="${c}" stroke-width="5"/>`;
  } else if (pose==='martillo'){
    pier = `<path d="M${x-k(4)} ${y-k(70)} L${x-k(22)} ${y} M${x-k(4)} ${y-k(70)} L${x+k(18)} ${y-k(30)} L${x+k(14)} ${y}" stroke="${c}" stroke-width="5"/>`;
    braz = `<path d="M${x-k(2)} ${y-k(118)} L${x+k(30)} ${y-k(100)} L${x+k(44)} ${y-k(134)} M${x+k(36)} ${y-k(150)} L${x+k(54)} ${y-k(118)} M${x+k(30)} ${y-k(152)} L${x+k(44)} ${y-k(146)} M${x-k(2)} ${y-k(118)} L${x-k(20)} ${y-k(86)}" stroke="${c}" stroke-width="5"/>`;
  } else {
    pier = `<path d="M${x-k(4)} ${y-k(70)} L${x+k(16)} ${y} M${x-k(4)} ${y-k(70)} L${x-k(24)} ${y}" stroke="${c}" stroke-width="5"/>`;
    braz = `<path d="M${x-k(2)} ${y-k(118)} L${x+k(18)} ${y-k(70)} M${x-k(2)} ${y-k(118)} L${x-k(22)} ${y-k(72)}" stroke="${c}" stroke-width="5"/>`;
  }
  return cab + tronco + pier + braz;
}
const L = (d, c=N, w=5, extra='') => `<path d="${d}" stroke="${c}" stroke-width="${w}" ${extra}/>`;

window.ILUSTRACIONES = {
  /* Se puede correr todo el día sin moverse de lugar */
  'FABBENOK_2026-12-15_POST_03': svg(
    // camino al horizonte (amarillo)
    `<path d="M500 520 L620 520 L740 300 L726 300 Z" fill="${AM}"/>` + L('M20 300 L780 300', N, 3) +
    // cinta
    L('M150 470 L470 470 M150 470 C130 470 130 500 150 500 L470 500 C490 500 490 470 470 470') +
    L('M430 470 L455 330 L480 330') + L('M190 500 L180 540 M440 500 L450 540') +
    figura(300, 470, 'corre')
  ),
  /* No siempre necesitás más oportunidades... */
  'FABBENOK_2026-12-18_POST_02': svg(
    L('M20 470 L780 470', N, 3) +
    // puerta lejana
    L('M690 470 L690 400 L722 400 L722 470', N, 4) +
    // puertas abiertas detrás (azul + luz amarilla)
    [60,170,280].map((x,i)=>`<path d="M${x} 470 L${x} 300 L${x+70} 300 L${x+70} 470" stroke="${AZ}" stroke-width="6"/><path d="M${x+6} 466 L${x+6} 306 L${x+64} 306 L${x+64} 466 Z" fill="${AM}" opacity=".85"/><path d="M${x+70} 300 L${x+98} 318 L${x+98} 452 L${x+70} 470" stroke="${AZ}" stroke-width="5"/>`).join('') +
    figura(520, 470, 'camina')
  ),
  /* Si no hay lugar en la mesa para tu idea, armá la mesa */
  'FABBENOK_2026-12-20_POST_02': svg(
    // mesa larga ocupada, gris
    L('M30 380 L400 380 M50 380 L50 470 M380 380 L380 470', G, 5) +
    [70,150,230,310].map(x => `<circle cx="${x+20}" cy="312" r="15" stroke="${G}" stroke-width="5"/><path d="M${x+20} 328 L${x+20} 376 M${x} 400 L${x} 470 M${x+40} 400 L${x+40} 470 M${x} 400 L${x+40} 400" stroke="${G}" stroke-width="5"/>`).join('') +
    // mesa nueva azul + lamparita
    L('M500 380 L720 380 M520 380 L520 470 M700 380 L700 440', AZ, 7) +
    `<circle cx="610" cy="338" r="22" fill="${AM}" stroke="${N}" stroke-width="4"/>` + L('M600 360 L620 360 M602 370 L618 370', N, 4) +
    figura(640, 470, 'martillo', N, .85) + L('M20 470 L780 470', N, 3)
  ),
  /* Guardé en el bolsillo una frase para vos */
  'HUELGA_AFECTIVA_2026-12-16_POST_03': svg(
    L('M330 70 L470 70', N, 3) + L('M400 70 L400 100 C400 112 388 116 380 110', N, 3) +
    L('M400 110 C360 120 300 140 280 170 L250 470 L370 490 L400 200 L430 490 L550 470 L520 170 C500 140 440 120 400 110', N, 3) +
    L('M400 200 L400 480', N, 2) + L('M440 360 L515 352 L520 420 L446 428 Z', N, 3) +
    `<path d="M458 350 L470 318 L506 326 L498 356 Z" fill="${AMH}" stroke="${N}" stroke-width="2.5"/>` +
    L('M472 330 L496 336', N, 2)
  ),
  /* Algunas personas se van y dejan encendida una manera de mirar */
  'HUELGA_AFECTIVA_2026-12-18_POST_02': svg(
    `<path d="M560 214 L470 470 L700 470 L630 214 Z" fill="${AMH}" opacity=".75"/>` +
    L('M20 470 L780 470', N, 2.5) +
    L('M90 120 L250 120 L250 300 L90 300 Z M170 120 L170 300 M90 210 L250 210', N, 2.5) +
    L('M300 470 L300 330 L380 330 L380 470 M300 390 L380 390 M380 330 L380 250', N, 2.5) +
    L('M520 470 L520 300 L680 300 L680 470', N, 2.5) +
    L('M600 300 L600 214 M560 214 L630 214 L616 170 L574 170 Z', N, 2.5)
  ),
  /* Me fui sin portazo. Cerré despacio... */
  'HUELGA_AFECTIVA_2026-12-20_POST_03': svg(
    L('M280 60 L520 60 L520 520 L280 520 Z', N, 3) +
    `<path d="M486 64 L498 64 L498 516 L486 516 Z" fill="${AMH}"/>` +
    `<path d="M498 520 L620 560 L740 560" stroke="${AMH}" stroke-width="10" opacity=".8"/>` +
    L('M284 64 L486 64 L486 516 L284 516', N, 3) + L('M460 300 L470 300', N, 6) + L('M120 520 L780 520', N, 2)
  ),
};

/* genérica: una figura geométrica distinta según el número de pieza o diapositiva */
window.iluGenerica = function(item, slide){
  const n = (slide ? slide.n : item.numero) || 1, fb = item.plano.startsWith('FB');
  const c = fb ? N : N, a = fb ? AM : AMH, b = fb ? AZ : N;
  const f = [
    svg(`<circle cx="400" cy="300" r="170" stroke="${c}" stroke-width="5"/><circle cx="470" cy="250" r="60" fill="${a}"/>`),
    svg(`<path d="M120 420 L680 420" stroke="${c}" stroke-width="5"/><path d="M200 420 L400 160 L600 420" stroke="${b}" stroke-width="6"/><circle cx="400" cy="160" r="26" fill="${a}"/>`),
    svg(`<path d="M160 300 L640 300" stroke="${c}" stroke-width="5" stroke-dasharray="4 22"/><circle cx="160" cy="300" r="22" fill="${c}"/><circle cx="640" cy="300" r="40" fill="${a}"/>`),
    svg(`<rect x="230" y="150" width="340" height="300" stroke="${c}" stroke-width="5"/><rect x="330" y="230" width="140" height="220" fill="${a}"/>`),
    svg(`<path d="M150 450 C250 200 550 200 650 450" stroke="${b}" stroke-width="6"/><circle cx="400" cy="255" r="30" fill="${a}"/>`),
    svg(`<path d="M400 120 L400 480" stroke="${c}" stroke-width="5"/><path d="M400 200 C470 180 520 220 560 200 M400 300 C330 280 280 320 240 300" stroke="${c}" stroke-width="5"/><circle cx="400" cy="120" r="24" fill="${a}"/>`),
    svg(`<path d="M200 400 L300 300 L400 380 L520 220 L620 300" stroke="${c}" stroke-width="5"/><circle cx="520" cy="220" r="26" fill="${a}"/>`),
    svg(`<circle cx="330" cy="300" r="120" stroke="${c}" stroke-width="5"/><circle cx="470" cy="300" r="120" stroke="${b}" stroke-width="5"/><path d="M400 205 C440 240 440 360 400 395 C360 360 360 240 400 205Z" fill="${a}"/>`),
  ];
  return f[(n-1) % f.length];
};
})();
