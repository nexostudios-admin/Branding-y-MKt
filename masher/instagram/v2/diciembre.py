"""Masherr · Instagram · carruseles del miércoles 9 al martes 22 de diciembre de 2026.

Un carrusel por día. Las portadas rotan de fondo (blanco → gris → azul → negro) para que el feed no quede igual.
Sin precios. Sin año de fundación.

Uso: python3 diciembre.py && node exportar_v2.js --manifiesto manifiesto_dic.json --salida salida_dic --sin-pdf
"""
import json, datetime
from mes import *  # noqa: F401,F403
from mes import AQUI, P, r, LAZ, LBL, WA, WEB, CSS, rafaga, marcas, barras, ct, cpaso, cduo, h_compartir, h_compartir_texto, DIAS

P.update({'m18combo': 'combo-taladro-atornillador-impacto-18v-milwaukee-2691-259a-ofeff60a', 'fis_sb': 'anclaje-quimico-fis-sb-of4a7dd7',
  'stanley150': 'juego-de-herramientas-mecanicas-150pzas-r99150stanley-1xp7e-0', 'sx8': 'tarugo-fischer-universal-sx-8-of2c3ed0',
  'sensitiva': 'sierra-sensitiva-2200w-14-nemes062200nebraska-1s1wb-0', 'impacto': 'llave-de-impacto-m18-fuel-de-1-2-milwaukee-2962-20-color-rojo-of7e113c',
  'torre': 'torre-reflector-led-milwaukee-dual-m18-2131-20-s-bat-s-carga-rojo-blanco-frio-of596d91', 'fwa': 'bulon-de-expansion-fwa-10-x-95-of2b30ca',
  'org_packout': 'caja-organizador-herramientas-packout-milwaukee-48-22-8430-color-rojo-of44ae2a',
  'pinzas_comp': 'set-de-pinzas-y-alicate-3pzas-accion-compuesta-epls2351-emtop-226ro-0',
  'pinzas_ind': 'set-de-pinzas-y-alicate-3pzas-industrial-epls0321-emtop-fcyep-0',
  'sds': 'broca-sds-plus-10-x-160mm-p100-160venturo-aliafor-18vdd-0',
  'broca_diam': 'broca-diamantada-8mm-para-mandril-uso-en-seco-bdas-8aliafor-1fc3x-0',
  'bahco': 'pinza-pico-de-loro-poligrip-8224-ip-bahco-1jc3h-0'})
for k, v in P.items():
    if not (AQUI / 'recortes' / f'{v}.png').exists():
        raise SystemExit(f'Falta recorte: {k} → {v}')

OSC = ('az', 'ne')

# ====================================================================== PORTADA Y CIERRE CON FONDO VARIABLE
def portada(T, fondo, titulo, sub, prods, tam=104, rotulo='Consejo de ferretero', tag='GUÍA', calado=''):
    """Portada del carrusel en blanco (bl), gris (gr), azul (az) o negro (ne)."""
    o = fondo in OSC
    acento = 'var(--ce)' if o else 'var(--az)'
    raf = {'bl': 'var(--gr)', 'gr': '#fff', 'az': 'var(--az2)', 'ne': 'var(--az)'}[fondo]
    cal = {'bl': 'var(--gr2)', 'gr': '#D3D8E4', 'az': 'rgba(154,174,255,.32)', 'ne': 'rgba(154,174,255,.32)'}[fondo]
    imgs = ''.join(f'<img class="prod" src="{r(P[p])}" style="--rot:{a}deg;left:{x}px;top:{y}px;width:{w}px" alt="">' for p, x, y, w, a in prods)
    franja = '' if o else f'<div class="abs" style="left:0;top:0;width:22px;height:1350px;background:var(--az)"></div>'
    return f'''<section class="post {fondo}">{marcas()}{franja}
{rafaga(380, 210, 700, 760, n=12, color=raf, delay=0)}
{f'<div class="abs calado" style="right:-20px;top:120px;font-size:520px;color:{cal};-webkit-text-stroke-width:5px">{calado}</div>' if calado else ''}
<div class="meta"><img src="{LBL if o else LAZ}" alt="Masherr"><span style="color:{acento}">{tag} · 01/{T:02d}</span></div>
{imgs}
<div class="abs" style="left:72px;top:690px"><div class="rot" style="color:{acento}">{rotulo}</div></div>
<div class="abs C" style="left:72px;right:72px;top:750px;font-size:{tam}px;line-height:.98;color:{'#fff' if o else 'var(--az)'}">{titulo}</div>
<p class="abs" style="left:72px;right:240px;top:1110px;font-size:30px;line-height:1.4;color:{'#C9CDDA' if o else 'var(--tx)'}">{sub}</p>
<div class="desliza" style="color:{acento}">DESLIZÁ<b></b></div><div class="pag" style="color:{acento}">01 / {T:02d}</div>
</section>'''

