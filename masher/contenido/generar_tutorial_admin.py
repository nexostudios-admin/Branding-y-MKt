"""Tutorial del panel de administración (masherrferreteria.com.ar/admin/) con el branding de Masherr.
Uso: python3 generar_tutorial_admin.py && node exportar_pdf.js tutorial_admin.html Masherr_Tutorial_Panel_Administrador.pdf
Las capturas (img/admin/) se sacaron del panel real con datos de ejemplo inventados: no hay datos de clientes.
"""
import html
from pathlib import Path

AQUI = Path(__file__).parent
e = lambda s: html.escape(s, quote=True)

# (título de cabecera, rótulo, título, pasos/párrafos (HTML permitido), captura, epígrafe)
SEC = [
 ('Cómo entrar', 'Paso 1', 'ENTRAR AL PANEL.',
  ['Abrí <b>masherrferreteria.com.ar/admin/</b> desde el celular o la computadora. No aparece en el menú de la web: es una dirección privada.',
   'Ingresá con el <b>email y la contraseña de la cuenta administradora</b> (redesmasherr@gmail.com) y tocá <b>Ingresar</b>.',
   'Si ya habías iniciado sesión con esa cuenta en la web, entra directo, sin pedir datos.',
   '<b>Consejo:</b> guardalo en favoritos o en la pantalla de inicio del celular (Compartir → Agregar a inicio) para entrar con un toque.'],
  'login', 'Pantalla de ingreso del panel.'),
 ('Problemas para entrar', 'Si algo falla', 'SI NO TE DEJA ENTRAR.',
  ['<b>“… no tiene permiso de administrador”:</b> entraste con otra cuenta (por ejemplo, la de un cliente o una personal). Tocá <b>Cerrar sesión</b> y volvé a ingresar con la cuenta administradora.',
   '<b>Olvidaste la contraseña:</b> andá a masherrferreteria.com.ar/cuenta/ → <b>Ingresar</b> → <b>Olvidé mi contraseña</b>. Te llega un mail para elegir una nueva y después volvés a /admin/.',
   '<b>Sumar otro administrador</b> (por ejemplo, Guido): primero esa persona crea su cuenta en la web y confirma el mail. Después se la habilita desde Supabase (lo hace quien administra la web). Por seguridad, cada uno con su propia cuenta: no compartan la contraseña.'],
  'sinpermiso', 'Lo que aparece si la cuenta no es administradora.'),
 ('Resumen', 'Pestaña Resumen', 'EL ESTADO DE LA VENTA ONLINE.',
  ['Arriba están las pestañas: <b>Resumen, Pedidos, Clientes, Empresas y Productos</b>. El número rojo en Pedidos y Empresas avisa lo que falta atender.',
   '<b>Pedidos hoy</b> y <b>Pedidos · 30 días</b> (con la comparación contra el mes anterior).',
   '<b>Sin atender:</b> pedidos que siguen en estado “Nuevo”. Tiene que quedar en 0 al final del día.',
   '<b>Ventas · 30 días</b> y <b>Ticket promedio:</b> se calculan con el <b>monto que ustedes cargan</b> en cada pedido. Si no se carga, no suma.',
   '<b>Conversión:</b> qué porcentaje de los pedidos se concretó (confirmados o entregados).',
   '<b>Clientes registrados</b> y <b>Empresas pendientes</b> de aprobar.'],
  'resumen', 'Recuadros del Resumen (datos de ejemplo).'),
 ('Gráficos', 'Pestaña Resumen', 'GRÁFICOS Y RANKINGS.',
  ['<b>Pedidos por día</b> y <b>Ventas por día</b> de los últimos 30 días. En la computadora, pasando el mouse por una barra ves el valor de ese día.',
   '<b>Productos más pedidos</b> en los últimos 90 días: sirve para saber qué reponer y qué mostrar en redes.',
   '<b>Origen de los pedidos:</b> cuántos vienen de clientes con cuenta y cuántos sin cuenta.',
   '<b>Entrega:</b> cuántos eligen retiro en el local y cuántos envío.',
   'El botón <b>Actualizar</b> (arriba, al lado de tu email) trae los pedidos nuevos sin salir del panel.'],
  'graficos', 'Gráficos del Resumen (datos de ejemplo).'),
 ('Pedidos', 'Pestaña Pedidos', 'BUSCAR Y EXPORTAR PEDIDOS.',
  ['Todos los pedidos que llegan desde la web, con o sin cuenta, quedan registrados acá.',
   '<b>Filtros:</b> por estado (Nuevo, Confirmado, Entregado, Cancelado), por fechas <b>Desde / Hasta</b> y un buscador por cliente o producto.',
   'Debajo de los filtros ves la cantidad de pedidos y el total vendido de lo que estás mirando.',
   '<b>Descargar Excel (CSV):</b> baja los pedidos filtrados para abrirlos en Excel o Google Sheets (fecha, cliente, productos, entrega, pago, factura, estado, monto y nota).'],
  'pedidos', 'Filtros de la pestaña Pedidos (datos de ejemplo).'),
 ('Atender un pedido', 'Pestaña Pedidos', 'ATENDER UN PEDIDO.',
  ['Cada pedido muestra número, fecha, cliente, productos, entrega, pago y factura.',
   'El botón verde de <b>WhatsApp</b> abre el chat con el cliente para confirmar stock, precio y forma de pago.',
   'Cuando se cierra la venta: cambiá el <b>Estado</b> a <b>Confirmado</b> y cargá el <b>Monto $</b> final (la web no muestra precios, así que el monto lo cargan ustedes).',
   'Cuando lo retira o se envía: <b>Entregado</b>. Si no se concreta o era una prueba: <b>Cancelado</b> (no suma en ventas).',
   '<b>Nota interna</b> (solo la ven ustedes): “retira el viernes”, “falta 1 unidad”, etc. Tocá <b>Guardar</b> después de cada cambio.'],
  'pedido', 'Un pedido abierto (datos de ejemplo).'),
 ('Clientes', 'Pestaña Clientes', 'CLIENTES REGISTRADOS.',
  ['La lista de personas que crearon su cuenta en la web, con email, teléfono, localidad, fecha de alta, cantidad de pedidos, último pedido y total comprado.',
   'Sirve para saber quién compra seguido y a quién escribirle con una promo o para la Comunidad Masherr.',
   'En el celular, la tabla se desliza de costado para ver todas las columnas.',
   'Son datos personales: usarlos solo para atender y avisar novedades a los clientes, y no compartirlos.'],
  'clientes', 'Lista de clientes (datos de ejemplo).'),
 ('Empresas', 'Pestaña Empresas', 'APROBAR CUENTAS EMPRESA.',
  ['Acá llegan las solicitudes de cuenta empresa que se hacen desde “Mi cuenta → Empresa”: razón social, CUIT, IVA, rubro, contacto y teléfono.',
   'En <b>Condiciones / nota para el cliente</b> escribís lo acordado (por ejemplo, “cuenta corriente 30 días”). <b>Esa nota la ve el cliente</b> en su cuenta.',
   'Tocá <b>Aprobar</b> o <b>Rechazar</b>. Avisale por WhatsApp: el cliente ve el estado cuando entra a su cuenta.',
   'Las pendientes aparecen con borde amarillo y suman en el número rojo de la pestaña.'],
  'empresas', 'Solicitudes de cuenta empresa (datos de ejemplo).'),
 ('Productos', 'Pestaña Productos', 'QUÉ SE PIDE Y QUÉ SE GUARDA.',
  ['<b>Más pedidos:</b> ranking histórico de productos por unidades pedidas.',
   '<b>Más guardados en favoritos:</b> lo que los clientes con cuenta marcaron con el corazón. Es interés de compra: buenos candidatos para promos y videos.',
   'Para cambiar productos, fotos o stock no se usa el panel: se edita la planilla de productos y la web se actualiza.',
   'Al terminar, tocá <b>Salir</b> (sobre todo en una computadora compartida).'],
  'productos', 'Rankings de productos (datos de ejemplo).'),
]

