// Pasa la propuesta comercial (comercial.html) a PDF en dos formatos:
//   horizontal 1920×1080 y vertical 1080×1920 (para leer en el celular).
// Uso: node comercial/exportar-pdf.js
const path = require('path'), { chromium } = require('playwright');
const FORMATOS = [
  { nombre: 'Hablemos_de_Mecanica_propuesta_comercial_horizontal.pdf', q: '', w: 1920, h: 1080 },
  { nombre: 'Hablemos_de_Mecanica_propuesta_comercial_vertical.pdf', q: '?v', w: 1080, h: 1920 }
];
(async () => {
  const b = await chromium.launch();
  for (const f of FORMATOS) {
    const p = await b.newPage({ viewport: { width: f.w, height: f.h } });
    await p.goto('file://' + path.join(__dirname, 'comercial.html') + f.q, { waitUntil: 'networkidle' });
    await p.evaluate(() => document.fonts.ready);
    await p.addStyleTag({ content: `@page { size: ${f.w}px ${f.h}px; margin: 0; }` });
    const sal = path.join(__dirname, f.nombre);
    await p.pdf({ path: sal, width: f.w + 'px', height: f.h + 'px', printBackground: true, preferCSSPageSize: true });
    if (process.env.CAPTURAS) {
      const n = await p.evaluate(() => document.querySelectorAll('.pag').length);
      for (let i = 0; i < n; i++) { await p.evaluate(([i, h]) => window.scrollTo(0, i * h), [i, f.h]); await p.screenshot({ path: path.join(process.env.CAPTURAS, `${f.q ? 'v' : 'h'}${i + 1}.png`) }); }
    }
    await p.close(); console.log('listo', sal);
  }
  await b.close();
})();
