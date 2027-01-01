import bpy,sys,math,bmesh
from mathutils import Vector,noise
A=sys.argv;sc=A[1];pct=int(A[2]);spp=int(A[3])
bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=spp;S.cycles.use_denoising=True;S.render.threads_mode='FIXED';S.render.threads=int(A[4]) if len(A)>4 else 4
S.view_settings.view_transform='Standard';S.render.resolution_percentage=pct;S.cycles.max_bounces=5
W=bpy.data.worlds.new('w');S.world=W;W.use_nodes=True;nt=W.node_tree;bg=nt.nodes.get('Background') or nt.nodes.new('ShaderNodeBackground');wo=nt.nodes.get('World Output') or nt.nodes.new('ShaderNodeOutputWorld');nt.links.new(bg.outputs[0],wo.inputs[0])
def world(s):bg.inputs[0].default_value=(1,.99,.985,1);bg.inputs[1].default_value=s
def lin(h):
    v=[int(h[i:i+2],16)/255 for i in(1,3,5)];return tuple(x/12.92 if x<=.04045 else((x+.055)/1.055)**2.4 for x in v)
def mat(c,rough=.12,coat=1,sss=.0,img=None):
    m=bpy.data.materials.new('m');m.use_nodes=True;b=m.node_tree.nodes['Principled BSDF'];b.inputs['Roughness'].default_value=rough;b.inputs['Coat Weight'].default_value=coat;b.inputs['Coat Roughness'].default_value=.03
    b.inputs['Base Color'].default_value=(*lin(c),1);b.inputs['Subsurface Weight'].default_value=sss;b.inputs['Subsurface Radius'].default_value=(.5,.3,.22);b.inputs['Subsurface Scale'].default_value=.35
    if img:
        i=m.node_tree.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(img);m.node_tree.links.new(i.outputs[0],b.inputs['Base Color'])
    return m
def alu(c,rough=.3,metal=.85):
    m=mat(c,rough,0);b=m.node_tree.nodes['Principled BSDF'];b.inputs['Metallic'].default_value=metal;return m