def cierre(T, fondo, titulo, rotulo='¿No sabés cuál?', calado='?', chips=None):
    """Cierre: siempre oscuro (azul o negro), el opuesto a la portada cuando la portada es oscura."""
    f = 'ne' if fondo == 'az' else 'az'
    chips = chips or [f'<span class="chip wa">{WA}WhatsApp 11 3182-6166</span>', f'<span class="chip blanco">{WEB}masherrferreteria.com.ar</span>']
    return f'''<section class="post {f}">{marcas()}
{rafaga(0, 820, 1080, 530, n=10, color='rgba(255,255,255,.09)' if f == 'az' else 'var(--az)', delay=0, origen='left')}
<div class="meta"><img src="{LBL}" alt="Masherr"><span style="color:var(--ce)">{T:02d} / {T:02d}</span></div>
<div class="abs calado" style="right:-30px;top:120px;font-size:520px;color:rgba(154,174,255,.35)">{calado}</div>
<div class="abs" style="left:72px;top:300px"><div class="rot" style="color:var(--ce)">{rotulo}</div></div>
<div class="abs C" style="left:72px;right:72px;top:370px;font-size:100px;line-height:1">{titulo}</div>
<div class="abs" style="left:72px;top:840px;display:flex;flex-direction:column;gap:20px;align-items:flex-start">{''.join(chips)}</div>
<div class="pag" style="color:var(--ce);left:72px;right:auto">CALLE 38 4335 · VILLA LYNCH</div>
</section>'''

def lista(items, osc=False):
    """Lista de ítems con tilde para las placas de texto."""
    c = 'var(--ce)' if osc else 'var(--az)'
    li = ''.join(f'<div style="display:flex;gap:22px;align-items:flex-start"><span class="C" style="color:{c};font-size:38px">✓</span><span>{t}</span></div>' for t in items)
    return f'<div class="abs" style="left:72px;right:90px;top:1000px;display:flex;flex-direction:column;gap:16px;font-size:32px;line-height:1.3;color:{"#C9CDDA" if osc else "var(--tx)"}">{li}</div>'

CHIP_EMP = [f'<span class="chip wa">{WA}WhatsApp 11 3182-6166</span>', f'<span class="chip blanco">{WEB}masherrferreteria.com.ar/empresas</span>']

# ====================================================================== CARRUSELES
def k_consumibles(F='bl'):
    T = 6
    return [portada(T, F, 'Que tu planta<br>no se frene.', 'Consumibles e insumos para industria y talleres, con pedidos por cantidad.',
                    [('corte', 430, 190, 360, -10), ('flap40', 760, 200, 250, 10), ('fis_sb', 560, 400, 190, -6), ('sx8', 830, 470, 90, 14)], 108, 'Consumibles', 'INSUMOS'),
            cpaso(2, T, '01', 'CORTE Y DESBASTE', 'Discos de<br>corte y flap', 'Discos y piedras', 'Corte de acero, desbaste y terminación. Medidas de 115 a 230 mm.', 'corte', -8),
            ct(3, T, '02', 'SOLDADURA', 'Electrodos<br>y alambres.', 'Electrodos para cada material y alambre para MIG. Consultanos por la medida y la cantidad que usa tu taller.', 'gr', rot_txt='Soldadura'),
            cpaso(4, T, '03', 'FIJACIÓN', 'Bulonería y<br>anclajes', 'Fijaciones', 'Tarugos, bulones de expansión, anclajes químicos y bulonería en general.', 'fis_sb', -4),
            ct(5, T, '04', 'PEGADO Y SELLADO', 'Adhesivos y<br>selladores.', 'Cianoacrilatos, siliconas, selladores y lubricantes para mantenimiento.', 'bl', rot_txt='Mantenimiento'),
            cierre(T, F, 'Mandanos tu<br>lista y te<br>cotizamos.', 'Pedidos por cantidad', '+', CHIP_EMP)]

