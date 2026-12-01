import json,re,unicodedata,collections,sys
def n(s): return ''.join(c for c in unicodedata.normalize('NFD',(s or '').lower()) if unicodedata.category(c)!='Mn')
# (clave, título, bajada, palabras) — se asigna el PRIMER sector que coincide
SECT=[
 ('metal','Metalúrgica, herrería y soldadura','Soldadoras, máscaras, corte y desbaste de metales, escuadras y sierras para perfiles.',
  ['soldad','mascara','electrodo','sensitiva','escuadra','flap','disco de corte','discos de corte','corte de acero','disco de sierra metal','corte para metales','amoladora','sierra sable','hoja sable','sierra copa','sierras copa','tronzadora']),
 ('const','Construcción y obra','Perforación y demolición en hormigón, fijaciones y anclajes, nivelación y trabajo en altura.',
  ['rotomartillo','demoledor','percusion','durlock','diamantad','cincel','sds','percutor','fischer','tarugo','anclaje','bulon de expansion','tornillo de hormigon','fbs','ampolla','taco','nivel','escalera','chocla','hormigon','widia','mezcladora','plomada','balde']),
 ('mant','Mantenimiento industrial y de planta','Llaves de impacto, neumáticas, engrase y lubricación, máquinas de banco e iluminación de trabajo.',
  ['pistola de calor','mini torno','aparejo','impacto','neumat','engras','wd-40','lubricante','de banco','morsa','reflector','linterna','compresor','remachadora','bateria','cargador','arenador','pistola aplicadora','bomba de engrase']),
 ('mec','Mecánica y automotor','Juegos de tubos y criques, llaves, caballetes, gatos y herramientas para el taller mecánico.',
  ['torquimetro','inflador','bocallave','crique','caballete','llave combinada','llaves combinadas','seeger','juego de herramientas mecanicas','tubo','torx','allen','extractor','gato','llave ajustable','pico de loro']),
 ('madera','Carpintería y madera','Sierras, caladoras, lijadoras, fresadoras, formones, clavadoras y adhesivos de contacto.',
  ['ingletadora','sierra circular','caladora','lijadora','lijad','fresadora','router','formon','cepillo','clavadora','engrampadora','engrapadora','adhesivo de contacto','diluyente','madera','ingleteadora','multiherramienta','oscilante','tupi']),
 ('elec','Electricidad e instalaciones','Destornilladores aislados, pinzas, testers y herramientas para instaladores.',
  ['aislad','1000v','tester','pinza','alicate','pelacable','buscapolo','destornillador','puntas','punta ','portapuntas','atornillador','taladro']),
 ('limp','Limpieza, jardín y servicios generales','Hidrolavadoras, aspiradoras, bombas de agua y herramientas de jardín para servicios generales.',
  ['hidrolavadora','aspiradora','bomba','cortacerco','motosierra','manguera','sopladora','bordeadora','riego','presurizadora']),
 ('org','Organización, medición y equipamiento','Sistemas Packout, cajas y mochilas, medición láser y cintas, y equipamiento general.',
  ['packout','caja','mochila','bolso','organizador','carro','cinta','medidor','laser','metro','banqueta','espuma','adhesivo','sellador','silicona']),
]
FALLBACK={'herramientas-electricas':'metal','inalambricas':'mant','herramientas-manuales':'mec','medicion':'org','accesorios':'metal','maquinas':'mant',
 'agua-jardin':'limp','adhesivos':'org','almacenamiento':'org','fijaciones':'const','seguridad':'org','ferreteria':'org','otros':'org'}
def sector(x):
    t=n(x['nombre'])
    for k,_,_,ws in SECT:
        if any(w in t for w in ws): return k
    return FALLBACK.get(x['cat'],'org')
if __name__=='__main__':
    p=json.load(open(sys.argv[1]))['productos']
    c=collections.Counter(sector(x) for x in p); print(c)
    for k in [s[0] for s in SECT]:
        xs=[x['nombre'][:55] for x in p if sector(x)==k]; print('\n##',k,len(xs)); print('  '+'\n  '.join(xs[:60:4]))
