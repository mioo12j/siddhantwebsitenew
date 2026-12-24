"""The places in the poems: snow, rock, wire, marsh, sea floor, the helicopter, the parachutes, the house."""
from folk import *
from gale_kit import C,d
from scipy.spatial import Delaunay
def pnoise(x,y,seed=0):
    rs=np.random.RandomState(seed); p=rs.permutation(256); p=np.concatenate([p,p]); an=np.linspace(0,2*math.pi,256,endpoint=False); g=np.stack([np.cos(an),np.sin(an)],1); x=np.asarray(x,float); y=np.asarray(y,float)
    xi=np.floor(x).astype(int); yi=np.floor(y).astype(int); xf=x-xi; yf=y-yi; f=lambda t:t*t*t*(t*(t*6-15)+10); u,v=f(xf),f(yf); h=lambda i,j:g[p[(p[i&255]+j)&255]]
    a=lambda i,j,dx,dy:(h(xi+i,yi+j)*np.stack([xf-dx,yf-dy],-1)).sum(-1); return ((a(0,0,0,0)*(1-u)+a(1,0,1,0)*u)*(1-v)+(a(0,1,0,1)*(1-u)+a(1,1,1,1)*u)*v)*1.42
def fbm(x,y,seed=0,n=4,ridged=False,gain=.5):
    s=0.;a=1.;t=0.
    for i in range(n):
        q=pnoise(np.asarray(x)*2**i,np.asarray(y)*2**i,seed+i*17); s=s+a*((1-np.abs(q)*2) if ridged else q); t+=a; a*=gain
    return s/t
def sheet_(xy,P,pal,pick,flip=False):
    """Triangles over scattered points; every facet takes its paper from pick(centre, normal)."""
    T=Delaunay(xy).simplices; F=[]
    for t in T:
        a,b,c=P[t]; n=np.cross(b-a,c-a); 
        if (n[2]<0) if not flip else (n[1]>0): t=t[::-1]; n=-n
        F.append((tuple(int(i) for i in t),H.unit(n),(a+b+c)/3))
    me=bpy.data.meshes.new('land'); me.from_pydata([tuple(p) for p in P],[],[f[0] for f in F]); me.update(); o=bpy.data.objects.new('land',me); link(o)
    for m in pal: me.materials.append(m)
    me.polygons.foreach_set('material_index',[pick(c,n) for _,n,c in F]); return facets(o)
def scatter(x0,x1,y0,y1,nx,ny,seed,j=.40,extra=()):
    r=np.random.RandomState(seed); X,Y=np.meshgrid(np.linspace(x0,x1,nx),np.linspace(y0,y1,ny)); dx,dy=(x1-x0)/(nx-1),(y1-y0)/(ny-1); X=X+(np.arange(ny)%2)[:,None]*dx*.5; X=X+r.uniform(-j,j,X.shape)*dx; Y2=Y+r.uniform(-j,j,Y.shape)*dy; Y2[0]=y0; Y2[-1]=y1; q=np.stack([X.ravel(),Y2.ravel()],1); return np.concatenate([q]+list(extra)) if len(extra) else q
def ridge_(seed,peaks,base,depth,cells,pal,snow=.55,line=.0,spur=.30,rough=.10,width=5.6):
    """A mountain range seen from the front. peaks: (x, height, half width)."""
    xy=scatter(-width,width,0,depth,cells,max(5,int(cells*depth/width/2*1.1)),seed)
    def crest(x):
        c=np.full_like(x,base)
        for px,h,w in peaks: t=np.abs(x-px)/w; c=np.maximum(c,base+(h-base)*np.clip(1-t,0,1)**1.12)
        return c+.10*fbm(x*1.5,x*0+3.3,seed+5,3)
    x,y=xy[:,0],xy[:,1]; t=y/depth; wx=x+.35*fbm(x*.9,y*1.2,seed+9,2); c=crest(wx); up=np.where(t<.72,(t/.72)**1.15,1-(t-.72)/.28*.55); r=fbm(x*1.25,y*.55,seed+2,3,True); z=c*up*(1+spur*(r-.55)*(1.2-up*.75))+rough*fbm(x*3.2,y*3.2,seed+3,2)*(.3+up)
    z=np.maximum(z,-.05); P=np.stack([x,y,z],1); top=max(p[1] for p in peaks)
    def pick(c_,n):
        k=n[2]+.34*fbm(np.array([c_[0]*1.7]),np.array([c_[1]*.7]),seed+11,2)[0]; 
        if k>snow and c_[2]>line+.42*fbm(np.array([c_[0]*1.9]),np.array([7.7]),seed+31,3)[0]: return 0 if k>snow+.12 else 1
        return 2 if n[0]<0 else 3
    return sheet_(xy,P,pal,pick)