def k_fijaciones(F='gr'):
    T = 5
    return [portada(T, F, '¿Tarugo, bulón<br>o anclaje<br>químico?', 'La fijación correcta depende del material y del peso. Guardá esta guía.',
                    [('fwa', 470, 200, 150, -14), ('fis_sb', 640, 180, 280, 8), ('sx8', 900, 380, 110, 18)], 98, 'Fijaciones', 'GUÍA'),
            cpaso(2, T, '01', 'CARGAS LIVIANAS', 'Ladrillo y<br>hormigón', 'Tarugo universal', 'Cuadros, estantes, cortineros y soportes livianos. Se elige según el diámetro del tornillo.', 'sx8', 14),
            cpaso(3, T, '02', 'CARGAS PESADAS', 'Hormigón<br>macizo', 'Bulón de expansión', 'Estructuras, máquinas, barandas y soportes que llevan peso. Agarre por expansión.', 'fwa', -10),
            cpaso(4, T, '03', 'SIN TENSIÓN', 'Ladrillo hueco<br>y bordes', 'Anclaje químico', 'Para materiales huecos o cerca de bordes: el anclaje no expande, se adhiere.', 'fis_sb', 6),
            cierre(T, F, 'Contanos qué<br>vas a colgar.<br>Te decimos cuál.')]

def k_empresas(F='az'):
    T = 5
    return [portada(T, F, 'Presupuestos<br>con envío a toda<br>la Argentina.', 'Mandanos tu lista, planilla o pliego y te cotizamos el pedido completo.',
                    [('packout', 520, 180, 270, 6), ('stanley150', 760, 300, 300, -8)], 92, 'Empresas', 'EMPRESAS', '→'),
            ct(2, T, '01', 'ENVIANOS', 'Tu lista,<br>como la tengas.', 'Planilla, foto, mail o pliego de licitación. Por WhatsApp o desde la web.', 'bl', rot_txt='Paso 01'),
            ct(3, T, '02', 'COTIZAMOS', 'Todo el pedido<br>en una sola<br>cotización.', 'Herramientas, máquinas, consumibles y elementos de seguridad, con marcas y alternativas.', 'gr', rot_txt='Paso 02'),
            ct(4, T, '03', 'DESPACHAMOS', 'Retiro o envío<br>al país.', 'Retirás en el local de Villa Lynch o lo despachamos por transporte a tu provincia.', 'bl', rot_txt='Paso 03'),
            cierre(T, F, 'Pedí tu<br>presupuesto.', 'Empresas e industria', '→', CHIP_EMP)]

def k_milwaukee(F='ne'):
    T = 5
    return [portada(T, F, 'Una batería<br>M18 para todo<br>el taller.', 'Milwaukee M18: taladro, impacto e iluminación con la misma batería.',
                    [('torre', 440, 170, 120, -4), ('m18combo', 580, 190, 400, -6), ('impacto', 860, 420, 170, 8)], 104, 'Milwaukee', 'M18', '18'),
            cpaso(2, T, '01', 'PERFORAR Y ATORNILLAR', 'Combo<br>taladro +<br>impacto', 'Combo M18', 'Taladro percutor y atornillador de impacto para obra, montaje y mantenimiento.', 'm18combo', -4),
            cpaso(3, T, '02', 'AJUSTE PESADO', 'Llave de<br>impacto 1/2"', 'Llave de impacto M18 FUEL', 'Para bulones grandes, ruedas y mantenimiento industrial.', 'impacto', 6),
            cpaso(4, T, '03', 'ILUMINACIÓN', 'Torre<br>reflectora<br>LED', 'Torre LED M18', 'Iluminación de obra y emergencias, sin cables.', 'torre', 0),
            cierre(T, F, 'Consultá<br>la línea<br>completa.', 'Milwaukee en Masherr', 'M')]

