"""Placas de Masherr para productos sin foto: una por tipo de producto (lo que dice el nombre).
Uso: python3 planilla/placas.py  → genera sitio/img/productos/placa-<tipo>-*.webp y las asigna en planilla/fotos_oficiales.json
Solo para productos que todavía no tienen foto. Cuando tengan foto real (planilla "Fotos nuevas"), la foto reemplaza a la placa."""
import csv, json, sys, re
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
AQUI = Path(__file__).parent; WEB = AQUI.parent
sys.path.insert(0, str(AQUI)); from planilla import norm, slugify
FB = str(WEB.parent / 'catalogo' / 'fonts' / 'DejaVuSansCondensed-Bold.ttf')
AZ, AZ2, CEL = (23, 37, 107), (36, 52, 135), (154, 174, 255)
# (palabra clave en el nombre, texto de la placa) — gana la primera que coincide
TIPOS = [('pistola de calor','PISTOLAS DE CALOR'),('encolad','ENCOLADORAS'),('pistola encolar','ENCOLADORAS'),('pistola pintar','PISTOLAS DE PINTAR'),('pistola para pintar','PISTOLAS DE PINTAR'),
 ('pistola de pintar','PISTOLAS DE PINTAR'),('equipo p pintar','EQUIPOS DE PINTAR'),('equipo pintar','EQUIPOS DE PINTAR'),('pistola aplicadora','APLICADORES'),('pistola para aplicar','APLICADORES'),
 ('adaptador pistola','APLICADORES'),('criquet tensor','AMARRE DE CARGA'),('pico loro','PINZAS'),('crique botella','CRIQUES'),('crique hidraulico','CRIQUES'),('crique carrito','CRIQUES'),
 ('cinta metrica','CINTAS MÉTRICAS'),('cintas metricas','CINTAS MÉTRICAS'),('cinta de senalizacion','SEÑALIZACIÓN'),('reflectiva','SEÑALIZACIÓN'),('antideslizante','CINTAS'),
 ('centro p acopl','ACOPLAMIENTOS'),('cortacesped','CORTACÉSPEDES'),('cortadora cesped','CORTACÉSPEDES'),('lustradora','LUSTRADORAS'),('portapuntas','ACCESORIOS'),
 ('adaptador','ACCESORIOS'),('film','EMBALAJE'),('cojinete','MACHOS Y TERRAJAS'),('llave','LLAVES'),('manija','MANIJAS'),
 ('desmalezadora','DESMALEZADORAS'),('lustralijadora','LIJADORAS'),('lijadora','LIJADORAS'),('rotomartillo','ROTOMARTILLOS'),('martillo demoledor','MARTILLOS DEMOLEDORES'),
 ('amoladora','AMOLADORAS'),('atornillador','ATORNILLADORES'),('taladro','TALADROS'),('soldadora','SOLDADORAS'),('electrodo','ELECTRODOS'),('alambre','ALAMBRES'),
 ('compresor','COMPRESORES'),('grupo electrogeno','GRUPOS ELECTRÓGENOS'),('grupo elect','GRUPOS ELECTRÓGENOS'),('generador','GENERADORES'),('hidrolavadora','HIDROLAVADORAS'),
 ('aspiradora','ASPIRADORAS'),('bomba','BOMBAS'),('fresadora','FRESADORAS'),('sierra','SIERRAS'),('hoja','HOJAS DE SIERRA'),('serrucho','SERRUCHOS'),('disco','DISCOS'),
 ('mecha','MECHAS'),('broca','MECHAS'),('macho','MACHOS Y TERRAJAS'),('fresa','FRESAS'),('roloc','DISCOS ROLOC'),('bateria','BATERÍAS'),('cargador','CARGADORES'),
 ('guante','GUANTES'),('casco','CASCOS'),('antiparra','PROTECCIÓN OCULAR'),('anteojo','PROTECCIÓN OCULAR'),('mascarilla','PROTECCIÓN RESPIRATORIA'),('respirador','PROTECCIÓN RESPIRATORIA'),
 ('auricular','PROTECCIÓN AUDITIVA'),('tapon','PROTECCIÓN AUDITIVA'),('protector auditivo','PROTECCIÓN AUDITIVA'),('mentonera','PROTECCIÓN FACIAL'),('careta','PROTECCIÓN FACIAL'),('protector','PROTECCIÓN'),
 ('zapato','CALZADO DE SEGURIDAD'),('zapatilla','CALZADO DE SEGURIDAD'),('botin','CALZADO DE SEGURIDAD'),('bota','CALZADO DE SEGURIDAD'),('arnes','ARNESES'),('faja','FAJAS'),
 ('pantalon','ROPA DE TRABAJO'),('camisa','ROPA DE TRABAJO'),('campera','ROPA DE TRABAJO'),('mameluco','ROPA DE TRABAJO'),('chaleco','ROPA DE TRABAJO'),('capa','ROPA DE LLUVIA'),
 ('traje','ROPA DE TRABAJO'),('gorro','ROPA PARA SOLDADOR'),('polaina','ROPA PARA SOLDADOR'),('manga','ROPA PARA SOLDADOR'),('delantal','ROPA PARA SOLDADOR'),
 ('candado','CANDADOS'),('cerradura','CERRADURAS'),('cerrojo','CERROJOS'),('rueda','RUEDAS'),('escalera','ESCALERAS'),('manguera','MANGUERAS'),('rodamiento','RODAMIENTOS'),
 ('reten','RETENES'),('acoplamiento','ACOPLAMIENTOS'),('cadena','CADENAS'),('correa','CORREAS'),('mosqueton','MOSQUETONES'),('caballete','CABALLETES'),
 ('bocallave','BOCALLAVES'),('llave','LLAVES'),('pinza','PINZAS'),('alicate','ALICATES'),('tenaza','TENAZAS'),('destor','DESTORNILLADORES'),('martillo','MARTILLOS'),('maza','MAZAS'),
 ('masa','MAZAS'),('formon','FORMONES'),('cortafierro','CORTAFIERROS'),('barreta','BARRETAS'),('pala','PALAS'),('machete','MACHETES'),('grinfa','GRIFAS'),('pistola','PISTOLAS'),
 ('juego','JUEGOS DE HERRAMIENTAS'),('set','JUEGOS DE HERRAMIENTAS'),('kit','JUEGOS DE HERRAMIENTAS'),('combo','COMBOS'),('maletin','MALETINES'),('bolso','BOLSOS'),('carro','CARROS'),
 ('caja','CAJAS'),('manija','MANIJAS'),('mango','MANGOS'),('tuerca','TUERCAS'),('arandela','ARANDELAS'),('bulon','BULONES'),('tornillo','TORNILLOS'),('torn','TORNILLOS'),
 ('fastix','SELLADORES'),('sellador','SELLADORES'),('silicona','SILICONAS'),('poxipol','ADHESIVOS'),('poxiran','ADHESIVOS'),('gotita','ADHESIVOS'),('ciano','ADHESIVOS'),
 ('adhesivo','ADHESIVOS'),('cola','ADHESIVOS'),('lubricante','LUBRICANTES'),('wd','LUBRICANTES'),('aceite','LUBRICANTES'),('aerosol','AEROSOLES'),('estano','SOLDADURA BLANDA'),
 ('cinta','CINTAS'),('rollo','ROLLOS'),('trapo','LIMPIEZA'),('absorvente','LIMPIEZA'),('malla','MALLAS'),('valvula','VÁLVULAS'),('termo','TERMOS'),('cono','SEÑALIZACIÓN'),
 ('carton','EMBALAJE'),('luz','ILUMINACIÓN'),('linterna','ILUMINACIÓN'),('centro','CENTROS DE TRABAJO'),('equipo','EQUIPOS'),('herramienta','HERRAMIENTAS')]
