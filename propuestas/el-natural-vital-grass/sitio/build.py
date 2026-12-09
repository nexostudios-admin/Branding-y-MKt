#!/usr/bin/env python3
"""Genera las páginas del sitio El Natural × Vital Grass con encabezado y pie comunes.
Uso: python3 build.py  (escribe index.html, vital-grass.html, eventos.html, comunidad.html)"""
from pathlib import Path

AQUI = Path(__file__).parent
FUENTES = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
           '<link href="https://fonts.googleapis.com/css2?family=Allura&family=Cormorant+Garamond:ital,wght@0,500;0,600;0,700;1,500'
           '&family=Montserrat:wght@400;500;600&display=swap" rel="stylesheet">')
IG_SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>'
NAV = [('index.html#nosotros', 'Nosotros'), ('vital-grass.html', 'Vital Grass'), ('universo.html', 'Universo Natural'),
       ('eventos.html', 'Eventos'), ('comunidad.html', 'Comunidad'), ('index.html#contacto', 'Contacto'), ('cuenta.html', 'Mi cuenta')]


# Dirección pública final del sitio (cambiar si Netlify asigna otra)
SITE_URL = 'https://elnatural.netlify.app'


def pagina(archivo, titulo, desc, cuerpo, scripts=()):
    links = ''.join(f'<a href="{h}"{" aria-current=page" if h == archivo else ""}{" data-cuenta" if h == "cuenta.html" else ""}>{t}</a>' for h, t in NAV)
    extra = ''.join(f'<script src="{s if s.startswith("http") else "js/" + s}" defer></script>' for s in scripts)
    html = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="website"><meta property="og:site_name" content="El Natural · Vital Grass"><meta property="og:locale" content="es_AR">
<meta property="og:title" content="{titulo}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{SITE_URL}/{"" if archivo == "index.html" else archivo}">
<meta property="og:image" content="{SITE_URL}/img/og-elnatural.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="El Natural · Vital Grass, jugo de pasto de trigo prensado en frío">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{SITE_URL}/img/og-elnatural.jpg">
<meta name="theme-color" content="#123f2b">
<link rel="icon" href="img/isotipo_color.svg"><link rel="apple-touch-icon" href="img/apple-touch-icon.png">
{FUENTES}
<link rel="stylesheet" href="css/estilo.css">
</head>
<body>
<header><nav class="nav" aria-label="Principal">
  <a class="marca" href="index.html"><img src="img/isotipo_color.svg" alt=""><b>EL NATURAL</b></a>
  <div class="links" id="menu">{links}</div>
  <a class="btn fill chico compra" data-compra href="#"><span data-compra-txt>Pedí tu shot</span></a>
  <button class="menu-btn" type="button" aria-controls="menu" aria-expanded="false">Menú</button>
</nav></header>
<main>
{cuerpo}
</main>
<footer>
  <div class="cols">
    <div><img src="img/el-natural_beige.svg" alt="El Natural" style="width:150px;margin-bottom:14px">
      <p>Volver a la tierra es volver a vos.</p>
      <p class="small" style="margin-top:12px;opacity:.8">Vital Grass es un alimento. La información de este sitio es educativa y no reemplaza la consulta con un profesional de la salud.</p></div>
    <div><h4>Sitio</h4><a href="index.html#nosotros">Nosotros</a><a href="vital-grass.html">Vital Grass</a><a href="universo.html">Universo Natural</a><a href="eventos.html">Eventos 2027</a><a href="comunidad.html">Comunidad</a></div>
    <div><h4>Comprar</h4><a data-compra href="#"><span data-compra-txt>Pedí tu shot</span></a><a data-liberty href="#"><span data-liberty-txt>Tienda en Liberty</span></a><a href="index.html#tienda">Tienda Nordelta</a></div>
    <div><h4>Contacto</h4><a data-ig href="#"><span data-ig-user>@elnaturalvitalgrass</span></a><a data-ig-dm href="#">Escribinos</a><a data-email href="#"></a></div>
  </div>
  <div class="base"><span>© <span data-anio>2027</span> El Natural · Vital Grass</span>
    <span class="nexo">Sitio por Nexo Social Media <img src="img/nexo.png" alt="Nexo Social Media"></span></div>
