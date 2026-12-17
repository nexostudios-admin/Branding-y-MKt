/* =========================================================
   BBM STORE · Datos de la tienda
   Para cambiar productos, precios o datos de contacto,
   editá solamente este archivo.
   ========================================================= */

const CONFIG = {
  // Número de WhatsApp que recibe los pedidos: código de país + área + número, sin "+", espacios ni guiones.
  // REEMPLAZAR por el número real de BBM Store.
  whatsapp: '5491112345678',
  telefonoVisible: '11 1234 5678',
  email: 'hola@bbmstore.com.ar',
  horario: 'Lunes a viernes, 9 a 18 h',
  instagram: 'https://instagram.com/',
  facebook: 'https://facebook.com/',
  costoEnvio: 2500,          // en pesos. Poné 0 si el envío se coordina aparte.
  envioGratisDesde: 100000,  // compras desde este monto tienen envío gratis. Poné 0 para desactivar.
  mediosDePago: ['Transferencia bancaria', 'Mercado Pago', 'Tarjeta de crédito', 'Tarjeta de débito', 'Efectivo al recibir'],
};

const CATEGORIAS = [
  { id: 'bazar',        nombre: 'Bazar',        bajada: 'Todo para tu hogar',    dibujo: 'ollas' },
  { id: 'blanqueria',   nombre: 'Blanquería',   bajada: 'Confort para tu casa',  dibujo: 'toallas' },
  { id: 'muebleria',    nombre: 'Mueblería',    bajada: 'Dale vida a tus espacios', dibujo: 'mesa' },
  { id: 'indumentaria', nombre: 'Indumentaria', bajada: 'Moda para todos',       dibujo: 'buzo' },
];

/* Cada producto:
   id        identificador único (sin espacios)
   nombre    título de la tarjeta
   detalle   segunda línea (medida, material, talle)
   cat       id de la categoría
   precio    precio actual en pesos
   antes     precio anterior (opcional: si está, el producto aparece en Ofertas)
   cuotas    cantidad de cuotas sin interés (opcional)
   opciones  lista de variantes para elegir (opcional: talle, color, medida)
   top       true si va en "Los más vendidos"
   nuevo     true si va en "Novedades"
   foto      ruta a una foto real, ej. 'img/productos/sabanas.jpg' (opcional; si falta se usa la ilustración)
   dibujo    ilustración de reemplazo mientras no haya foto
*/
const PRODUCTOS = [
  // Bazar
  { id: 'ollas-7',      nombre: 'Set de Ollas Antiadherentes', detalle: '7 piezas', cat: 'bazar', precio: 35490, antes: 49990, cuotas: 6, top: true, dibujo: 'ollas' },
  { id: 'sarten-28',    nombre: 'Sartén Antiadherente', detalle: '28 cm, mango soft touch', cat: 'bazar', precio: 14990, cuotas: 3, dibujo: 'sarten' },
  { id: 'vajilla-18',   nombre: 'Vajilla de Cerámica', detalle: '18 piezas, blanca', cat: 'bazar', precio: 29990, cuotas: 6, nuevo: true, dibujo: 'vajilla' },
  { id: 'vasos-6',      nombre: 'Set de Vasos de Vidrio', detalle: '6 unidades, 350 ml', cat: 'bazar', precio: 8990, antes: 12990, cuotas: 3, dibujo: 'vasos' },

  // Blanquería
  { id: 'sabanas-queen', nombre: 'Juego de Sábanas', detalle: 'Queen Size, 180 hilos', cat: 'blanqueria', precio: 18990, cuotas: 6, top: true, opciones: ['Gris', 'Blanco', 'Azul'], dibujo: 'cama' },
  { id: 'toallas-set',   nombre: 'Set Toalla y Toallón', detalle: '100% algodón, 500 g/m²', cat: 'blanqueria', precio: 12490, antes: 17990, cuotas: 3, opciones: ['Gris', 'Blanco', 'Azul'], dibujo: 'toallas' },
  { id: 'acolchado-2p',  nombre: 'Acolchado Reversible', detalle: '2 plazas, microfibra', cat: 'blanqueria', precio: 32990, cuotas: 6, nuevo: true, opciones: ['2 plazas', '2½ plazas'], dibujo: 'acolchado' },
  { id: 'almohadas-2',   nombre: 'Almohadas de Fibra', detalle: 'Pack x2, 70 × 40 cm', cat: 'blanqueria', precio: 15990, cuotas: 3, dibujo: 'almohadas' },

  // Mueblería
  { id: 'mesa-nordica', nombre: 'Mesa Nórdica Redonda', detalle: '90 cm, blanca', cat: 'muebleria', precio: 59990, cuotas: 6, top: true, dibujo: 'mesa' },
  { id: 'silla-nordica', nombre: 'Silla Nórdica', detalle: 'Patas de madera', cat: 'muebleria', precio: 24990, antes: 34990, cuotas: 6, opciones: ['Blanca', 'Gris', 'Negra'], dibujo: 'silla' },
  { id: 'sillon-1c',    nombre: 'Sillón Individual', detalle: 'Tapizado tusor, gris claro', cat: 'muebleria', precio: 129990, cuotas: 6, nuevo: true, dibujo: 'sillon' },
  { id: 'rack-tv',      nombre: 'Rack para TV', detalle: '140 cm, roble claro', cat: 'muebleria', precio: 74990, cuotas: 6, dibujo: 'rack' },

  // Indumentaria
  { id: 'buzo-canguro', nombre: 'Buzo Canguro Frizado', detalle: 'Unisex', cat: 'indumentaria', precio: 24990, cuotas: 3, top: true, opciones: ['S', 'M', 'L', 'XL'], dibujo: 'buzo' },
  { id: 'jogger',       nombre: 'Jogger Frizado', detalle: 'Unisex, puño elastizado', cat: 'indumentaria', precio: 19990, antes: 26990, cuotas: 3, opciones: ['S', 'M', 'L', 'XL'], dibujo: 'jogger' },
  { id: 'remera',       nombre: 'Remera Básica', detalle: '100% algodón peinado', cat: 'indumentaria', precio: 9990, cuotas: 3, nuevo: true, opciones: ['S', 'M', 'L', 'XL'], dibujo: 'remera' },
  { id: 'gorra',        nombre: 'Gorra de Gabardina', detalle: 'Talle único, regulable', cat: 'indumentaria', precio: 7990, dibujo: 'gorra' },
];

