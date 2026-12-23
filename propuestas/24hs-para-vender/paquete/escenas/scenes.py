from lib import *
def neo(c,cam_s=2.6,li=20):
    m=mat(em=li,emc=c);t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');lp=t.nodes.new('ShaderNodeLightPath');mr=t.nodes.new('ShaderNodeMapRange');mr.inputs[3].default_value=li;mr.inputs[4].default_value=cam_s*.42;t.links.new(lp.outputs['Is Camera Ray'],mr.inputs[0]);t.links.new(mr.outputs[0],b.inputs['Emission Strength']);return m
def marble(base,vein,rough=.08,sc=1.2):
    m=mat(base,rough,coat=.5);t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED');n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=9;n.inputs['Distortion'].default_value=2.2;r=t.nodes.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].position=.47;e[0].color=(*base,1);e[1].position=.53;e[1].color=(*base,1);k=e.new(.5);k.color=(*vein,1);tc=t.nodes.new('ShaderNodeTexCoord');t.links.new(tc.outputs['Object'],n.inputs['Vector']);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs['Base Color']);return m
def grad(stops,s=1):
    m=D.materials.new('g');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;o=N('ShaderNodeOutputMaterial');e=N('ShaderNodeEmission');r=N('ShaderNodeValToRGB');sp=N('ShaderNodeSeparateXYZ');tc=N('ShaderNodeTexCoord');t.links.new(tc.outputs['Generated'],sp.inputs[0]);t.links.new(sp.outputs[2],r.inputs[0]);t.links.new(r.outputs[0],e.inputs[0]);t.links.new(e.outputs[0],o.inputs[0]);e.inputs[1].default_value=s
    el=r.color_ramp.elements
    for i,(p,c) in enumerate(stops):
        q=el[i] if i<2 else el.new(p);q.position=p;q.color=(*c,1)
    return m
def base(rough=.13,**k):
    global fl,bk,ch,gl,st,wh,off
    reset(**k);fl=mat((.008,.008,.012),rough,bump=.02,bscale=3);bk=mat((.008,.008,.01),.45);ch=mat((.8,.8,.85),.15,1);gl=mat((.005,.006,.01),.04,coat=1);st=mat((.55,.57,.62),.22,1);wh=mat((.8,.8,.8),.3);off=mat((.022,.022,.03),.5)
def paint(c,m=.3):return mat(c,.2,m,coat=1)
CL=lambda i:C if i<18 else Y if i<22 else Z
def arena(r0=13,tiers=9,a0=0,a1=360,n=900,seed=1):
    for i in range(tiers):
        r=r0+i*1.1;tube([(r*math.cos(math.radians(a)),r*math.sin(math.radians(a)),i*.462+1.15) for a in range(a0,a1+1,3)],.018 if i%3 else .05,neo(R if i%3==0 else C,1.6 if i%3==0 else .5,3))
    crowd(n,r0+.4,r0+tiers*1.1,a0,a1,mat((.02,.02,.03),.6),seed=seed,lights=[neo(W,5,4),neo(C,3,4),neo(R,3,4)])
def cover():
    base(spp=40);box(0,0,-.05,120,120,.1,fl,0);arena(15,10,-5,185,900)
    cyl(0,3,.2,10,.4,mat((.012,.012,.018),.18),.03);ring(0,3,.42,9.95,.05,neo(C,3,14));ring(0,3,.04,10.1,.05,neo(R,3,14))
    cyl(0,4,.7,7,.7,mat((.012,.012,.018),.15),.03);ring(0,4,1.06,6.95,.05,neo(R,3,14))
    n24(0,10,8.3,2.1,neo(R,3,16),.15);ticks(0,10,8.3,5.8,7.0,lambda i:neo(CL(i),3,16),.15)
    car(-5.6,.2,.4,paint((.5,.004,.02)),gl,bk,ch,-.75,1.25,0,neo(W,6,9),neo(Z,4,9));car(5.8,.4,.4,paint((.75,.78,.82),.7),gl,bk,ch,math.pi+.75,1.25,.18,neo(W,6,9),neo(Z,4,9))
    s=1.05;fridge(-1.7,3,s,st,bk,.15);fridge(1.9,3.1,s,bk,st,-.15);tower(-3.3,4.4,s,1.5,3.1,mat((.05,.05,.07),.3),neo((1,.75,.35),2.5,4),.2,3);tower(3.6,4.6,s,1.3,2.5,mat((.05,.05,.07),.3),neo((1,.75,.35),2.5,4),-.2,5)
    washer(-.75,2.4,s,wh,ch,gl,.1);washer(.95,2.4,s,wh,ch,gl,-.1);tv(.1,3.3,s+.9,bk,neo(C,1.6,3),0,1.9);sofa(0,-.6,.4,mat((.6,.02,.22),.8,sheen=1),0,2.5);bike(-2.5,-1.5,.4,paint((1,.5,.02),.1),bk,.35,1.05)
    for x in(-9,-5.4,5.4,9):beam((x,12,17),(x*.45,-1,0),.12,2.2,C if abs(x)>6 else R,.55)
    light(-9,-9,9,0,1,1,1500,(.55,.85,1),5);light(9,-8,8,0,1,1,1300,(1,.6,.8),5);light(0,-6,11,0,1,1,900,W,4)
    cam((0,-19,3.2),(0,3,3.5),24);
