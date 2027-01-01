# Scene 3D del sito Marketing (Blender via pip install bpy). Uso: python st3d.py "nodo:5,3" 88 26 ; "nodom:5,3" 90 26 ; "lampadab:" 75 32
import bpy,os,sys,math,random
from mathutils import Vector,noise
scene,_,ARG=sys.argv[1].partition(':');ARG=ARG.split(','); pct=int(sys.argv[2]); spp=int(sys.argv[3])
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene; S.render.engine='CYCLES'
S.cycles.samples=spp;S.cycles.use_denoising=True
S.render.resolution_x=1080;S.render.resolution_y=1440;S.render.resolution_percentage=pct
S.view_settings.view_transform='Standard'
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True
def world(c,s):
    b=W.node_tree.nodes.get('Background') or W.node_tree.nodes.new('ShaderNodeBackground')
    o=W.node_tree.nodes.get('World Output') or W.node_tree.nodes.new('ShaderNodeOutputWorld')
    W.node_tree.links.new(b.outputs[0],o.inputs[0]);b.inputs[0].default_value=(*c,1);b.inputs[1].default_value=s
def lin(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v)
def mat(n,col=None,img=None,rough=.5,metal=0,sheen=0,bump=0,bscale=200,coat=0):
    m=bpy.data.materials.new(n);m.use_nodes=True;t=m.node_tree;b=t.nodes.get('Principled BSDF')
    b.inputs['Roughness'].default_value=rough;b.inputs['Metallic'].default_value=metal
    b.inputs['Sheen Weight'].default_value=sheen;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.15
    if img:
        i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(img);i.extension='EXTEND';t.links.new(i.outputs[0],b.inputs['Base Color'])
    else:b.inputs['Base Color'].default_value=(*lin(col),1)
    if bump:
        z=t.nodes.new('ShaderNodeTexNoise');z.inputs['Scale'].default_value=bscale;z.inputs['Detail'].default_value=6
        q=t.nodes.new('ShaderNodeBump');q.inputs['Strength'].default_value=bump;q.inputs['Distance'].default_value=.01
        t.links.new(z.outputs[0],q.inputs['Height']);t.links.new(q.outputs[0],b.inputs['Normal'])
    return m
def mesh(n,v,f,m,uv=None,smooth=False):
    me=bpy.data.meshes.new(n);me.from_pydata(v,[],f);o=bpy.data.objects.new(n,me);S.collection.objects.link(o)
    me.materials.append(m)
    if uv:
        l=me.uv_layers.new()
        for p in me.polygons:
            for li,vi in zip(p.loop_indices,p.vertices):l.data[li].uv=uv[vi]
    if smooth:
        for p in me.polygons:p.use_smooth=True
    return o
def box(n,a,b,m):
    (x0,y0,z0),(x1,y1,z1)=a,b
    v=[(x,y,z) for x in(x0,x1) for y in(y0,y1) for z in(z0,z1)]
    return mesh(n,v,[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)],m)