/* Ilustraciones de reemplazo (se usan mientras el producto no tenga foto). */
const DIBUJOS = (() => {
  const az = '#1534C8', azc = '#8FA2F0', gc = '#E3E6EE', gm = '#C5CAD6', go = '#5B6272', ng = '#2A2E38', md = '#C99660', mdo = '#9C6B3A', bl = '#FFFFFF';
  const sombra = '<ellipse cx="100" cy="138" rx="70" ry="7" fill="#000" opacity=".07"/>';
  const s = (c) => `<svg viewBox="0 0 200 150" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">${sombra}${c}</svg>`;
  return {
    ollas: s(`
      <rect x="22" y="92" width="58" height="40" rx="7" fill="${go}"/><ellipse cx="51" cy="92" rx="29" ry="6" fill="${ng}"/>
      <rect x="10" y="96" width="14" height="5" rx="2.5" fill="${ng}"/><rect x="78" y="96" width="14" height="5" rx="2.5" fill="${ng}"/>
      <rect x="78" y="62" width="88" height="70" rx="9" fill="${ng}"/><ellipse cx="122" cy="62" rx="44" ry="9" fill="${go}"/>
      <ellipse cx="122" cy="58" rx="40" ry="7" fill="${gm}" opacity=".55"/><rect x="113" y="45" width="18" height="8" rx="4" fill="${ng}"/>
      <rect x="62" y="68" width="18" height="7" rx="3.5" fill="${go}"/><rect x="164" y="68" width="18" height="7" rx="3.5" fill="${go}"/>
      <rect x="84" y="80" width="6" height="44" rx="3" fill="#fff" opacity=".08"/>`),
    sarten: s(`
      <ellipse cx="82" cy="104" rx="58" ry="26" fill="${ng}"/><ellipse cx="82" cy="100" rx="50" ry="21" fill="${go}"/>
      <ellipse cx="78" cy="96" rx="28" ry="9" fill="#fff" opacity=".08"/>
      <path d="M136 92 L186 70 a6 6 0 0 1 5 11 L141 103 Z" fill="${ng}"/>`),
    vajilla: s(`
      <ellipse cx="88" cy="128" rx="62" ry="10" fill="${gm}"/><ellipse cx="88" cy="122" rx="62" ry="10" fill="${bl}" stroke="${gc}" stroke-width="2"/>
      <ellipse cx="88" cy="114" rx="62" ry="10" fill="${bl}" stroke="${gc}" stroke-width="2"/><ellipse cx="88" cy="113" rx="40" ry="6" fill="${gc}"/>
      <ellipse cx="88" cy="104" rx="50" ry="8" fill="${bl}" stroke="${gc}" stroke-width="2"/><ellipse cx="88" cy="103" rx="32" ry="5" fill="${gc}"/>
      <path d="M128 70 h56 a28 26 0 0 1 -56 0 Z" fill="${bl}" stroke="${gc}" stroke-width="2"/><ellipse cx="156" cy="70" rx="28" ry="5" fill="${gc}"/>
      <rect x="146" y="95" width="20" height="5" rx="2" fill="${gc}"/>`),
    vasos: s(`
      ${[38, 82, 126].map((x, i) => `<path d="M${x} ${50 + i * 4} h36 l-4 80 h-28 Z" fill="${azc}" opacity=".35"/><path d="M${x} ${50 + i * 4} h36 l-4 80 h-28 Z" fill="none" stroke="${az}" stroke-opacity=".45" stroke-width="2"/><path d="M${x + 6} ${60 + i * 4} l3 64" stroke="#fff" stroke-width="4" stroke-linecap="round" opacity=".7"/>`).join('')}`),
    cama: s(`
      <rect x="18" y="40" width="10" height="94" rx="3" fill="${md}"/><rect x="18" y="40" width="44" height="54" rx="6" fill="${md}"/>
      <rect x="28" y="84" width="160" height="30" rx="6" fill="${bl}" stroke="${gc}" stroke-width="2"/>
      <rect x="34" y="68" width="40" height="20" rx="9" fill="${bl}" stroke="${gc}" stroke-width="2"/><rect x="58" y="72" width="40" height="18" rx="9" fill="${gc}"/>
      <path d="M92 86 h96 v30 h-110 q6 -14 14 -30 Z" fill="${gm}"/><path d="M100 90 h86" stroke="${go}" stroke-opacity=".2" stroke-width="2"/>
      <rect x="30" y="114" width="6" height="20" fill="${mdo}"/><rect x="178" y="114" width="6" height="20" fill="${mdo}"/>`),
    toallas: s(`
      <rect x="42" y="104" width="116" height="30" rx="10" fill="${gm}"/><rect x="42" y="104" width="116" height="6" rx="3" fill="#fff" opacity=".25"/>
      <rect x="48" y="76" width="104" height="30" rx="10" fill="${gc}"/><rect x="48" y="96" width="104" height="4" fill="${gm}" opacity=".6"/>
      <rect x="54" y="48" width="92" height="30" rx="10" fill="${bl}" stroke="${gc}" stroke-width="2"/><rect x="54" y="68" width="92" height="4" fill="${gc}"/>
      <rect x="62" y="28" width="76" height="22" rx="9" fill="${azc}"/>`),
    acolchado: s(`
      <rect x="30" y="98" width="140" height="36" rx="10" fill="${az}"/><path d="M30 116 h140" stroke="#fff" stroke-opacity=".25" stroke-width="2" stroke-dasharray="6 6"/>
      <rect x="36" y="64" width="128" height="36" rx="10" fill="${bl}" stroke="${gc}" stroke-width="2"/><path d="M36 82 h128" stroke="${gm}" stroke-width="2" stroke-dasharray="6 6"/>
      <rect x="42" y="30" width="116" height="36" rx="10" fill="${azc}"/><path d="M42 48 h116" stroke="#fff" stroke-opacity=".5" stroke-width="2" stroke-dasharray="6 6"/>`),
    almohadas: s(`
      <path d="M20 108 q0 -30 30 -32 h70 q30 2 30 32 q0 28 -30 28 h-70 q-30 0 -30 -28 Z" fill="${gc}"/>
      <path d="M50 92 q0 -32 32 -34 h68 q32 2 32 34 q0 30 -32 30 h-68 q-32 0 -32 -30 Z" fill="${bl}" stroke="${gc}" stroke-width="2"/>
      <path d="M70 80 q46 8 92 0" stroke="${gc}" stroke-width="2" fill="none"/>`),
    mesa: s(`
      <path d="M76 66 L50 134" stroke="${md}" stroke-width="7" stroke-linecap="round"/><path d="M124 66 L150 134" stroke="${md}" stroke-width="7" stroke-linecap="round"/>
      <path d="M92 68 L86 128" stroke="${mdo}" stroke-width="6" stroke-linecap="round"/><path d="M108 68 L114 128" stroke="${mdo}" stroke-width="6" stroke-linecap="round"/>
      <ellipse cx="100" cy="64" rx="76" ry="16" fill="${gc}"/><ellipse cx="100" cy="60" rx="76" ry="16" fill="${bl}" stroke="${gc}" stroke-width="2"/>`),
    silla: s(`
      <path d="M72 96 L62 136" stroke="${md}" stroke-width="6" stroke-linecap="round"/><path d="M128 96 L138 136" stroke="${md}" stroke-width="6" stroke-linecap="round"/>
      <path d="M88 98 L86 128" stroke="${mdo}" stroke-width="5" stroke-linecap="round"/><path d="M112 98 L114 128" stroke="${mdo}" stroke-width="5" stroke-linecap="round"/>
      <path d="M66 34 q34 -14 68 0 l-6 52 h-56 Z" fill="${bl}" stroke="${gc}" stroke-width="2"/>
      <path d="M62 84 h76 q6 0 6 6 v4 q0 6 -6 6 h-76 q-6 0 -6 -6 v-4 q0 -6 6 -6 Z" fill="${bl}" stroke="${gc}" stroke-width="2"/>`),
    sillon: s(`
      <path d="M64 118 L58 136" stroke="${mdo}" stroke-width="6" stroke-linecap="round"/><path d="M136 118 L142 136" stroke="${mdo}" stroke-width="6" stroke-linecap="round"/>
      <path d="M54 26 q46 -16 92 0 q6 2 6 10 v60 h-104 v-60 q0 -8 6 -10 Z" fill="${gm}"/>
      <rect x="54" y="84" width="92" height="22" rx="8" fill="${gc}"/>
      <path d="M30 62 q0 -12 14 -12 h12 v68 h-18 q-8 0 -8 -8 Z" fill="${gm}"/><path d="M170 62 q0 -12 -14 -12 h-12 v68 h18 q8 0 8 -8 Z" fill="${gm}"/>
      <rect x="38" y="102" width="124" height="18" rx="6" fill="${go}" opacity=".35"/>`),
    rack: s(`
      <rect x="20" y="70" width="160" height="56" rx="4" fill="${md}"/><rect x="20" y="70" width="160" height="6" fill="${mdo}" opacity=".5"/>
      <rect x="28" y="82" width="44" height="36" rx="2" fill="${bl}" opacity=".9"/><rect x="128" y="82" width="44" height="36" rx="2" fill="${bl}" opacity=".9"/>
      <rect x="78" y="82" width="44" height="36" rx="2" fill="${mdo}" opacity=".35"/>
      <rect x="66" y="98" width="3" height="8" rx="1.5" fill="${go}"/><rect x="131" y="98" width="3" height="8" rx="1.5" fill="${go}"/>
      <path d="M32 126 l-4 10 M168 126 l4 10" stroke="${ng}" stroke-width="5" stroke-linecap="round"/>
      <rect x="52" y="22" width="96" height="44" rx="3" fill="${ng}"/><rect x="92" y="64" width="16" height="6" fill="${ng}"/>`),
    buzo: s(`
      <path d="M78 26 q22 -14 44 0 l34 14 q10 4 12 14 l10 66 h-22 l-6 -40 v66 h-100 v-66 l-6 40 h-22 l10 -66 q2 -10 12 -14 Z" fill="${az}"/>
      <path d="M78 26 q22 22 44 0 q-2 22 -22 26 q-20 -4 -22 -26 Z" fill="#0F269A"/>
      <path d="M94 50 v20 M106 50 v20" stroke="${bl}" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M70 102 h60 l6 22 h-72 Z" fill="#0F269A" opacity=".6"/><rect x="50" y="128" width="100" height="6" rx="2" fill="#0F269A"/>`),
    jogger: s(`
      <path d="M62 18 h76 l8 108 h-34 l-12 -76 l-12 76 h-34 Z" fill="${go}"/>
      <rect x="62" y="16" width="76" height="12" rx="3" fill="${ng}"/>
      <rect x="54" y="122" width="34" height="12" rx="3" fill="${ng}"/><rect x="112" y="122" width="34" height="12" rx="3" fill="${ng}"/>
      <path d="M96 28 l-4 14 M104 28 l4 14" stroke="${bl}" stroke-width="2" stroke-linecap="round"/>
      <path d="M70 40 q8 14 20 10" stroke="${ng}" stroke-width="2" fill="none"/>`),
    remera: s(`
      <path d="M80 24 q20 12 40 0 l44 18 l-12 30 l-20 -8 v70 h-64 v-70 l-20 8 l-12 -30 Z" fill="${bl}" stroke="${gc}" stroke-width="2"/>
      <path d="M80 24 q20 12 40 0" stroke="${gm}" stroke-width="5" fill="none"/>`),
    gorra: s(`
      <path d="M44 104 q0 -64 58 -64 q58 0 58 64 Z" fill="${az}"/>
      <path d="M102 40 v64 M72 50 q-6 28 -4 54 M132 50 q6 28 4 54" stroke="#0F269A" stroke-width="2" fill="none"/>
      <circle cx="102" cy="40" r="5" fill="#0F269A"/>
      <path d="M40 102 h70 q60 0 76 16 q-4 10 -20 10 h-70 q-40 0 -56 -10 Z" fill="#0F269A"/>`),
  };
})();
