/* Sala: sincroniza el panel del mago con las salidas de vMix por internet, sin servidor propio.
   Antes usaba ntfy.sh, pero ntfy.sh ahora rechaza (403 "blocked") todo lo que se publica desde un navegador.
   Ahora usa brokers MQTT públicos por WebSocket seguro (sin cuenta), varios a la vez por si alguno falla:
   se publica en los dos y se escucha de los dos; cada mensaje lleva la hora y se queda el más nuevo.
   Cada tipo de mensaje queda "retenido" en el broker: una salida que se abre (o que vMix recarga) recibe al instante lo último que está al aire.
   El código de sala es la "llave": quien no lo sabe no ve ni toca nada.
   Mensaje: JSON {k: tipo, d: datos, o: origen, t: hora}.
   ?mqtt=wss://uno/mqtt,wss://otro/mqtt cambia los brokers. */
var Sala = (function () {
  "use strict";
  var Q = new URLSearchParams(location.search);
  var BROKERS = (Q.get("mqtt") || "wss://mqtt.eclipseprojects.io/mqtt,wss://public:public@public.cloud.shiftr.io,wss://broker.emqx.io:8084/mqtt,wss://broker.hivemq.com:8884/mqtt").split(",").filter(Boolean);
  var ORIGEN = Math.random().toString(36).slice(2, 10);
  var LETRAS = "abcdefghjkmnpqrstuvwxyz23456789";
  function nuevoCodigo() { var s = ""; var r = new Uint8Array(10); (window.crypto || window.msCrypto).getRandomValues(r); for (var i = 0; i < r.length; i++) s += LETRAS[r[i] % LETRAS.length]; return s; }
  function limpiar(c) { return String(c || "").toLowerCase().replace(/[^a-z0-9]/g, "").slice(0, 32); }

  /* ---------- MQTT 3.1.1 mínimo por WebSocket (QoS 0) ---------- */
  var enc = new TextEncoder(), dec = new TextDecoder();
  function largo(n) { var b = []; do { var x = n % 128; n = Math.floor(n / 128); if (n > 0) x |= 128; b.push(x); } while (n > 0); return b; }
  function cadena(s) { var u = enc.encode(s); return [u.length >> 8, u.length & 255].concat(Array.prototype.slice.call(u)); }
  function paquete(tipo, cuerpo) { var h = [tipo].concat(largo(cuerpo.length)); var out = new Uint8Array(h.length + cuerpo.length); out.set(h, 0); out.set(cuerpo, h.length); return out; }

  function Conexion(url, alMensaje, alCambio) {
    var usu = "", cla = "", mu = /^(wss?:\/\/)([^:@\/]+):([^@\/]*)@(.*)$/.exec(url);
    if (mu) { url = mu[1] + mu[4]; usu = mu[2]; cla = mu[3]; }
    var ws = null, listo = false, buf = new Uint8Array(0), ping = null, reintento = null, filtro = "", pend = {}, cerrado = false, espera = 2000;
    function abrir() {
      if (cerrado) return;
      try { ws = new WebSocket(url, "mqtt"); } catch (e) { return falla(); }
      ws.binaryType = "arraybuffer";
      ws.onopen = function () {
        var id = "nexo-" + ORIGEN + "-" + Math.random().toString(36).slice(2, 6);
        var vh = cadena("MQTT").concat([4, 2 | (usu ? 0xC0 : 0), 0, 30]), pl = cadena(id);
        if (usu) pl = pl.concat(cadena(usu), cadena(cla));
        enviarCrudo(paquete(0x10, vh.concat(pl)));
      };
      ws.onmessage = function (ev) { var u = new Uint8Array(ev.data), n = new Uint8Array(buf.length + u.length); n.set(buf, 0); n.set(u, buf.length); buf = n; leer(); };
      ws.onclose = function () { falla(); };
      ws.onerror = function () { try { ws.close(); } catch (e) {} };
    }
    function falla() {
      var era = listo; listo = false; clearInterval(ping); buf = new Uint8Array(0);
      if (ws) { ws.onclose = ws.onerror = ws.onmessage = ws.onopen = null; try { ws.close(); } catch (e) {} ws = null; }
      if (era) alCambio();
      if (cerrado) return;
      clearTimeout(reintento); reintento = setTimeout(abrir, espera); espera = Math.min(espera * 2, 15000);
    }
    function enviarCrudo(b) { try { if (ws && ws.readyState === 1) ws.send(b); } catch (e) {} }
    function leer() {
      while (buf.length >= 2) {
        var mult = 1, len = 0, i = 1, x;
        do { if (i >= buf.length) return; x = buf[i++]; len += (x & 127) * mult; mult *= 128; } while (x & 128);
        if (buf.length < i + len) return;
        var tipo = buf[0] >> 4, flags = buf[0] & 15, c = buf.subarray(i, i + len);
        buf = buf.slice(i + len);
        if (tipo === 2) { /* CONNACK */
          if (c[1] !== 0) { falla(); return; }
          listo = true; espera = 2000;
          clearInterval(ping); ping = setInterval(function () { enviarCrudo(new Uint8Array([0xC0, 0])); }, 20000);
          if (filtro) suscribir();
          for (var t in pend) publicarYa(t, pend[t]);
          pend = {};
          alCambio();
        } else if (tipo === 3) { /* PUBLISH */
          var tl = (c[0] << 8) | c[1], tema = dec.decode(c.subarray(2, 2 + tl)), p = 2 + tl;
          if ((flags >> 1) & 3) p += 2;
          alMensaje(tema, dec.decode(c.subarray(p)), !!(flags & 1));
        }
      }
    }
    function suscribir() { enviarCrudo(paquete(0x82, [0, 1].concat(cadena(filtro), [0]))); }
    function publicarYa(tema, texto) {
      var t = cadena(tema), u = enc.encode(texto), cuerpo = new Uint8Array(t.length + u.length);
      cuerpo.set(t, 0); cuerpo.set(u, t.length);
      enviarCrudo(paquete(0x31, cuerpo)); /* PUBLISH, QoS 0, retenido */
    }
    abrir();
    return {
      listo: function () { return listo; },
      suscribir: function (f) { filtro = f; if (listo) suscribir(); },
      publicar: function (tema, texto) { if (listo) publicarYa(tema, texto); else pend[tema] = texto; },
      cerrar: function () { cerrado = true; clearTimeout(reintento); falla(); }
    };
  }

  function crear(prefijo, alRecibir, alEstado) {
    var codigo = "", conexiones = [], colas = {}, ultimo = {};
    function raiz() { return "nexo-studios/" + prefijo + "/" + codigo + "/"; }
    function estado(t, ok) { if (alEstado) alEstado(t, ok); }
    function pintar() {
      if (!codigo) return;
      var n = conexiones.filter(function (c) { return c.listo(); }).length;
      if (n) estado("Conectado a la sala " + codigo + (n < conexiones.length ? " (" + n + " de " + conexiones.length + " servidores)" : ""), true);
      else estado("Sin conexión con la sala: reintentando…", false);
    }
    function recibir(tema, texto, retenido) {
      if (tema.indexOf(raiz()) !== 0) return;
      var x; try { x = JSON.parse(texto); } catch (e) { return; }
      if (!x || !x.k || x.o === ORIGEN) return;
      if (x.t && ultimo[x.k] && x.t <= ultimo[x.k]) return; /* ya llegó este (por el otro servidor) o uno más nuevo */
      ultimo[x.k] = x.t || Date.now();
      alRecibir(x.k, x.d, retenido);
    }
    function conectar(c) {
      codigo = limpiar(c);
      conexiones.forEach(function (x) { x.cerrar(); }); conexiones = []; ultimo = {};
      if (!codigo) { estado("Sin sala: solo funciona en esta compu", false); return; }
      if (!window.WebSocket) { estado("Este navegador no puede conectarse a la sala", false); return; }
      estado("Conectando a la sala…", false);
      conexiones = BROKERS.map(function (u) { var x = Conexion(u, recibir, pintar); x.suscribir(raiz() + "+"); return x; });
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
        var t = Date.now(); if (ultimo[k] && t <= ultimo[k]) t = ultimo[k] + 1; ultimo[k] = t;
        var texto = JSON.stringify({ k: k, d: c.d, o: ORIGEN, t: t });
        conexiones.forEach(function (x) { x.publicar(raiz() + k, texto); });
      }, espera == null ? 120 : espera);
    }
    function olvidar(k) { if (colas[k]) colas[k].ult = ""; }
    return { conectar: conectar, enviar: enviar, olvidar: olvidar, codigo: function () { return codigo; },
      conectado: function () { return conexiones.some(function (x) { return x.listo(); }); } };
  }
  return { crear: crear, nuevoCodigo: nuevoCodigo, limpiar: limpiar, param: function (n) { return Q.get(n); } };
})();