def cover_v():
    cover();sc=bpy.context.scene;sc.render.resolution_x=1080;sc.render.resolution_y=1920;cam((0,-23,3.6),(0,3,5.6),30);sc.camera=bpy.context.scene.camera
def vend():
    base(spp=40,rough=.09);box(0,0,-.05,120,160,.1,fl,0);box(0,2,.1,3.4,34,.2,mat((.012,.012,.018),.12),.02)
    for s in(-1,1):
        box(s*1.7,2,.2,.05,34,.04,neo(C,3,16),0)
        for i in range(7):
            y=-6+i*4.2;box(s*8.6,y,4,.5,.9,8,mat((.012,.012,.02),.25),.02);box(s*8.3,y,4,.03,.12,7.8,neo(R if i%2 else C,2.6,9),0)
        random.seed(3)
    person(0,-5.4,.2,1.82,mat((.012,.012,.016),.5),math.pi)
    box(0,24,8,90,.1,26,grad([(0.05,(.02,.30,.42)),(1,(.0,.004,.02)),(.45,(.02,.05,.14))],.8),0);clock('24:00',0,18,6.6,4.6,neo(C,3,11),off,0,.2);ring(0,19,6.6,8.6,.12,neo(R,3,16),(math.pi/2,0,0))
    for x in(-4,4):beam((x,17,16),(x*.2,-1,0),.1,1.8,C,.5)
    light(0,6,7,0,-3,1.3,500,C,3);light(-3,-7,4,0,-3,1.2,60,R,2)
    cam((-1.0,-10,1.25),(1.9,8,4.4),27)
def top():
    base(spp=48,rough=.2);box(0,0,-.05,140,140,.1,fl,0);cyl(0,0,.15,11,.3,mat((.012,.012,.02),.2),.03);ring(0,0,.32,10.9,.07,neo(R,3,14))
    for i in range(24):
        a=math.pi/2-(i+.5)*math.pi/12;tube([(8.6*math.cos(a),8.6*math.sin(a),.34),(10.2*math.cos(a),10.2*math.sin(a),.34)],.11,neo(CL(i),3,14))
    cyl(0,0,.4,2.1,.5,mat((.02,.02,.03),.2),.03);ring(0,0,.67,2.05,.05,neo(R,3,14))
    for p in(P2,P4):tube([(a,c,1.0) for a,_,c in p],.11,neo(R,3,14),sc=.75)
    for i in range(5):
        a=math.pi/2-i*2*math.pi/5;x,y=5.6*math.cos(a),5.6*math.sin(a);c=[C,C,Y,C,Z][i];cyl(x,y,.45,1.85,.3,mat((.02,.02,.03),.2),.03);ring(x,y,.62,1.82,.06,neo(c,3,14));z=.6
        if i==0:car(x,y,z,paint((.5,.004,.02)),gl,bk,ch,.3,.75,0,neo(W,6,9),neo(Z,4,9))
        if i==1:tower(x,y,z,1.3,2.3,mat((.07,.07,.1),.3),neo((1,.75,.35),2.5,4),.2,3);tower(x+.9,y-.5,z,.8,1.4,mat((.07,.07,.1),.3),neo((1,.75,.35),2.5,4),.2,4)
        if i==2:fridge(x-.6,y+.2,z,st,bk,.2);washer(x+.35,y+.1,z,wh,ch,gl,-.1);tv(x+.1,y-.7,z,bk,neo(C,1.6,3),0,1.1)
        if i==3:sofa(x,y,z,mat((.6,.02,.22),.8,sheen=1),.2,2.2)
        if i==4:bike(x,y-.1,z,paint((1,.5,.02),.1),bk,.3,1.35)
        light(x,y-1,6,x,y,.6,260,W,1.4).visible_glossy=False
    arena(12.6,9,0,360,1100);light(0,-10,16,0,0,0,900,(.7,.8,1),6).visible_glossy=False;cam((0,-17,19.5),(0,-.6,0),31)
