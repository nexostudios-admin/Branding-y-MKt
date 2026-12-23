import numpy as np,os,sys
from PIL import Image
from concurrent.futures import ProcessPoolExecutor as X
R='./ref/out/';O=sys.argv[1]
INK={'k':(9,12,17),'y':(215,255,0),'w':(242,244,245),'g':(229,198,106)}
def ht(o,src,W,pitch=11,ang=45,ink='k',crop=None,g=1.,lo=2,hi=98,ab=1,sat=0,inv=None,th=.5):
    im=Image.open(R+src).convert('RGBA')
    if crop:w,h=im.size;im=im.crop([int(v*s) for v,s in zip(crop,(w,h,w,h))])
    a=np.asarray(im.getchannel('A'),float)/255
    if ab!=1:
        im2=im.convert('RGB');ys,xs=np.where(a>.08);bx=(xs.min(),ys.min(),xs.max()+1,ys.max()+1);im=im.crop(bx)
    k=2;H=round(W*im.height/im.width);im=im.resize((W*k,H*k),Image.LANCZOS);A=np.asarray(im,np.float32);a=np.clip(A[...,3]/255*ab,0,1);A=A[...,:3]
    L=A.max(2) if sat else A@np.array([.3,.59,.11],np.float32)
    v=L[a>.5];p,q=np.percentile(v,[lo,hi]);L=np.clip((L-p)/(q-p),0,1)**g
    D=(1-L) if (ink=='k') != bool(inv) else L          # cobertura de tinta
    D=D*a;y,x=np.mgrid[0:H*k,0:W*k].astype(np.float32);t=np.deg2rad(ang);P=pitch*k
    s=np.cos(np.pi*(x*np.cos(t)+y*np.sin(t))/P*1)*np.cos(np.pi*(-x*np.sin(t)+y*np.cos(t))/P*1)
    T=.5+.5*np.sign(s)*0+.5*(np.cos(2*np.pi*(x*np.cos(t)+y*np.sin(t))/P)+np.cos(2*np.pi*(-x*np.sin(t)+y*np.cos(t))/P))/2
    m=np.clip((D-(1-T))*6+.5,0,1);m[D<.03]=0;m*=(a>th)
    m=m.reshape(H,k,W,k).mean((1,3));al=(np.round(m*7)/7*255).astype('uint8')
    pal=Image.fromarray((al//36).clip(0,7).astype('uint8'),'P');pal.putpalette([c for _ in range(8) for c in INK[ink]]);pal.save(f'{O}/{o}.png',transparency=bytes(min(255,i*36+(3 if i==7 else 0)) for i in range(8)),optimize=True)
J=[('team','k_a_team.png',2300,9,45,'k',None,.75,2,97,3),('punta','k_punta.png',1500,11,45,'k',(0,0,1,.79),.7,2,97,2),('jurado','k_jurado.png',2300,9,45,'k',None,.6,2,98,2),('mano','k_mano.png',1400,10,45,'k',None,.8,2,99,5),
('set_y','a_set.png',1900,9,45,'y',None,1.1,25,99.5,1,1),('arena_y','a_arena.png',2300,9,45,'y',None,1.1,25,99.5,1,1),('mesa_k','mesa.png',2300,10,45,'k',None,1.,3,97),('team_y','a_team.png',2300,9,45,'y',None,1.1,15,99)]
J+=[(c,c+'.png',1100,10,45,'k',None,.6,2,98) for c in('c_auto','c_depto','c_electro','c_hogar','c_recre')]
J+=[(e,'z_'+e+'.png',1300,13,45,'k',None,.8,5,97,1.001,1) for e in('e_original','e_deluxe','e_famosos','e_solidaria')]
J=[j if j[0][:2]!='e_' else j+(None,.5) for j in J]+[('e_boutique','z_e_boutique.png',1300,13,45,'k',(0,0,1,.80),.8,5,97,1.001,1,None,.5),('e_luxury','e_luxury.png',1500,13,45,'g',(0,0,1,.97),1.3,62,99.5,1,1),('e_original_y','e_original.png',1500,13,45,'y',None,1.2,45,99.5,1,1)]
def go(j):ht(*j)
with X(4) as x:list(x.map(go,J))
