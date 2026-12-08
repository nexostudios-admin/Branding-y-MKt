/* ============================================================
   CONFIGURACIÓN DEL SITIO · El Natural × Vital Grass
   Todo lo que se cambia sin tocar el diseño está acá.
   ============================================================ */
window.SITIO = {
  instagram: {
    usuario: 'elnaturalvitalgrass',
    url: 'https://www.instagram.com/elnaturalvitalgrass/',
    // Para mostrar publicaciones reales, pegá acá los links de los posts
    // (ej. 'https://www.instagram.com/p/XXXXXXXX/'). Si queda vacío,
    // se muestra la grilla de fotos de marca con link al perfil.
    posts: []
  },

  // WhatsApp de pedidos: número en formato internacional, sin + ni espacios.
  // Vacío = los botones de pedido llevan al Instagram (mensaje directo).
  whatsapp: { numero: '', grupo: '',   // grupo: link de invitación al grupo Comunidad Vital (chat.whatsapp.com/...)
    mensaje: 'Hola! Quiero pedir mi primer shot de Vital Grass 🌱' },

  // DESTINO DE COMPRA
  // 'instagram' → primera etapa: los botones "Comprar" llevan al Instagram / WhatsApp.
  // 'liberty'   → cuando la tienda esté publicada en Liberty: pegar la URL y cambiar el destino.
  compra: {
    destino: 'instagram',
    libertyUrl: ''
  },

  // COMUNIDAD (cuentas, publicaciones, fotos y videos): proyecto de Supabase.
  // url y anonKey están en Supabase → Project Settings → API. La anonKey es pública (la protegen las reglas de la base).
  supabase: { url: '', anonKey: '' },

  contacto: { email: 'hola@elnatural.com.ar' }   // ejemplo, a confirmar
};