def zero():
    base(spp=40,rough=.08);box(0,0,-.05,120,120,.1,fl,0)
    box(0,15,6,80,.1,18,grad([(0.02,(.75,.02,.015)),(1,(.02,.0,.0)),(.4,(.22,.006,.006))],.9),0);clock('00:00',0,9,5.4,4.6,neo(Z,3.4,12),off,0,.2)
    person(0,-2.6,0,1.8,mat((.008,.006,.006),.8),0);ring(0,-2.6,.02,1.5,.04,neo(Z,3,14))
    for i in range(9):
        x=-12+i*3;box(x,13,5,.06,.06,10,neo(Z,.9,3),0)
    beam((0,-1,13),(0,-2.6,0),.1,1.7,Z,.5);light(0,3,6,0,0,1,500,Z,2);light(3,-5,3,0,0,1.3,40,(1,.4,.3),2)
    cam((0,-8,.7),(0,4,3.2),26)
def line():
    base(spp=40,rough=.12);box(0,0,-.05,120,120,.1,fl,0);box(0,9,5,80,.2,14,mat((.012,.01,.03),.6),0)
    for i in range(5):
        x=(i-2)*3.3;box(x,0,.25,2.9,2.4,.5,mat((.015,.015,.022),.18),.03);box(x,-1.21,.47,2.86,.03,.035,neo([R,C,Y,R,C][i],3,12),0);light(x,-3.5,6,x,0,1.2,330,W,1.6);light(x,3,4.5,x,0,1.2,160,[R,C,Y,R,C][i],1.5)
        beam((x,2.5,9),(x,.8,.5),.08,1.25,[R,C,Y,R,C][i],.4)
    car(-6.6,0,.5,paint((.5,.004,.02)),gl,bk,ch,-.75,.72,0,neo(W,6,9),neo(Z,4,9))
    tower(-3.55,0,.5,1.1,2.4,mat((.08,.08,.11),.3),neo((1,.75,.35),2.5,4),.35,3);tower(-2.6,.2,.5,.75,1.5,mat((.08,.08,.11),.3),neo((1,.75,.35),2.5,4),.35,4)
    fridge(-.45,.2,.5,mat((.62,.64,.68),.35,.4),bk,.25);washer(.62,-.15,.5,wh,ch,gl,.1)
    sofa(3.3,0,.5,mat((.6,.02,.22),.8,sheen=1),.25,2.2);bike(6.6,0,.5,paint((1,.5,.02),.1),bk,.3,1.35)
    cam((0,-24,3.1),(0,0,1.05),50)
def offer():
    base(spp=40,rough=.08);box(0,0,-.05,120,120,.1,fl,0)
    ticks(3,6,3.4,3.5,4.5,lambda i:neo(Y if i<1 else R,3,14),.1);ring(3,6.2,3.4,5,.03,neo(C,2.5,8),(math.pi/2,0,0))
    for i,(r,h) in enumerate(((2.6,.25),(2.0,.5),(1.45,.75))):cyl(3,0,h/2,r,h,mat((.015,.015,.022),.15),.02);ring(3,0,h+.01,r-.03,.025,neo([C,R,Y][i],3,12))
    tv(3,.35,1.85,bk,neo(C,1.3,3),0,2.1);box(3,.35,1.3,1.5,.5,1.1,bk,.03);washer(2.05,-.45,.75,wh,ch,gl,.15);washer(3.95,-.45,.75,st,bk,gl,-.15)
    beam((3,1,12),(3,0,.6),.15,2.6,Y,.8);light(3,-4,7,3,0,1.5,700,(1,.9,.7),2);light(-3,-4,4,3,0,1.2,260,R,3)
    for i in range(16):
        random.seed(i+2);x=random.uniform(-9,9.5);person(x,-5.2-random.random()*.9,-.95,1.75,mat((.006,.006,.008),.7),math.pi,random.choice((0,1,2)))
    cam((0,-12,1.75),(0,0,2.5),32)