</footer>
<script src="js/config.js"></script>
<script src="js/sitio.js" defer></script>{extra}
</body>
</html>
'''
    (AQUI / archivo).write_text(html, encoding='utf-8')
    print('ok', archivo)


ICONOS = ''.join(f'<div><img src="img/{f}_bosque.svg" alt="">{t}</div>' for f, t in [
    ('100-natural', '100% natural'), ('sin-aditivos', 'Sin aditivos'), ('organico', 'Orgánico'),
    ('prensado-en-frio', 'Prensado en frío'), ('fuente-de-vida', 'Fuente de vida')])

COMPRA = '''<section class="band" id="tienda"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Cómo comprar</p><h2>Hoy por Instagram,<br>pronto en Liberty.</h2>
    <p class="lead">Empezamos cerca: pedís por mensaje y coordinamos la entrega. Cuando abra nuestra tienda en Liberty, el marketplace descentralizado, vas a poder comprar y suscribirte desde acá.</p></div>
    <span class="estado" data-liberty-estado>Próximamente en Liberty</span></div>
  <div class="compra-box">
    <div><span class="paso">1</span><h3>Escribinos</h3><p class="muted">Mandanos un mensaje a <b data-ig-user>@elnaturalvitalgrass</b> con lo que querés: shot, sachet, caja o kit.</p><a class="btn chico" data-ig-dm href="#" style="align-self:flex-start">Enviar mensaje</a></div>
    <div><span class="paso">2</span><h3>Coordinamos</h3><p class="muted">Te confirmamos stock, forma de pago y entrega en zona norte. Producto refrigerado, llega fresco.</p></div>
    <div><span class="paso">3</span><h3>Liberty</h3><p class="muted">Muy pronto: catálogo, pago y suscripción mensual en Liberty. Los botones del sitio te van a llevar directo a la tienda.</p><a class="btn chico" data-liberty href="#" style="align-self:flex-start"><span data-liberty-txt>Ir a Liberty</span></a></div>
  </div>
</div></section>'''

# ------------------------------------------------------------------ INICIO
pagina('index.html', 'El Natural · Vital Grass', 'El Natural cultiva su propio pasto de trigo y elabora Vital Grass, clorofila de brotes jóvenes de trigo. Comunidad, eventos y compra.', f'''
<section class="band" style="padding-top:clamp(32px,5vw,72px)"><div class="wrap">
  <div class="hero">
    <div><p class="eyebrow">El Natural · Vital Grass</p>
      <h1>Volver a la tierra es volver a vos.</h1>
      <p class="lead" style="margin-top:22px">Cultivamos nuestro propio pasto de trigo y elaboramos Vital Grass: clorofila de brotes jóvenes de trigo, para sumar a tu ritual de cada mañana.</p>
      <div class="acc"><a class="btn fill" data-compra href="#"><span data-compra-txt>Pedí tu primer shot</span></a><a class="btn" href="vital-grass.html">Conocer Vital Grass</a></div></div>
    <div class="foto"><img src="img/botella.jpg" alt="Botella de Vital Grass sobre fondo natural"><span class="sello"><img src="img/isotipo_brote.svg" alt="">Cultivo propio · Nordelta</span></div>
  </div>
  <div class="iconos">{ICONOS}</div>
</div></section>

<section class="band" id="nosotros" style="background:var(--paper)"><div class="wrap dos">
  <img class="ph" src="img/local.jpg" alt="Espacio El Natural">
  <div><p class="eyebrow">Nosotros</p><h2>Cultivamos lo que ofrecemos.</h2>
    <p class="lead" style="margin-top:18px">El Natural nace para acercar el pasto de trigo a la vida cotidiana, con información clara sobre su origen. Creemos en procesos cortos, origen visible y comunicación honesta.</p>
    <div class="valores"><div><b>Origen</b><span>Cultivo propio, de la semilla a la botella.</span></div><div><b>Transparencia</b><span>Lo que se sabe, y lo que todavía se estudia.</span></div>
      <div><b>Calidad</b><span>Producto fresco y cuidado en cada paso.</span></div><div><b>Comunidad</b><span>Personas que eligen lo que comen por su origen.</span></div></div></div>
</div></section>

<section class="band verde"><div class="wrap dos">
  <div><img class="vgnombre" src="img/vital-grass_brote.svg" alt="Vital Grass">
    <p class="lead">Nuestro producto insignia: jugo de brotes jóvenes de trigo, rico en clorofila. Un shot al día, idealmente por la mañana.</p>
    <div class="ficha"><div><b>Qué es</b><span>Jugo de brotes jóvenes de trigo.</span></div><div><b>Cómo se hace</b><span>Cosechado y prensado en frío de cultivo propio.</span></div>
      <div><b>Cómo se toma</b><span>Un shot, solo o en tu licuado.</span></div><div><b>Conservación</b><span>Siempre refrigerado.</span></div></div>
    <div class="acc"><a class="btn fill" data-compra href="#"><span data-compra-txt>Pedí tu shot</span></a><a class="btn" href="vital-grass.html">Ver el producto</a></div></div>
  <img class="ph" src="img/kit.jpg" alt="Kit Vital Grass" style="aspect-ratio:4/5">
