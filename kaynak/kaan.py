"""KAAN modeli (Blender 5.x), koddan. Plan ölçüsü herkese açık üstten görüntüden (21 x 14 m). kur(ad, oyuncak) -> parent nesne. +X burun, +Z üst."""
import bpy, math, os
K=os.path.dirname(os.path.abspath(__file__)).replace('\\','/')
X=lambda y:(410-y)/30; Y=lambda x:x/30
def mat(ad,renk,met=.0,ruf=.45,doku=False,yay=0,coat=0):
    m=bpy.data.materials.new(ad); m.use_nodes=True; nt=m.node_tree; b=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*renk,1); b.inputs['Metallic'].default_value=met; b.inputs['Roughness'].default_value=ruf; b.inputs['Coat Weight'].default_value=coat
    if yay: b.inputs['Emission Color'].default_value=(*renk,1); b.inputs['Emission Strength'].default_value=yay
    if doku:
        N=nt.nodes.new; L=nt.links.new; t=N('ShaderNodeTexImage'); t.image=bpy.data.images.load(f'{K}/{doku}.png',check_existing=True); L(t.outputs[0],b.inputs['Base Color'])
        if doku=='govde_renk': q=N('ShaderNodeTexImage'); q.image=bpy.data.images.load(K+'/govde_normal.png',check_existing=True); q.image.colorspace_settings.name='Non-Color'; nm=N('ShaderNodeNormalMap'); nm.inputs['Strength'].default_value=.7; L(q.outputs[0],nm.inputs['Color']); L(nm.outputs[0],b.inputs['Normal'])
    return m
def ag(ad,v,f,m,kok,pah=.03):
    me=bpy.data.meshes.new(ad); me.from_pydata(v,[],f); me.validate(); o=bpy.data.objects.new(ad,me); bpy.context.collection.objects.link(o); me.materials.append(m); o.parent=kok
    import bmesh; b=bmesh.new(); b.from_mesh(me); bmesh.ops.recalc_face_normals(b,faces=b.faces); b.to_mesh(me); b.free()
    uv=me.uv_layers.new(name='UV')
    for l in me.loops:
        c=me.vertices[l.vertex_index].co; uv.data[l.index].uv=((X(86)-c.x)/21.6,.5-c.y/14.6) if m.name!='kuyruk' else (0,0)
    if pah: d=o.modifiers.new('p','BEVEL'); d.width=pah; d.segments=3; d.limit_method='ANGLE'; d.angle_limit=math.radians(22)
    for p in me.polygons: p.use_smooth=True
    e=o.modifiers.new('n','WEIGHTED_NORMAL'); e.keep_sharp=True; return o
def loft(ad,ist,kes,m,kok,pah=.03,uc=None):   # ist: (y,w,zt,zb)
    v=[];f=[];n=None
    for y,w,zt,zb in ist:
        h=kes(w,zt,zb); r=h+[(-a,b) for a,b in h[::-1] if a>1e-6]; n=len(r); v+=[(X(y),a,b) for a,b in r]
    for i in range(len(ist)-1):
        for j in range(n): f.append((i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j))
    f.append(tuple(range(n))); f.append(tuple(range((len(ist)-1)*n,len(ist)*n))); return ag(ad,v,f,m,kok,pah)
def levha(ad,pl,z0,z1,k,m,kok,s=1,pah=.02):  # pl: (y,x), kalınlık köke göre
    n=len(pl); xm=max(p[1] for p in pl); xi=min(p[1] for p in pl); t=lambda x:k*(1-.72*(x-xi)/(xm-xi)); z=lambda x:z0+(z1-z0)*(x-xi)/(xm-xi)
    cy=sum(p[0] for p in pl)/n; cx=sum(p[1] for p in pl)/n; ic=[(cy+(y-cy)*.80,cx+(x-cx)*.93) for y,x in pl]
    v=[(X(y),s*Y(x),z(x)) for y,x in pl]+[(X(y),s*Y(x),z(x)+t(x)/2) for y,x in ic]+[(X(y),s*Y(x),z(x)-t(x)/2) for y,x in ic]
    f=[tuple(range(n,2*n)),tuple(range(2*n,3*n))[::-1]]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+[(i,2*n+i,2*n+(i+1)%n,(i+1)%n) for i in range(n)]
    return ag(ad,v,f,m,kok,pah)