def jury():
    base(spp=40,rough=.09);box(0,0,-.05,120,120,.1,fl,0);box(0,1,.4,15,5,.8,mat((.012,.012,.018),.15),.03);box(0,-1.51,.78,14.9,.03,.04,neo(R,3,14),0)
    for i,c in enumerate((Y,C,R)):
        x=(i-1)*4.6;ring(x,3.4,3.5,2.0,.09,neo(c,3,16),(math.pi/2,0,0));cyl(x,3.6,3.5,1.9,.05,mat(em=.16,emc=c),0,(math.pi/2,0,0))
        person(x,1.2,1.0,2.35,mat((.012,.012,.016),.6),0);box(x,.4,1.35,2.9,.8,1.1,mat((.02,.02,.03),.14),.05);box(x,-.02,1.86,2.86,.03,.04,neo(c,3,14),0);box(x,-.02,.86,2.86,.03,.03,neo(c,2,8),0)
        0
        beam((x,3,12),(x,1.2,1),.1,1.5,c,.55);light(x,-3,5.5,x,1.3,2.4,130,W,1.2);light(x,3,5,x,1.4,2.4,200,c,1)
    cam((0,-11.5,1.7),(0,1.4,2.6),30)
def boutique():
    base(spp=48,world=(.30,.19,.20));pl=mat((.62,.17,.13),.85,bump=.08,bscale=14);pw=mat((.74,.27,.20),.9,bump=.06,bscale=10)
    box(0,0,-.05,40,40,.1,pl,0);box(0,5,5,40,.3,14,pw,0)
    def arch(x,y,w,h,t,m):
        p=[(x-w/2,y,0),(x-w/2,y,h)]+[(x+w/2*math.cos(math.pi-a*math.pi/24),y,h+w/2*math.sin(math.pi-a*math.pi/24)) for a in range(1,24)]+[(x+w/2,y,h),(x+w/2,y,0)];o=tube(p,t,m);o.data.bevel_resolution=8
    for i in range(4):arch(3.2,4.4-i*.75,6.4-i*0,2.9,.22,mat([(.70,.22,.16),(.55,.10,.08),(.42,.05,.05),(.88,.48,.42)][i],.8)) if i<3 else None
    n24(3.1,1.6,1.95,1.02,mat((.95,.70,.45),.2,1),.13);
    g=mat((.95,.62,.25),.18,1);cr=mat((.93,.86,.78),.7)
    cyl(5.6,-.4,.45,.55,.9,cr,.03);cyl(6.7,.6,.75,.5,1.5,pl,.03);cyl(1.0,-.7,.3,.65,.6,pl,.03);cyl(4.3,-1.0,.2,.7,.4,cr,.03)
    box(1.0,-.7,.95,.75,.32,.55,mat((.35,.02,.05),.4,coat=.4),.09);tube([(1+.26*math.cos(a*math.pi/20),-.7,1.2+.34*math.sin(a*math.pi/20)) for a in range(21)],.025,mat((.35,.02,.05),.4));box(1.0,-.875,1.0,.12,.03,.09,g,.01)
    box(5.6,-.4,1.2,.34,.2,.56,mat((1,.75,.6),.02,trans=.9),.05);cyl(5.6,-.4,1.58,.09,.2,g,.01)
    for k in range(3):cyl(4.3,-1.0,.48+k*.02,.3-k*.05,.03,g,.01)
    ring(4.3,-1.0,.78,.27,.035,g,(math.pi/2-.2,0,0));ball(4.3,-1.02,1.09,.075,mat((.9,1,1),.0,trans=1))
    v=ball(6.7,.6,1.85,.36,cr,(1,1,1.05));cyl(6.7,.6,2.28,.12,.4,cr,.02)
    for k in range(9):
        random.seed(k);a=random.uniform(-1,1);tube([(6.7,.6,2.4),(6.7+a*.3,.5,3.0),(6.7+a*.75,.4+random.uniform(-.3,.3),3.3+random.random()*.5)],.012,mat((.45,.2,.08),.8));ball(6.7+a*.75,.4,3.35+random.random()*.45,.09,mat((.98,.8,.6),.9))
    s=D.lights.new('s','SUN');s.energy=3.4;s.angle=.02;s.color=(1,.86,.7);o=D.objects.new('s',s);bpy.context.scene.collection.objects.link(o);o.rotation_euler=(math.radians(48),math.radians(8),math.radians(-38))
    cam((0,-12,2.1),(0,0,2.35),32)
