import bpy,math,random,sys
from mathutils import Vector
C=(.015,.75,1);R=(1,.035,.42);Y=(1,.62,.03);Z=(1,.03,.02);W=(1,1,1);G=(1,.55,.16)
D=bpy.data;S=None
def reset(w=1920,h=1080,spp=48,world=(.002,.002,.006),haze=0):
    global S
    bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
    S.render.engine='CYCLES';c=S.cycles;c.samples=spp;c.use_denoising=True;c.denoiser='OPENIMAGEDENOISE';c.max_bounces=5;c.volume_bounces=0;c.sample_clamp_indirect=4;c.use_adaptive_sampling=True;c.adaptive_threshold=.03
    S.render.resolution_x=w;S.render.resolution_y=h;S.view_settings.view_transform='AgX';S.view_settings.look='AgX - High Contrast'
    wd=D.worlds.new('w');S.world=wd;wd.use_nodes=True;n=wd.node_tree.nodes['Background'] if 'Background' in wd.node_tree.nodes else wd.node_tree.nodes.new('ShaderNodeBackground')
    n.inputs[0].default_value=(*world,1)
    S.render.image_settings.file_format='JPEG';S.render.image_settings.quality=93
def mat(col=(.02,.02,.025),rough=.35,metal=0,em=0,emc=None,trans=0,coat=0,sheen=0,bump=0,bscale=8):
    m=D.materials.new('m');m.use_nodes=True;t=m.node_tree;b=next(n for n in t.nodes if n.type=='BSDF_PRINCIPLED')
    b.inputs['Base Color'].default_value=(*col,1);b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Transmission Weight'].default_value=trans;b.inputs['Coat Weight'].default_value=coat;b.inputs['Sheen Weight'].default_value=sheen
    if em:b.inputs['Emission Color'].default_value=(*(emc or col),1);b.inputs['Emission Strength'].default_value=em
    if bump:
        n=t.nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=bscale;n.inputs['Detail'].default_value=6;u=t.nodes.new('ShaderNodeBump');u.inputs['Strength'].default_value=bump;t.links.new(n.outputs[0],u.inputs['Height']);t.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def put(o,m):o.data.materials.clear();o.data.materials.append(m);return o
def box(x,y,z,sx,sy,sz,m,bev=.03,rz=0):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z),rotation=(0,0,rz));o=bpy.context.object;o.scale=(sx,sy,sz);bpy.ops.object.transform_apply(location=False,rotation=False)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return put(o,m)
def cyl(x,y,z,r,h,m,bev=.02,rot=(0,0,0),v=96):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=(x,y,z),rotation=rot,vertices=v);o=bpy.context.object
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE'
    bpy.ops.object.shade_auto_smooth();return put(o,m)
def ball(x,y,z,r,m,sc=(1,1,1)):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r,location=(x,y,z),segments=32,ring_count=16);o=bpy.context.object;o.scale=sc;bpy.ops.object.shade_smooth();return put(o,m)
def tube(pts,r,m,cyc=False,loc=(0,0,0),rot=(0,0,0),sc=1,smooth=False):
    c=D.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=5;c.use_fill_caps=True;s=c.splines.new('POLY');s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts):p.co=(*q,1)
    s.use_cyclic_u=cyc;o=D.objects.new('t',c);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;o.scale=(sc,)*3;c.materials.append(m);return o
def circ(r,n=128,z=0):return[(r*math.cos(a*2*math.pi/n),r*math.sin(a*2*math.pi/n),z) for a in range(n)]
def ring(x,y,z,r,t,m,rot=(0,0,0)):return tube(circ(r),t,m,True,(x,y,z),rot)
def light(x,y,z,tx,ty,tz,e,col=W,size=1,spot=None,blend=.4):
    l=D.lights.new('l','SPOT' if spot else 'AREA');l.energy=e;l.color=col
    if spot:l.spot_size=math.radians(spot);l.spot_blend=blend;l.shadow_soft_size=size*.2
    else:l.size=size
    o=D.objects.new('l',l);S.collection.objects.link(o);o.location=(x,y,z);o.rotation_euler=(Vector((tx,ty,tz))-Vector((x,y,z))).to_track_quat('-Z','Y').to_euler();return o
