/* Sala: sincroniza el panel del mago con las salidas de vMix por internet, sin servidor propio.
   Usa ntfy.sh (servicio público de mensajes; no hace falta cuenta). El código de sala es la "llave": quien no lo sabe no ve ni toca nada.
   Cada mensaje es JSON {k: tipo, d: datos, o: origen, p: [parte, total]}. Los mensajes grandes se parten (ntfy acepta hasta 4 KB por mensaje).
   ?relay=https://otro-servidor cambia el servicio (sirve para un ntfy propio o para pruebas). */
var Sala = (function () {
  "use strict";
  var Q = new URLSearchParams(location.search);
  var BASE = (Q.get("relay") || "https://ntfy.sh").replace(/\/+$/, "");
  var ORIGEN = Math.random().toString(36).slice(2, 10);
  var LETRAS = "abcdefghjkmnpqrstuvwxyz23456789";
  function nuevoCodigo() { var s = ""; var r = new Uint8Array(10); (window.crypto || window.msCrypto).getRandomValues(r); for (var i = 0; i < r.length; i++) s += LETRAS[r[i] % LETRAS.length]; return s; }
  function limpiar(c) { return String(c || "").toLowerCase().replace(/[^a-z0-9]/g, "").slice(0, 32); }

  function crear(prefijo, alRecibir, alEstado) {
    var codigo = "", es = null, ultimoId = "", partes = {}, colas = {}, reintento = null;
    function tema() { return prefijo + "-" + codigo; }
    function estado(t, ok) { if (alEstado) alEstado(t, ok); }
    function conectar(c) {
      codigo = limpiar(c);
      if (es) { es.close(); es = null; }
      clearTimeout(reintento);
      if (!codigo) { estado("Sin sala: solo funciona en esta compu", false); return; }
      if (!window.EventSource) { estado("Este navegador no puede conectarse a la sala", false); return; }
      abrir();
    }
    function abrir() {
      var url = BASE + "/" + tema() + "/sse?since=" + (ultimoId || "12h");
      estado("Conectando a la sala…", false);
      es = new EventSource(url);
      es.onopen = function () { estado("Conectado a la sala " + codigo, true); };
      es.onmessage = function (ev) {
        var m; try { m = JSON.parse(ev.data); } catch (e) { return; }
        if (m.event !== "message" || !m.message) return;
        ultimoId = m.id || ultimoId;
        var x; try { x = JSON.parse(m.message); } catch (e) { return; }
        if (!x || x.o === ORIGEN) return;
        if (x.p) { /* mensaje partido: se arma cuando llegan todas las partes */
          var cl = x.o + x.k + x.p[2], b = partes[cl] || (partes[cl] = []);
          b[x.p[0]] = x.d;
          for (var i = 0; i < x.p[1]; i++) if (b[i] == null) return;
          delete partes[cl];
          try { x.d = JSON.parse(b.join("")); } catch (e) { return; }
        }
        alRecibir(x.k, x.d);
      };
      es.onerror = function () {
        estado("Sin conexión con la sala: reintentando…", false);
        if (es) es.close(); es = null;
        clearTimeout(reintento); reintento = setTimeout(abrir, 3000);
      };
    }
    function post(cuerpo) {
      return fetch(BASE + "/" + tema(), { method: "POST", body: cuerpo, headers: { "Content-Type": "text/plain" } })
        .then(function (r) { if (!r.ok) throw new Error(r.status); estado("Conectado a la sala " + codigo, true); })
        .catch(function (e) { estado(String(e.message) === "429" ? "La sala está mandando demasiados cambios: esperá unos segundos" : "No se pudo mandar el cambio a la sala", false); });
    }
    /* Manda lo último de cada tipo, como mucho una vez cada `espera` ms */
    /* rebote: espera a que se dejen de hacer cambios (sirve para lo que se tipea), pero nunca más de 2,5 s */
    function enviar(k, d, espera, rebote) {
      if (!codigo) return;
      var c = colas[k] || (colas[k] = { t: null, d: null, ult: "", desde: 0 });
      c.d = d;
      if (c.t && !(rebote && Date.now() - c.desde < 2500)) return;
      if (c.t) clearTimeout(c.t); else c.desde = Date.now();
      c.t = setTimeout(function () {
        c.t = null;
        var json = JSON.stringify(c.d);
        if (json === c.ult) return;
        c.ult = json;
        if (json.length < 3400) { post(JSON.stringify({ k: k, d: c.d, o: ORIGEN })); return; }
        var n = Math.ceil(json.length / 3000), id = Date.now().toString(36), cadena = Promise.resolve();
        for (var i = 0; i < n; i++) (function (i) { cadena = cadena.then(function () { return post(JSON.stringify({ k: k, d: json.slice(i * 3000, (i + 1) * 3000), o: ORIGEN, p: [i, n, id] })); }); })(i);
      }, espera == null ? 120 : espera);
    }
    function olvidar(k) { if (colas[k]) colas[k].ult = ""; }
    return { conectar: conectar, enviar: enviar, olvidar: olvidar, codigo: function () { return codigo; } };
  }
  return { crear: crear, nuevoCodigo: nuevoCodigo, limpiar: limpiar, param: function (n) { return Q.get(n); } };
})();