def deluxe():
    base(spp=40,rough=.07);g=mat((1,.6,.2),.16,1);box(0,0,-.05,120,120,.1,mat((.006,.005,.004),.07),0)
    for i in range(26):box(-13+i*1.05,7.5+.6*math.sin(i*.6),3.5,.8,.12,8,mat((.03,.024,.018),.2,.6),.02)
    cyl(2.9,1,.15,3.4,.3,mat((.015,.012,.01),.12),.03);ring(2.9,1,.31,3.36,.04,neo(G,3,16))
    car(2.9,1,.3,paint((.006,.006,.008),.5),gl,bk,g,-.72,1.18,.07,neo(W,6,9),neo(Z,4,9))
    ring(2.9,6.3,3.7,3.3,.12,g,(math.pi/2,0,0));ring(2.9,6.6,3.7,3.45,.05,neo(G,3,18),(math.pi/2,0,0));n24(2.9,6.1,3.9,1.25,g,.13)
    light(2.9,-2,9,2.9,1,0,900,(1,.85,.65),5);light(9,-4,4,3,1,1,600,(1,.65,.3),3);light(3,2,8,3,7,4,800,(1,.75,.45),2)
    cam((0,-11,1.5),(0,1,2.35),32)
def famosos():
    base(spp=40,rough=.12);box(0,0,-.05,120,120,.1,fl,0);box(3,2,.02,3.4,40,.05,mat((.55,.003,.012),.85,sheen=1),.01)
    n24(3,12,4.6,1.9,neo(R,3,16),.12);ring(3,12.3,4.6,5.2,.08,neo(W,3,14),(math.pi/2,0,0))
    person(3,-.6,.05,1.86,mat((.02,.018,.02),.35,coat=.6),0,1)
    random.seed(5);fm=neo(W,60,120);sk=mat((.01,.01,.012),.6);k=0
    for s in(-1,1):
        for i in range(9):
            for j in range(2):
                x=3+s*(2.5+j*1.0+random.random()*.3);y=-3.4+i*1.25+random.random()*.5;h=random.uniform(1.65,1.85);person(x,y,j*.35,h,sk,-s*math.pi/2+random.uniform(-.2,.2))
                bx=x-s*.26;bz=j*.35+h*.93;box(bx,y,bz,.16,.2,.14,bk,.02);k+=1
                if k%3==0:ball(bx-s*.12,y,bz+.13,.10,fm)
        for i in range(8):cyl(3+s*1.9,-3+i*1.6,.5,.03,1,mat((1,.6,.2),.2,1),0)
    for x in(-3,9):beam((x,11,13),(3,-.5,0),.1,1.7,W,.4)
    light(3,-5,5,3,-.6,1.3,240,W,1.5);light(3,4,5,3,-.6,1.4,380,(1,.6,.75),2)
    cam((.6,-8.2,1.5),(.1,1,2.45),30)
def solidaria():
    base(spp=40,world=(.10,.05,.06));box(0,34,14,140,.1,42,grad([(0.12,(1,.42,.12)),(1,(.02,.03,.12)),(.3,(.85,.2,.14)),(.5,(.28,.08,.22))],1.1),0);box(0,0,-.05,120,68,.1,mat((.02,.015,.02),.25,bump=.05),0)
    random.seed(4);lm=[neo((1,.55,.15),3.2,16),neo((1,.75,.35),3.2,16),neo((1,.35,.12),2.8,16)]
    def lantern(x,y,z,s):box(x,y,z,.3*s,.3*s,.38*s,random.choice(lm),.05*s,random.random())
    for p in(P2,P4):
        for a,b in zip(p,p[1:]):
            L=math.dist(a,b);n=max(1,round(L/.115))
            for i in range(n):
                t=i/n;lantern(3.4+(a[0]+(b[0]-a[0])*t)*2.05+random.uniform(-.05,.05),8+random.uniform(-.3,.3),5.6+(a[2]+(b[2]-a[2])*t)*2.05,.62)
    for i in range(70):lantern(random.uniform(-13,15),random.uniform(9,24),random.uniform(1.5,14),random.uniform(.5,1))
    sk=mat((.012,.008,.01),.7);random.seed(8)
    for i in range(34):
        y=random.uniform(-4.5,3.5);person(random.uniform(-9,10),y,-.25,random.uniform(1.3,1.88),sk,math.pi+random.uniform(-.3,.3),random.choice((0,1,2,1)))
    cam((0,-12,1.9),(0,2,3.5),30)