def book(w,h,t,front,spine,rough=.35,curl=0):
    """fronte verso -Y, dorso a x=0, base z=0. Pagine incassate e copertina sottile."""
    e=bpy.data.objects.new('book',None);S.collection.objects.link(e)
    k=t*.03
    pg=mat('pg','#efece4',rough=.9)
    t_=pg.node_tree;wv=t_.nodes.new('ShaderNodeTexWave');wv.bands_direction='Y';wv.inputs['Scale'].default_value=9/t;wv.inputs['Distortion'].default_value=1
    co=t_.nodes.new('ShaderNodeTexCoord');t_.links.new(co.outputs['Object'],wv.inputs[0])
    rp=t_.nodes.new('ShaderNodeValToRGB');rp.color_ramp.elements[0].color=(.55,.53,.49,1);rp.color_ramp.elements[1].color=(.86,.84,.79,1)
    t_.links.new(wv.outputs[0],rp.inputs[0]);t_.links.new(rp.outputs[0],t_.nodes['Principled BSDF'].inputs['Base Color'])
    obs=[box('pages',(t*.05,k,t*.012),(w-t*.01,t-k,h-t*.012),pg)]
    fm=mat('front',img=front,rough=rough);sm=mat('spine',img=spine,rough=rough) if spine.endswith('png') else mat('spine',spine,rough=rough)
    bm=mat('back',spine if spine[0]=='#' else '#2B4BF2',rough=rough)
    # copertina: griglia con leggera apertura sul lato libero
    N=24;v=[];uv=[];f=[]
    for i in range(N+1):
        x=w*i/N;y=-curl*(i/N)**3
        for z in(0,h):v.append((x,y,z));uv.append((i/N,z/h))
    f=[(2*i,2*i+2,2*i+3,2*i+1) for i in range(N)]
    c=mesh('cover',v,f,fm,uv,True);so=c.modifiers.new('s','SOLIDIFY');so.thickness=k;so.offset=-1
    obs.append(c)
    # dorso arrotondato
    r=t*.06;prof=[(r*(1-math.cos(a)),r*(1-math.sin(a))) for a in[math.pi/2*(1-j/4) for j in range(5)]]
    sv=[(0,0,0),(0,t,0),(0,t,h),(0,0,h)]
    obs.append(mesh('sp',sv,[(1,0,3,2)],sm,[(1,0),(0,0),(0,1),(1,1)]))
    obs.append(box('bk',(0,t-k,0),(w,t,h),bm))
    for o in obs:o.parent=e
    return e
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(p,t,f,fst=None,dist=None):
    c=bpy.data.cameras.new('c');c.lens=f;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=p;look(o,t);S.camera=o;c.sensor_fit='VERTICAL';c.sensor_height=36
    if fst:c.dof.use_dof=True;c.dof.aperture_fstop=fst;c.dof.focus_distance=dist
    return o
def area(p,t,sx,sy,e,col=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=col;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=p;look(o,t);return o
def cyl(a,b,r,m):
    a,b=Vector(a),Vector(b);bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=(b-a).length,location=(a+b)/2,vertices=24)
    o=bpy.context.object;o.rotation_euler=(b-a).to_track_quat('Z','Y').to_euler();o.data.materials.append(m)
    for p in o.data.polygons:p.use_smooth=len(p.vertices)==4
import json
def ricampiona(P,step):
    o=[Vector(P[0])];acc=0
    for a,b in zip(P,P[1:]):
        a=Vector(a);b=Vector(b);L=(b-a).length
        if L<1e-6:continue
        t=step-acc
        while t<=L:o.append(a+(b-a)*(t/L));t+=step
        acc=(acc+L)%step
    return o
