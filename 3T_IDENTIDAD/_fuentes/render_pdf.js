// Exporta el manual HTML a PDF (A4) y, opcionalmente, una vista previa por página.
// Uso: node render_pdf.js                 -> 01_MANUAL/Manual_de_Marca_3T.pdf
//      node render_pdf.js --preview DIR   -> además, PNG de cada página en DIR
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

const ROOT = path.resolve(__dirname, '..');
// --src y --out permiten exportar otros documentos (p. ej. el dossier de servicios)
const arg = (k, d) => { const i = process.argv.indexOf(k); return i > -1 ? path.resolve(process.argv[i + 1]) : d; };
const SRC = arg('--src', path.join(ROOT, '01_MANUAL/Archivo_Editable/Manual_de_Marca_3T.html'));
const PDF = arg('--out', path.join(ROOT, '01_MANUAL/Manual_de_Marca_3T.pdf'));

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 900, height: 1200 } });
  await page.goto('file://' + SRC, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const broken = await page.evaluate(() => [...document.images].filter(i => !i.complete || i.naturalWidth === 0).map(i => i.getAttribute('src')));
  if (broken.length) console.warn('Imágenes no cargadas:', broken);
  const pi = process.argv.indexOf('--preview');
  if (pi > -1) {
    const dir = process.argv[pi + 1];
    fs.mkdirSync(dir, { recursive: true });
    await page.emulateMedia({ media: 'print' });
    const els = await page.$$('section.page');
    for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(dir, `p${String(i + 1).padStart(2, '0')}.png`) });
    console.log('preview:', els.length, 'páginas');
  }
  await page.emulateMedia({ media: 'print' });
  await page.pdf({ path: PDF, preferCSSPageSize: true, printBackground: true });
  console.log('PDF:', PDF);
  await browser.close();
})();
