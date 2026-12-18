import sys, os, shutil
sys.argv=[sys.argv[0]]
import armar as A
from PIL import Image
O='/tmp/claude-0/s/482607124701/scratchpad/olmo/img/'
def reg(clave, archivo):
    w,h=Image.open(O+archivo).size
    A.R[clave]=(O+archivo,(0,0,w,h),'oficial','c',[])
PLAN={
 'bicicleta-olmo-all-terra-29':[('at_pro','all-terra-pro__pro-1.jpg','OLMO ALL TERRA · RODADO 29'),
                                ('at_elite','all-terra-elite__all-terra-elite-2.jpg','ALL TERRA ELITE · RODADO 29'),
                                ('at_pro2','all-terra-pro__pro-2.jpg','OLMO ALL TERRA · RODADO 29')],
 'bicicleta-olmo-raven-r20-29':[('raven_of','raven__raven-r20.jpg','OLMO RAVEN R20 · RODADO 29')],
 'bicicleta-olmo-wish-26-29':[('w290','wish-290__wish-290-15.jpg','OLMO WISH 290 · RODADO 29'),
                              ('w2027','wish-290-2027__wish-290-2027.jpg','OLMO WISH 290 · RODADO 29'),
                              ('w260','wish-260__wish-260.jpg','OLMO WISH 260 · RODADO 26'),
                              ('w265','wish-265__wish-265-8.jpg','OLMO WISH 265 · RODADO 26'),
                              ('w295','wish-295__wish-295.jpg','OLMO WISH 295 · RODADO 29')]}
for slug,fotos in PLAN.items():
    d=f'{A.APP}/public/catalogo/{slug}'; shutil.rmtree(d,ignore_errors=True)
    L=f'limpias/{slug}'; shutil.rmtree(L,ignore_errors=True); os.makedirs(L)
    for n,(clave,arch,texto) in enumerate(fotos,1):
        reg(clave,arch)
        A.armar(clave,texto,f'{d}/{n:02d}.webp')
        A.recorte_limpio(clave).save(f'{L}/{n:02d}.png')
print('ok')