def luxury():
    base(spp=48,rough=.03);mw=marble((.82,.81,.79),(.30,.28,.27),.1,.9);g=mat((.95,.7,.35),.15,1);box(0,0,-.05,60,60,.1,marble((.012,.013,.018),(.35,.27,.14),.035,.6),0)
    for i in range(6):
        for s in(-1,1):
            y=-2+i*2.6;x=3+s*5.2;cyl(x,y,3.6,.42,7.2,mw,.02);box(x,y,.12,1.2,1.2,.24,mw,.03);cyl(x,y,.3,.55,.12,g,.03);cyl(x,y,6.7,.52,.1,g,.02)
    box(3,16,4,16,.2,10,mw,0);ring(3,15.6,4.1,2.9,.07,neo((1,.86,.62),3.5,18),(math.pi/2,0,0));n24(3,15.5,4.2,1.15,g,.09)
    for i in range(3):ring(3,2+i*4,6.9,3.2,.05,neo((1,.88,.7),3.5,16))
    car(3,1.2,0,mat((.86,.87,.9),.16,.75,coat=1),gl,bk,ch,-.95,1.12,-.05,neo(W,6,9),neo(Z,4,9))
    light(3,-1,6.6,3,1.2,0,650,(1,.94,.85),4);light(-3,-6,4,3,1,1,300,(.75,.85,1),3);light(3,10,6.5,3,15,3,600,(1,.9,.75),3)
    cam((-.3,-9.6,1.35),(-.3,1,2.2),30)
def win():
    base(spp=40,rough=.1);box(0,0,-.05,120,120,.1,fl,0);arena(13,9,10,170,500,4)
    for i,(r,h) in enumerate(((3.4,.3),(2.5,.6),(1.6,.95))):cyl(-3.4,0,h/2,r,h,mat((.02,.016,.012),.15),.02);ring(-3.4,0,h+.01,r-.03,.03,neo([R,C,Y][i],3,12))
    person(-3.4,0,.95,1.85,mat((.02,.02,.025),.4),0,3);ring(-3.4,7,4.4,4.2,.11,neo(Y,3,16),(math.pi/2,0,0));cyl(-3.4,7.3,4.4,4.1,.05,mat(em=.10,emc=Y),0,(math.pi/2,0,0));ticks(-3.4,7,4.4,3.1,3.8,lambda i:neo(C,3,14),.09)
    random.seed(9);ms=[mat((1,.6,.12),.25,.9),mat(R,.4),mat(C,.4),mat((.9,.9,.9),.3)]
    for i in range(420):
        o=box(random.uniform(-10,8),random.uniform(-7,5),random.uniform(.1,8.5),.09,.16,.004,random.choice(ms),0);o.rotation_euler=tuple(random.uniform(0,6.28) for _ in range(3))
    for x in(-8,1.2):beam((x,6,13),(-3.4,0,.5),.1,1.9,Y,.6)
    light(-3.4,-5,7,-3.4,0,2,800,(1,.85,.6),3);light(3,-6,4,-3,0,3,400,R,3);light(-9,-4,5,-3,0,3,400,C,3)
    cam((0,-10.5,1.3),(0,0,3.0),30,2.2,10.8)