def beam(a,b,r1,r2,col,s):
    # haz de luz falso: cono con emisión aditiva que se apaga hacia la punta y los bordes
    a,b=Vector(a),Vector(b);d=b-a
    bpy.ops.mesh.primitive_cone_add(vertices=64,radius1=r2,radius2=r1,depth=d.length,end_fill_type='NOTHING',location=(a+b)/2,rotation=(-d).to_track_quat('Z','Y').to_euler());o=bpy.context.object;bpy.ops.object.shade_smooth()
    m=D.materials.new('bm');m.use_nodes=True;t=m.node_tree;t.nodes.clear();N=t.nodes.new;L=t.links.new
    out=N('ShaderNodeOutputMaterial');add=N('ShaderNodeAddShader');tr=N('ShaderNodeBsdfTransparent');em=N('ShaderNodeEmission');lw=N('ShaderNodeLayerWeight');lw.inputs[0].default_value=.35;tc=N('ShaderNodeTexCoord');sp=N('ShaderNodeSeparateXYZ');mr=N('ShaderNodeMapRange');mu=N('ShaderNodeMath');mu.operation='MULTIPLY';inv=N('ShaderNodeMath');inv.operation='SUBTRACT';inv.inputs[0].default_value=1;pw=N('ShaderNodeMath');pw.operation='POWER';pw.inputs[1].default_value=2.2;m2=N('ShaderNodeMath');m2.operation='MULTIPLY';m2.inputs[1].default_value=s
    L(tc.outputs['Generated'],sp.inputs[0]);L(sp.outputs[2],pw.inputs[0]);L(lw.outputs['Facing'],inv.inputs[1]);L(pw.outputs[0],mu.inputs[0]);L(inv.outputs[0],mu.inputs[1]);L(mu.outputs[0],m2.inputs[0]);em.inputs[0].default_value=(*col,1);L(m2.outputs[0],em.inputs[1]);L(tr.outputs[0],add.inputs[0]);L(em.outputs[0],add.inputs[1]);L(add.outputs[0],out.inputs[0])
    o.visible_shadow=False;return put(o,m)
def cam(p,t,lens=35,f=None,fd=None):
    c=D.cameras.new('c');c.lens=lens;c.clip_end=2000;o=D.objects.new('c',c);S.collection.objects.link(o);o.location=p;v=Vector(t)-Vector(p);o.rotation_euler=v.to_track_quat('-Z','Y').to_euler();S.camera=o
    if f:c.dof.use_dof=True;c.dof.aperture_fstop=f;c.dof.focus_distance=fd or v.length
def arc(cx,cz,r,a,b,n=40):return[(cx+r*math.cos(math.radians(a+(b-a)*i/n)),0,cz+r*math.sin(math.radians(a+(b-a)*i/n))) for i in range(n+1)]
# el 24 de neón de la marca, alto 3, centrado
P2=arc(-1.02,.78,.72,190,-38)+[(-1.74,0,-1.5),(-.24,0,-1.5)]
P4=[(1.24,0,-1.5),(1.24,0,1.5),(.02,0,-.55),(1.72,0,-.55)]
def n24(x,y,z,sc,m,t=.09,rot=(0,0,0)):
    for p in(P2,P4):tube(p,t,m,False,(x,y,z),rot,sc)
def ticks(x,y,z,r1,r2,mf,t=.1,rot=(0,0,0),n=24):
    for i in range(n):
        a=math.pi/2-(i+.5)*2*math.pi/n;tube([(r1*math.cos(a),0,r1*math.sin(a)),(r2*math.cos(a),0,r2*math.sin(a))],t,mf(i),False,(x,y,z),rot)
SEG={'0':'abcdef','1':'bc','2':'abged','3':'abgcd','4':'fgbc','5':'afgcd','6':'afgedc','7':'abc','8':'abcdefg','9':'abcdfg'}
SP={'a':(0,1,1),'g':(0,0,1),'d':(0,-1,1),'f':(-.5,.5,0),'b':(.5,.5,0),'e':(-.5,-.5,0),'c':(.5,-.5,0)}
def clock(t,x,y,z,h,on,off,rz=0,dep=.12):
    w=0;items=[]
    for ch in t:
        if ch==':':items.append((ch,w+.1));w+=.5
        else:items.append((ch,w+.5));w+=1.45
    w-=.45;s=h/2.2;ca,sa=math.cos(rz),math.sin(rz)
    for ch,px in items:
        q=(px-w/2)*s
        if ch==':':
            for k in(-.4,.4):box(x+q*ca,y+q*sa,z+k*s,.2*s,dep*s,.2*s,on,0,rz)
            continue
        for k,(dx,dz,hz) in SP.items():
            u=q+dx*s;box(x+u*ca,y+u*sa,z+dz*s,(.8 if hz else .2)*s,dep*s,(.2 if hz else .8)*s,on if k in SEG[ch] else off,.05*s,rz)