def schermo(img):
    m=mat('#000000',.06,1);t=m.node_tree;b=t.nodes['Principled BSDF'];i=t.nodes.new('ShaderNodeTexImage');i.image=bpy.data.images.load(img);t.links.new(i.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=.94;b.inputs['Coat Weight'].default_value=.35;b.inputs['Specular IOR Level'].default_value=.25;return m
def tel(img,c,loc,rot):
    a=slab(rr(3.56,7.5,.62),0,.4,alu(c,.27,.9),.1,8);b=slab(rr(3.44,7.38,.56),.34,.43,mat('#0b0a0a',.06,1),.03,6)
    w,h=3.28,7.2;P=rr(w,h,.48);s=obj([(p[0],p[1],.434) for p in P],[tuple(range(len(P)))],schermo(img),False,[(p[0]/w+.5,p[1]/h+.5) for p in P])
    I=slab(rr(.95,.25,.124),.433,.44,mat('#0b0a0a',.1,1),.003,2);
    for v in I.data.vertices:v.co.y+=3.28
    k=slab(rr(.1,.9,.045),0,.1,alu(c,.27,.9),.03,4);k.rotation_euler=(0,math.radians(90),0);k.location=(1.74,1.4,.2)
    return par([a,b,s,I,k],loc,rot)
def obj(v,f,m,smooth=True,uv=None):
    me=bpy.data.meshes.new('o');me.from_pydata(v,[],f);o=bpy.data.objects.new('o',me);S.collection.objects.link(o);me.materials.append(m)
    if uv:
        l=me.uv_layers.new()
        for p in me.polygons:
            for a,b in zip(p.loop_indices,p.vertices):l.data[a].uv=uv[b]
    for p in me.polygons:p.use_smooth=smooth
    return o
def rr(w,h,r,n=14):
    P=[]
    for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
        for k in range(n+1):a=math.radians(a0+90*k/n);P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    return P
def slab(P,z0,z1,m,bev,seg=10):
    """profilo 2D estruso con bordo morbido: anelli rientranti"""
    n=len(P);C=Vector((sum(p[0] for p in P)/n,sum(p[1] for p in P)/n));v=[];f=[]
    N=[]
    for i in range(n):
        a=Vector(P[i-1]);b=Vector(P[(i+1)%n]);t=(b-a).normalized();N.append(Vector((t.y,-t.x)))
    R=[(bev*(1-math.sin(k/seg*math.pi/2)),z0+bev*(1-math.cos(k/seg*math.pi/2))) for k in range(seg+1)]
    R+=[(bev*(1-math.cos(k/seg*math.pi/2)),z1-bev*(1-math.sin(k/seg*math.pi/2))) for k in range(seg+1)]
    for ins,z in R:
        for p,q in zip(P,N):v.append((p[0]-q.x*ins,p[1]-q.y*ins,z))
    for k in range(len(R)-1):
        for i in range(n):f.append((k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i))
    f.append(tuple(reversed(range(n))));f.append(tuple((len(R)-1)*n+i for i in range(n)))
    o=obj(v,f,m);o.data.polygons[-1].use_smooth=False;return o
def smear(P,w,H,m,seed=0,rid=1,z=0):
    """striscia di crema stesa: P punti di controllo (Catmull)"""
    import numpy as np
    P=[Vector(p) for p in P];Q=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]];C=[]
    for i in range(1,len(Q)-2):
        a,b,c,d=Q[i-1:i+3]
        for k in range(70):
            t=k/70;C.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    n=len(C);M=90;v=[];f=[]
    for i,c in enumerate(C):
        s=i/(n-1);t=(C[min(n-1,i+1)]-C[max(0,i-1)]).normalized();no=Vector((-t.y,t.x))
        e=min(1,s/.1,(1-s)/.07);e=math.sqrt(max(0,1-(1-e)**2))
        wl=w*e*(1+.16*noise.noise(Vector((s*5,seed,1))));wr=w*e*(1+.16*noise.noise(Vector((s*5,seed,7))))
        for j in range(M+1):
            u=2*j/M-1;q=c+no*u*(wl if u<0 else wr)
            r=noise.noise(Vector((u*4.2,s*1.1,seed+3)))*.5+noise.noise(Vector((u*10,s*1.6,seed+9)))*.16
            hh=H*e*(1-abs(u)**3.2)**.5*(1+rid*r+.25*noise.noise(Vector((s*4,u,seed+20))))
            v.append((q.x,q.y,z+max(0,hh)))
    for i in range(n-1):
        for j in range(M):a=i*(M+1)+j;f.append((a,a+1,a+M+2,a+M+1))
    return obj(v,f,m)
def drop(x,y,r,h,m):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=64,ring_count=32,radius=1,location=(x,y,0));o=bpy.context.object;o.scale=(r,r*.94,h);o.data.materials.append(m);bpy.ops.object.shade_smooth();return o
def look(o,t):o.rotation_euler=(Vector(t)-o.location).to_track_quat('-Z','Y').to_euler()
def cam(p,t,f):
    c=bpy.data.cameras.new('c');c.lens=f;o=bpy.data.objects.new('c',c);S.collection.objects.link(o);o.location=p;look(o,t);S.camera=o
def area(p,t,sx,sy,e,c=(1,1,1)):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=e;l.color=c;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=p;look(o,t)
def par(os,loc,rot):
    e=bpy.data.objects.new('e',None);S.collection.objects.link(e)
    for o in os:o.parent=e
    e.location=loc;e.rotation_euler=[math.radians(a) for a in rot];return e
def floor(c,r=.5):obj([(-60,-60,0),(60,-60,0),(60,60,0),(-60,60,0)],[(0,1,2,3)],mat(c,r,0),False)
def molle(o,vox=.05,it=12):
    m=o.modifiers.new('r','REMESH');m.mode='VOXEL';m.voxel_size=vox;m.use_smooth_shade=True
    s=o.modifiers.new('s','SMOOTH');s.iterations=it;s.factor=.5
def join(L):
    bpy.ops.object.select_all(action='DESELECT')
    for o in L:o.select_set(True)
    bpy.context.view_layer.objects.active=L[0];bpy.ops.object.join();return L[0]
