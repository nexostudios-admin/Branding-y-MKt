# Vectoriza los logos de una tinta (PNG en alta) con potrace -> SVG para imprenta, bordado y serigrafía.
# Requiere: apt-get install potrace
import subprocess, re, sys
from PIL import Image
import numpy as np
from scipy import ndimage
M='/home/user/Branding-y-MKt/propuestas/el-natural-vital-grass/'
src={'isotipo':M+'marca/02 Isotipo/Una tinta/isotipo_bosque.png',
'el-natural-apilado':M+'marca/01 Logo El Natural/Una tinta/el-natural-apilado_bosque.png',
'el-natural':M+'marca/01 Logo El Natural/Una tinta/el-natural_bosque.png',
'el-natural-palabra':M+'manual/img/n/el-natural-palabra_bosque.png',
'vital-grass-bajada':M+'manual/img/n/vital-grass-bajada_bosque.png'}
import os; os.makedirs('vec', exist_ok=True); os.chdir('vec')
for n,f in src.items():
    im=Image.open(f).convert('RGBA'); a=im.split()[3]
    W,H=im.size
    if W<3000: a=a.resize((W*2,H*2),Image.LANCZOS); W,H=W*2,H*2
    bw=a.point(lambda v:0 if v>110 else 255,'1')
    # rellena motas sueltas dentro de las formas (huecos de fondo de menos de 200 px)
    fondo=np.array(bw).astype(bool); lab,k=ndimage.label(fondo)
    tam=ndimage.sum(fondo,lab,range(1,k+1))
    for i,t in enumerate(tam,1):
        if t<200: fondo[lab==i]=False
    bw=Image.fromarray(fondo)
    bw.save(n+'.pbm')
    subprocess.run(['potrace',n+'.pbm','-s','-o',n+'.svg','--turdsize','60','--alphamax','1.0','--opttolerance','0.2','--flat','-W',f'{W}pt','-H',f'{H}pt'],check=True)
    os.remove(n+'.pbm')
    s=open(n+'.svg').read()
    s=re.sub(r'<metadata>.*?</metadata>','',s,flags=re.S)
    s=re.sub(r'<\?xml.*?>\s*','',s); s=re.sub(r'<!DOCTYPE.*?>\s*','',s,flags=re.S)
    s=re.sub(r' width="[0-9.]+pt" height="[0-9.]+pt"','',s)
    s=s.replace('fill="#000000"','fill="currentColor"')
    open(n+'.svg','w').write(s)
    print(n,W,H,len(s)//1024,'KB')