def k_packout(F='bl'):
    T = 5
    return [portada(T, F, 'Packout:<br>se apila,<br>se traba, se va.', 'El sistema modular de Milwaukee para llevar el taller a la obra.',
                    [('packout', 460, 170, 260, -6), ('org_packout', 730, 260, 330, 8)], 100, 'Orden', 'PACKOUT'),
            cpaso(2, T, '01', 'MÓDULOS', 'Carro de<br>3 módulos', 'Carro Packout', 'Con ruedas para mover todo junto, y se separa en cajas.', 'packout', 4),
            cpaso(3, T, '02', 'ORGANIZAR', 'Organizador<br>con tapa', 'Organizador Packout', 'Para tornillería, puntas y repuestos, sin que se mezclen.', 'org_packout', -4),
            ct(4, T, '03', 'COMPATIBLE', 'Arma tu<br>sistema.', 'Cajas, organizadores y bolsos de la línea se traban entre sí. Empezá con uno y sumá.', 'gr', rot_txt='Sistema'),
            cierre(T, F, '¿Qué módulo<br>te falta?', 'Consultanos')]

def k_corte_metal(F='gr'):
    T = 5
    return [portada(T, F, '¿Sensitiva o<br>amoladora?', 'Las dos cortan metal. Cuál conviene depende del corte que hagas todos los días.',
                    [('sensitiva', 430, 170, 480, -4), ('amo180', 700, 440, 330, 10)], 112, 'Corte de metal', 'GUÍA'),
            cpaso(2, T, '01', 'CORTES A ESCUADRA', 'Sierra<br>sensitiva', 'Sensitiva 14"', 'Cortes rectos y repetidos en perfiles, caños y hierros. Ideal para herrería.', 'sensitiva', -2),
            cpaso(3, T, '02', 'CORTES EN LA PIEZA', 'Amoladora<br>angular', 'Amoladora 180 mm', 'Corta y desbasta donde la pieza ya está armada. Más versátil, menos precisa.', 'amo180', 6),
            cpaso(4, T, '03', 'EL DISCO', 'Disco para<br>cada máquina', 'Discos de corte', 'Usá el diámetro y las RPM que indica la máquina. Nunca un disco más grande.', 'corte', -8),
            cierre(T, F, 'Contanos qué<br>vas a cortar.<br>Te asesoramos.')]

def k_estado(F='az'):
    T = 5
    return [portada(T, F, 'Proveedores<br>del Estado.', 'Trabajamos con organismos nacionales y de la Provincia de Buenos Aires.', [], 120, 'Sector público', 'ESTADO', '✓'),
            ct(2, T, '01', 'MODALIDADES', 'Compras y<br>licitaciones.', 'Compras directas, contrataciones y licitaciones según pliego.', 'bl', rot_txt='Cómo trabajamos'),
            ct(3, T, '02', 'COTIZACIÓN', 'Según<br>tu pliego.', 'Respetamos especificaciones, marcas y cantidades. Si algo no está, proponemos equivalentes.', 'gr', rot_txt='Cotización'),
            ct(4, T, '03', 'ENTREGA', 'Entrega<br>coordinada.', 'Retiro en el local o envío a todo el país.', 'bl', rot_txt='Entrega'),
            cierre(T, F, 'Enviá tu<br>pliego.', 'Sector público', '✓', CHIP_EMP)]

def k_seguridad(F='ne'):
    T = 6
    return [portada(T, F, '5 reglas de<br>seguridad en<br>el taller.', 'La herramienta más cara es la que te lastima. Guardá esta lista.',
                    [('mascara', 500, 180, 300, -8), ('amo115', 760, 330, 280, 10)], 100, 'Seguridad', 'TALLER', '!'),
            ct(2, T, '01', 'OJOS', 'Anteojos<br>siempre.', 'Al cortar, amolar, perforar o soldar. Una esquirla alcanza.', 'bl', rot_txt='Regla 01'),
            ct(3, T, '02', 'MANOS', 'Guantes<br>adecuados.', 'De cuero para soldar, anticorte para chapa. Sin guantes con máquinas que giran a mano suelta.', 'gr', rot_txt='Regla 02'),
            ct(4, T, '03', 'OÍDOS', 'Protección<br>auditiva.', 'Amoladoras, sensitivas y rotomartillos superan el ruido que tu oído aguanta sin daño.', 'bl', rot_txt='Regla 03'),
            ct(5, T, '04 · 05', 'MÁQUINA', 'Protector puesto<br>y enchufe afuera.', 'Nunca saques la protección del disco. Y desenchufá siempre para cambiar disco, mecha o cuchilla.', 'gr', rot_txt='Reglas 04 y 05'),
            cierre(T, F, 'Tenemos los<br>elementos de<br>seguridad.', 'Cuidate', '!')]