def kur(ad='KAAN',oyuncak=False):
    kok=bpy.data.objects.new(ad,None); bpy.context.collection.objects.link(kok)
    KU=None
    if oyuncak: G=mat('govde',(.86,.87,.90),0,.22,coat=.8); A2=mat('kirmizi',(.72,.012,.02),0,.22,coat=.8); C=mat('cam',(.012,.014,.02),0,.06,coat=1); M=mat('motor',(.10,.10,.11),.4,.35); I=mat('ic',(.03,.03,.035)); B=mat('burun',(.72,.012,.02),0,.22,coat=.8)
    else: G=mat('govde',(.40,.425,.455),.30,.40,'govde_renk'); A2=G; KU=mat('kuyruk',(.4,.42,.45),.25,.42,'kuyruk'); C=mat('cam',(.02,.025,.03),.6,.06); M=mat('motor',(.20,.165,.135),1,.30); I=mat('ic',(.012,.012,.014),0,.9); B=mat('burun',(.075,.082,.095),.1,.42)
    AL=mat('alev',(1,.36,.09),0,.5,yay=14)
    kn=lambda w,t,b:[(0,t),(w*.55,t*.82),(w,t*.02),(w*.62,b*.80),(0,b)]
    loft('burun',[(95,.03,.03,-.03),(112,.27,.20,-.20),(150,.63,.44,-.42)],kn,B,kok,.02)
    loft('on',[(150,.63,.44,-.42),(195,.84,.70,-.62),(240,1.0,.95,-.78),(290,1.10,1.08,-.92),(420,1.2,1.05,-.98)],kn,G,kok,.03)
    gv=lambda w,t,b:[(0,t),(w*.55,t*.86),(w,.16),(w,-.02),(w*.80,b),(0,b)]
    loft('orta',[(246,1.04,.60,-.86),(279,2.05,.66,-.97),(300,2.12,.80,-1.02),(400,2.47,1.0,-1.08),(500,2.42,.98,-1.05),(575,2.25,.86,-.90),(640,1.92,.62,-.62)],gv,G,kok,.05)
    for s in(1,-1):
        # hava alığı: öne eğik, karanlık ağız
        v=[(X(250)+.10,s*1.22,.36),(X(274)+.10,s*1.88,.09),(X(271)+.10,s*1.54,-.80),(X(252)+.10,s*1.16,-.70)]; ag('alik',v,[(0,1,2,3)],I,kok,0)
        levha('kanat',[(396,60),(400,74),(518,210),(566,210),(596,94),(598,60)],.02,-.10,.34,G,kok,s)
        levha('yatay',[(590,58),(597,92),(655,154),(708,154),(725,84),(676,58)],-.05,-.16,.20,A2,kok,s)
        # motor ve lüle
        for y0,y1,r0,r1,mm in((560,640,.80,.74,G),(636,668,.72,.55,M),(640,667.5,.50,.47,I)):
            n=28; v=[(X(y),s*1.12+r*math.cos(2*math.pi*i/n),-.05+r*math.sin(2*math.pi*i/n)) for y,r in((y0,r0),(y1,r1)) for i in range(n)]; ag('motor',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]+([tuple(range(n))] if mm is I else []),mm,kok,0)
        if not oyuncak:
            n=28; v=[(X(652),s*1.12+.44*math.cos(2*math.pi*i/n),-.05+.44*math.sin(2*math.pi*i/n)) for i in range(n)]; ag('alev',v,[tuple(range(n))],AL,kok,0)
            for i in range(16):
                a=2*math.pi*i/16; v=[(X(y),s*1.12+(r+.02)*math.cos(a+d),-.05+(r+.02)*math.sin(a+d)) for y,r in((638,.72),(674 if i%2 else 669,.55)) for d in(-.17,.17)]; ag('yaprak',v,[(0,1,3,2)],M,kok,0)
        # dikey kuyruk: dışa yatık
        pl=[(560,0),(640,0),(676,2.35),(638,2.35)]; w=lambda z:1.75+z*.52; k=.14
        v=[(X(y),s*(w(z)+q*k*(1-.6*z/2.35)),.50+z) for q in(.5,-.5) for y,z in pl]; ag('dikey',v,[(0,1,2,3),(7,6,5,4)]+[(i,4+i,4+(i+1)%4,(i+1)%4) for i in range(4)],KU or A2,kok,.02)
        if KU:
            o=bpy.context.collection.objects[-1]; me=o.data; ud=me.uv_layers[0].data
            for l in me.loops: c=me.vertices[l.vertex_index].co; q=(c.x-X(676))/(X(560)-X(676)); ud[l.index].uv=(1-q,(c.z-.5)/2.35)
    loft('kuyruk',[(600,.50,.30,-.42),(660,.42,.22,-.30),(692,.12,.08,-.08)],gv if False else kn,G,kok,.03)
    loft('kanopi',[(182,.05,.62,.5),(205,.40,1.06,.5),(232,.52,1.34,.5),(262,.46,1.36,.6),(296,.10,1.12,.8)],lambda w,t,b:[(0,t),(w*.62,b+(t-b)*.82),(w,b+(t-b)*.35),(w*.9,b)],C,kok,.04)
    return kok