def world():
    base(spp=48,rough=.25);box(0,0,-.05,300,300,.1,mat((.006,.007,.013),.3),0);random.seed(2)
    hubs=[(-9,-3,C),(4,3,R),(15,-2,Y),(-20,14,R),(13,19,C),(30,20,Y),(-2,24,Y)]
    bm=mat((.018,.02,.035),.35);ws=[neo((1,.7,.35),1.8,2),neo((.5,.75,1),1.6,2)]
    for i in range(1100):
        x=random.uniform(-52,56);y=random.uniform(-14,62)
        if min(math.dist((x,y),h[:2])for h in hubs)<5.2:continue
        h=random.expovariate(.8)*1.1+.3;w=random.uniform(.5,1.2);box(x,y,h/2,w,w,h,bm,0)
        for k in range(3):
            if random.random()<.75:box(x+random.uniform(-.3,.3)*w,y-w*.505,random.random()*h*.9+.05,w*random.uniform(.1,.35),.01,.07,random.choice(ws),0)
    for x,y,c in hubs:
        cyl(x,y,.4,3.3,.8,mat((.02,.02,.03),.2),.05);ring(x,y,.85,3.25,.08,neo(c,3,14))
        for i in range(24):a=i*math.pi/12;tube([(x+2.2*math.cos(a),y+2.2*math.sin(a),.85),(x+2.9*math.cos(a),y+2.9*math.sin(a),.85)],.07,neo(c,3,12))
        beam((x,y,16),(x,y,.8),1.6,1.7,c,.35)
    a=hubs[0]
    for b in hubs[1:]:
        L=math.dist(a[:2],b[:2]);tube([(a[0]+(b[0]-a[0])*t/40,a[1]+(b[1]-a[1])*t/40,.9+L*.28*math.sin(math.pi*t/40)) for t in range(41)],.045,neo(W,2.5,4))
    light(0,-20,30,0,10,0,5000,(.4,.5,1),20);cam((-2,-27,14.5),(3,8,.5),30)
def casting():
    base(spp=40,rough=.07);box(0,0,-.05,120,120,.1,fl,0);box(0,16,7,90,.1,20,grad([(0.03,(.34,.02,.16)),(1,(.004,.0,.012)),(.4,(.09,.006,.06))],.8),0)
    cyl(3.2,0,.15,2.1,.3,mat((.015,.015,.022),.14),.03);ring(3.2,0,.31,2.06,.035,neo(Y,3,14));ring(3.2,7,4.2,4.4,.1,neo(R,3,16),(math.pi/2,0,0));ticks(3.2,7,4.2,3.2,4.0,lambda i:neo(C if i else Y,3,14),.09)
    cyl(3.2,0,.34,.32,.05,ch,.02);cyl(3.2,0,1.0,.022,1.35,ch,0);tube([(3.2,0,1.67),(3.1,-.12,1.75)],.02,ch);cyl(3.06,-.17,1.78,.035,.26,bk,.01,(math.radians(62),0,math.radians(-35)));ball(2.98,-.27,1.84,.075,ch)
    beam((3.2,1,12),(3.2,0,.3),.15,2.0,Y,1.0);light(3.2,-1,9,3.2,0,1,700,(1,.88,.6),1.5);light(0,-5,3,3.2,0,1.2,160,W,2)
    for i,x in enumerate((-3.6,-2.5,-1.4,-.3)):person(x,3.2+i*.5,0,1.72+.04*i,mat((.008,.006,.01),.6),0)
    cam((0,-9,1.35),(0,1,2.4),30)
def token():
    base(spp=48,rough=.06);g=mat((1,.62,.2),.2,1);g2=mat((.75,.4,.1),.32,1);box(0,0,-.05,120,120,.1,mat((.006,.006,.012),.06),0);box(0,16,7,90,.1,20,grad([(0.03,(.02,.12,.20)),(1,(.0,.002,.01)),(.4,(.008,.03,.07))],.8),0)
    def coin(x,y,z,r,rx,rz,rich=True):
        e=D.objects.new('e',None);bpy.context.scene.collection.objects.link(e);o=[cyl(0,0,0,r,.16*r,g2,.02,(math.pi/2,0,0)),ring(0,-.08*r,0,r*.95,.055*r,g,(math.pi/2,0,0)),ring(0,.08*r,0,r*.95,.055*r,g,(math.pi/2,0,0))]
        if rich:
            o.append(ring(0,-.085*r,0,r*.62,.012*r,g,(math.pi/2,0,0)))
            for i in range(24):
                a=i*math.pi/12+math.pi/24;o.append(tube([(.7*r*math.cos(a),-.09*r,.7*r*math.sin(a)),(.84*r*math.cos(a),-.09*r,.84*r*math.sin(a))],.02*r,neo(C,3,.8)))
            for p in(P2,P4):o.append(tube(p,.13,g,False,(0,-.1*r,0),(0,0,0),.245*r))
        for q in o:q.parent=e
        e.location=(x,y,z);e.rotation_euler=(rx,0,rz)
    coin(3.2,1,2.75,2.35,0,.38);random.seed(3)
    for i in range(26):
        x=random.uniform(-1,8);y=random.uniform(-2.5,4.5);coin(x,y,.06+.07*(i%3),.45,math.pi/2,random.random()*6,False)
    light(-2,-6,6,3.2,1,2.6,1100,(1,.9,.7),4);light(8,-4,3,3.2,1,2.6,450,(1,.55,.75),3);light(3,5,8,3.2,1,3,700,R,3);cam((0,-9.6,1.6),(0,1,2.45),30)
