# Dibuja el logo en curvas. Uso: python logo.py  -> ../logos/*.svg y logo.json
import json,math,os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
H=os.path.dirname(os.path.abspath(__file__));f=TTFont(H+'/fonts/Anton-Regular.ttf');gs=f.getGlyphSet();cm=f.getBestCmap();K=math.tan(math.radians(13));R=math.radians(-6)
def text(t,x,y,h,tr=0,rot=True):
    # h = alto de mayúscula; inclina 13° y gira 6°
    b=BoundsPen(gs);gs[cm[ord('H')]].draw(b);s=h/b.bounds[3];p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
    for c in t:
        g=gs[cm[ord(c)]]
        a,b_,c_,d,e,F=s,0,K*s,-s,x+K*0,y
        if rot:
            co,si=math.cos(R),math.sin(R);a,b_,c_,d,e,F=co*a-si*b_,si*a+co*b_,co*c_-si*d,si*c_+co*d,co*e-si*F,si*e+co*F
        g.draw(TransformPen(p,(a,b_,c_,d,e,F)));x+=(g.width+tr)*s
    return p.getCommands(),x-tr*s
def poly(pts,rot=True):
    co,si=(math.cos(R),math.sin(R)) if rot else (1,0);return 'M'+'L'.join(f'{co*x-si*y:.1f} {si*x+co*y:.1f}' for x,y in pts)+'Z'
def box(x0,x1,y0,y1,rot=True):return poly([(x0+K*(y1-y0),y0),(x1+K*(y1-y0),y0),(x1,y1),(x0,y1)],rot)
def width(t,h,tr=0):return text(t,0,0,h,tr)[1]
def principal(rot=True):
    # bloque: 24 + HS arriba, PARA VENDER calado en la caja
    w24=width('24',300,-30);n,_=text('24',34,0,300,-30,rot);hs,xe=text('HS',34+w24+14,0,196,0,rot)
    x1=xe+6;pv_h=112;wp=width('PARA VENDER',pv_h,14);e=(x1-20-22)/wp;pv_h*=e
    y0=26;y1=y0+pv_h+44;pv,_=text('PARA VENDER',22,y1-22,pv_h,14,rot)
    return dict(n=n,hs=hs,box=box(0,x1,y0,y1,rot),pv=pv)
def iso():
    n,xe=text('24',30,0,300,-30,False);w=xe-30;h=width('HS',100,20);s=100*(w)/h*.98
    hs,_=text('HS',30-K*0,s+26,s,20,False);return dict(n=n,hs=hs)
def horiz():
    n,x=text('24',0,0,200,-30,False);hs,x=text('HS',x+10,0,200,0,False);wp=width('PARA VENDER',132,14);x+=34
    pv,xp=text('PARA VENDER',x+34,-34,132,14,False);return dict(n=n,hs=hs,box=box(x,xp+26,-200,0,False),pv=pv)
from fontTools.svgLib.path import parse_path
def bb(ds):
    b=BoundsPen(None)
    for d in ds:parse_path(d,b)
    return b.bounds
out={}
for k,L in dict(principal=principal(),horizontal=horiz(),isotipo=iso()).items():
    b=bb(L.values());out[k]=dict(L,vb=[round(b[0],1),round(b[1],1),round(b[2]-b[0],1),round(b[3]-b[1],1)])
json.dump(out,open(H+'/logo.json','w'))
C=dict(color=('#D7FF00','#F2F4F5','#D7FF00','#090C11'),blanco=('#F2F4F5',)*3+(None,),negro=('#090C11',)*3+(None,),sobre_amarillo=('#090C11','#090C11','#090C11','#D7FF00'))
for k,L in out.items():
    for c,(a,b,x,t) in C.items():
        vb=' '.join(map(str,L['vb']));s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"><title>24 hs para vender</title><path fill="{a}" d="{L["n"]}"/><path fill="{b}" d="{L["hs"]}"/>'
        if 'box' in L:s+=f'<path fill="{x}" d="{L["box"]}"/><path fill="{t}" d="{L["pv"]}"/>' if t else f'<path fill="{x}" fill-rule="evenodd" d="{L["box"]}{L["pv"]}"/>'
        open(f'{H}/../logos/{k}_{c}.svg','w').write(s+'</svg>')