def k_pinzas(F='bl'):
    T = 5
    return [portada(T, F, '¿Qué pinza<br>uso?', 'Universal, pico de loro o corte: cada una tiene su trabajo.',
                    [('pinzas_ind', 450, 190, 380, -8), ('bahco', 780, 200, 240, 12), ('pinza', 600, 420, 220, -16)], 120, 'Herramientas de mano', 'GUÍA'),
            cpaso(2, T, '01', 'SUJETAR Y CORTAR', 'Universal,<br>punta y corte', 'Set de pinzas y alicate', 'Las tres básicas: sujetar, doblar alambre y cortar cable.', 'pinzas_ind', -6),
            cpaso(3, T, '02', 'TUERCAS Y CAÑOS', 'Pico<br>de loro', 'Pinza regulable', 'Se ajusta a distintas medidas: canillas, sifones y caños.', 'bahco', 14),
            cpaso(4, T, '03', 'MENOS ESFUERZO', 'Acción<br>compuesta', 'Pinzas de acción compuesta', 'Multiplican la fuerza: cortan alambre más duro con menos esfuerzo.', 'pinzas_comp', -6),
            cierre(T, F, 'Vení a<br>probarlas al<br>mostrador.', 'En el local')]

def k_clientes(F='gr'):
    T = 5
    return [portada(T, F, '+68 empresas<br>confían en<br>nosotros.', 'Industrias, constructoras, comercios, colegios y organismos públicos.', [], 104, 'Clientes', 'CLIENTES', '+'),
            ct(2, T, '01', 'INDUSTRIA', 'Plantas e<br>industrias.', 'Mantenimiento, producción y depósitos que necesitan reposición constante.', 'bl', rot_txt='Industria'),
            ct(3, T, '02', 'SERVICIOS', 'Constructoras<br>y servicios.', 'Obras, instalaciones y mantenimiento de edificios.', 'gr', rot_txt='Servicios'),
            ct(4, T, '03', 'INSTITUCIONES', 'Organismos<br>y educación.', 'Municipios, universidades, colegios y entidades profesionales.', 'bl', rot_txt='Instituciones'),
            cierre(T, F, '¿Tu empresa<br>es la próxima?', 'Gracias por elegirnos', '+', CHIP_EMP)]

def k_medicion_laser(F='az'):
    T = 5
    return [portada(T, F, 'Nivel láser,<br>medidor o nivel<br>de burbuja.', 'Tres herramientas para medir y nivelar. Cada una tiene su momento.',
                    [('laser', 470, 190, 280, -8), ('medidor', 780, 200, 180, 10), ('nivel', 520, 470, 480, -4)], 96, 'Medición', 'GUÍA'),
            cpaso(2, T, '01', 'NIVELAR LARGO', 'Nivel<br>láser', 'Nivel láser de líneas', 'Proyecta líneas para cerámicos, durlock, alacenas y cuadros en toda la pared.', 'laser', -6),
            cpaso(3, T, '02', 'MEDIR DISTANCIAS', 'Medidor<br>láser', 'Medidor de 40 metros', 'Medí ambientes sin ayuda: calcula superficie y volumen.', 'medidor', 8),
            cpaso(4, T, '03', 'CONTROLAR', 'Nivel de<br>burbuja', 'Nivel de aluminio', 'Para controlar cada pieza: estantes, marcos y perfiles.', 'nivel', -4),
            cierre(T, F, 'Contanos tu<br>obra. Te<br>asesoramos.')]