def corda(P,r,m):
    """filo appoggiato: dove i giri si incrociano, uno passa sopra l'altro."""
    import numpy as np
    step=r*.6;Q=ricampiona(P,step);A=np.array([(q.x,q.y) for q in Q]);n=len(A)
    D=np.hypot(A[:,None,0]-A[None,:,0],A[:,None,1]-A[None,:,1]);I,J=np.where(np.triu(D<2.1*r,k=int(7)))
    z=np.full(n,r);
    rng=np.random.default_rng(4);z+=.2*r*np.sin(np.linspace(0,40,n))
    need=np.sqrt(np.maximum(0,(2.1*r)**2-D[I,J]**2))
    for it in range(1500):
        d=z[I]-z[J];s=np.where(d>=0,1,-1);e=np.maximum(0,need-np.abs(d))*.5
        up=np.zeros(n);dn=np.zeros(n)
        np.maximum.at(up,np.where(s>0,I,J),e);np.maximum.at(dn,np.where(s>0,J,I),e)
        z=z+up*.8-dn*.8
        z[1:-1]=.6*z[1:-1]+.2*(z[:-2]+z[2:]);z=np.maximum(r,z-.02*r)
    c=bpy.data.curves.new('k','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=10;c.use_fill_caps=True
    s=c.splines.new('NURBS');s.points.add(n-1);s.order_u=4;s.use_endpoint_u=True
    for i in range(n):s.points[i].co=(A[i,0],A[i,1],z[i],1)
    o=bpy.data.objects.new('k',c);S.collection.objects.link(o);c.materials.append(m);return o
def fune(giri,cx,a,b,x0,x1,r,seed,drift):
    """corda vera: molla sulla lunghezza, rigidezza, niente compenetrazioni, appoggiata al piano."""
    import numpy as np
    T=np.linspace(0,1,1400);th=-math.pi/2+2*math.pi*giri*T
    rg=np.random.default_rng(seed);f=rg.uniform(0,6.28,4)
    aa=a*(1+.22*np.sin(2*math.pi*T*1.7+f[0]));bb=b*(1+.25*np.sin(2*math.pi*T*1.3+f[1]))
    X=cx+drift*(T-.5)+.28*a*np.sin(2*math.pi*T*2.1+f[2])+aa*np.cos(th);Y=bb*np.sin(th)+.3*b*np.sin(2*math.pi*T*1.6+f[3]);Z=r+r*3.2*(1+np.sin(th*1.37+seed))
    def ponte(p,d,q,dq,n=120):
        t=np.linspace(0,1,n)[:,None];return (2*t**3-3*t**2+1)*p+(t**3-2*t**2+t)*d+(-2*t**3+3*t**2)*q+(t**3-t**2)*dq
    C=np.c_[X,Y,Z];u=(C[1]-C[0]);u/=np.linalg.norm(u);v=C[-1]-C[-2];v/=np.linalg.norm(v)
    L0=np.array([x0,-.1,r]);R0=np.array([x1,0,r])
    l1=abs(C[0][0]-x0);l2=abs(x1-C[-1][0])
    A=np.r_[ponte(L0,np.array([l1*1.1,.5,0]),C[0],u*l1*.9)[:-1],C,ponte(C[-1],v*l2*.9,R0,np.array([l2*1.1,-.4,0]))[1:]]
    P=np.array([tuple(q) for q in ricampiona([tuple(p) for p in A],r*.5)]);n=len(P);step=r*.5
    i,j=np.triu_indices(n,k=16);E0,E1=P[0].copy(),P[-1].copy()
    for it in range(520):
        D=P[i]-P[j];m=(np.abs(D)<2.06*r).all(1);I,J,d=i[m],j[m],D[m];l=np.linalg.norm(d,axis=1)+1e-9;k=l<2.06*r
        I,J,d,l=I[k],J[k],d[k],l[k];push=(d/l[:,None])*((2.06*r-l)*.5)[:,None];M=np.zeros_like(P);cn=np.zeros(n)
        np.add.at(M,I,push);np.add.at(M,J,-push);np.add.at(cn,I,1);np.add.at(cn,J,1);P=P+M/np.maximum(1,cn)[:,None]*1.3
        for _ in range(2):
            d=P[1:]-P[:-1];l=np.linalg.norm(d,axis=1);c=(d/l[:,None])*((l-step)*.5)[:,None];P[:-1]+=c*.7;P[1:]-=c*.7
        if it<500:
            g=.12;Q=P.copy();Q[2:-2]=(P[:-4]+P[4:]+2*P[1:-3]+2*P[3:-1]+2*P[2:-2])/8;P=P*(1-g)+Q*g;P[:,2]-=.03*r
        P[:,2]=np.maximum(P[:,2],r);P[0],P[-1]=E0,E1
    for _ in range(14):
        Q=P.copy();Q[1:-1]=.25*P[:-2]+.5*P[1:-1]+.25*P[2:];P=Q
    print('compenetrazione',float((2*r-l.min()) if len(l) else 0),'n',n,'z',P[:,2].max()/r)
    return P
if scene in('nodo','nodom'):
    M=scene=='nodom';sd=int(ARG[0] or 3) if ARG[0] else 3;ARG=ARG+['2.5']
    fl=mat('fl','#eee5d6',rough=.9,bump=.03,bscale=60)
    mesh('f',[(-40,-40,0),(40,-40,0),(40,40,0),(-40,40,0)],[(0,1,2,3)],fl)
    if M:S.render.resolution_x,S.render.resolution_y=1080,1320;r=.15;P=fune(float(ARG[1]),-.1,1.25,1.3,-5.5,2.05,r,sd,.5);bx=2.3
    else:S.render.resolution_x,S.render.resolution_y=2400,1180;r=.17;P=fune(float(ARG[1]),-.5,1.75,1.45,-9,4.75,r,sd,1.3);bx=5.05
    c=bpy.data.curves.new('k','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=12;c.use_fill_caps=True
    q=c.splines.new('NURBS');q.points.add(len(P)-1);q.order_u=4;q.use_endpoint_u=True
    for i,p in enumerate(P):q.points[i].co=(*p,1)
    o=bpy.data.objects.new('k',c);S.collection.objects.link(o);c.materials.append(mat('blu','#2340E6',rough=.32,coat=.35))
    br=.42 if not M else .34
    bpy.ops.mesh.primitive_uv_sphere_add(radius=br,segments=64,ring_count=32,location=(bx,0,br));bpy.context.object.data.materials.append(mat('lime','#CDEB62',rough=.35,coat=.3));bpy.ops.object.shade_smooth()
    world((1,.99,.97),.62)
    area((-9,9,11),(0,0,0),3,3,800,(1,.99,.975));area((7,-5,9),(0,0,0),9,9,120)
    if M:cam((0,-3.6,12.5),(0,.85,0),64)
    else:cam((.1,-4.4,11.6),(.1,.95,0),62)
if scene in('lampada','lampadab'):
    notte=scene=='lampada';S.render.resolution_x,S.render.resolution_y=(1200,900) if notte else (1200,860)
    fl=mat('fl','#cdb89e' if notte else '#a9cbec',rough=.55 if notte else .85,bump=.03,bscale=40);wl=mat('wl','#bfa98f' if notte else '#bad6f1',rough=.95)
    mesh('f',[(-20,-20,0),(20,-20,0),(20,3,0),(-20,3,0)],[(0,1,2,3)],fl);mesh('w',[(-20,3,0),(20,3,0),(20,3,20),(-20,3,20)],[(0,1,2,3)],wl)
    pk=mat('pk','#F29ABD' if notte else '#FF3A1A',rough=.22,coat=.6)
    def giro(pr,m):
        n=96;v=[];f=[]
        for a in range(n):
            t=2*math.pi*a/n
            for(x,zz)in pr:v.append((x*math.cos(t),x*math.sin(t),zz))
        q=len(pr)
        for a in range(n):
            for i in range(q-1):f.append((a*q+i,((a+1)%n)*q+i,((a+1)%n)*q+i+1,a*q+i+1))
        o=mesh('g',v,f,m,None,True);return o
    st=[(0,0),(.62,0),(.66,.04),(.64,.09)]+[(.30+.32*(1-t)**3+.02*t,.1+1.35*t) for t in[i/20 for i in range(21)]]
    giro(st,pk)
    cap=[(1.22*math.sin(a),1.42+.98*math.cos(a)) for a in[i/40*math.pi*.5 for i in range(41)]]
    cap+=[(1.2,1.37),(1.14,1.36)]+[(1.14*math.sin(a),1.38+.88*math.cos(a)) for a in[math.pi*.5*(1-i/30) for i in range(31)]]
    giro(cap,pk)
    if notte:
        e=mat('e','#ffffff');b=e.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(*lin('#FFD9A0'),1);b.inputs['Emission Strength'].default_value=9
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(0,0,1.72));bpy.context.object.data.materials.append(e)
        pt=bpy.data.lights.new('p','POINT');pt.energy=34;pt.color=(1,.86,.68);pt.shadow_soft_size=.2;q=bpy.data.objects.new('p',pt);S.collection.objects.link(q);q.location=(0,0,1.45)
        bk=mat('bk','#2340E6',rough=.5);pb=mat('pb','#EFEBE2',rough=.8)
        box('b1',(1.5,-.5,0),(3.1,.6,.2),bk);box('b2',(1.6,-.42,.2),(2.95,.55,.36),pb)
        world((.75,.78,1),.16);area((-5,-5,6),(0,0,1),3,3,210,(.9,.92,1))
        cam((0.55,-8.2,2.5),(.55,0,1.35),68)
    else:
        world((1,.99,.97),.45);area((-5,-5,7),(0,0,1),1.4,1.4,430,(1,.985,.965));cam((0,-9,2.6),(0,0,1.2),96)
os.makedirs('rs',exist_ok=True);S.render.filepath=f'/tmp/w/rs/{scene}.png';bpy.ops.render.render(write_still=True)
