import sys,numpy as np
from PIL import Image,ImageFilter
for n in sys.argv[2:]:
    im=Image.open(f'r/{n}.jpg').convert('RGB');a=np.asarray(im).astype(float)/255;W=im.width
    mx=a.max(2,keepdims=True);sat=(mx-a.min(2,keepdims=True))/(mx+1e-6);light=n.replace('p_','') in('boutique','luxury','solidaria')
    m=np.clip((mx-.62)/.38,0,1)*(np.clip(sat*1.6,0,1)*.9+.25);h=Image.fromarray((np.clip(a*m,0,1)*255).astype('uint8'));g=np.zeros_like(a)
    for r,k in((.004,.55),(.013,.55),(.045,.6)):g+=np.asarray(h.filter(ImageFilter.GaussianBlur(W*r))).astype(float)/255*k
    a=1-(1-a)*(1-np.clip(g*(.45 if light else 1.15),0,1))
    H=im.height;y,x=np.mgrid[0:H,0:W];v=1-.28*np.clip((((x/W-.5)*1.25)**2+((y/H-.5)*1.25)**2)*1.6,0,1);a*=v[...,None]
    a+=np.random.default_rng(1).normal(0,.011,(H,W,1));Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(f'{sys.argv[1]}/{n}.jpg',quality=88)