def phone(case,x,y,rot,z=0,tilt=(0,0)):
    a=slab(rr(3.9,7.9,.72),0,.62,mat(case,.16,1,.15),.27);b=slab(rr(3.42,7.42,.5),.5,.66,mat('#141212',.1,1),.05)
    w,h=3.28,7.16;P=rr(w,h,.42);s=obj([(p[0],p[1],.665) for p in P],[tuple(range(len(P)))],mat('#ffffff',.3,.35,0,'./scr.png'),False,[(p[0]/w+.5,p[1]/h+.5) for p in P])
    return par([a,b,s],(x,y,z),(*tilt,rot))
if sc in('hero','herom'):
    M=sc=='herom';S.render.resolution_x,S.render.resolution_y=(1170,1290) if M else (2400,1500);world(.4)
    # fondale curvo
    pr=[(-14,0)]+[(5,0)]+[(5+3.5*math.sin(a),3.5-3.5*math.cos(a)) for a in[math.pi/2*i/24 for i in range(1,25)]]+[(8.5,30)]
    v=[];f=[]
    for y,z in pr:v+=[(-40,y,z),(40,y,z)]
    for i in range(len(pr)-1):f.append((2*i,2*i+1,2*i+3,2*i+2))
    obj(v,f,mat('#ddd3cd',.8,0))
    # basamento
    def disco(r,h,x,y,m,z=0):
        P=[(x+r*math.cos(2*math.pi*i/160),y+r*math.sin(2*math.pi*i/160)) for i in range(160)];o=slab(P,z,z+h,m,.07,8);return o
    bs=mat('#cdbfb8',.28,.4);disco(4.9,.5,3.6,.6,bs)
    tel('./scr.png','#cdbfb8',(2.1,-.55,.5+3.75),(90,0,-16))
    tel('./scr2.png','#8a756c',(5.25,1.5,.5+3.75),(90,0,-16))
    area((-9,-4,10),(2.5,0,3.5),3.2,6,1150,(1,.97,.94));area((9,-3,7),(3,0,4),1.2,8,330);area((3,6.5,13),(3,0,4),8,2,300);area((-2,-14,5),(2,0,4),8,8,170)
    if M:cam((3.55,-25,5.6),(3.55,0,4.15),82)
    else:cam((.1,-25,5.6),(.1,0,4.25),60)