def snow_(seed,h,depth,cells,pal,width=5.6,drift=.16):
    """A near snow slope: drifts pressed by the wind."""
    xy=scatter(-width,width,0,depth,cells,max(5,int(cells*depth/width/2*1.2)),seed); x,y=xy[:,0],xy[:,1]; t=y/depth; z=h(x)*t**.8+drift*fbm(x*.9+y*.5,y*1.6,seed,3)*(.25+t); return sheet_(xy,np.stack([x,y,z],1),pal,lambda c,n:0 if n[0]<.05 else (1 if n[0]<.22 else 2))
def cliff_(seed,w,h,nx,nz,prof,pal,deep=.42,snow=.36):
    """A face of rock to climb. prof(z/h) is its half width there; it leans back as it rises."""
    xz=scatter(-1,1,0,h,nx,nz,seed,.38); z=xz[:,1]; hw=prof(z/h); x=xz[:,0]*hw*w; hw=hw*(1+.16*fbm(z*1.3,xz[:,0]*.6+4.,seed+21,3)+.05*np.sign(xz[:,0])*fbm(z*2.6,z*0+7.7,seed+23,2)); x=xz[:,0]*hw*w; e=np.abs(xz[:,0]); led=fbm(x*.5,z*1.1,seed+3,3); y=z*.16+e**2.2*.9-deep*fbm(x*1.5,z*.45,seed+1,4,True)-.22*np.sin(z*3.1+2.2*led)*(.4+.6*led)+.06*fbm(x*5,z*5,seed+6,2)
    P=np.stack([x,y,z],1); q=np.stack([xz[:,0]*w,z],1)
    return sheet_(q,P,pal,lambda c,n:0 if n[2]>snow+.12 else 1 if n[2]>snow else (2 if n[0]<-.12 else 3 if n[0]<.28 else 4),flip=True)
def rod(a,b,r,mat,n=6): v,f=tube([a,b],r,n); return raw(v,f,mat,'rod')
def lump(parts,mat,faces=0,voxel=None,**k): return folded(parts,mat,faces,voxel,**k)
def fence():
    """Nathu La: posts and barbed wire going away into the snow."""
    st=C('#5a4b3f'); wi=C('#5b6569',crease=.2); sn=C('#f1f4f3',crease=.1); r=random.Random(4); obs=[]; T=[]
    n=9
    for i in range(n):
        x=-5.2+i*1.30; y=.0+.85*i**1.02*.62; h=1.36+r.uniform(-.06,.06); lean=r.uniform(-.09,.09); b=d(x,y,-.25+.06*math.sin(i)); t=d(x+lean,y+r.uniform(-.05,.05),b[2]+.25+h); T.append((b,t)); q=H.unit(t-b); v,f=tube([b,t],.052,5); obs.append(raw(v,f,st,'post')); obs.append(lump([dome(t-q*.02,.085,.085,.07,0,7,2)],sn))
        if i in (0,4,8): obs.append(rod(t-q*.25,d(x+.55,y+.12,b[2]+.02),.032,st,5))
    for k in range(4):
        for i in range(n-1):
            a=T[i][0]+(T[i][1]-T[i][0])*(.34+.20*k); b=T[i+1][0]+(T[i+1][1]-T[i+1][0])*(.34+.20*k); sag=r.uniform(.03,.09); pa=[a+(b-a)*t-d(0,.05,sag*4*t*(1-t)) for t in np.linspace(0,1,9)]; v,f=tube(pa,.0075,4); obs.append(raw(v,f,wi,'wire'))
            for t in np.linspace(.08,.92,7):
                p=a+(b-a)*t-d(0,.05,sag*4*t*(1-t)); u=r.uniform(0,3)
                for s_ in (0,1.7): w=d(math.cos(u+s_)*.3,-.5,math.sin(u+s_)); w=H.unit(w)*.036; obs.append(rod(p-w,p+w,.0055,wi,3))
    return join_(obs)
