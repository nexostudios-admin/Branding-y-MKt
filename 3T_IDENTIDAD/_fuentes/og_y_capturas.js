// Genera public/og.png (1200x630) y las capturas del sitio usadas en el manual.
// Uso: node og_y_capturas.js http://localhost:3100
const { chromium, devices } = require('playwright');
const fs = require('fs'); const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const BASE = process.argv[2] || 'http://localhost:3100';
(async () => {
  const b = await chromium.launch();
  const logo = fs.readFileSync(path.join(ROOT, '02_LOGOTIPOS/Logo_Horizontal_Negativo.svg'), 'utf8').replace(/width="[\d.]+" height="[\d.]+"/, 'width="620"');
  const p = await b.newPage({ viewport: { width: 1200, height: 630 } });
  await p.setContent(`<body style="margin:0;width:1200px;height:630px;background:#172B27;position:relative;overflow:hidden">
    <div style="position:absolute;right:-120px;top:0;bottom:0;width:560px;background:#2A4640;opacity:.6;transform:skewX(-30deg)"></div>
    <div style="position:absolute;right:250px;top:-20px;bottom:-20px;width:26px;background:#D6A642;transform:skewX(-30deg)"></div>
    <div style="position:absolute;right:205px;top:-20px;bottom:-20px;width:13px;background:#D6A642;opacity:.5;transform:skewX(-30deg)"></div>
    <div style="position:absolute;left:0;top:0;bottom:0;width:18px;background:#D6A642"></div>
    <div style="position:absolute;left:90px;top:50%;transform:translateY(-50%)">${logo}</div></body>`);
  await p.screenshot({ path: path.join(ROOT, '04_WEB/Codigo_Fuente/public/og.png') });
  const d = await b.newPage({ viewport: { width: 1440, height: 900 } });
  await d.goto(BASE + '/', { waitUntil: 'networkidle' });
  await d.screenshot({ path: path.join(ROOT, '01_MANUAL/Archivo_Editable/capturas/web_desktop.png') });
  const mc = await b.newContext({ ...devices['iPhone 13'] });
  const m = await mc.newPage();
  await m.goto(BASE + '/', { waitUntil: 'networkidle' });
  await m.screenshot({ path: path.join(ROOT, '01_MANUAL/Archivo_Editable/capturas/web_mobile.png'), clip: { x: 0, y: 0, width: 390, height: 1400 }, fullPage: true });
  await b.close();
})();