def k_cuidado(F='ne'):
    T = 6
    return [portada(T, F, 'Tus máquinas<br>te van a durar<br>el doble.', '5 hábitos simples de mantenimiento para herramientas eléctricas.',
                    [('percutor', 470, 200, 340, -10), ('amo115', 760, 330, 270, 8)], 100, 'Mantenimiento', 'CONSEJOS', '×2'),
            ct(2, T, '01', 'LIMPIEZA', 'Soplá las<br>rejillas.', 'El polvo tapa la ventilación y recalienta el motor. Limpialas después de cada uso.', 'bl', rot_txt='Hábito 01'),
            ct(3, T, '02', 'ESCOBILLAS', 'Revisá las<br>escobillas.', 'Si la máquina chispea o pierde fuerza, puede que estén gastadas. Se cambian y sigue como nueva.', 'gr', rot_txt='Hábito 02'),
            ct(4, T, '03', 'BATERÍAS', 'Cuidá las<br>baterías.', 'No las dejes descargadas mucho tiempo ni al sol. Guardalas con algo de carga.', 'bl', rot_txt='Hábito 03'),
            ct(5, T, '04 · 05', 'USO', 'Accesorio<br>correcto y<br>sin forzar.', 'Mecha o disco afilado para cada material. Si tenés que empujar, algo no está bien.', 'gr', rot_txt='Hábitos 04 y 05'),
            cierre(T, F, '¿Tu máquina<br>anda rara?<br>Consultanos.', 'Te asesoramos')]

def k_regalos(F='bl'):
    T = 6
    return [portada(T, F, 'Regalos para<br>el que arregla<br>todo.', 'Ideas de Navidad para regalar algo que se usa todo el año.',
                    [('kit', 440, 180, 420, -6), ('stanley150', 790, 230, 250, 10), ('medidor', 640, 440, 140, -12)], 104, 'Navidad', 'REGALOS', '★'),
            cpaso(2, T, '01', 'PARA EMPEZAR', 'Kit de<br>máquinas', 'Kit percutor, atornillador y amoladora', 'Tres máquinas para la casa y el taller, en un solo regalo.', 'kit', -4),
            cpaso(3, T, '02', 'PARA EL AUTO', 'Juego de<br>herramientas', 'Juego mecánico de 150 piezas', 'Tubos, llaves y puntas en un maletín.', 'stanley150', 4),
            cpaso(4, T, '03', 'PARA LA OBRA', 'Medidor<br>láser', 'Medidor de 40 metros', 'Chico, práctico y siempre útil.', 'medidor', 8),
            cpaso(5, T, '04', 'PARA ORDENAR', 'Caja de<br>herramientas', 'Caja plástica de 19"', 'Para que cada cosa tenga su lugar.', 'caja_stanley', -6),
            cierre(T, F, '¿No sabés qué<br>regalar? Te<br>ayudamos.', 'Navidad en Masherr', '★')]

def k_pedido_whatsapp(F='gr'):
    T = 5
    return [portada(T, F, 'Pedí por<br>WhatsApp en<br>1 minuto.', '3 datos que nos ayudan a responderte más rápido.', [], 112, 'Pedidos', 'WHATSAPP', '1′'),
            ct(2, T, '01', 'FOTO', 'Mandá una<br>foto.', 'De la pieza, la etiqueta o la máquina. Vale más que mil descripciones.', 'bl'),
            ct(3, T, '02', 'MEDIDA', 'Decinos la<br>medida.', 'Diámetro, largo, rosca o potencia. Si no la sabés, medila con la cinta y mandá la foto.', 'gr'),
            ct(4, T, '03', 'USO', 'Contanos<br>para qué es.', 'Qué material, cada cuánto y si es para casa o trabajo. Así te ofrecemos lo justo.', 'bl'),
            cierre(T, F, 'Escribinos.<br>Te respondemos<br>enseguida.', 'WhatsApp', '✓')]

