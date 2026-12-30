/**
 * Nexo Studios · Encuesta (/encuesta/) y cuestionario (/cuestionario/) para potenciales clientes
 * Recibe cada respuesta de la web y la guarda como una fila de esta planilla.
 * Además manda cada respuesta completa a MAIL_DESTINO.
 *
 * Instalación (una sola vez, los pasos son estos):
 *   Planilla > Extensiones > Apps Script > pegar este código > Guardar >
 *   Implementar > Nueva implementación > Tipo: Aplicación web >
 *   Ejecutar como: Yo · Quién tiene acceso: Cualquier persona > Implementar > copiar la URL.
 */

var HOJA = "Respuestas";
var AVISAR_POR_MAIL = true;
var MAIL_DESTINO = "nexostudios.adm@gmail.com";

var COLUMNAS = [
  ["fecha", "Fecha"], ["nombre", "Nombre"], ["proyecto", "Proyecto / marca"], ["mail", "Mail"], ["tel", "Teléfono"],
  ["otro", "Otro contacto"], ["pref", "Prefiere"], ["redes", "Redes / web"],
  ["servicios", "Qué quiere hacer"], ["etapa", "Etapa"], ["tema", "Tema"], ["objetivo", "Objetivo"], ["publico", "Público"],
  ["frecuencia", "Frecuencia"], ["duracion", "Duración"], ["personas", "Personas al aire"], ["vivo", "Vivo o grabado"], ["plataformas", "Plataformas"],
  ["necesita", "Qué necesita"], ["inicio", "Para cuándo"], ["presupuesto", "Presupuesto"], ["conocio", "Cómo nos conoció"],
  ["comentarios", "Algo más"], ["estado", "Estado (lo completa Nexo)"], ["texto", "Respuesta completa"]
];

function doPost(e) {
  var lock = LockService.getScriptLock();
  lock.waitLock(20000);
  try {
    var d = JSON.parse(e.postData.contents);
    var hoja = hojaRespuestas_();
    var fila = {};
    var c = d.c || {};
    fila.fecha = new Date();
    ["nombre", "proyecto", "mail", "tel", "otro", "pref", "redes"].forEach(function (k) { fila[k] = c[k] || ""; });
    (d.respuestas || []).forEach(function (r) {
      fila[r.id] = [r.sel, r.propia].filter(function (x) { return x; }).join(" / Propia: ");
    });
    fila.comentarios = d.comentarios || "";
    fila.estado = "Nuevo";
    fila.texto = d.texto || "";
    hoja.appendRow(COLUMNAS.map(function (col) { return limpiar_(fila[col[0]]); }));
    if (AVISAR_POR_MAIL) {
      var quien = c.nombre || c.mail || c.otro || "alguien";
      MailApp.sendEmail(MAIL_DESTINO, "Nexo · nuevo proyecto de " + quien, (d.texto || "") + "\n\nPlanilla: " + SpreadsheetApp.getActive().getUrl());
    }
    return ContentService.createTextOutput("ok");
  } catch (err) {
    return ContentService.createTextOutput("error: " + err);
  } finally {
    lock.releaseLock();
  }
}

/* Para probar que la URL anda: abrirla en el navegador muestra este texto. */
function doGet() {
  return ContentService.createTextOutput("Cuestionario de Nexo: listo para recibir respuestas.");
}

function hojaRespuestas_() {
  var libro = SpreadsheetApp.getActive();
  var hoja = libro.getSheetByName(HOJA) || libro.insertSheet(HOJA);
  if (hoja.getLastRow() === 0) {
    hoja.appendRow(COLUMNAS.map(function (c) { return c[1]; }));
    hoja.setFrozenRows(1);
    hoja.getRange(1, 1, 1, COLUMNAS.length).setFontWeight("bold");
  }
  return hoja;
}

/* Lo que escribe la gente no se convierte en fórmula (evita inyección de fórmulas) y se recorta a 5000 caracteres. */
function limpiar_(v) {
  if (v instanceof Date) return v;
  var s = String(v == null ? "" : v).slice(0, 5000);
  return /^[=+\-@]/.test(s) ? "'" + s : s;
}
