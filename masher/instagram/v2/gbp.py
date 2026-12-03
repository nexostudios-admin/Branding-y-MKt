"""Imágenes 1200x900 para las publicaciones de la ficha de Google (Perfil de Empresa). Uso: python3 gbp.py && node exportar_gbp.js"""
from mes import AQUI, CSS, P, r, LAZ, LBL, WA, WEB, STAR, rafaga, marcas
CSS2 = CSS + '.gbp{width:1200px;height:900px}'
def g(fondo, rot, titulo, sub, prods, chip, calado='', tam=80):
    osc = fondo in ('az', 'ne')
    c1 = 'var(--ce)' if osc else 'var(--az)'
    imgs = ''.join(f'<img class="prod" src="{r(P[p])}" style="--rot:{a}deg;left:{x}px;top:{y}px;width:{w}px" alt="">' for p, x, y, w, a in prods)
    return f'''<section class="gbp {fondo}">{marcas()}
{rafaga(560, 90, 640, 720, n=12, color='var(--az)' if fondo == 'ne' else ('rgba(255,255,255,.09)' if osc else 'var(--gr2)'), delay=0)}
{f'<div class="abs calado" style="right:30px;top:60px;font-size:560px;color:{"rgba(154,174,255,.32)" if osc else "var(--gr2)"}">{calado}</div>' if calado else ''}
<img class="abs" src="{LBL if osc else LAZ}" style="left:80px;top:80px;height:64px" alt="Masherr">
{imgs}
<div class="abs" style="left:80px;top:250px;width:560px"><div class="rot" style="color:{c1}">{rot}</div>
<div class="C" style="font-size:{tam}px;line-height:1;margin-top:22px">{titulo}</div>
<p style="font-size:28px;line-height:1.42;margin-top:22px;color:{'#C9CDDA' if osc else 'var(--tx)'}">{sub}</p></div>
<div class="abs" style="left:80px;bottom:80px"><span class="chip {'wa' if 'WhatsApp' in chip else ('blanco' if osc else 'azul')}" style="font-size:30px">{WA if 'WhatsApp' in chip else WEB}{chip}</span></div>
<div class="abs C" style="right:80px;bottom:92px;font-size:22px;letter-spacing:.18em;color:{c1}">VILLA LYNCH · SAN MARTÍN</div>
</section>'''
P.update({'m18combo': 'combo-taladro-atornillador-impacto-18v-milwaukee-2691-259a-ofeff60a', 'fis_sb': 'anclaje-quimico-fis-sb-of4a7dd7',
  'stanley150': 'juego-de-herramientas-mecanicas-150pzas-r99150stanley-1xp7e-0', 'sx8': 'tarugo-fischer-universal-sx-8-of2c3ed0',
  'sensitiva': 'sierra-sensitiva-2200w-14-nemes062200nebraska-1s1wb-0', 'impacto': 'llave-de-impacto-m18-fuel-de-1-2-milwaukee-2962-20-color-rojo-of7e113c',
  'torre': 'torre-reflector-led-milwaukee-dual-m18-2131-20-s-bat-s-carga-rojo-blanco-frio-of596d91', 'fwa': 'bulon-de-expansion-fwa-10-x-95-of2b30ca'})