</div></section>

<section class="band"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Universo Natural</p><h2>Todo lo que sabemos del pasto de trigo.</h2>
    <p class="lead">Historia, ciencia y cultivo, contados con datos y sin exagerar.</p></div>
    <a class="btn" href="universo.html">Ir a Universo Natural</a></div>
  <div class="grid3">
    <a class="card" href="universo.html#historia"><img src="img/local.jpg" alt="" loading="lazy"><div class="in"><span class="chip tierra">Historia</span><h3>Del laboratorio a tu mañana</h3><p>De las gallinas de Schnabel en 1930 al jugo fresco de Ann Wigmore.</p></div></a>
    <a class="card" href="universo.html#mitos"><img src="img/sachet.jpg" alt="" loading="lazy"><div class="in"><span class="chip azul">Ciencia</span><h3>Mitos y verdades</h3><p>¿Más vitamina C que la naranja? Lo que dicen los datos.</p></div></a>
    <a class="card" href="universo.html#cultivo"><img src="img/kit.jpg" alt="" loading="lazy"><div class="in"><span class="chip">De la marca</span><h3>Cultivá en casa</h3><p>Cinco pasos para tu propia bandeja de pasto de trigo.</p></div></a>
  </div>
</div></section>

<section class="band"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Instagram</p><h2>Seguinos en <span data-ig-user>@elnaturalvitalgrass</span></h2>
    <p class="lead">Cultivo, rituales, recetas y todo lo que pasa en la comunidad, primero en Instagram.</p></div>
    <a class="btn" data-ig href="#">{IG_SVG}Seguir en Instagram</a></div>
  <div class="ig-grid" id="ig-feed"></div>
</div></section>

<section class="band" style="background:var(--paper)"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Agenda 2027</p><h2>Eventos durante el año</h2>
    <p class="lead">Coffee raves, encuentros holísticos en el Delta, talleres de cultivo y ferias. Vení a probar Vital Grass en persona.</p></div>
    <a class="btn" href="eventos.html">Ver calendario completo</a></div>
  <div class="ev-lista" id="ev-lista" data-limite="3"></div>
</div></section>

<section class="band"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Comunidad</p><h2>La comunidad de Vital Grass</h2>
    <p class="lead">Un espacio para preguntar, compartir recetas y rituales, y aprender a cultivar en casa.</p></div>
    <a class="btn fill" href="comunidad.html">Sumarme a la comunidad</a></div>
  <div class="grid3">
    <a class="card" href="comunidad.html"><img src="img/botella.jpg" alt="" loading="lazy"><div class="in"><span class="chip">Rituales y recetas</span><h3>¿Cómo es tu ritual de la mañana?</h3><p>Solo, con naranja o en un licuado: contanos cómo lo tomás.</p></div></a>
    <a class="card" href="comunidad.html"><img src="img/kit.jpg" alt="" loading="lazy"><div class="in"><span class="chip tierra">Cultivo en casa</span><h3>Cultivá tu bandeja</h3><p>Semilla, riego y cosecha. Subí tu foto y lo ajustamos juntos.</p></div></a>
    <a class="card" href="comunidad.html"><img src="img/sachet.jpg" alt="" loading="lazy"><div class="in"><span class="chip azul">Preguntas</span><h3>Todo sobre Vital Grass</h3><p>Conservación, presentaciones y envíos. Responde el equipo.</p></div></a>
  </div>
</div></section>

{COMPRA}

<section class="band cierre" id="contacto"><div class="wrap dos">
  <div><h2>Hablemos.</h2><p class="lead" style="margin-top:14px">Pedidos, suscripciones, distribuidores, prensa y alianzas. Escribinos por Instagram o por mail.</p></div>
  <div class="acc" style="margin:0;justify-content:flex-end"><a class="btn" data-ig-dm href="#">{IG_SVG}Mensaje por Instagram</a><a class="btn linea" data-email href="#">mail</a></div>