# ====================================================================== CALENDARIO (portadas rotando blanco → gris → azul → negro)
ORDEN = ['bl', 'gr', 'az', 'ne']
NOMBRE_FONDO = {'bl': 'blanco', 'gr': 'gris', 'az': 'azul', 'ne': 'negro'}
# (nombre, función, compartir: (título historia, producto|None, giro o símbolo), copy)
PLAN = [
 ('Consumibles para tu planta', k_consumibles, (['Que tu planta', 'no se frene.'], 'corte', -10),
  '¿Tu planta o taller no puede frenar? 🏭\nEn Masherr tenemos consumibles e insumos para reponer todo el mes:\n🔩 Discos de corte, flap y piedras\n⚡ Electrodos y alambres para soldar\n🔧 Bulonería, tarugos y anclajes\n🧴 Cianoacrilatos, siliconas y selladores\nMandanos tu lista por WhatsApp y te cotizamos el pedido completo.\n#consumibles #insumosindustriales #ferreteriaindustrial #sanmartin #villalynch #masherr'),
 ('Tarugo bulon o anclaje quimico', k_fijaciones, (['¿Tarugo o', 'anclaje?'], 'fis_sb', 6),
  '¿Tarugo, bulón de expansión o anclaje químico? 🤔\nLa fijación correcta depende del material de la pared y del peso que vas a colgar.\nDeslizá y guardá esta guía 👉\n¿Dudas? Traenos una foto de la pared y te decimos cuál.\n#fijaciones #fischer #tarugos #bricolaje #ferreteria #villalynch #masherr'),
 ('Presupuestos para empresas', k_empresas, (['Presupuestos', 'para empresas.'], None, '→'),
  '¿Comprás para tu empresa? 🏢\nMandanos tu lista, planilla o pliego y te armamos una sola cotización con todo el pedido.\n📦 Retiro en Villa Lynch o envío a toda la Argentina.\nPedí tu presupuesto en masherrferreteria.com.ar/empresas o por WhatsApp.\n#empresas #industria #presupuestos #ferreteriaindustrial #masherr'),
 ('Milwaukee M18', k_milwaukee, (['Una batería', 'para todo.'], 'm18combo', -6),
  'Una batería M18 para todo el taller 🔋\nTaladro, llave de impacto e iluminación de obra Milwaukee con el mismo sistema de baterías.\nConsultá la línea completa en el local o por WhatsApp.\n#milwaukee #m18 #herramientasinalambricas #taller #ferreteria #masherr'),
 ('Packout Milwaukee', k_packout, (['Packout:', 'todo en orden.'], 'org_packout', 6),
  'Packout: se apila, se traba y se va con vos 🧰\nEl sistema modular de Milwaukee para llevar el taller a la obra. Empezá con un módulo y sumá.\n#packout #milwaukee #orden #taller #herramientas #masherr'),
 ('Sensitiva o amoladora', k_corte_metal, (['¿Sensitiva o', 'amoladora?'], 'sensitiva', -4),
  '¿Sensitiva o amoladora? ⚙️\nLas dos cortan metal, pero no hacen el mismo trabajo. Deslizá y elegí la tuya 👉\nY siempre: el disco correcto para cada máquina.\n#herreria #corte #amoladora #sensitiva #taller #ferreteria #masherr'),
 ('Proveedores del Estado', k_estado, (['Proveedores', 'del Estado.'], None, '✓'),
  'Somos proveedores del Estado nacional y de la Provincia de Buenos Aires ✅\nCompras directas, contrataciones y licitaciones: cotizamos según pliego y coordinamos la entrega.\nEnvianos tu pliego por WhatsApp o desde masherrferreteria.com.ar/empresas.\n#proveedoresdelestado #licitaciones #sectorpublico #ferreteriaindustrial #masherr'),
 ('Seguridad en el taller', k_seguridad, (['5 reglas de', 'seguridad.'], 'mascara', -8),
  '5 reglas de seguridad en el taller ⚠️\nLa herramienta más cara es la que te lastima. Guardá esta lista y compartila con tu equipo.\nTenemos anteojos, guantes, protectores auditivos y máscaras para soldar.\n#seguridad #taller #epp #herreria #ferreteria #masherr'),
 ('Que pinza uso', k_pinzas, (['¿Qué pinza', 'uso?'], 'bahco', 12),
  '¿Qué pinza uso? 🔧\nUniversal, pico de loro o acción compuesta: cada una tiene su trabajo. Deslizá 👉\nVení a probarlas al mostrador.\n#herramientasdemano #pinzas #bahco #bricolaje #ferreteria #villalynch #masherr'),
 ('Clientes que confian', k_clientes, (['+68 empresas', 'confían.'], None, '+'),
  'Más de 68 empresas confían en Masherr 🤝\nIndustrias, constructoras, comercios, colegios y organismos públicos nos eligen para equipar sus equipos de trabajo.\nGracias a cada uno. ¿Tu empresa es la próxima?\n#clientes #empresas #industria #sanmartin #masherr'),
 ('Medicion laser', k_medicion_laser, (['Medí y', 'nivelá bien.'], 'medidor', 8),
  'Nivel láser, medidor láser o nivel de burbuja 📏\nTres herramientas para medir y nivelar. Deslizá y mirá cuál necesitás para tu obra 👉\n#nivellaser #medicion #obra #construccion #ferreteria #masherr'),
 ('Cuida tus maquinas', k_cuidado, (['Tus máquinas', 'duran el doble.'], 'percutor', -10),
  '5 hábitos para que tus máquinas duren el doble 🛠️\nLimpieza, escobillas, baterías y el accesorio correcto. Guardá este carrusel 👉\n¿Tu máquina anda rara? Traela y te asesoramos.\n#mantenimiento #herramientaselectricas #taller #consejos #masherr'),
 ('Regalos de Navidad', k_regalos, (['Regalos para', 'el que arregla', 'todo.'], 'kit', -6),
  'Regalos para el que arregla todo 🎁\nIdeas de Navidad para regalar algo que se usa todo el año: kits de máquinas, juegos de herramientas, medidores y cajas.\n¿No sabés qué elegir? Escribinos y te ayudamos.\n#regalosdenavidad #navidad #herramientas #regalos #villalynch #masherr'),
 ('Pedi por WhatsApp', k_pedido_whatsapp, (['Pedí por', 'WhatsApp.'], None, '✓'),
  'Pedí por WhatsApp en 1 minuto 💬\nMandanos foto, medida y para qué lo usás: así te respondemos más rápido y con lo justo.\n📲 11 3182-6166\n#whatsapp #pedidos #ferreteria #sanmartin #villalynch #masherr'),
]

