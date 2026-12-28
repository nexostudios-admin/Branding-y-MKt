// QR de participación por WhatsApp (1920×1080). Uso: node whatsapp/exportar-participa.js
const { chromium } = require('playwright'), path = require('path');
(async () => { const b = await chromium.launch();
  for (const [h, f] of [['placa', 'participa-qr-pantalla-completa'], ['chico', 'participa-qr-esquina-transparente']]) {
    const p = await b.newPage({ viewport: { width: 1920, height: 1080 } }); await p.goto('file://' + path.join(__dirname, 'participa.html') + '#' + h);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(500); await p.screenshot({ path: path.join(__dirname, f + '.png'), omitBackground: true }); }
  await b.close(); })();