def person(x,y,z,h,m,rz=0,pose=0):
    s=h/1.8;ca,sa=math.cos(rz),math.sin(rz)
    g=lambda a,b,c:(x+(a*ca-b*sa)*s,y+(a*sa+b*ca)*s,z+c*s)
    mb=D.metaballs.new('p');mb.resolution=max(.02,.04*s);mb.render_resolution=max(.012,.022*s);mb.threshold=.3;o=D.objects.new('p',mb);S.collection.objects.link(o);mb.materials.append(m)
    def seg(a,b,r1,r2,n=14):
        for i in range(n):
            k=i/(n-1);e=mb.elements.new();e.co=g(*[a[j]+(b[j]-a[j])*k for j in range(3)]);e.radius=(r1+(r2-r1)*k)*s*1.45
    seg((-.13,0,.04),(-.09,0,.9),.06,.1);seg((.15,-.04,.04),(.09,0,.9),.06,.1);seg((0,0,.92),(0,0,1.38),.14,.155);seg((-.15,0,1.4),(.15,0,1.4),.085,.085);seg((0,0,1.46),(0,0,1.55),.06,.06,4);seg((0,-.01,1.62),(0,-.01,1.71),.1,.1,3)
    if pose in(1,3):seg((-.2,0,1.42),(-.42,-.05,1.75),.06,.05);seg((-.42,-.05,1.75),(-.36,-.05,2.12),.05,.045)
    else:seg((-.22,0,1.4),(-.3,0,1.12),.06,.05);seg((-.3,0,1.12),(-.26,-.12,.86),.05,.045)
    if pose in(2,3):seg((.2,0,1.42),(.42,-.05,1.75),.06,.05);seg((.42,-.05,1.75),(.36,-.05,2.12),.05,.045)
    else:seg((.22,0,1.4),(.32,0,1.14),.06,.05);seg((.32,0,1.14),(.28,-.14,.9),.05,.045)
    return o
def crowd(n,rmin,rmax,a0,a1,m,step=.42,seed=1,lights=None):
    random.seed(seed);base=person(0,0,-500,1.75,m);dg=bpy.context.evaluated_depsgraph_get();me=D.meshes.new_from_object(base.evaluated_get(dg));me.materials.clear();me.materials.append(m);D.objects.remove(base)
    for i in range(n):
        a=math.radians(random.uniform(a0,a1));r=rmin+int(random.random()*((rmax-rmin)/1.1))*1.1;zz=(r-rmin)*step+1.2;s=random.uniform(.92,1.08)
        o=D.objects.new('cw',me);S.collection.objects.link(o);o.scale=(s,s,s);o.location=(r*math.cos(a),r*math.sin(a),zz+500*s);o.rotation_euler=(0,0,a-math.pi/2+random.uniform(-.3,.3))
        if lights and random.random()<.16:ball(r*math.cos(a)*.985,r*math.sin(a)*.985,zz+random.uniform(1.6,2.1)*s,.045,random.choice(lights))
# productos
def fridge(x,y,z,m,k,rz=0):
    box(x,y,z+.95,.9,.75,1.9,m,.04,rz)
    ca,sa=math.cos(rz),math.sin(rz);q=lambda a,b:(x+a*ca-b*sa,y+a*sa+b*ca)
    box(*q(0,-.378),z+.95,.012,.01,1.86,k,0,rz)
    for a in(-.07,.07):box(*q(a,-.42),z+1.05,.025,.03,.9,k,.01,rz)