</div></section>
''', scripts=('eventos.js',))

# ------------------------------------------------------------------ VITAL GRASS
FAQ = [('¿Qué es el pasto de trigo?', 'Es el brote joven de la planta de trigo, cosechado unos 8 días después de la siembra, cuando está en su verde más intenso. De ese brote se prensa el jugo.'),
       ('¿Cuánto y cuándo lo tomo?', 'Un shot de 30 ml al día. Muchas personas lo eligen por la mañana, en ayunas, como un ritual para empezar el día. Si es tu primera vez, podés empezar con medio shot.'),
       ('¿Cómo lo combino?', 'Solo, de un trago; en un licuado con banana y frutos rojos; o con agua de coco bien fría.'),
       ('¿Cómo se conserva?', 'Siempre refrigerado. El jugo fresco pierde clorofila y vitaminas con el tiempo, por eso conviene tomarlo rápido. La fecha de cada presentación figura en el envase.'),
       ('¿Tiene gluten?', 'El jugo se obtiene de la hoja del brote, no del grano. Igual, si sos celíaco o tenés alergia al trigo, consultá con tu profesional antes de consumirlo.'),
       ('¿Quién debería consultar antes?', 'Embarazo y lactancia, celiaquía o alergia al trigo, personas que toman medicación (sobre todo anticoagulantes) y quienes estén en un tratamiento. Si algo te cae mal, suspendelo y consultá.'),
       ('¿Qué dice la ciencia?', 'Su composición nutricional está bien documentada. Los efectos sobre la salud se estudian sobre todo en laboratorio y en animales; los ensayos en personas todavía son pocos. Por eso lo presentamos como lo que es: un alimento.'),
       ('¿Hacen envíos?', 'Sí, coordinamos entregas en zona norte por mensaje. Pronto vas a poder comprar y suscribirte desde Liberty.')]
NUTRI = [('Energía', '21 kcal'), ('Carbohidratos', '2 g'), ('Grasa', '0,06 g'), ('Clorofila', '42 a 71 mg'), ('Potasio', '147 mg'), ('Fósforo', '75 mg'),
         ('Magnesio', '24 mg'), ('Calcio', '24 mg'), ('Hierro', '0,6 mg'), ('Vitamina C', '3,6 mg'), ('Vitamina A', '427 UI'), ('Vitamina E', '15,2 UI'), ('Aminoácidos', '17 tipos')]
HISTORIA = [('1930', 'En Kansas, el químico agrícola Charles F. Schnabel alimenta gallinas con brotes jóvenes de pasto y empieza a estudiarlo como alimento. Lo vende en polvo con la marca Cerophyl.'),
            ('1956', 'En Boston, Ann Wigmore funda el Hippocrates Health Institute y difunde el jugo fresco, extraído con un molinillo manual.'),
            ('1985', 'Wigmore publica The Wheatgrass Book y enseña a cultivar bandejas en casa. Nace el shot verde como ritual diario.'),
            ('Hoy', 'Se toma en juguerías de Estados Unidos, Canadá, Reino Unido, Australia, Alemania y Japón. Y lo cultivamos en Nordelta.')]
PRES = [('botella', 'Shot en botella', 'Listo para tomar. Tu ritual de cada mañana.'),
        ('sachet', 'Sachet', 'Práctico para llevar o para el freezer.'),
        ('caja', 'Caja regalo', 'Para compartir el ritual verde.'),
        ('kit', 'Kit de cultivo', 'Cultivá tu propio pasto de trigo en casa.')]
pagina('vital-grass.html', 'Vital Grass · El Natural', 'Vital Grass: jugo de brotes jóvenes de trigo, rico en clorofila. Qué es, cómo se hace, presentaciones y preguntas frecuentes.', f'''
<section class="band verde"><div class="wrap hero">
  <div><img class="vgnombre" src="img/vital-grass_brote.svg" alt="Vital Grass">
    <h1 style="font-size:clamp(36px,5vw,64px)">Clorofila de brotes jóvenes de trigo.</h1>
    <p class="lead" style="margin-top:20px">Jugo de brotes jóvenes de trigo, cultivados y prensados en frío por El Natural. Clorofila de origen visible, para tomar cada mañana.</p>
    <div class="acc"><a class="btn fill" data-compra href="#"><span data-compra-txt>Pedí tu shot</span></a><a class="btn" href="#faq">Preguntas frecuentes</a></div></div>
  <div class="foto"><img src="img/botella.jpg" alt="Shot de Vital Grass"></div>
</div></section>

<section class="band"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Del brote a la botella</p><h2>Un proceso corto, a la vista.</h2></div></div>
  <div class="compra-box cuatro">
    <div><span class="paso">1</span><h3>Semilla</h3><p class="muted">Grano de trigo sembrado en bandejas.</p></div>
    <div><span class="paso">2</span><h3>Brote</h3><p class="muted">Crece unos días con luz y agua.</p></div>
    <div><span class="paso">3</span><h3>Cosecha</h3><p class="muted">Se corta joven, en su verde más intenso.</p></div>
    <div><span class="paso">4</span><h3>Prensado en frío</h3><p class="muted">Se extrae el jugo y se envasa fresco.</p></div>
  </div>
  <div class="iconos">{ICONOS}</div>
</div></section>

