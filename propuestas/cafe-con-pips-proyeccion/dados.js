// Convierte <span class="dado" data-n="5"></span> en una cara de dado con sus pips.
const CARAS = {1:[4],2:[0,8],3:[0,4,8],4:[0,2,6,8],5:[0,2,4,6,8],6:[0,2,3,5,6,8]};
document.querySelectorAll('.dado[data-n]').forEach(d => {
  const on = CARAS[d.dataset.n] || [];
  d.innerHTML = Array.from({length: 9}, (_, i) => `<i class="${on.includes(i) ? 'p' : ''}"></i>`).join('');
});
document.querySelectorAll('.pie .pips[data-of]').forEach(p => {
  const of = +p.dataset.of, at = +p.dataset.at;
  p.innerHTML = Array.from({length: of}, (_, i) => `<i class="${i < at ? 'on' : ''}"></i>`).join('');
});