def washer(x,y,z,m,k,glass,rz=0):
    box(x,y,z+.43,.62,.6,.86,m,.03,rz);ca,sa=math.cos(rz),math.sin(rz);q=lambda a,b:(x+a*ca-b*sa,y+a*sa+b*ca)
    cyl(*q(0,-.31),z+.38,.23,.04,k,.01,(math.pi/2,0,rz));cyl(*q(0,-.335),z+.38,.175,.03,glass,.01,(math.pi/2,0,rz));box(*q(0,-.302),z+.76,.56,.01,.09,k,0,rz)
def tv(x,y,z,m,scr,rz=0,w=1.5):
    box(x,y,z+w*.36+.1,w,.05,w*.565,m,.015,rz);ca,sa=math.cos(rz),math.sin(rz);box(x+.03*sa,y-.03*ca,z+w*.36+.1,w*.97,.01,w*.535,scr,0,rz);box(x,y,z+.02,w*.4,.25,.03,m,.01,rz)
def sofa(x,y,z,m,rz=0,w=2.2):
    ca,sa=math.cos(rz),math.sin(rz);q=lambda a,b:(x+a*ca-b*sa,y+a*sa+b*ca)
    box(*q(0,0),z+.24,w,.95,.24,m,.08,rz);box(*q(0,.38),z+.55,w,.24,.7,m,.11,rz)
    for s in(-1,1):box(*q(s*(w/2-.1),0),z+.38,.22,.95,.56,m,.1,rz);box(*q(s*(w-.44)/4,-.06),z+.44,(w-.46)/2,.8,.2,m,.09,rz)
def bike(x,y,z,m,k,rz=0,s=1):
    f=lambda *p:[(a*s,0,b*s) for a,b in p];L=dict(loc=(x,y,z),rot=(0,0,rz))
    for cx in(-.55,.55):
        tube([(cx*s+.34*s*math.cos(a/64*6.2832),0,.36*s+.34*s*math.sin(a/64*6.2832)) for a in range(64)],.022*s,k,True,**L)
        for i in range(12):tube(f((cx,.36),(cx+.33*math.cos(i*.5236),.36+.33*math.sin(i*.5236))),.002*s,m,**L)
    for p in[((-.55,.36),(-.08,.32),(.36,.72),(-.2,.76),(-.55,.36)),((-.08,.32),(-.23,.88)),((.55,.36),(.33,.88))]:tube(f(*p),.02*s,m,**L)
    tube(f((-.36,.9),(-.12,.9)),.03*s,k,**L);tube([(.32*s,-.3*s,.92*s),(.33*s,0,.88*s),(.32*s,.3*s,.92*s)],.015*s,k,**L)