def compartir(D, datos):
    titulo, prod, extra = datos
    if prod:
        return h_compartir(*D, titulo, prod, extra, 680, 990, 'Nuevo carrusel')
    return h_compartir_texto(*D, titulo, 'Nuevo carrusel', extra, 'az')

MESES = {12: 'DICIEMBRE'}
CAL = []
for k, (nom, fun, comp, copy) in enumerate(PLAN):
    f = datetime.date(2026, 12, 9) + datetime.timedelta(days=k)
    dn = DIAS[f.weekday()]
    D = (dn, f'{f.day:02d}.12')
    hora = '11.00' if f.weekday() == 6 else '11.30' if f.weekday() == 5 else '13.00'
    fondo = ORDEN[k % 4]
    piezas = [('historia', f'Compartir carrusel {hora[:2]}.{int(hora[3:]) + 5:02d}', compartir(D, comp))]
    piezas += [('carrusel', f'Carrusel {hora} - {nom}/{i:02d}', s) for i, s in enumerate(fun(fondo), 1)]
    CAL.append({'fecha': f.isoformat(), 'dia': dn, 'n': f.day, 'carpeta': f'{f.day:02d} - {dn.title()} {f.day}',
                'nombre': nom, 'hora': hora, 'fondo': fondo, 'copy': copy, 'piezas': piezas})

if __name__ == '__main__':
    man = []
    for d in CAL:
        base = AQUI / d['fecha']; base.mkdir(exist_ok=True)
        for tipo, nombre, html in d['piezas']:
            archivo = f"{tipo}__{nombre.replace('/', '__').replace(' ', '_')}.html"
            (base / archivo).write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS}</style></head><body>{html}</body></html>')
            man.append({'dia': d['fecha'], 'carpeta': d['carpeta'], 'tipo': tipo, 'nombre': nombre, 'html': f"{d['fecha']}/{archivo}"})
    (AQUI / 'manifiesto_dic.json').write_text(json.dumps(man, ensure_ascii=False, indent=1))
    # copys
    out = ['MASHERR · CARRUSELES DEL 9 AL 22 DE DICIEMBRE', '=' * 50,
           'Un carrusel por día. Portadas rotando blanco → gris → azul → negro.',
           'Horario: lunes a viernes 13:00 · sábado 11:30 · domingo 11:00.',
           'A los 5 minutos: subir la historia "Compartir carrusel" de la carpeta y compartir el carrusel encima del recuadro.', '']
    for d in CAL:
        out += ['=' * 50, f"{d['dia']} {d['n']} DE DICIEMBRE · {d['hora'].replace('.', ':')} · portada {NOMBRE_FONDO[d['fondo']]}",
                f"CARRUSEL · {d['nombre']}", '-' * 50, d['copy'], '']
    (AQUI / 'COPYS_DICIEMBRE.txt').write_text('\n'.join(out))
    from collections import Counter
    print(len(man), 'piezas', Counter(m['tipo'] for m in man))