# Set permanente para la ficha de Google (sin fechas): se sube completo y se va rotando en publicaciones.
GBP = [
 ('01 - Ferreteria industrial', g('ne', 'Ferretería industrial · Villa Lynch', 'Herramientas,<br>máquinas e<br>insumos.', 'Para industria, talleres, obra y hogar. Más de 450 productos de las mejores marcas y asesoramiento técnico.', [('kit', 640, 170, 470, -6), ('sold160', 900, 450, 230, 8)], 'masherrferreteria.com.ar', tam=74)),
 ('02 - Empresas todo el pais', g('az', 'Empresas e industria', 'Presupuestos<br>con envío a toda<br>la Argentina.', 'Mandanos tu lista, planilla o pliego y te cotizamos el pedido completo.', [('packout', 820, 170, 290, 6), ('stanley150', 720, 480, 280, -8)], 'masherrferreteria.com.ar', tam=62)),
 ('03 - Proveedores del Estado', g('ne', 'Sector público', 'Proveedores<br>del Estado.', 'Nación y Provincia de Buenos Aires. Compras directas, contrataciones y licitaciones según pliego.', [], 'masherrferreteria.com.ar', '✓', tam=78)),
 ('04 - Consumibles', g('gr', 'Consumibles e insumos', 'Que tu planta<br>no se frene.', 'Electrodos, alambres, discos y piedras, bulonería, cianoacrilatos, siliconas y selladores. Pedidos por cantidad.', [('corte', 640, 170, 300, -10), ('flap40', 920, 200, 210, 10), ('fis_sb', 700, 430, 200, -6), ('sx8', 940, 460, 90, 12), ('fwa', 1040, 430, 70, -8)], 'masherrferreteria.com.ar', tam=66)),
 ('05 - Compra online', g('bl', 'Comprá online', 'Armá el pedido.<br>Retiralo<br>en el local.', 'Elegí en la web, mandalo por WhatsApp y te confirmamos stock, precio y retiro.', [('kit', 650, 200, 500, -6)], 'masherrferreteria.com.ar', tam=66)),
 ('06 - Clientes', g('az', 'Clientes', '+68 empresas<br>confían en<br>nosotros.', 'Industrias, constructoras, comercios y organismos públicos de San Martín y alrededores.', [], 'masherrferreteria.com.ar', '+', tam=68)),
 ('07 - Milwaukee M18', g('ne', 'Inalámbricas Milwaukee', 'Una batería<br>para todo.', 'Taladros, llaves de impacto, iluminación de obra y sistema Packout.', [('m18combo', 640, 170, 380, -6), ('impacto', 960, 380, 200, 8), ('torre', 1050, 130, 90, 0)], 'Consultá por WhatsApp')),
 ('08 - Fijaciones Fischer', g('bl', 'Fijaciones Fischer', 'Anclajes para<br>cada pared.', 'Tarugos, bulones de expansión, anclajes químicos y tornillos para hormigón.', [('fis_sb', 660, 180, 300, -8), ('sx8', 960, 230, 120, 10), ('fwa', 1060, 260, 90, -6)], 'Consultá por WhatsApp', tam=70)),
 ('09 - Taller y mantenimiento', g('gr', 'Equipá tu taller', 'Máquinas para<br>trabajar en serio.', 'Sierras sensitivas, amoladoras, soldadoras y compresores para talleres y mantenimiento.', [('sensitiva', 640, 200, 440, -4), ('amo180', 700, 520, 340, 6)], 'Consultá por WhatsApp', tam=66)),
 ('10 - Soldadoras', g('ne', 'Soldadura', 'Soldadoras<br>inverter.', 'Para arreglos en casa, herrería y uso intensivo en el taller. Máscaras fotosensibles.', [('sold140', 640, 210, 260, -8), ('sold190', 880, 230, 270, 6), ('mascara', 770, 470, 220, -10)], 'Consultá por WhatsApp')),
 ('11 - Comunidad', g('az', 'Comunidad Masherr', 'Descuentos.<br>Promos.<br>Rifas.', 'Sumate gratis a nuestro grupo de WhatsApp y enterate antes que nadie.', [], 'Unite por WhatsApp', '%')),
 ('12 - Resenas', g('ne', 'Gracias', '4,7 ★<br>en Google.', '131 clientes nos dejaron su opinión. ¿Te atendimos bien? Contalo en Google.', [], 'masherrferreteria.com.ar', '★')),
]
if __name__ == '__main__':
    import json
    import shutil
    d = AQUI / 'gbp'; shutil.rmtree(d, ignore_errors=True); d.mkdir(exist_ok=True)
    for n, h in GBP:
        (d / f'{n}.html').write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><style>{CSS2}</style></head><body>{h}</body></html>')
    print(len(GBP))
