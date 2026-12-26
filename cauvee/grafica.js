/* Gráfica de Cauveé: zócalo y mosca animados en SVG. La usan la consola (vista previa) y aire.html (vMix). */
var CSS_GRAFICA = '.k{font:600 25px "Cauvee Inter"}.k{letter-spacing:.13em}.t{font-family:"Cauvee Bebas";letter-spacing:.012em}.s{font:450 29px "Cauvee Inter"}';
(function () { var s = document.createElement("style"); s.textContent = '@font-face{font-family:"Cauvee Bebas";src:url(fuentes/bebas.woff2)}@font-face{font-family:"Cauvee Inter";src:url(fuentes/inter.woff2);font-weight:100 900}' + CSS_GRAFICA; document.head.appendChild(s); })();
var FUENTES_LISTAS = Promise.all([document.fonts.load('80px "Cauvee Bebas"', "AÉ"), document.fonts.load('600 25px "Cauvee Inter"', "A®"), document.fonts.load('450 29px "Cauvee Inter"', "A·")]);

function Grafica(svg, vertical) {
  "use strict";
  var C = "#10cdec", N = "#071019", D = "#009fbd", K = 0.5, SALE = 0.7;
  var w, h, actual = null, proximo = null, mosca = { on: false, tinta: false, desde: -9 }, t0Mosca = 0, ultimo = "";
  var ahora = function () { return performance.now() / 1000; };
  var esc = function (t) { return String(t == null ? "" : t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var e = function (t, a, b) { var x = Math.min(1, Math.max(0, (t - a) / (b - a))); return 1 - Math.pow(1 - x, 4); };
  var lienzo = document.createElement("canvas").getContext("2d");
  function ancho(texto, fuente, esp) { lienzo.font = fuente; return lienzo.measureText(texto).width + texto.length * esp; }
  function formato(v) { vertical = !!v; w = v ? 1080 : 1920; h = v ? 1920 : 1080; svg.setAttribute("viewBox", "0 0 " + w + " " + h); ultimo = ""; }

  /* Medidas: el título elige su tamaño y, si no entra, se parte en dos renglones y después se achica */
  function medir(z) {
    var k = (z.k || "").toUpperCase(), s = z.s || "", tit = (z.t || "").toUpperCase().trim(), max = vertical ? 710 : 1500;
    var at = function (x, px) { return ancho(x, px + 'px "Cauvee Bebas"', px * 0.012); };
    var px = tit.length <= 10 ? 122 : 96, lineas = [tit];
    if (at(tit, vertical ? 84 : 78) > max && tit.indexOf(" ") > 0) {
      var p = tit.split(/\s+/), mejor = null;
      for (var i = 1; i < p.length; i++) { var a = p.slice(0, i).join(" "), b = p.slice(i).join(" "), m = Math.max(at(a, 96), at(b, 96)); if (!mejor || m < mejor.m) mejor = { m: m, l: [a, b] }; }
      lineas = mejor.l;
    }
    var mayor = function () { return Math.max.apply(null, lineas.map(function (l) { return at(l, px); })); };
    if (mayor() > max) px = Math.floor(px * max / mayor());
    var m1 = Math.max(mayor(), ancho(k, '600 25px "Cauvee Inter"', 3.25), ancho(s, '450 29px "Cauvee Inter"', 0), 200), kk = 1;
    if (m1 > max) kk = max / m1; /* bajada o volanta larguísima: se achica todo el zócalo */
    var tilde = /[\u0300-\u036f]/.test(lineas[0].normalize("NFD"));
    var y1 = k ? 60 : 14, y2 = y1 + (tilde ? 44 : 26) + px * 0.7, gap = px * (/[\u0300-\u036f]/.test((lineas[1] || "").normalize("NFD")) ? 1.06 : 0.86), yl = y2 + gap * (lineas.length - 1), ys = yl + 50, H = (s ? ys + 8 : yl) + 34;
    return { k: k, s: s, l: lineas, px: px, y1: y1, y2: y2, gap: gap, ys: ys, H: H, W: m1 + 78 + H * K, kk: kk };
  }
  function zocalo(m, t, dur, id) {
    var H = m.H, W = m.W, o = e(t, dur - SALE, dur - 0.05), x = vertical ? 64 : 96, y = (vertical ? 1500 : h - 86) - H * m.kk;
    var L = e(t, 0, 0.55) * (1 - e(t, dur - 0.35, dur - 0.02)), P = e(t, 0.15, 0.85) * (1 - o), R = e(t, 0.35, 1.05) * (1 - o), al = P * (W + 4);
    var X = function (i) { var a = e(t, 0.45 + i * 0.09, 1.05 + i * 0.09) * (1 - e(t, dur - 0.8, dur - 0.4)); return 'transform="translate(0 ' + (1 - a) * 34 + ')" opacity="' + a + '"'; };
    var corte = function (d, sw, op) { return '<path d="M' + (al + d) + ' 0L' + (al + d - H * K) + ' ' + H + '" stroke="' + C + '" stroke-width="' + sw + '" opacity="' + op * Math.min(1, P * 3) + '"/>'; };
    return '<g transform="translate(' + x + ' ' + y + ') scale(' + m.kk + ')"><defs><clipPath id="' + id + '"><path d="M0 -3H' + al + 'L' + (al - H * K) + ' ' + H + 'H0Z"/></clipPath></defs>' +
      '<circle cx="' + (W - H * K * 0.45) + '" cy="' + H * 0.42 + '" r="' + Math.max(0, H * 0.5 * R) + '" fill="' + D + '" opacity=".72"/>' +
      '<g clip-path="url(#' + id + ')"><path d="M0 0H' + W + 'L' + (W - H * K) + ' ' + H + 'H0Z" fill="' + N + '" opacity=".95"/><g transform="translate(44 0)">' +
      '<g ' + X(0) + '><text class="k" y="' + m.y1 + '" fill="' + C + '">' + esc(m.k) + '</text></g>' +
      m.l.map(function (l, i) { return '<g ' + X(1 + i) + '><text class="t" font-size="' + m.px + '" y="' + (m.y2 + i * m.gap) + '" fill="#f4f4f1">' + esc(l) + '</text></g>'; }).join("") +
      '<g ' + X(2) + '><text class="s" y="' + m.ys + '" fill="#c5ced8">' + esc(m.s) + '</text></g></g></g>' + corte(11, 3, 1) + corte(23, 1.5, 0.55) +
      '<path d="M0 0H' + W * L + '" stroke="#fff" stroke-width="1.5" opacity=".35"/><path d="M0 0H' + W * 0.24 * L + '" stroke="' + C + '" stroke-width="6"/></g>';
  }
  function dibMosca(t, tinta, op) {
    if (op <= 0) return "";
    var W = vertical ? 250 : 236, s = W / LW, x = vertical ? 64 : w - 96 - W, y = vertical ? 270 : 62, u = ((t % 10) - 4) / 2;
    u = u < 0 ? 0 : u > 1 ? 1 : u < 0.5 ? 4 * u * u * u : 1 - Math.pow(-2 * u + 2, 3) / 2;
    var seg = W * 0.24, a = u * (W + seg), f = tinta ? N : "#fff", c = tinta ? D : C;
    return '<defs><filter id="sh" x="-20%" y="-60%" width="140%" height="260%"><feDropShadow dx="0" dy="1" stdDeviation="5" flood-color="#000" flood-opacity="' + (tinta ? 0 : 0.55) + '"/></filter><clipPath id="mc"><rect width="' + W + '" height="60" y="-30"/></clipPath></defs>' +
      '<g transform="translate(' + x + ' ' + y + ')" filter="url(#sh)" opacity="' + 0.94 * op + '"><g clip-path="url(#mc)"><path d="M0 0H' + W + '" stroke="' + f + '" stroke-width="1.5" opacity=".45"/><path d="M' + a + ' 0h' + seg + 'M' + (a - W - seg) + ' 0h' + seg + '" stroke="' + c + '" stroke-width="4"/></g><g transform="translate(0 15) scale(' + s + ')">' + LOGO(f) + '</g></g>';
  }
  function cuadro() {
    var n = ahora(), out = "";
    if (actual && actual.fin && n >= actual.fin) { actual = null; if (proximo) { actual = { z: proximo, t0: n, fin: 0 }; proximo = null; } }
    if (actual) out += zocalo(medir(actual.z), n - actual.t0, actual.fin ? actual.fin - actual.t0 : 1e6, "zc");
    var r = Math.min(1, (n - mosca.desde) / 0.4);
    out += dibMosca(n - t0Mosca, mosca.tinta, mosca.on ? r : 1 - r);
    if (out !== ultimo) { ultimo = out; svg.innerHTML = out; }
  }
  function poner(z, m, tinta) {
    var n = ahora();
    if (!z) { proximo = null; if (actual && !actual.fin) actual.fin = n + SALE; }
    else if (!actual) actual = { z: z, id: z.id, t0: n, fin: 0 };
    else if (!actual.fin && actual.z.id === z.id) actual.z = z; /* mismo zócalo: se corrige el texto sin volver a entrar */
    else { proximo = z; if (!actual.fin) actual.fin = n + SALE; }
    if (!!m !== mosca.on) { mosca.on = !!m; mosca.desde = n; if (m) t0Mosca = n; }
    mosca.tinta = !!tinta;
  }
  /* PNG fijo transparente con las fuentes adentro */
  function png(z, m, tinta) {
    var b64 = function (u) { return fetch(u).then(function (r) { return r.blob(); }).then(function (b) { return new Promise(function (ok) { var f = new FileReader(); f.onload = function () { ok(f.result); }; f.readAsDataURL(b); }); }); };
    return Promise.all([b64("fuentes/bebas.woff2"), b64("fuentes/inter.woff2")]).then(function (f) {
      var s = '<svg xmlns="http://www.w3.org/2000/svg" width="' + w + '" height="' + h + '" viewBox="0 0 ' + w + ' ' + h + '"><style>@font-face{font-family:"Cauvee Bebas";src:url(' + f[0] + ')}@font-face{font-family:"Cauvee Inter";src:url(' + f[1] + ');font-weight:100 900}' + CSS_GRAFICA + '</style>' + (z ? zocalo(medir(z), 3, 1e6, "zp") : "") + (m ? dibMosca(0, tinta, 1) : "") + "</svg>";
      var i = new Image(); i.src = URL.createObjectURL(new Blob([s], { type: "image/svg+xml" }));
      return i.decode().then(function () { return new Promise(function (ok) { setTimeout(ok, 150); }); }).then(function () {
        var c = document.createElement("canvas"); c.width = w; c.height = h; c.getContext("2d").drawImage(i, 0, 0); URL.revokeObjectURL(i.src);
        return new Promise(function (ok) { c.toBlob(ok, "image/png"); });
      });
    });
  }
  formato(vertical);
  FUENTES_LISTAS.then(function () { (function ciclo() { cuadro(); requestAnimationFrame(ciclo); })(); });
  return { poner: poner, formato: formato, png: png };
}