RUTINA = [('Al abrir', 'Entrar al panel, mirar “Sin atender” y responder por WhatsApp cada pedido nuevo.'),
          ('Al cerrar cada venta', 'Estado “Confirmado” + monto final + Guardar.'),
          ('Al entregar', 'Estado “Entregado”. Si no se concretó, “Cancelado”.'),
          ('Una vez por semana', 'Revisar Empresas pendientes y mirar Productos más pedidos y favoritos para reponer y planificar contenido.'),
          ('Una vez por mes', 'Descargar el Excel (CSV) de los pedidos del mes y guardarlo en el Drive de Masherr.')]

TOTAL = 2 + len(SEC)
def hoja(n, cab, cuerpo):
    return f'''<section class="hoja"><div class="cab"><img src="../catalogo/img/masher-logo-azul.png" alt="Masherr"><span>{e(cab)}</span></div>
<div class="cuerpo">{cuerpo}</div><div class="pie"><span>Masherr · Tutorial del panel de administración</span><b>{n:02d} / {TOTAL:02d}</b></div></section>'''

pags = [f'''<section class="hoja oscura"><div class="barra"></div><div class="sup">MASHERR / TUTORIAL</div>
<img class="logo" src="../catalogo/img/masher-logo-blanco.png" alt="Masherr máquinas - herramientas"><div class="rayas"></div>
<div class="eyebrow rotulo">Panel de administración de la web</div>
<h1>CÓMO USAR<br>EL PANEL DE<br>VENTAS ONLINE.</h1>
<p class="bajada">Entrar, atender pedidos, cargar ventas, aprobar empresas y seguir las estadísticas. En masherrferreteria.com.ar/admin/</p>
<div class="pie-t"><span>Ferretería industrial</span><b>@masherrferreteria</b></div></section>''']