<section class="band verde"><div class="wrap dos" style="align-items:start">
  <div><p class="eyebrow">Qué tiene</p><h2>Lo que trae el brote.</h2>
    <p class="lead" style="margin-top:16px">El jugo de pasto de trigo aporta clorofila, vitaminas A, C, E y del grupo B, minerales y 17 aminoácidos. Sin azúcar agregada ni cafeína.</p>
    <p class="small" style="margin-top:16px;color:#c9d8c2">Valores de referencia del jugo de pasto de trigo cada 100 g, según la revisión de Tullo y Abera (2023). Varían con la variedad y el cultivo; no son el análisis de Vital Grass.</p></div>
  <table class="nutri"><caption class="small" style="text-align:left;color:#c9d8c2;padding-bottom:8px">Cada 100 g de jugo</caption>
    {''.join(f'<tr><th scope="row">{n}</th><td>{v}</td></tr>' for n, v in NUTRI)}</table>
</div></section>

<section class="band"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Historia</p><h2>Del laboratorio a tu mañana.</h2><p class="lead" style="margin-top:14px">La historia moderna del pasto de trigo empieza en la ciencia agrícola de los años 30 y se vuelve ritual con el jugo fresco.</p></div></div>
  <div class="compra-box cuatro">
    {''.join(f'<div><span class="paso" style="font-size:26px">{a}</span><p class="muted">{t}</p></div>' for a, t in HISTORIA)}
  </div>
</div></section>

<section class="band" style="background:var(--paper)"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Presentaciones</p><h2>Elegí cómo sumarlo.</h2></div><span class="estado" data-liberty-estado>Próximamente en Liberty</span></div>
  <div class="grid3" style="grid-template-columns:repeat(auto-fit,minmax(220px,1fr))">
    {''.join(f'<article class="card"><img src="img/{f}.jpg" alt="{t}" loading="lazy"><div class="in"><h3>{t}</h3><p>{d}</p><a class="btn chico" data-compra href="#"><span data-compra-txt>Pedir</span></a></div></article>' for f, t, d in PRES)}
  </div>
  <p class="small muted" style="margin-top:16px">Presentaciones, precios y suscripción mensual se confirman al pedir.</p>
</div></section>

<section class="band" id="faq"><div class="wrap dos" style="align-items:start">
  <div><p class="eyebrow">Preguntas frecuentes</p><h2>Lo que más nos preguntan.</h2>
    <p class="lead" style="margin-top:16px">¿Tenés otra duda? Preguntá en el foro o escribinos.</p>
    <div class="acc"><a class="btn" href="comunidad.html">Preguntar en el foro</a></div></div>
  <div>{''.join(f'<details style="border-bottom:1px solid var(--line);padding:18px 0"><summary style="cursor:pointer;font:600 22px Cormorant Garamond,serif">{q}</summary><p class="muted" style="margin-top:10px">{a}</p></details>' for q, a in FAQ)}</div>
</div></section>

{COMPRA}
''')

# ------------------------------------------------------------------ EVENTOS
pagina('eventos.html', 'Eventos 2027 · El Natural', 'Calendario de eventos El Natural × Vital Grass 2027: coffee raves, encuentros holísticos en el Delta, talleres de cultivo y ferias.', f'''
<section class="band verde"><div class="wrap hero">
  <div><p class="eyebrow">Agenda 2027</p><h1 style="font-size:clamp(40px,5.6vw,72px)">Eventos para vivir lo natural.</h1>
    <p class="lead" style="margin-top:20px">Durante todo el año salimos a encontrarnos: coffee raves, encuentros holísticos en el Delta de Tigre, talleres para cultivar en casa y ferias de bienestar. En cada uno, degustación de Vital Grass.</p>
    <div class="acc"><a class="btn fill" data-ig href="#">{IG_SVG}Avisos en Instagram</a><a class="btn" href="#calendario">Ver calendario</a></div></div>
  <div class="foto"><img src="img/tag.jpg" alt="Comunidad El Natural"></div>
</div></section>

<section class="band" id="calendario"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Calendario</p><h2>Todo el año</h2>
    <p class="lead">Las fechas exactas se confirman con cada evento y se anuncian primero en Instagram. Reservá tu lugar por mensaje.</p></div></div>
  <div class="filtros" id="ev-filtros" role="group" aria-label="Filtrar por tipo de evento"></div>
  <div class="ev-lista" id="ev-lista"></div>
</div></section>

<section class="band" style="background:var(--paper)"><div class="wrap grid3">
  <div><p class="eyebrow">Coffee raves</p><h3>Mañanas con música</h3><p class="muted" style="margin-top:10px">DJ, café de especialidad y el shot verde para arrancar el día.</p></div>
  <div><p class="eyebrow">Holísticos</p><h3>Naturaleza en el Delta</h3><p class="muted" style="margin-top:10px">Constelaciones, respiración y alimentación consciente.</p></div>
  <div><p class="eyebrow">Talleres</p><h3>Cultivá en casa</h3><p class="muted" style="margin-top:10px">Aprendé a cultivar y preparar tu propio pasto de trigo.</p></div>