def comer():
    base(spp=40,rough=.1);box(0,0,-.05,120,120,.1,fl,0);kb=mat((.42,.24,.11),.75,bump=.05,bscale=20);tp=mat((.75,.55,.3),.4);random.seed(12)
    box(2.6,6,.25,3.6,30,.5,mat((.02,.02,.03),.3,.4),.03)
    for s in(-1,1):box(2.6+s*1.82,6,.5,.05,30,.05,neo(C if s<0 else R,3,14),0)
    def cart(x,y,z,a,b,h,rz):
        box(x,y,z+h/2,a,b,h,kb,.02,rz);box(x,y,z+h/2,a*.16,b*1.004,h*1.006,tp,.0,rz)
    for i in range(9):
        y=-3.5+i*2.5;w=random.uniform(1.2,1.7);h=random.uniform(.9,1.5);cart(2.6+random.uniform(-.25,.25),y,.5,w,1.1,h,random.uniform(-.2,.2))
        if i%2==0:cart(2.6+random.uniform(-.2,.2),y,.5+h,w*.6,.8,.65,random.uniform(-.4,.4))
    for i in range(5):
        y=1+i*3.4;tube([(2.6-3.2,y,0),(2.6-3.2,y,5.2),(2.6+3.2,y,5.2),(2.6+3.2,y,0)],.08,neo([R,C,Y,R,C][i],3,14))
    n24(2.6,20,4.6,1.7,neo(R,3,18),.16);ring(2.6,20.4,4.6,4.4,.12,neo(C,3,16),(math.pi/2,0,0))
    light(-3,-7,5,2.6,-1,1,700,(1,.85,.7),3);light(8,-3,4,2.6,0,1,350,R,2);cam((-.6,-10,2.3),(.6,2,2.2),30)
def spons():
    base(spp=48);box(0,0,-.05,140,140,.1,fl,0);arena(15,10,-5,185,900);cyl(0,3,.2,9,.4,mat((.012,.012,.018),.18),.03);ring(0,3,.42,8.95,.05,neo(R,3,14))
    pan=mat((.9,.9,.9),.5,em=.55,emc=(1,1,1))
    for a,w in((-32,6.4),(0,8.6),(32,6.4)):
        r=math.radians(a);x=13*math.sin(r);y=3+9*math.cos(r)-(0 if a==0 else -.4);z=8.6 if a==0 else 7.8;box(x,y,z,w,.25,w*.5,bk,.05,-r);box(x-.16*math.sin(r),y-.16*math.cos(r),z,w*.95,.02,w*.45,pan,0,-r);tube([(-w/2,-.1,-w*.25),(w/2,-.1,-w*.25)],.05,neo([Y,R,C][(a+32)//32],3,14),False,(x,y-.1,z),(0,0,-r))
    for i in range(5):
        a=math.radians(200+i*35);x,y=6.2*math.cos(a),3+6.2*math.sin(a);c=[C,Y,R,Y,C][i];cyl(x,y,.55,1.1,.3,bk,.03);ring(x,y,.71,1.07,.04,neo(c,3,14));person(x,y,.7,1.8,mat((.02,.02,.026),.5),0,i%2);light(x,y-1,5,x,y,1.5,90,W,.8)
    for x in(-9,9):beam((x,12,17),(x*.4,1,0),.12,2.2,C,.5)
    cam((0,-17,3.0),(0,3,4.6),25)
if __name__=='__main__':
    sc=float(sys.argv[1])
    for n in sys.argv[2:]:
        globals()[n]()
        if sc<1:bpy.context.scene.cycles.samples=12
        out(('p_' if sc<1 else '')+n,sc)
