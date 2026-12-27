// Uso: node exportar.js  (genera La_Unidad_Stream_propuesta.pdf y avisa si algún texto se sale de la página)
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + path.join(__dirname, 'propuesta.html')); await p.evaluate(() => document.fonts.ready);
  console.log(await p.evaluate(() => [...document.querySelectorAll('.p')].map((s, i) => { const t = s.getBoundingClientRect().top; const f = s.querySelector('.pie'); let m = 0; for (const e of s.children) if (e !== f && getComputedStyle(e).position !== 'absolute') m = Math.max(m, e.getBoundingClientRect().bottom - t); return (i + 1) + ':' + Math.round(m); }).join(' ')));
  await p.pdf({ path: path.join(__dirname, 'La_Unidad_Stream_propuesta.pdf'), printBackground: true, preferCSSPageSize: true }); await b.close();
})();