</div></section>

<section class="band cierre"><div class="wrap dos">
  <div><h2>¿Querés sumar tu espacio?</h2><p class="lead" style="margin-top:14px">Cafeterías, centros holísticos, ferias y comunidades: armemos un evento juntos.</p></div>
  <div class="acc" style="margin:0;justify-content:flex-end"><a class="btn" data-ig-dm href="#">Proponer un evento</a></div>
</div></section>
''', scripts=('eventos.js',))

# ------------------------------------------------------------------ COMUNIDAD
MITOS = [('Mito', 'mal', '“Tiene más vitamina C que una naranja.”', 'El jugo tiene unos 3,6 mg cada 100 g. La naranja, unos 50 mg: catorce veces más.'),
         ('Mito', 'mal', '“Tiene más hierro que la espinaca.”', 'Tiene unos 0,6 mg cada 100 g. La espinaca, unos 2,7 mg.'),
         ('Mito', 'mal', '“Es 70 % clorofila.”', 'Los análisis encuentran entre 42 y 71 mg cada 100 g de jugo: menos del 0,1 %.'),
         ('Verdad', '', '“No tiene azúcar ni cafeína.”', 'Unas 21 kcal cada 100 g, sin azúcar agregada ni cafeína.'),
         ('A medias', 'tierra', '“Hay que tomarlo en ayunas.”', 'Es una costumbre muy linda para empezar el día, pero no hay estudios que muestren que en ayunas funcione mejor.'),
         ('Mito', 'mal', '“Si te cae mal, son toxinas saliendo.”', 'No. Si algo te cae mal, suspendelo y consultá con un profesional.')]
PASOS = [('Remojo', 'Dejá las semillas de trigo en agua de 8 a 12 horas.'),
         ('Siembra', 'Esparcilas juntas sobre una bandeja con sustrato húmedo.'),
         ('Brote', 'Regá suave todos los días y dales luz indirecta.'),
         ('Cosecha', 'A los 8 a 10 días, cuando miden unos 15 cm, cortá un centímetro arriba del sustrato.'),
         ('Jugo', 'Prensalo con un extractor lento o un molinillo manual y tomalo enseguida.')]

pagina('universo.html', 'Universo Natural · El Natural', 'Todo sobre el pasto de trigo: qué es, su historia, qué tiene, qué dice la ciencia, mitos y verdades, y cómo cultivarlo en casa.', f'''
<section class="band" style="padding-bottom:32px"><div class="wrap">
  <p class="eyebrow">Universo Natural</p><h1 style="font-size:clamp(40px,5.6vw,72px);max-width:15ch">Todo lo que sabemos del pasto de trigo.</h1>
  <p class="lead" style="margin-top:18px">Qué es, de dónde viene, qué tiene y qué dice la ciencia. Cada nota indica si es divulgación, historia o ciencia, para que sepas qué estás leyendo.</p>
  <nav class="filtros" aria-label="Notas" style="margin:28px 0 0"><a class="tab" href="#que-es">Qué es</a><a class="tab" href="#historia">Historia</a><a class="tab" href="#clorofila">Clorofila</a><a class="tab" href="#ciencia">Qué dice la ciencia</a><a class="tab" href="#mitos">Mitos y verdades</a><a class="tab" href="#cultivo">Cultivá en casa</a></nav>
</div></section>

<section class="band" id="que-es" style="background:var(--paper)"><div class="wrap dos">
  <img class="ph" src="img/kit.jpg" alt="Bandeja de pasto de trigo" loading="lazy">
  <div><span class="chip">Divulgación</span><h2 style="margin-top:12px">El brote más joven del trigo.</h2>
    <p class="lead" style="margin-top:16px">El pasto de trigo es la planta de trigo (<i>Triticum aestivum</i>) en sus primeros días de vida. Se siembra en bandejas y se cosecha a los 8 a 10 días, justo antes de que forme el tallo con nudos.</p>
    <p class="muted" style="margin-top:14px">De ese brote se prensa el jugo: un líquido verde intenso que conserva la clorofila, las vitaminas y los minerales de la hoja. Como el jugo fresco pierde nutrientes con el tiempo, se conserva en frío y se toma rápido.</p></div>
</div></section>