def join_(obs):
    """Same material objects become one, so the render starts faster."""
    by={}
    for o in obs: by.setdefault(tuple(m.name for m in o.data.materials),[]).append(o)
    out=[]
    for L in by.values():
        if len(L)==1: out.append(L[0]); continue
        V=[];F=[];X=[];MI=[]
        for o in L:
            n=len(V); M=o.matrix_world; V+=[tuple(M@v.co) for v in o.data.vertices]; a=o.data.attributes.get('fv')
            for i,p in enumerate(o.data.polygons): F.append(tuple(n+j for j in p.vertices)); X.append(a.data[i].value if a else .5); MI.append(p.material_index)
        me=bpy.data.meshes.new('j'); me.from_pydata(V,[],F); me.update(); [me.materials.append(m) for m in L[0].data.materials]; at=me.attributes.new('fv','FLOAT','FACE'); at.data.foreach_set('value',X); me.polygons.foreach_set('material_index',MI); q=bpy.data.objects.new('j',me); link(q); out.append(q); [bpy.data.objects.remove(o) for o in L]
    return out
def blade(p,h,w,lean,az,mat,n=6,droop=.5):
    """A folded leaf: two faces along a spine that bends over."""
    V=[];F=[]; a=d(math.cos(az),math.sin(az),0); b=d(-math.sin(az),math.cos(az),0)
    for i in range(n+1):
        t=i/n; c=np.asarray(p,float)+d(0,0,h*(t-droop*.38*t**3))+a*(lean*t+droop*h*.55*t**2.6); q=w*(1-t)**.8*(.55+.45*min(1,t*5)); V+=[c-b*q,c-a*q*.42,c+b*q]
    for i in range(n): j=3*i; F+=[(j,j+1,j+4,j+3),(j+1,j+2,j+5,j+4)]
    return raw(np.array(V),F,mat,'blade')
def reeds(seed,n,h,pal,width=5.5,depth=.9,cat=.12):
    r=random.Random(seed); obs=[]; mats=[C(c,crease=.25,trans=.22) for c in pal]; br=C('#5f4330')
    for i in range(n):
        cx=r.uniform(-width,width); k=.62+.38*math.sin(cx*1.3+seed)+.18*math.sin(cx*3.1)
        for j in range(r.randint(2,5)): obs.append(blade((cx+r.uniform(-.09,.09),r.uniform(0,depth),0),h*k*r.uniform(.62,1.12),r.uniform(.020,.036),r.uniform(-.02,.30),r.uniform(-.7,.7)+r.choice((0,0,0,math.pi)),r.choice(mats),6,r.uniform(.15,.8)))
        if r.random()<cat: q=h*k*1.05; y=r.uniform(0,depth); v,f=tube([(cx,y,0),(cx+.10,y,q)],.010,4); obs.append(raw(v,f,mats[0],'st')); v,f=tube([(cx+.082,y,q*.80),(cx+.10,y,q)],.034,7); obs.append(raw(v,f,br,'cat'))
    return join_(obs)
def palm(p,h,s,mat,leaf,seed):
    r=random.Random(seed); lean=r.uniform(-.35,.35); path=[np.asarray(p,float)+d(lean*t**1.6*h*.4,0,h*t) for t in np.linspace(0,1,7)]; v,f=tube(path,.055*s,6,True,lambda t:1.25-.55*t); obs=[raw(v,f,mat,'trunk')]; top=path[-1]
    for i in range(11):
        a=2*math.pi*i/11+r.uniform(-.2,.2); u=r.uniform(.25,.75); L=1.05*s*r.uniform(.8,1.1); V=[];F=[]; ax=d(math.cos(a),math.sin(a)*.55,0); b=H.unit(np.cross(ax,(0,0,1)))
        for k in range(7):
            t=k/6; c=top+ax*L*t+d(0,0,L*(u*t-1.15*t*t)); w=.17*s*math.sin(math.pi*min(1,t*.86+.12)); V+=[c-b*w-d(0,0,w*.55),c,c+b*w-d(0,0,w*.55)]
        for k in range(6): j=3*k; F+=[(j,j+1,j+4,j+3),(j+1,j+2,j+5,j+4)]
        obs.append(raw(np.array(V),F,leaf,'leaf'))
    return obs