for i, (cab, rot, tit, pasos, img, epi) in enumerate(SEC, 2):
    pags.append(hoja(i, cab, f'''<div class="rotulo">{e(rot)}</div><h2>{e(tit)}</h2>
<div class="dos-col"><ol class="pasos-t">{''.join(f'<li>{p}</li>' for p in pasos)}</ol>
<figure><img src="img/admin/{img}.jpg" alt="{e(epi)}"><figcaption>{e(epi)}</figcaption></figure></div>'''))

pags.append(hoja(TOTAL, 'Rutina', f'''<div class="rotulo">Para que las estadísticas sirvan</div><h2>LA RUTINA DEL PANEL.</h2>
<ul class="rutina">{''.join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in RUTINA)}</ul>
<div class="nota ojo" style="margin-top:16px"><span><b>Importante.</b> Las ventas, el ticket promedio y la conversión dependen de que cada pedido tenga su <b>estado</b> y su <b>monto</b> cargados. Un pedido que queda en “Nuevo” o sin monto no cuenta como venta.</span></div>
<div class="nota" style="margin-top:10px"><span><b>Seguridad.</b> No compartan la contraseña de la cuenta administradora: cada persona que use el panel tiene que tener su propia cuenta habilitada. Si alguien deja de trabajar en Masherr, se le saca el permiso.</span></div>
<p class="ayuda" style="margin-top:14px">Las capturas de este tutorial usan datos de ejemplo inventados; en el panel real van a ver los pedidos y clientes de Masherr.</p>'''))

CSS = (AQUI / 'estilo.css').read_text() + '''
.dos-col { display: grid; grid-template-columns: 1fr 300px; gap: 20px; align-items: start; margin-top: 6px; }
.pasos-t { list-style: none; counter-reset: p; }
.pasos-t li { counter-increment: p; position: relative; padding: 0 0 12px 38px; font-size: 16px; line-height: 1.45; }
.pasos-t li::before { content: counter(p); position: absolute; left: 0; top: 0; width: 26px; height: 26px; border-radius: 50%;
  background: var(--azul); color: #fff; font-family: "Cond"; font-size: 14px; display: flex; align-items: center; justify-content: center; }
.pasos-t b { color: var(--negro); }
figure { margin: 0; }
figure img { width: 100%; border: 6px solid var(--negro); border-radius: 22px; display: block; box-shadow: 0 6px 18px rgba(8,9,11,.18); }
figcaption { font-size: 12px; color: #5A6072; text-align: center; margin-top: 6px; }
.rutina { list-style: none; border-top: 2px solid var(--negro); }
.rutina li { padding: 12px 0; border-bottom: 1px solid var(--linea); display: grid; grid-template-columns: 190px 1fr; gap: 12px; }
.rutina b { font-family: "Cond"; font-size: 18px; color: var(--azul); }
.rutina span { font-size: 16px; line-height: 1.4; }
.nota.ojo { border-left-color: #B42318; background: #FDECEA; }
'''
(AQUI / 'tutorial_admin.html').write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Masherr · Tutorial del panel</title><style>{CSS}</style></head><body>{"".join(pags)}</body></html>')
print(TOTAL, 'páginas')
