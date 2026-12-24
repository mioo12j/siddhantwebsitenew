"""Folded-paper people for the Guardians page: a posed body, dressed in parts, each part remeshed to a few hundred flat facets."""
import bmesh, random
from lib import *
import human as H

def fold(col,crease=.42,size=.0045,var=.045,trans=.04,rough=.9,emit=0.):
    """Paper with creases: every fold catches a hair of light, every facet is a touch lighter or darker than its neighbour."""
    import lib; key=('fold',col,crease,size,var,trans,rough,emit)
    if key in lib._M: return lib._M[key]
    m,nt=nodes('fold'); L=nt.links.new; out=N(nt,'ShaderNodeOutputMaterial'); mix=N(nt,'ShaderNodeMixShader'); mix.inputs[0].default_value=trans
    p=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=rough); p.inputs['Specular IOR Level'].default_value=.25; tr=N(nt,'ShaderNodeBsdfTranslucent')
    c=srgb(col); li=tuple(min(1.,x*1.75+.022) for x in c[:3])+(1.,)
    at=N(nt,'ShaderNodeAttribute'); at.attribute_name='fv'; mr=N(nt,'ShaderNodeMapRange'); mr.inputs['To Min'].default_value=1-var*1.6; mr.inputs['To Max'].default_value=1+var; L(at.outputs['Fac'],mr.inputs[0])
    rgb=N(nt,'ShaderNodeRGB'); rgb.outputs[0].default_value=c; hs=N(nt,'ShaderNodeHueSaturation'); L(rgb.outputs[0],hs.inputs['Color']); L(mr.outputs[0],hs.inputs['Value'])
    ge=N(nt,'ShaderNodeNewGeometry'); bv=N(nt,'ShaderNodeBevel'); bv.samples=4; bv.inputs['Radius'].default_value=size; dt=N(nt,'ShaderNodeVectorMath',operation='DOT_PRODUCT'); L(ge.outputs['True Normal'],dt.inputs[0]); L(bv.outputs[0],dt.inputs[1])
    mu=N(nt,'ShaderNodeMapRange'); mu.inputs['From Min'].default_value=.997; mu.inputs['From Max'].default_value=.955; mu.inputs['To Min'].default_value=0.; mu.inputs['To Max'].default_value=crease; L(dt.outputs['Value'],mu.inputs[0])
    mx=N(nt,'ShaderNodeMix'); mx.data_type='RGBA'; L(mu.outputs[0],mx.inputs[0]); L(hs.outputs[0],mx.inputs[6]); mx.inputs[7].default_value=li
    tc=N(nt,'ShaderNodeTexCoord'); g=N(nt,'ShaderNodeTexImage'); g.image=bpy.data.images.load(os.path.join(TEX,'grain.png'),check_existing=True); g.image.colorspace_settings.name='Non-Color'; g.extension='REPEAT'; g.projection='BOX'; g.projection_blend=.3; mp=N(nt,'ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,1.6); L(tc.outputs['Object'],mp.inputs[0]); L(mp.outputs[0],g.inputs['Vector']); sp=N(nt,'ShaderNodeSeparateColor'); L(g.outputs['Color'],sp.inputs[0])
    bp=N(nt,'ShaderNodeBump',_Strength=.16,_Distance=.006); L(sp.outputs[0],bp.inputs['Height']); L(bp.outputs[0],p.inputs['Normal'])
    L(mx.outputs[2],p.inputs['Base Color']); L(mx.outputs[2],tr.inputs['Color'])
    if emit: p.inputs['Emission Strength'].default_value=emit; L(mx.outputs[2],p.inputs['Emission Color'])
    L(p.outputs[0],mix.inputs[1]); L(tr.outputs[0],mix.inputs[2]); L(mix.outputs[0],out.inputs[0]); lib._M[key]=m; return m

_r=random.Random(5)
def facets(o):
    """Flat faces, each with its own small shade."""
    me=o.data
    for p in me.polygons: p.use_smooth=False
    a=me.attributes.get('fv') or me.attributes.new('fv','FLOAT','FACE'); a.data.foreach_set('value',[_r.random() for _ in me.polygons]); return o
def raw(verts,faces,mat,name='raw',flat=True):
    o=mesh(verts,faces,mat,name); return facets(o) if flat else o
def settle(o,mods,name=None):
    """Apply modifiers and replace the mesh."""
    dg=bpy.context.evaluated_depsgraph_get(); dg.update(); me=bpy.data.meshes.new_from_object(o.evaluated_get(dg)); mats=[m for m in o.data.materials]; o.modifiers.clear(); old=o.data; o.data=me
    if not me.materials:
        for m in mats: me.materials.append(m)
    bpy.data.meshes.remove(old); return o
def folded(parts,mat,faces=300,voxel=.012,name='part',smooth=0,planar=9.):
    """Closed lumps (verts, faces) joined into one skin of about `faces` flat facets."""
    me=bpy.data.meshes.new(name); VV=[];F=[]
    for v,f in parts:
        # each lump is closed and turned the right way out on its own, whatever its shape
        bm=bmesh.new(); ix=[bm.verts.new(tuple(p)) for p in v]
        for q in f:
            try: bm.faces.new([ix[i] for i in q])
            except ValueError: pass
        ed={e for e in bm.edges if e.is_boundary}
        while ed:
            # each open rim gets a fan to its middle, so the lump is always closed
            grp=set(); todo=[ed.pop()]
            while todo:
                e=todo.pop(); grp.add(e)
                for w in e.verts:
                    for x in w.link_edges:
                        if x in ed: ed.discard(x); todo.append(x)
            c=bm.verts.new(sum((w.co for e in grp for w in e.verts),V((0,0,0)))/(2*len(grp)))
            for e in grp:
                try: bm.faces.new((e.verts[0],e.verts[1],c))
                except ValueError: pass
        bmesh.ops.recalc_face_normals(bm,faces=bm.faces[:])
        if bm.calc_volume(signed=True)<0: bmesh.ops.reverse_faces(bm,faces=bm.faces[:])
        bm.verts.index_update(); n0=len(VV); VV+=[tuple(x.co) for x in bm.verts]; F+=[tuple(n0+x.index for x in g.verts) for g in bm.faces]; bm.free()
    me.from_pydata(VV,[],F); me.update(); o=bpy.data.objects.new(name,me); link(o); me.materials.append(mat)
    if voxel:
        r=o.modifiers.new('r','REMESH'); r.mode='VOXEL'; r.voxel_size=voxel; r.adaptivity=0.
    if smooth: s=o.modifiers.new('s','SMOOTH'); s.factor=.5; s.iterations=smooth
    settle(o,1); n=max(1,sum(len(p.vertices)-2 for p in o.data.polygons))
    if faces and n>faces: d=o.modifiers.new('d','DECIMATE'); d.ratio=faces/n; settle(o,1)
    if planar: d=o.modifiers.new('p','DECIMATE'); d.decimate_type='DISSOLVE'; d.angle_limit=math.radians(planar); settle(o,1)
    return facets(o)
def hull(pts):
    """Convex hull as (verts, faces)."""
    from scipy.spatial import ConvexHull
    pts=np.asarray(pts,float); h=ConvexHull(pts); used=np.unique(h.simplices); ix={v:i for i,v in enumerate(used)}; c=pts[used].mean(0); F=[]
    for s,e in zip(h.simplices,h.equations):
        a,b,d=pts[s]; F.append([ix[i] for i in (s if np.cross(b-a,d-a)@e[:3]>0 else s[::-1])])
    return pts[used],F
def boxhull(c,s,r=.25,R=None):
    """A soft block: a box with its corners cut."""
    P=[]; s=np.asarray(s,float)/2
    for x in (-1,1):
        for y in (-1,1):
            for z in (-1,1):
                for k in range(3):
                    q=np.array([x,y,z],float); q*=s; q[k]*=1-r*min(s)/s[k]*1.; P.append(q)
    P=np.array(P); P=P if R is None else (np.asarray(R)@P.T).T
    return hull(P+np.asarray(c,float))
def dome(c,rx,ry,rz,lo=0.,n=12,m=4,flare=0.,R=None,fl=None):
    """Helmet bowl: n sides, m rings, open below (closed with a flat base)."""
    V=[];F=[]
    for j in range(m):
        a=lo+(math.pi/2-lo)*j/m; k=1+(flare if j==0 else 0)
        for i in range(n):
            t=2*math.pi*(i+.5*(j%2))/n; f=fl(t) if fl and j==0 else 1.; V.append((rx*math.cos(a)*math.cos(t)*k*f,ry*math.cos(a)*math.sin(t)*k*f,rz*math.sin(a)))
    V.append((0,0,rz)); top=len(V)-1
    for j in range(m-1):
        for i in range(n):
            a,b=j*n+i,j*n+(i+1)%n; c_,d=(j+1)*n+i,(j+1)*n+(i+1)%n
            if j%2==0: F+= [(a,b,c_),(b,d,c_)]
            else: F+=[(a,d,c_),(a,b,d)]
    for i in range(n): F.append(((m-1)*n+i,(m-1)*n+(i+1)%n,top))
    F.append(tuple(range(n))[::-1]); V=np.array(V); V=V if R is None else (np.asarray(R)@V.T).T; return V+np.asarray(c,float),F
def tube(path,r,n=6,cap=True,taper=None):
    P=[np.asarray(p,float) for p in path]; V=[];F=[]; up=np.array([0,0,1.]); 
    for i,p in enumerate(P):
        d=H.unit(P[min(i+1,len(P)-1)]-P[max(i-1,0)]); a=np.cross(d,up); a=H.unit(a) if np.linalg.norm(a)>1e-3 else np.array([1.,0,0]); b=np.cross(d,a); q=r*(taper(i/(len(P)-1)) if taper else 1.)
        for k in range(n): t=2*math.pi*k/n; V.append(p+q*(math.cos(t)*a+math.sin(t)*b))
    for i in range(len(P)-1):
        for k in range(n): a,b=i*n+k,i*n+(k+1)%n; F.append((a,b,b+n,a+n))
    if cap: F+=[tuple(range(n))[::-1],tuple(range((len(P)-1)*n,len(P)*n))]
    return np.array(V),F
def extr(poly,th,M):
    """A flat outline (x along, y up) given thickness and placed by the 4x4 matrix M."""
    o=card(poly,None,th,'x',min(.0016,th*.2)); o.matrix_world=M; return o
def place(o,p,x,up):
    """x axis of the object along x, its y axis towards up."""
    x=H.unit(x); y=np.asarray(up,float); y=H.unit(y-(y@x)*x); z=np.cross(x,y); o.matrix_world=Matrix(((x[0],y[0],z[0],p[0]),(x[1],y[1],z[1],p[1]),(x[2],y[2],z[2],p[2]),(0,0,0,1))); return o

# ---- rifles, drawn from the side; 0,0 is the pistol grip, the muzzle points along +x, metres
def rifle(kind='slr'):
    if kind=='slr':
        wood=[Polygon([(-.335,-.055),(-.345,.045),(-.06,.052),(-.045,.0),(-.09,-.022)]),Polygon([(.17,.008),(.17,.048),(.42,.046),(.42,.014)]),Polygon([(-.045,.0),(-.075,-.10),(-.035,-.105),(.0,.0)])]
        met=[box(-.06,.0,.175,.062),box(.175,.028,.70,.044),Polygon([(.05,.0),(.10,.0),(.135,-.125),(.085,-.135)]),box(.655,.02,.675,.085),box(-.01,.06,.012,.088),box(.70,.024,.78,.048),box(.30,.044,.62,.056)]
    elif kind=='ak':
        wood=[Polygon([(-.30,-.075),(-.305,.01),(-.05,.05),(-.045,.005)]),Polygon([(.17,.0),(.17,.05),(.33,.05),(.33,.005)]),Polygon([(-.04,.0),(-.065,-.095),(-.03,-.10),(.0,.0)])]
        met=[box(-.05,.0,.175,.066),box(.33,.018,.60,.034),Polygon([(.055,.0),(.10,.0),(.115,-.08),(.155,-.155),(.115,-.175),(.07,-.09)]),box(.53,.02,.55,.085),box(.33,.040,.46,.054),box(.07,.064,.10,.080)]
    else:   # short carbine with a sight
        wood=[Polygon([(-.03,.0),(-.055,-.085),(-.022,-.09),(.005,.0)])]
        met=[Polygon([(-.26,-.05),(-.265,.05),(-.05,.05),(-.05,.01),(-.16,.0),(-.215,-.055)]),box(-.06,.0,.26,.056),box(.26,.016,.42,.032),Polygon([(.06,.0),(.095,.0),(.115,-.13),(.08,-.135)]),box(.02,.056,.12,.10),Polygon([(.17,.0),(.19,.0),(.185,-.065),(.165,-.065)])]
    return wood,met
def gun(kind,p,x,up,cw='#5b3d27',cm='#23282b',s=1.):
    w,m=rifle(kind); obs=[]
    for g,th,c in ((unary_union([q.buffer(.003) for q in w]),.034,cw),(unary_union([q.buffer(.002) for q in m]),.026,cm)):
        o=card(aff.scale(g,s,s,origin=(0,0)),fold(c,.0,var=.02),th*s,'gun',.004); facets(o); place(o,p,x,up); obs.append(o)
    return obs

class Man:
    """A posed person. zones() picks body faces by bone and rest position; every garment is made from those."""
    def __init__(s,spec,body=None,**k):
        s.V0=H.body(**k) if body is None else body; s.V0=s.V0-np.array([0,0,s.V0[:13380,2].min()]); s.P=H.Pose(s.V0,spec); s.F=H.base()[1]['body']; s.d=s.P.dom(); s.n=H.normals(s.P.v,s.F); s.obs=[]; s.J=s.P.H0
    def add(s,*o):
        for q in o: s.obs+=q if isinstance(q,list) else [q]
        return s
    def zone(s,bones,test=None,off=.0):
        """(verts, faces) of the body faces whose bones start with any of `bones`, pushed out by off."""
        ok=np.zeros(len(s.d),bool); ok[:13380]=[any(b.startswith(x) for x in bones) for b in s.d[:13380]]
        if test is not None: ok[:13380]&=np.array([bool(test(*v)) for v in s.V0[:13380]])
        F=[f for f in s.F if all(ok[i] for i in f)]; u=sorted({i for f in F for i in f}); ix={v:i for i,v in enumerate(u)}; o=np.array([off(*s.V0[i]) if callable(off) else off for i in u])
        return s.P.v[u]+s.n[u]*o[:,None],[[ix[i] for i in f] for f in F]
    def cut(s,bones,z,off=0.,test=None):
        """Points where the body crosses the rest height z."""
        if not hasattr(s,'E'): s.E=np.array(sorted({(min(a,b),max(a,b)) for f in s.F for a,b in zip(f,f[1:]+f[:1])}))
        a,b=s.E[:,0],s.E[:,1]; za,zb=s.V0[a,2],s.V0[b,2]; ok=((za-z)*(zb-z)<=0)&(za!=zb); bn=np.array([any(x.startswith(q) for q in bones) for x in s.d]); ok&=bn[a]&bn[b]
        if test is not None: ok&=np.array([bool(test(*v)) for v in s.V0[a]])
        a,b,za,zb=a[ok],b[ok],za[ok],zb[ok]; t=((z-za)/(zb-za))[:,None]; return (s.P.v[a]+s.n[a]*off)*(1-t)+(s.P.v[b]+s.n[b]*off)*t
    def band(s,bones,z0,z1,off,test=None): return hull(np.concatenate([s.cut(bones,z,off,test) for z in (z0,(z0+z1)/2,z1)]))
    def pts(s,bones,test=None,off=0.): return s.zone(bones,test,off)[0]
    def wear(s,bones,off,mat,faces,test=None,voxel=.012,more=(),smooth=2,name='cloth'):
        s.add(folded([s.zone(bones,test,off)]+list(more),mat,faces,voxel,name,smooth)); return s
    def on(s,bone,v): return (s.P.G[bone]@(np.asarray(v,float)-s.J[bone]).T).T+s.P.P[bone]
    def on2(s,bone,vf): return s.on(bone,vf[0]),vf[1]
    # the usual things
    def head(s,skin,faces=260): return s.wear(('head','neck'),.0,skin,faces,voxel=.008,smooth=1,name='head')
    def hands(s,mat,off=.003,faces=150,sides='lr'):
        for q in sides: s.wear(tuple(b+q for b in ('hand_','index_01_','index_02_','index_03_','middle_01_','middle_02_','middle_03_','ring_01_','ring_02_','ring_03_','pinky_01_','pinky_02_','pinky_03_','thumb_01_','thumb_02_','thumb_03_')),off,mat,faces,voxel=.006,smooth=1,name='hand')
        return s
    def boots(s,mat,sole=None,up=.17,cuff=None):
        for q in 'lr':
            f=s.pts(('foot_'+q,'ball_'+q),lambda x,y,z:z<.085,.008); lo=s.on('foot_'+q,np.array([(x,y,-.012) for x,y in (lambda c:[(c+.045,.055),(c-.045,.055),(c+.050,-.06),(c-.050,-.06),(c+.048,-.15),(c-.046,-.15),(c+.02,-.20),(c-.022,-.20)])((1 if q=='l' else -1)*.199)]))
            k=s.pts(('calf_'+q,'foot_'+q),lambda x,y,z:.05<z<.075+up,.014); s.add(folded([hull(np.concatenate([f,lo])),hull(k)],mat,90,.009,'boot',1,12.))
            if cuff: s.add(folded([s.band(('calf_'+q,),.05+up,.115+up,.026)],cuff,40,None,'cuff'))
        return s
    def belt(s,mat,z=1.03,h=.05,off=.056,bone=('spine','pelvis')):
        s.add(folded([s.band(bone,z-h/2,z+h/2,off,lambda x,y,zz:abs(x)<.24)],mat,44,None,'belt')); return s
    def ribbon(s,mat,path,w,twist=0.,th=.006,up=(0,0,1)):
        P=[np.asarray(p,float) for p in path]; V=[]; n=len(P)
        for i,p in enumerate(P):
            d=H.unit(P[min(i+1,n-1)]-P[max(i-1,0)]); u=np.asarray(up,float); u=H.unit(u-(u@d)*d); a=twist*i/(n-1); q=H.rot(d,a)@u; ww=w(i/(n-1)) if callable(w) else w; V+=[p-q*ww/2,p+q*ww/2]
        F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n-1)]; o=raw(np.array(V),F,mat,'ribbon'); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=th; so.offset=0; s.add(facets(settle(o,1))); return s
    def trousers(s,mat,off=.020,faces=420,blouse=.0,low=.20):
        z0=low; s.wear(('pelvis','spine_01','thigh','calf'),lambda x,y,z:off+blouse*math.exp(-((z-z0-.04)/.05)**2),mat,faces,lambda x,y,z:z>z0-.03 and z<1.02,name='trousers'); return s
    def jacket(s,mat,off=.026,arm=.020,faces=620,hem=.86,cuff=.0,more=()):
        s.wear(('pelvis','spine','clavicle','upperarm','lowerarm','neck','thigh'),lambda x,y,z:arm if abs(x)>.23 else off,mat,faces,lambda x,y,z:(z>hem or abs(x)>.24) and z<1.49,more=more,name='jacket'); return s
    def skirt(s,lo,hi,off,n=4,flare=.0):
        """Coat tails: hulls of slices of hip and thigh, for clothes that hang."""
        out=[]; Z=np.linspace(lo,hi,n+1)
        for i in range(n):
            a,b=Z[i],Z[i+1]+.02; p=s.pts(('pelvis','thigh','spine'),lambda x,y,z:a<z<b and abs(x)<.24,off+flare*(1-(i/n)))
            if len(p)>8: out.append(hull(p))
        return out
    def pack(s,mat,strap,w=.34,h=.46,d=.19,z=1.30,top=True,bone='spine_03',y=None):
        y0=s.V0[(s.V0[:,2]>z-.1)&(s.V0[:,2]<z+.05)&(abs(s.V0[:,0])<.12)][:,1].max()+.03 if y is None else y; b=[boxhull((0,y0+d/2,z-h*.12),(w,d,h),.5)]
        s.add(folded([s.on2(bone,x) for x in b],mat,70,None,'pack')); c=[boxhull((0,y0+d*.52,z+h*.40),(w*1.04,d*1.12,h*.20),.6)] if top else []
        if c: s.add(folded([s.on2(bone,x) for x in c],strap,40,None,'lid'))
        s.add(folded([s.on2(bone,boxhull((q*w*.62,y0+d*.5,z-h*.26),(w*.26,d*.8,h*.38),.5)) for q in (-1,1)],strap,60,None,'pouch')); return s
    def straps(s,mat,w=.040):
        for q in (-1,1):
            c=[(q*.105,.135,1.20),(q*.115,.125,1.34),(q*.118,.03,1.462),(q*.115,-.10,1.40),(q*.105,-.150,1.28),(q*.12,-.13,1.12),(q*.16,.02,1.06)]
            V=[];F=[]; 
            for i,p in enumerate(c):
                for k in (-1,1): V.append((p[0]+k*w/2,p[1],p[2]))
            F=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(c)-1)]; o=raw(s.on('spine_03',np.array(V)),F,mat,'strap'); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.008; so.offset=0; s.add(facets(settle(o,1)))
        return s
    def helmet(s,mat,rx=.118,ry=.140,rz=.142,z=1.615,y=-.05,flare=.16,tilt=8,band=None,n=12):
        R=H.euler(tilt); h=s.on2('head',dome((0,y,z),rx,ry,rz,-.10,n,4,flare,R)); s.add(folded([h],mat,0,None,'helmet'))
        if band: b=s.on2('head',dome((0,y,z+.018),rx*1.035,ry*1.035,rz*.40,-.02,n,2,0.,R)); s.add(folded([b],band,0,None,'band'))
        return s
    def show(s,M):
        for o in s.obs: o.matrix_world=M@o.matrix_world
        return s.obs