def grove(seed=3):
    """A far bank: palms, bamboo and a few thatched roofs."""
    r=random.Random(seed); tr=C('#7f8a78',crease=.1); lf=C('#8d9b84',crease=.18,trans=.12); lf2=C('#7b8c7c',crease=.18,trans=.12); hut=C('#a29c84',crease=.2); wall=C('#8b8c7b',crease=.1); obs=[]
    xy=scatter(-5.6,5.6,0,1.1,34,6,seed); z=.10+.13*fbm(xy[:,0]*1.2,xy[:,1],seed,3)+.10*xy[:,1]; obs.append(sheet_(xy,np.column_stack([xy,z]),[C('#94a08a',crease=.1)],lambda c,n:0))
    for i in range(13):
        x=-5.3+i*.86+r.uniform(-.3,.3); 
        if r.random()<.72: obs+=palm((x,r.uniform(.3,.9),.1),r.uniform(1.15,2.0),r.uniform(.62,.9),tr,r.choice((lf,lf2)),i*7+seed)
        else:
            for j in range(16): obs.append(blade((x+r.uniform(-.2,.2),r.uniform(.3,.8),.05),r.uniform(1.0,1.75),r.uniform(.03,.05),r.uniform(-.1,.5),r.uniform(-.5,.5)+r.choice((0,math.pi)),r.choice((lf,lf2)),6,r.uniform(.3,.9)))
    for x in (-3.55,-2.75,1.65,3.9):
        s=r.uniform(.8,1.); obs.append(lump([boxhull((x,.55,.27*s),(.62*s,.5,.42*s),.05)],wall)); obs.append(lump([hull(np.array([(x-.46*s,.20,.42*s),(x+.46*s,.20,.42*s),(x-.46*s,.92,.42*s),(x+.46*s,.92,.42*s),(x-.26*s,.56,.86*s),(x+.26*s,.56,.86*s)]))],hut))
    return join_(obs)
def water(seed,pal,cells=46,depth=1.5,amp=.075,width=5.7):
    xy=scatter(-width,width,0,depth,cells,max(4,int(cells*depth/width/2*1.7)),seed); x,y=xy[:,0],xy[:,1]; z=amp*(np.sin(x*2.3+y*4.6+seed)+.7*np.sin(x*4.7-y*6.1+seed*2.))*.6+amp*.8*fbm(x*1.6,y*3.,seed,2); return [sheet_(xy,np.column_stack([xy,z]),pal,lambda c,n:0 if n[1]>.10 else (1 if n[1]>-.02 else (2 if n[1]>-.16 else 3)))]
def loft(sec,n=10,cap=True):
    """sec: list of (centre, half width along u, half height along v, u, v, squareness)"""
    V=[];F=[]
    for c,a,b,u,v,q in sec:
        for i in range(n):
            t=2*math.pi*(i+.5)/n; x,y=math.cos(t),math.sin(t); k=(abs(x)**q+abs(y)**q)**(-1/q); V.append(np.asarray(c,float)+np.asarray(u,float)*a*x*k+np.asarray(v,float)*b*y*k)
    for j in range(len(sec)-1):
        for i in range(n): a,b=j*n+i,j*n+(i+1)%n; F.append((a,b,b+n,a+n))
    if cap: F+=[tuple(range(n))[::-1],tuple(range((len(sec)-1)*n,len(sec)*n))]
    return np.array(V),F
