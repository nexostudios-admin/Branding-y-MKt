// Exporta las piezas gráficas de una semana a JPG (calidad 92, listo para Instagram).
// Uso: node plantillas/exportar.js semana-01 [filtro-de-id]
// Sale en PROYECTO/<MARCA>/<MES>/SEMANA_NN/<POSTS|CARRUSELES|REELS>/
const path = require('path'), fs = require('fs');
let chromium; try { ({ chromium } = require('playwright')); } catch { ({ chromium } = require('/opt/node-tools/node_modules/playwright')); }

const raiz = path.resolve(__dirname, '..');
const semana = process.argv[2] || 'semana-01';
const filtro = process.argv[3] || '';
const MESES = ['ENERO','FEBRERO','MARZO','ABRIL','MAYO','JUNIO','JULIO','AGOSTO','SEPTIEMBRE','OCTUBRE','NOVIEMBRE','DICIEMBRE'];
const CARPETA = { post:'POSTS', carrusel:'CARRUSELES', reel:'REELS' };
const numSemana = semana.replace(/\D/g,'').padStart(2,'0');

(async () => {
  const datos = path.join(raiz, semana, 'datos');
  const items = fs.readdirSync(datos).filter(f => f.endsWith('.json')).sort()
    .flatMap(f => JSON.parse(fs.readFileSync(path.join(datos, f), 'utf8')))
    .filter(i => !filtro || i.id.includes(filtro));
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 1200, height: 2100 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'render.html'));
  await page.evaluate(() => document.fonts.ready);
  let total = 0;
  for (const item of items) {
    const marca = item.marca === 'FABBenok' ? 'FABBenok' : 'HUELGA_AFECTIVA';
    const mes = MESES[Number(item.fecha.slice(5,7)) - 1];
    const dir = path.join(raiz, 'PROYECTO', marca, mes, `SEMANA_${numSemana}`, CARPETA[item.formato]);
    fs.mkdirSync(dir, { recursive: true });
    await page.evaluate(() => window.limpiar());
    const ids = await page.evaluate(it => window.renderItem(it), item);
    await page.evaluate(() => document.fonts.ready);
    for (const id of ids) {
      const el = await page.$(`[data-id="${id}"]`);
      await el.screenshot({ path: path.join(dir, id + '.jpg'), type: 'jpeg', quality: 92 });
      total++;
    }
  }
  await b.close();
  // Piezas elegidas en el laboratorio A/B/C reemplazan a la versión de plantilla
  const eleg = path.join(raiz, 'direccion', 'elegidas.json');
  if (fs.existsSync(eleg)) for (const [lab, destino] of Object.entries(JSON.parse(fs.readFileSync(eleg, 'utf8')))) {
    const src = path.join(raiz, 'direccion', 'laboratorio', lab + '.jpg'), dst = path.join(raiz, 'PROYECTO', destino);
    if (fs.existsSync(src) && fs.existsSync(path.dirname(dst)) && (!filtro || destino.includes(filtro))) fs.copyFileSync(src, dst);
  }
  console.log(`${items.length} piezas, ${total} imágenes`);
})();
