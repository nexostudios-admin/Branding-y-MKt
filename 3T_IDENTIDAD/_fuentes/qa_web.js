// Control de calidad del sitio: capturas, errores de consola, enlaces internos, formulario y accesibilidad básica.
// Uso: node qa_web.js http://localhost:3100 DIR_SALIDA
const { chromium, devices } = require('playwright');
const fs = require('fs');
const path = require('path');

const BASE = process.argv[2] || 'http://localhost:3100';
const OUT = process.argv[3] || './qa';
fs.mkdirSync(OUT, { recursive: true });
const RUTAS = ['/', '/nosotros', '/servicios', '/servicios/construccion', '/servicios/produccion-y-reciclado', '/proyectos', '/modelo-cooperativo', '/institucional', '/contacto', '/privacidad', '/novedades', '/no-existe'];

(async () => {
  const browser = await chromium.launch();
  const report = { consola: [], enlaces: {}, a11y: [], form: {} };
  const vistas = { escritorio: { viewport: { width: 1440, height: 900 } }, tablet: { viewport: { width: 820, height: 1180 } }, celular: devices['iPhone 13'] };
  const internos = new Set();
  for (const [nombre, opts] of Object.entries(vistas)) {
    const ctx = await browser.newContext(opts);
    const page = await ctx.newPage();
    page.on('console', (m) => { if (m.type() === 'error') report.consola.push(`${nombre} ${page.url()}: ${m.text()}`); });
    page.on('pageerror', (e) => report.consola.push(`${nombre} ${page.url()}: ${e.message}`));
    for (const r of RUTAS) {
      await page.goto(BASE + r, { waitUntil: 'networkidle' });
      if (nombre === 'escritorio') {
        (await page.$$eval('a[href^="/"]', (as) => as.map((a) => a.getAttribute('href')))).forEach((h) => internos.add(h.split('#')[0].split('?')[0]));
        const chk = await page.evaluate(() => {
          const out = [];
          if (document.querySelectorAll('h1').length !== 1) out.push(`h1 x${document.querySelectorAll('h1').length}`);
          document.querySelectorAll('img').forEach((i) => { if (!i.hasAttribute('alt')) out.push('img sin alt: ' + i.src); });
          document.querySelectorAll('input,select,textarea').forEach((el) => {
            if (el.type === 'hidden' || el.closest('[aria-hidden]')) return;
            if (!el.labels?.length && !el.getAttribute('aria-label')) out.push('control sin label: ' + el.name);
          });
          if (!document.documentElement.lang) out.push('sin lang');
          if (!document.querySelector('meta[name="description"]')) out.push('sin description');
          if (!document.querySelector('meta[property="og:image"]')) out.push('sin og:image');
          return out;
        });
        if (chk.length) report.a11y.push(`${r}: ${chk.join('; ')}`);
      }
      const slug = r === '/' ? 'inicio' : r.slice(1).replace(/\//g, '_');
      await page.screenshot({ path: path.join(OUT, `${nombre}_${slug}.png`), fullPage: true });
    }
    // menú móvil
    if (nombre === 'celular') {
      await page.goto(BASE + '/', { waitUntil: 'networkidle' });
      await page.click('button[aria-controls="menu-movil"]');
      await page.waitForTimeout(200);
      await page.screenshot({ path: path.join(OUT, 'celular_menu.png') });
      report.form.menuMovil = await page.isVisible('#menu-movil a[href="/servicios"]');
    }
    // formulario
    if (nombre === 'escritorio') {
      await page.goto(BASE + '/contacto?servicio=espacios-verdes', { waitUntil: 'networkidle' });
      report.form.preseleccion = await page.$eval('#servicio', (s) => s.value);
      await page.click('button[type=submit]');
      await page.waitForTimeout(200);
      report.form.erroresVacio = await page.$$eval('[aria-invalid=true]', (e) => e.map((x) => x.name));
      report.form.focoEn = await page.evaluate(() => document.activeElement?.name);
      await page.screenshot({ path: path.join(OUT, 'form_errores.png'), fullPage: false, clip: { x: 0, y: 300, width: 1440, height: 1100 } }).catch(() => {});
      await page.fill('#nombre', 'Prueba QA');
      await page.fill('#email', 'qa@example.com');
      await page.fill('#mensaje', 'Consulta de prueba automatizada para el control de calidad.');
      await page.check('input[name=consentimiento]');
      const [resp] = await Promise.all([page.waitForResponse('**/api/contacto'), page.click('button[type=submit]')]);
      report.form.apiStatus = resp.status();
      await page.waitForTimeout(300);
      report.form.mensajeUI = (await page.textContent('[aria-live=polite]'))?.trim().slice(0, 140);
      await page.screenshot({ path: path.join(OUT, 'form_resultado.png'), fullPage: true });
    }
    await ctx.close();
  }
  // enlaces internos
  for (const h of internos) {
    const r = await fetch(BASE + h);
    report.enlaces[h] = r.status;
  }
  // API: validación servidor
  const bad = await fetch(BASE + '/api/contacto', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ nombre: 'x' }) });
  report.form.apiValidacion = bad.status;
  const hp = await fetch(BASE + '/api/contacto', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ sitio_web: 'spam' }) });
  report.form.apiHoneypot = hp.status;
  console.log(JSON.stringify(report, null, 2));
  await browser.close();
})();