CAT_TXT = {'Seguridad industrial': 'SEGURIDAD INDUSTRIAL', 'Ferretería industrial': 'FERRETERÍA', 'Fijaciones y bulonería': 'FIJACIONES', 'Herramientas manuales': 'HERRAMIENTAS',
           'Herramientas eléctricas': 'HERRAMIENTAS ELÉCTRICAS', 'Inalámbricas a batería': 'INALÁMBRICAS', 'Soldadura y compresores': 'MÁQUINAS', 'Discos, brocas y puntas': 'ACCESORIOS',
           'Adhesivos y selladores': 'ADHESIVOS', 'Agua, limpieza y jardín': 'JARDÍN Y LIMPIEZA', 'Cajas y almacenamiento': 'ALMACENAMIENTO', 'Medición y nivelación': 'MEDICIÓN'}
def tipo(nombre, cat):
    n = ' ' + norm(nombre) + ' '
    for k, t in TIPOS:
        if re.search(r'\b' + re.escape(k), n): return t
    return CAT_TXT.get(cat, 'MASHERR')
def placa(texto, sz):
    im = Image.new('RGB', (sz, sz), AZ); d = ImageDraw.Draw(im); k = sz / 1024
    for y, w in [(90, 560), (140, 420), (190, 640), (240, 340), (290, 500), (340, 260)]:
        d.rectangle([sz - w * k, y * k, sz, (y + 22) * k], fill=AZ2)
    pal = texto.split(' '); lineas = []
    for p in pal:  # máximo ~12 caracteres por línea
        if lineas and len(lineas[-1]) + 1 + len(p) <= 12: lineas[-1] += ' ' + p
        else: lineas.append(p)
    size = int(150 * k); f = ImageFont.truetype(FB, size)
    while max(d.textlength(l, font=f) for l in lineas) > sz - 140 * k: size -= 6; f = ImageFont.truetype(FB, size)
    h = size * 1.08 * len(lineas); y0 = sz * 0.58 - h / 2
    for i, l in enumerate(lineas): d.text((70 * k, y0 + i * size * 1.08), l, font=f, fill='white')
    d.text((72 * k, y0 - 70 * k), 'MASHERR', font=ImageFont.truetype(FB, int(38 * k)), fill=CEL)
    d.rectangle([72 * k, y0 + h + 30 * k, 180 * k, y0 + h + 40 * k], fill=CEL)
    return im
if __name__ == '__main__':
    mapa = json.load(open(AQUI / 'fotos_oficiales.json'))
    filas = list(csv.DictReader(open(AQUI / 'catalogo_ampliado.csv', encoding='utf-8')))
    hechas, n, conteo = {}, 0, {}
    for r in filas:
        clave = norm(r['Producto'])
        if clave in mapa and not mapa[clave][0].startswith('img/productos/placa-masherr-'): continue  # ya tiene foto real
        t = tipo(r['Producto'], r['Categoría']); base = f'img/productos/placa-masherr-{slugify(t)}'
        if t not in hechas:
            placa(t, 1024).save(WEB / 'sitio' / (base + '-1024-1024.webp'), quality=88)
            placa(t, 480).save(WEB / 'sitio' / (base + '-480-0.webp'), quality=86); hechas[t] = base
        mapa[clave] = [base]; n += 1; conteo[t] = conteo.get(t, 0) + 1
    json.dump(mapa, open(AQUI / 'fotos_oficiales.json', 'w'), ensure_ascii=False, indent=0, sort_keys=True)
    print(n, 'productos con placa ·', len(hechas), 'placas'); print(sorted(conteo.items(), key=lambda x: -x[1]))