def car(x,y,z,body,glass,black,rim,rz=0,s=1,suv=0,lights=None,tail=None):
    # carrocería por secciones transversales + subdivisión
    e=bpy.data.objects.new('car',None);S.collection.objects.link(e)
    def sweep(secs,m,sub=3):
        vs=[];fs=[];n=len(secs[0])
        for q in secs:vs+=q
        for i in range(len(secs)-1):
            for j in range(n):fs.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
        fs.append(tuple(range(n))[::-1]);fs.append(tuple((len(secs)-1)*n+j for j in range(n)))
        me=D.meshes.new('b');me.from_pydata(vs,[],fs);me.update();o=D.objects.new('b',me);S.collection.objects.link(o);o.parent=e;d=o.modifiers.new('s','SUBSURF');d.levels=d.render_levels=sub
        for p in me.polygons:p.use_smooth=True
        me.materials.append(m);return o
    h=suv
    def sec(px,w,zb,zs,zt):return[(px,-w*.86,zb),(px,-w,zb+.12),(px,-w,zs-.06),(px,-w*.9,zs+.02),(px,-w*.55,zt),(px,w*.55,zt),(px,w*.9,zs+.02),(px,w,zs-.06),(px,w,zb+.12),(px,w*.86,zb)]
    b=sweep([sec(-2.2,.70,.42,.62,.66),sec(-2.12,.84,.28,.74+h,.80+h),sec(-1.6,.92,.24,.86+h,.92+h),sec(-.9,.92,.22,.88+h,.94+h),sec(.3,.92,.22,.86+h,.92+h),sec(1.05,.92,.22,.82+h,.90+h),sec(1.75,.90,.24,.72+h,.80+h),sec(2.12,.80,.27,.60+h*.7,.66+h*.7),sec(2.22,.62,.36,.5,.54)],body)
    def cab(px,w,zb,zt):return[(px,-w,zb),(px,-w*.80,zt),(px,-w*.5,zt+.05),(px,w*.5,zt+.05),(px,w*.80,zt),(px,w,zb)]
    c=sweep([cab(-1.85,.62,.82+h,.88+h),cab(-1.45,.80,.84+h,1.10+h),cab(-.75,.84,.84+h,1.40+h),cab(.0,.84,.84+h,1.42+h),cab(.5,.82,.83+h,1.26+h),cab(1.15,.70,.80+h,.86+h)],glass)
    r=sweep([cab(-1.42,.62,1.06+h,1.14+h),cab(-.75,.66,1.36+h,1.42+h),cab(.0,.66,1.38+h,1.44+h),cab(.28,.60,1.32+h,1.36+h)],body)
    for px in(-1.35,1.38):
        for sd in(-1,1):
            for rr,dd,mm in((.40+h*.15,.30,black),(.345+h*.15,.24,black),(.27+h*.12,.32,rim)):
                o=cyl(px,sd*.80,.345+h*.15,rr if mm is not black or dd>.25 else rr,dd,mm,.03,(math.pi/2,0,0));o.parent=e
            o=cyl(px,sd*.90,.345+h*.15,.23,.17,black,.01,(math.pi/2,0,0));o.parent=e
            for i in range(5):
                a=i*1.2566+.3;o=box(px+.13*math.cos(a),sd*.985,.345+h*.15+.13*math.sin(a),.24,.02,.05,rim,.01);o.rotation_euler=(0,-a,0);o.parent=e
    if lights:
        o=tube([(2.03,-.78,.63+h*.7),(2.16,-.62,.60+h*.7),(2.235,-.3,.585+h*.6),(2.235,.3,.585+h*.6),(2.16,.62,.60+h*.7),(2.03,.78,.63+h*.7)],.016,lights);o.parent=e
    if tail:
        o=tube([(-2.10,-.80,.70+h),(-2.20,-.5,.68+h*.9),(-2.22,0,.67+h*.9),(-2.20,.5,.68+h*.9),(-2.10,.80,.70+h)],.02,tail);o.parent=e
    e.location=(x,y,z);e.rotation_euler=(0,0,rz);e.scale=(s,s,s);return e
def tower(x,y,z,w,h,m,lit,rz=0,seed=1):
    random.seed(seed);box(x,y,z+h/2,w,w,h,m,.02,rz);ca,sa=math.cos(rz),math.sin(rz);nz=int(h/.32)
    for i in range(nz):
        for j in range(4):
            if random.random()<.62:
                a=(-.375+.25*j)*w;zz=z+.22+i*.32
                box(x+a*ca+w*.503*sa,y+a*sa-w*.503*ca,zz,w*.15,.012,.17,lit,0,rz)
def out(name,scale=1):
    S.render.resolution_percentage=int(scale*100);S.render.filepath=f'r/{name}.jpg';bpy.ops.render.render(write_still=True)
# --- versiones rápidas sin bpy.ops ---
import bmesh
from mathutils import Matrix,Euler
def _mk(bm,m,loc,rot=(0,0,0),smooth=False):
    me=D.meshes.new('m');
    if smooth:
        for f in bm.faces:f.smooth=len(f.verts)<=4
    bm.to_mesh(me);bm.free();me.materials.append(m);o=D.objects.new('o',me);S.collection.objects.link(o);o.location=loc;o.rotation_euler=rot;return o
def box(x,y,z,sx,sy,sz,m,bev=.03,rz=0):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1);bmesh.ops.scale(bm,vec=(sx,sy,sz),verts=bm.verts);o=_mk(bm,m,(x,y,z),(0,0,rz))
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3
    return o
def cyl(x,y,z,r,h,m,bev=.02,rot=(0,0,0),v=96):
    bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=v,radius1=r,radius2=r,depth=h);o=_mk(bm,m,(x,y,z),rot,True)
    if bev:b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=3;b.limit_method='ANGLE'
    return o
def ball(x,y,z,r,m,sc=(1,1,1)):
    bm=bmesh.new();bmesh.ops.create_uvsphere(bm,u_segments=24,v_segments=12,radius=r);o=_mk(bm,m,(x,y,z),(0,0,0),True);o.scale=sc
    for p in o.data.polygons:p.use_smooth=True
    return o
