/**
 * Verificación del sitio exportado (carpeta out/):
 *  - recorre todas las URLs del sitemap + 404
 *  - accesibilidad con axe-core (WCAG 2.1 A/AA)
 *  - errores de JavaScript en consola
 *  - enlaces internos rotos
 *  - desborde horizontal en mobile (390 px)
 * Uso: npm run build && npm run verificar
 * Requiere Playwright con Chromium (en este entorno: NODE_PATH=/opt/node-tools/node_modules).
 */
const http = require("node:http");
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require("playwright");
const { default: AxeBuilder } = require("@axe-core/playwright");

const OUT = path.join(__dirname, "..", "out");
const PUERTO = 4317;
const TIPOS = { ".html": "text/html", ".css": "text/css", ".js": "text/javascript", ".png": "image/png", ".webp": "image/webp", ".jpg": "image/jpeg", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".xml": "application/xml", ".txt": "text/plain", ".json": "application/json" };

function archivo(url) {
  let p = decodeURIComponent(url.split("?")[0]);
  if (p.endsWith("/")) p += "index.html";
  const f = path.join(OUT, p);
  return f.startsWith(OUT) && fs.existsSync(f) && fs.statSync(f).isFile() ? f : null;
}

const servidor = http.createServer((req, res) => {
  const f = archivo(req.url);
  if (!f) { res.writeHead(404, { "Content-Type": "text/html" }); return res.end(fs.readFileSync(path.join(OUT, "404.html"))); }
  res.writeHead(200, { "Content-Type": TIPOS[path.extname(f)] || "application/octet-stream" });
  fs.createReadStream(f).pipe(res);
});

(async () => {
  await new Promise((r) => servidor.listen(PUERTO, r));
  const base = `http://localhost:${PUERTO}`;
  const sitemap = fs.readFileSync(path.join(OUT, "sitemap.xml"), "utf8");
  const rutas = [...sitemap.matchAll(/<loc>https?:\/\/[^/]+(\/[^<]*)<\/loc>/g)].map((m) => m[1]);
  rutas.push("/no-existe/");
  const navegador = await chromium.launch();
  let fallas = 0;
  const internos = new Set();
  for (const ruta of rutas) {
    const ctx = await navegador.newContext({ viewport: { width: 390, height: 844 } });
    const pagina = await ctx.newPage();
    const errores = [];
    pagina.on("pageerror", (e) => errores.push(e.message));
    pagina.on("console", (m) => m.type() === "error" && !/404/.test(m.text()) && errores.push(m.text()));
    await pagina.goto(base + ruta, { waitUntil: "networkidle" });
    const axe = await new AxeBuilder({ page: pagina }).withTags(["wcag2a", "wcag2aa", "wcag21a", "wcag21aa"]).analyze();
    const desborde = await pagina.evaluate(() => document.documentElement.scrollWidth - innerWidth);
    (await pagina.$$eval("a[href^='/']", (as) => as.map((a) => a.getAttribute("href")))).forEach((h) => internos.add(h.split("#")[0]));
    const problemas = [
      ...axe.violations.map((v) => `axe ${v.impact}: ${v.id} (${v.nodes.length}) ${v.nodes[0]?.target}`),
      ...errores.map((e) => `js: ${e}`),
      ...(desborde > 0 ? [`desborde horizontal: ${desborde}px`] : []),
    ];
    if (problemas.length) fallas += problemas.length;
    console.log(`${problemas.length ? "✗" : "✓"} ${ruta}${problemas.length ? "\n   " + problemas.join("\n   ") : ""}`);
    await ctx.close();
  }
  const rotos = [...internos].filter((h) => h && !archivo(h));
  rotos.forEach((h) => console.log(`✗ enlace interno roto: ${h}`));
  fallas += rotos.length;
  console.log(`\n${rutas.length} páginas, ${internos.size} enlaces internos, ${fallas} problemas.`);
  await navegador.close();
  servidor.close();
  process.exit(fallas ? 1 : 0);
})();