def boat():
    """A country boat under its bamboo hood, and the man who poles it."""
    w=C('#6d5138'); w2=C('#8a6a48'); hood=C('#a08a5c'); U,W_=d(0,1,0),d(0,0,1); sec=[]
    for x,wd,z,h in ((-1.95,.05,.66,.05),(-1.5,.20,.36,.13),(-.9,.36,.17,.20),(0,.42,.12,.23),(.9,.36,.17,.20),(1.5,.20,.38,.13),(1.98,.05,.72,.05)): sec.append((d(x,0,z),wd,h,U,W_,2.6))
    obs=[lump([loft(sec,8)],w)]; rim=[d(x,s*wd*.98,z+h*.72) for s in (1,) for x,wd,z,h in ((-1.95,.05,.66,.05),(-1.5,.20,.36,.13),(-.9,.36,.17,.20),(0,.42,.12,.23),(.9,.36,.17,.20),(1.5,.20,.38,.13),(1.98,.05,.72,.05))]
    for s in (1,-1): v,f=tube([p*d(1,s,1) for p in rim],.028,5); obs.append(raw(v,f,w2,'rim'))
    V=[];F=[]; xs=np.linspace(-.70,.62,6); th=np.linspace(math.radians(8),math.radians(172),9)
    for x in xs:
        for t in th: V.append((x,.40*math.cos(t),.30+.52*math.sin(t)))
    for i in range(5):
        for j in range(8): a=i*9+j; F.append((a,a+1,a+10,a+9))
    o=raw(np.array(V),F,hood,'hood'); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.03; obs.append(facets(settle(o,1)))
    for x in (-.70,-.04,.62): v,f=tube([(x,.415*math.cos(t),.30+.535*math.sin(t)) for t in th],.018,4); obs.append(raw(v,f,w,'rib'))
    s=Man(dict(pelvis=(8,0,0),spine=d(0,-.30,1),neck=(d(0,-.2,1),0),head=(d(0,-.05,1),0),legL=dict(d=(d(.10,-.40,-1),d(.02,.10,-1)),end=d(.1,-1,-.3)),legR=dict(d=(d(-.10,.25,-1),d(-.02,.35,-1)),end=d(-.2,-1,-.3)),armL=dict(to=(.10,-.52,1.42),pole=(.8,-.1,1.0),end=d(-.2,-.5,.5)),armR=dict(to=(.02,-.36,1.02),pole=(-.8,.1,.9),end=d(.2,-.5,.4)),gripL=1.2,gripR=1.2),weight='min')
    s.head(C('#6b4a35'),150); s.jacket(C('#cfc6ae'),.018,.014,260,.92); s.hands(C('#6b4a35'),.0); s.wear(('foot','ball','calf'),.0,C('#6b4a35'),130,lambda x,y,z:z<.45,.010,name='legs'); s.add(folded(s.skirt(.30,1.0,.022,4,.02),C('#4f6f73'),150,.014,'lungi',2)); s.add(folded([s.band(('head',),1.60,1.72,.022)],C('#c9452f'),40,None,'gamcha'))
    a,b=s.P.tip('hand_r'),s.P.tip('hand_l'); q=H.unit(b-a); v,f=tube([a-q*2.1,b+q*.95],.018,6); s.add(raw(v,f,w2,'pole')); M=Matrix.Translation((1.28,0,.30))@Matrix.Rotation(math.radians(-90),4,'Z'); s.show(M); return obs+s.obs
def mi17():
    """A folded helicopter, door open."""
    U,W_=d(0,1,0),d(0,0,1); b=C('#5c7078'); dk=C('#3a4c54'); gl=C('#8fc3d2',crease=.5); S=[(-2.62,.10,.10,.16),(-2.45,.34,.32,.06),(-2.0,.60,.56,.0),(-1.3,.66,.64,.02),(.7,.66,.64,.02),(1.25,.54,.52,.12),(1.75,.30,.30,.32),(3.6,.17,.17,.52),(4.35,.10,.11,.62)]
    obs=[lump([loft([(d(x,0,z),a,h,U,W_,2.7) for x,a,h,z in S],12)],b)]; E=[(-1.75,.10,.10,.62),(-1.5,.36,.20,.72),(-.6,.42,.25,.78),(.5,.40,.23,.78),(1.0,.12,.10,.68)]; obs.append(lump([loft([(d(x,0,z),a,h,U,W_,2.6) for x,a,h,z in E],10)],dk))
    for s in (1,-1): v,f=tube([(-1.86,s*.24,.76),(-1.40,s*.24,.78)],.15,8); obs.append(raw(v,f,C('#22323a'),'intake')); v,f=tube([(-.9,s*.74,-.30),(.75,s*.74,-.30)],.17,8); obs.append(raw(v,f,dk,'tank'))
    obs.append(lump([hull(np.array([(3.95,-.03,.62),(4.75,-.03,1.72),(5.02,-.03,1.70),(4.62,-.03,.58),(3.95,.03,.62),(4.75,.03,1.72),(5.02,.03,1.70),(4.62,.03,.58)]))],b)); obs.append(lump([hull(np.array([(3.55,-.80,.56),(3.95,-.80,.56),(3.55,.80,.56),(3.95,.80,.56),(3.45,0,.60),(4.05,0,.60),(3.75,0,.52)]))],dk))
    for x,z,sx,sz in ((-2.28,.22,.30,.34),(-1.95,.30,.30,.36)): obs.append(lump([boxhull((x,-.50-.05*(x>-2.1),z),(sx,.10,sz),.4)],gl)); obs.append(lump([boxhull((x,.50+.05*(x>-2.1),z),(sx,.10,sz),.4)],gl))
    obs.append(lump([boxhull((-2.50,0,.24),(.14,.52,.28),.5)],gl))
    for x in (-.55,-.05,.45): obs.append(lump([boxhull((x,-.655,.20),(.24,.05,.24),.8)],gl))
    obs.append(lump([boxhull((-1.25,-.655,.05),(.62,.05,.92),.15)],C('#f2b24a',crease=.2,emit=1.1)))
    for x,s in ((-2.05,0),(1.05,1),(1.05,-1)): y=s*.72; obs.append(rod((x,y*.6,-.42),(x,y,-.82),.045,dk,6)); v,f=tube([(x,y-.07,-.86),(x,y+.07,-.86)],.17,10); obs.append(raw(v,f,C('#1f2a30'),'wheel'))
    v,f=tube([(-.55,0,.95),(-.55,0,1.30)],.09,8); obs.append(raw(v,f,dk,'mast')); return obs