<section class="band" id="historia"><div class="wrap">
  <div class="cab"><div><span class="chip tierra">Historia</span><h2 style="margin-top:12px">Del laboratorio a tu mañana.</h2>
    <p class="lead" style="margin-top:14px">El trigo se cultiva hace miles de años, pero el pasto de trigo como alimento moderno nace en Estados Unidos en la década de 1930. Su historia tiene dos protagonistas.</p></div></div>
  <div class="dos" style="align-items:start">
    <article class="nota"><p class="eyebrow">1930 · Kansas</p><h3>Charles F. Schnabel, el que lo estudió</h3>
      <p>Schnabel era un químico agrícola que buscaba mejorar la salud de gallinas ponedoras. Las alimentó con brotes tiernos de pasto, cosechados justo antes de que la planta forme el tallo con nudos, cuando concentra más nutrientes. Según su relato, las aves se recuperaron y su producción de huevos subió notablemente.</p>
      <p>Después deshidrató y molió el pasto, se lo dio a su familia y lo vendió en farmacias de Estados Unidos y Canadá con la marca Cerophyl. Con otros investigadores habló del “factor jugo de hierba” para describir su concentración de vitaminas, minerales y clorofila.</p></article>
    <article class="nota"><p class="eyebrow">1956 · Boston</p><h3>Ann Wigmore, la que lo convirtió en ritual</h3>
      <p>Ann Wigmore (1909-1994) nació en Lituania y se crió con su abuela, que usaba hierbas y pastos silvestres. Emigró joven a Estados Unidos y, ya adulta, volvió a esas raíces.</p>
      <p>Notó que nuestro cuerpo no digiere la fibra del pasto entero, pero sí puede aprovechar su jugo, y adaptó un viejo molinillo manual de hierro fundido para extraerlo. En Boston fundó el Hippocrates Health Institute y difundió el estilo de vida <i>Living Foods</i>, los alimentos vivos. Con <i>The Wheatgrass Book</i> (1985) enseñó a cultivar bandejas en casa y a tomar el jugo fresco cada día.</p></article>
  </div>
  <div class="compra-box cuatro" style="margin-top:28px">
    {''.join(f'<div><span class="paso" style="font-size:26px">{a}</span><p class="muted">{t}</p></div>' for a, t in HISTORIA)}
  </div>
  <p class="lead" style="margin-top:28px">En resumen: Schnabel lo estudió como alimento y Wigmore lo convirtió en jugo fresco y ritual diario. Hoy lo cultivamos y prensamos en frío en Nordelta.</p>
</div></section>

<section class="band verde" id="clorofila"><div class="wrap dos" style="align-items:start">
  <div><span class="chip" style="color:var(--brote)">Ciencia</span><h2 style="margin-top:12px">La clorofila, el verde de las plantas.</h2>
    <p class="lead" style="margin-top:16px">La clorofila es el pigmento que usan las plantas para transformar la luz en energía. Es lo que le da al jugo su verde intenso.</p>
    <p style="margin-top:14px;color:#c9d8c2">Un dato curioso de la química: su molécula se parece a la hemoglobina de nuestra sangre. Las dos tienen un anillo casi igual y cambian en el átomo del centro: magnesio en la clorofila, hierro en la hemoglobina. Es un parecido de forma, no un efecto en el cuerpo.</p>
    <div class="acc"><a class="btn" href="vital-grass.html">Ver qué tiene un shot</a></div></div>
  <table class="nutri"><caption class="small" style="text-align:left;color:#c9d8c2;padding-bottom:8px">Cada 100 g de jugo de pasto de trigo · Tullo y Abera (2023)</caption>
    {''.join(f'<tr><th scope="row">{n}</th><td>{v}</td></tr>' for n, v in NUTRI)}</table>
</div></section>

<section class="band" id="ciencia"><div class="wrap">
  <div class="cab"><div><span class="chip azul">Ciencia</span><h2 style="margin-top:12px">Qué dice la ciencia, sin exagerar.</h2>
    <p class="lead" style="margin-top:14px">La composición del pasto de trigo está bien estudiada. Sus efectos en la salud, todavía no: la mayoría de los estudios son de laboratorio o en animales, y los ensayos en personas son pocos y chicos.</p></div></div>
  <div class="compra-box">
    <div><h3>Bien documentado</h3><ul class="lista"><li>Aporta clorofila, vitaminas A, C, E y del grupo B.</li><li>Tiene potasio, fósforo, magnesio, calcio, hierro y zinc.</li><li>Contiene 17 aminoácidos, entre ellos los esenciales.</li><li>Tiene enzimas antioxidantes, como la SOD.</li></ul></div>
    <div><h3>En estudio</h3><ul class="lista"><li>Su acción antioxidante y antiinflamatoria.</li><li>Su relación con el colesterol y la glucosa.</li><li>Su efecto en la digestión.</li></ul><p class="small muted" style="margin-top:auto">Resultados preliminares: no alcanzan para prometer efectos.</p></div>
    <div><h3>Lo que no decimos</h3><p class="muted">Vital Grass es un alimento. No cura, no trata ni previene enfermedades, y no reemplaza ninguna indicación médica. Si estás en un tratamiento, tomás medicación, estás embarazada o sos celíaco, consultá antes.</p></div>
  </div>
