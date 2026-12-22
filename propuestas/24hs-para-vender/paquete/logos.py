# Exporta el logo en SVG con la tipografía convertida a curvas. Uso: python3 logos.py
import math,os
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
here=os.path.dirname(os.path.abspath(__file__));out=os.path.join(here,'..','logos');os.makedirs(out,exist_ok=True)
f=instantiateVariableFont(TTFont(os.path.join(here,'../fonts/archivo.woff2')),{'wght':900,'wdth':125});gs=f.getGlyphSet();cm=f.getBestCmap();U=f['head'].unitsPerEm
def text(t,x,y,size):
    k=size/U;d='';
    for c in t:
        g=cm[ord(c)];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}');gs[g].draw(TransformPen(p,(k,0,0,-k,x,y)));d+=p.getCommands();x+=gs[g].width*k-size*.035
    return d,x
C,R,Y,Z='#22e6ff','#ff3dbb','#ffd83d','#ff4444'
D=('M70 118A78 78 0 1 1 212 158L70 330H232','M392 330V46L262 236H440')
def st(d,c,w):return f'<path d="{d}" stroke="{c}" stroke-width="{w}"/>'
def neon(d,c,w):return ''.join(f'<path d="{d}" stroke="{c}" stroke-width="{w*m}" opacity="{o}"/>' for m,o in((5,.05),(3.4,.08),(2.2,.16)))+st(d,c,w)+f'<path d="{d}" stroke="#fff" stroke-width="{w*.3:.1f}" opacity=".9"/>'
def iso(col):
    s=''
    for i in range(24):
        a=(i+.5)/24*2*math.pi-math.pi/2;q=lambda r:f'{500+r*math.cos(a):.1f} {500+r*math.sin(a):.1f}';d=f'M{q(360)}L{q(455)}';s+=st(d,col,34) if col else neon(d,C if i<18 else Y if i<22 else Z,20)
    return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{s}<g transform="translate(173.6 259.4) scale(1.28)">'+''.join(st(d,col,42) if col else neon(d,R,22) for d in D)+'</g></g>'
def save(n,w,h,b):open(os.path.join(out,n+'.svg'),'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:.0f} {h}">{b}</svg>')
for v,col,tc in(('neon',None,'#ffffff'),('negro','#07060f','#07060f'),('blanco','#ffffff','#ffffff')):
    save(f'isotipo-{v}',1000,1000,iso(col))
    for n,l in(('logo',('HS PARA','VENDER')),('logo-internacional',('HOURS','TO SELL'))):
        a,x1=text(l[0],1110,470,400);b,x2=text(l[1],1110,822,400);save(f'{n}-{v}',max(x1,x2)+50,1000,iso(col)+f'<path fill="{tc}" d="{a}{b}"/>')