def rotor(a,R=3.7):
    dk=C('#2b3a41'); obs=[]; c=d(-.55,0,1.30)
    for i in range(5):
        t=math.radians(a+72*i); u,b=d(math.cos(t),math.sin(t),0),d(-math.sin(t),math.cos(t),0); obs.append(lump([hull(np.array([c+u*.12+b*.05,c+u*.12-b*.05,c+u*R+b*.10-d(0,0,.10),c+u*R-b*.10-d(0,0,.10),c+u*.12+d(0,0,.04),c+u*R-d(0,0,.06)]))],dk))
    v,f=tube([c-d(0,0,.04),c+d(0,0,.09)],.17,10); return obs+[raw(v,f,dk,'hub')]
def chute(seed=0,col=('#8e1f2b','#a52a35','#7a1824')):
    """Maroon silk, folded into gores, and the man under it."""
    n=20; m=6; V=[];F=[]; R=1.9; mats=[C(c,crease=.35,trans=.30) for c in col]
    for j in range(m+1):
        a=math.radians(8+82*j/m); 
        for i in range(2*n):
            t=2*math.pi*i/(2*n); k=1+(.055 if i%2 else -.045)*math.cos(a)**.6; sc=-.13*(1-abs(((i%2)*2-1)))*0; V.append((R*math.cos(a)*math.cos(t)*k,R*math.cos(a)*math.sin(t)*k,R*.72*math.sin(a)*(1.0 if j else (.90 if i%2 else 1.25))))
    N_=2*n; MI=[]
    for j in range(m):
        for i in range(N_): a,b=j*N_+i,j*N_+(i+1)%N_; F.append((a,b,b+N_,a+N_)); MI.append(((i+1)//2)%2 if j<m else 0)
    F.append(tuple(range(m*N_,(m+1)*N_))); MI.append(2); me=bpy.data.meshes.new('silk'); me.from_pydata([tuple(v) for v in V],[],F); me.update(); o=bpy.data.objects.new('silk',me); link(o); [me.materials.append(x) for x in mats]; me.polygons.foreach_set('material_index',MI); facets(o); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.012; facets(settle(o,1)); obs=[o]
    ln=C('#d9cfb8',crease=.0)
    for i in range(0,N_,2): p=np.array(V[i]); q=d(.10 if p[0]>0 else -.10,0,-2.05)+d(0,p[1]*.03,0); obs.append(rod(p,q,.0065,ln,3))
    s=Man(dict(pelvis=(-6,0,0),spine=d(0,-.02,1),neck=(d(0,-.1,1),0),head=(d(0,-.18,1),0),legL=dict(d=(d(.03,-.50,-1),d(.0,.10,-1)),end=d(0,-.7,-.8)),legR=dict(d=(d(-.03,-.42,-1),d(.0,.16,-1)),end=d(0,-.7,-.8)),armL=dict(to=(.20,-.10,1.80),pole=(.8,-.4,1.3),end=d(-.05,0,1)),armR=dict(to=(-.20,-.10,1.80),pole=(-.8,-.4,1.3),end=d(.05,0,1)),gripL=1.2,gripR=1.2))
    og=C('#6c7a57'); s.trousers(C('#5a674b'),.024,140,.01,.20); s.boots(C('#3a332c')); s.jacket(og,.028,.024,260,.92); s.hands(C('#7a553c'),.0); s.head(C('#7a553c'),140); s.helmet(C('#8e1f2b'),.120,.143,.140,1.622,-.045,.03,0); s.pack(C('#4d5a43'),C('#3a4534'),.27,.30,.15,1.26,False); s.belt(C('#3a4534'),1.03,.05,.042); s.show(Matrix.Translation((0,0,-3.72))); return obs+s.obs