T={'lamp':('#d9c0b8','#b98474'),'bagc':('#d9ccc5','#9c7c6f'),'bag':('#d6d2cf','#c9c3bf'),'cur':('#d9c0b8','#cda99f'),'env':('#cbb39f','#b8977f'),'bar':('#a98a7d','#8a6658')}
if sc in T:
    S.render.resolution_x,S.render.resolution_y=1000,1250;world(.55);fl,co=T[sc];floor(fl,.5);m=alu(co,.3,.8)
    if sc in('bag','bagc'):
        from shapely.geometry import Polygon
        g=Polygon([(-1.72,-1.75),(1.72,-1.75),(1.4,1.35),(-1.4,1.35)]).buffer(-.3).buffer(.3,quad_segs=14);P=list(g.exterior.coords)[:-1]
        P=P if g.exterior.is_ccw else P[::-1];o=slab(P,0,1.0,m,.3);L=[o]
        for zz,hh in((.98,2.55),(.12,2.85)):
            c=bpy.data.curves.new('h','CURVE');c.dimensions='3D';c.bevel_depth=.1;c.bevel_resolution=10;c.use_fill_caps=True;q=c.splines.new('NURBS');y0=.55 if zz>.5 else 1.2
            K=[(-.72,y0),(-.72,y0+.5),(-.72,1.9),(-.62,hh),(0,hh+.28),(.62,hh),(.72,1.9),(.72,y0+.5),(.72,y0)];q.points.add(len(K)-1);q.order_u=4;q.use_endpoint_u=True
            for n_,k in enumerate(K):q.points[n_].co=(*k,zz+.04,1)
            h=bpy.data.objects.new('h',c);S.collection.objects.link(h);c.materials.append(m);L.append(h)
        for x in(-.72,.72):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=1,location=(x,.55,1.0));o=bpy.context.object;o.scale=(.2,.2,.13);o.data.materials.append(m);bpy.ops.object.shade_smooth();L.append(o)
        off=(0,-.45)
    if sc=='lamp':
        S.render.resolution_x,S.render.resolution_y=1400,1100;L=[];off=(0,0)
        def giro(pr):
            n=128;v=[];f=[];q=len(pr)
            for a in range(n):
                t=2*math.pi*a/n
                for(x,zz)in pr:v.append((x*math.cos(t),x*math.sin(t),zz))
            for a in range(n):
                for i in range(q-1):f.append((a*q+i,((a+1)%n)*q+i,((a+1)%n)*q+i+1,a*q+i+1))
            return obj(v,f,m)
        giro([(0,0),(.62,0),(.66,.04),(.64,.09)]+[(.30+.32*(1-t)**3+.02*t,.1+1.35*t) for t in[i/20 for i in range(21)]])
        giro([(1.22*math.sin(a),1.42+.98*math.cos(a)) for a in[i/40*math.pi*.5 for i in range(41)]]+[(1.2,1.37),(1.14,1.36)]+[(1.14*math.sin(a),1.38+.88*math.cos(a)) for a in[math.pi*.5*(1-i/30) for i in range(31)]])
        obj([(-40,4,0),(40,4,0),(40,4,30),(-40,4,30)],[(0,1,2,3)],mat('#d9c0b8',.9,0),False)
    if sc=='cur':
        K=[(-1.45,2.5),(-1.45,-1.9),(-.5,-1.1),(.1,-2.6),(1.15,-2.15),(.5,-.7),(1.85,-.6)];P=[]
        from shapely.geometry import Polygon
        g=Polygon(K).buffer(-.3).buffer(.3,quad_segs=16).buffer(.25,quad_segs=16).buffer(-.25,quad_segs=16).buffer(.16,quad_segs=16)
        P=list(g.exterior.coords)[:-1]
        if not g.exterior.is_ccw:P=P[::-1]
        Q=[];n=len(P)
        for i in range(n):
            a,b=Vector(P[i]),Vector(P[(i+1)%n]);k=max(1,int((b-a).length/.06));Q+=[tuple(a+(b-a)*t/k) for t in range(k)]
        o=slab(Q,0,1.15,m,.02);molle(o,.04,170);L=[o];off=(.1,.1)
    if sc=='env':
        o=slab(rr(3.9,2.7,.42),0,.8,m,.36);c=bpy.data.curves.new('h','CURVE');c.dimensions='3D';c.bevel_depth=.11;c.bevel_resolution=10;c.use_fill_caps=True;s=c.splines.new('BEZIER');s.bezier_points.add(2)
        for bp,k in zip(s.bezier_points,((-1.7,1.0),(0,-.35),(1.7,1.0))):bp.co=(*k,.8);bp.handle_left_type=bp.handle_right_type='FREE';bp.handle_left=(k[0]-.32*(k[0]>-1)*(1 if k[0]==0 else 1),k[1]+(.0 if k[0]==0 else -.25),.8);bp.handle_right=(k[0]+.32,k[1]+(.0 if k[0]==0 else -.25),.8)
        h=bpy.data.objects.new('h',c);S.collection.objects.link(h);c.materials.append(m);L=[o,h];off=(0,0)
    if sc=='bar':
        L=[];off=(0,0)
        for x,hh in((-1.28,.55),(0,1.6),(1.28,2.8)):
            c=bpy.data.curves.new('h','CURVE');c.dimensions='3D';c.bevel_depth=.56;c.bevel_resolution=24;q=c.splines.new('POLY');q.points.add(1)
            for p,y in zip(q.points,(-1.5,-1.5+hh)):
                p.co=(x,y,.56,1);bpy.ops.mesh.primitive_uv_sphere_add(segments=96,ring_count=48,radius=.56,location=(x,y,.56));o=bpy.context.object;o.data.materials.append(m);bpy.ops.object.shade_smooth();L.append(o)
            o=bpy.data.objects.new('h',c);S.collection.objects.link(o);c.materials.append(m);L.append(o)
    if L:par(L,(off[0],off[1],.25),(6,-5,-12))
    area((-5,7,8),(0,0,0),5,1.6,520);area((7,2,7),(0,0,0),1.6,5,230);area((-5,-6,8),(0,0,0),5,5,90)
    cam((0,-9,2.8),(0,0,1.28),92) if sc=='lamp' else cam((0,-5.5,13),(0,-.25,0),59)
if sc=='lamp':S.view_settings.exposure=.75
S.render.filepath=f'./{sc}.png';bpy.ops.render.render(write_still=True)