</div></section>

<section class="band" id="mitos" style="background:var(--paper)"><div class="wrap">
  <div class="cab"><div><p class="eyebrow">Mitos y verdades</p><h2>Lo que circula, chequeado.</h2>
    <p class="lead" style="margin-top:14px">Seis frases que se repiten sobre el pasto de trigo y lo que dicen los datos.</p></div></div>
  <div class="grid3">
    {''.join(f'<article class="card"><div class="in"><span class="chip {c}">{v}</span><h3>{f}</h3><p>{t}</p></div></article>' for v, c, f, t in MITOS)}
  </div>
</div></section>

<section class="band" id="cultivo"><div class="wrap">
  <div class="cab"><div><span class="chip">De la marca</span><h2 style="margin-top:12px">Cultivá tu pasto de trigo en casa.</h2>
    <p class="lead" style="margin-top:14px">Lo que hacemos en Nordelta, en tu ventana. Necesitás semillas de trigo, una bandeja, sustrato y unos 10 días.</p></div>
    <a class="btn" href="eventos.html">Ver el taller de cultivo</a></div>
  <ol class="pasos">{''.join(f'<li><b>{a}</b><span>{t}</span></li>' for a, t in PASOS)}</ol>
</div></section>

<section class="band" style="padding-top:0"><div class="wrap">
  <p class="aviso"><b>Fuentes.</b> Tullo, A. y Abera, S. (2023), <a href="https://www.researchgate.net/publication/377568266_Review_on_Nutrient_Contents_and_Health_Benefits_of_Wheatgrass_Juice" target="_blank" rel="noopener">Review on Nutrient Contents and Health Benefits of Wheatgrass Juice</a>, International Journal of Smart Agriculture. Historia: <a href="https://en.wikipedia.org/wiki/Charles_Schnabel" target="_blank" rel="noopener">Charles Schnabel</a> y <a href="https://en.wikipedia.org/wiki/Ann_Wigmore" target="_blank" rel="noopener">Ann Wigmore</a>. La información de esta página es educativa y no reemplaza la consulta con un profesional de la salud.</p>
</div></section>
''')


NUBE = ('https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2.45.4/dist/umd/supabase.js', 'nube.js')
REGLAS = '''<div class="aviso" style="margin-top:20px"><b>Reglas de la comunidad</b>
      <ul class="reglas" style="padding-left:18px;margin:8px 0 0">
        <li>Respeto siempre.</li><li>Compartimos experiencias, no promesas de salud.</li>
        <li>Nada reemplaza la consulta médica.</li><li>Sin spam ni ventas de terceros.</li><li>El equipo modera las conversaciones.</li></ul></div>'''

pagina('comunidad.html', 'Comunidad · El Natural', 'Foro de la comunidad Vital Grass: rituales, recetas, cultivo en casa, preguntas y eventos. Compartí textos, fotos, videos y tus redes.', f'''
<section class="band" style="padding-bottom:32px"><div class="wrap cab" style="margin:0;align-items:end">
  <div><p class="eyebrow">Comunidad</p><h1 style="font-size:clamp(40px,5.6vw,72px);max-width:16ch">La comunidad de Vital Grass.</h1>
  <p class="lead" style="margin-top:18px">Compartí cómo sumás el shot verde a tu día, preguntá, contá tu experiencia y aprendé a cultivar en casa con otras personas que eligen lo natural.</p></div>
  <a class="btn fill solo-nube" href="cuenta.html#publicar">Compartir algo</a>
</div></section>
<section class="band" style="padding-top:0"><div class="wrap foro" id="foro">
  <aside>
    <div class="cats" id="foro-cats" role="group" aria-label="Categorías"></div>
    {REGLAS}
  </aside>
  <div id="foro-main"></div>
</div></section>
''', scripts=NUBE + ('comunidad.js',))

pagina('cuenta.html', 'Mi cuenta · El Natural', 'Ingresá a la comunidad El Natural: publicá textos, fotos y videos, editá tu perfil y tus redes.', '''
<section class="band"><div class="wrap" id="panel"><p class="muted">Cargando…</p></div></section>
''', scripts=NUBE + ('cuenta.js',))

pagina('perfil.html', 'Perfil · Comunidad El Natural', 'Perfil de un miembro de la comunidad El Natural × Vital Grass.', '''
<section class="band"><div class="wrap" id="perfil" style="max-width:880px"><p class="muted">Cargando…</p></div></section>
''', scripts=NUBE + ('perfil.js',))
