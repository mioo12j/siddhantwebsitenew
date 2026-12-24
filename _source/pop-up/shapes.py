from lib import *
import random
def ridge(w,h,seed,rough=.55,n=8,peaks=((0.,1.),),base=.12):
    """Mountain line by midpoint displacement around a few chosen peaks."""
    rnd=random.Random(seed); xs=np.linspace(-w,w,2**n+1); y=np.zeros_like(xs)
    for (px,ph,*pw) in peaks:
        s=pw[0] if pw else .55; y=np.maximum(y,ph*h*np.clip(1-np.abs(xs-px)/(w*s),0,1)**1.05)
    y=np.maximum(y,base*h); d=np.zeros_like(xs); step=2**n; amp=.16*h
    while step>1:
        half=step//2
        for i in range(half,len(xs)-1,step): d[i]=(d[i-half]+d[i+half])/2+rnd.uniform(-1,1)*amp
        step=half; amp*=rough
    y=np.maximum(y+d*np.clip(y/h*1.4,.15,1),.05*h)
    k=np.ones(3)/3; y[1:-1]=np.convolve(y,k,'same')[1:-1]
    return xs,y
def mountain(*a,**k):
    xs,y=ridge(*a,**k); return Polygon([(xs[0],0)]+list(zip(xs,y))+[(xs[-1],0)]).buffer(0),(xs,y)
def snow(m,xy,frac,seed,amp=1.,inset=.010,deep=.62):
    """Snow hugging the ridge: deep under the peaks, running out in long points down the gullies."""
    xs,y=xy; rnd=random.Random(seed); top=y.max(); thr=top*frac; caps=[]; i=0; n=len(xs)
    f=lambda x: float(np.interp(x,xs,y))
    while i<n:
        if y[i]<=thr: i+=1; continue
        j=i
        while j<n and y[j]>thr: j+=1
        a,b=xs[i],xs[min(j,n-1)]; pk=y[i:j].max(); low=[]; x=a; up=True
        while x<b:
            r=f(x); e=(r-thr); k=(.98 if up else .42)*rnd.uniform(.82,1.12); low.append((x,r-min(e*deep*k*1.35+.004,e*.98+.02))); x+=rnd.uniform(.03,.062)*(.8+1.2*(pk-thr)/top); up=not up
        low.append((b,f(b))); g=Polygon([(q,f(q)) for q in np.linspace(a,b,max(8,int((b-a)*240)))]+low[::-1]).buffer(0); caps.append(g); i=j
    return unary_union([p for p in polys(unary_union(caps).buffer(-inset*.5).intersection(m.buffer(-inset*.4))) if p.area>.003])
def cloud(w,h,seed,n=7):
    rnd=random.Random(seed); c=[]
    for i in range(n):
        t=(i+.5)/n; x=lerp(-w/2,w/2,t)+rnd.uniform(-.03,.03)*w; r=h*(.30+.36*math.sin(math.pi*t)**.8)*rnd.uniform(.85,1.12); c.append(Point(x,r*.92).buffer(r,32))
    g=unary_union(c+[box(-w*.46,0,w*.46,h*.34)]).intersection(box(-w,0,w,h*3)); return g.buffer(-.012).buffer(.024).buffer(-.012)
def wave(w,h,amp,per,phase=0.,seed=0,sharp=.86,n=900,vary=.35):
    """Trochoid sea: round troughs, crisp crests, drifting height."""
    rnd=random.Random(seed); t=np.linspace(-w*1.3,w*1.3,n)*2*math.pi/per+phase; b=per/(2*math.pi)*sharp
    x=(t-phase)*per/(2*math.pi)+b*np.sin(t); p1,p2=rnd.uniform(0,6),rnd.uniform(0,6)
    a=amp*(1+vary*np.sin(x*1.7+p1)*np.sin(x*.9+p2)); y=h+a*(.5-.5*np.cos(t+math.pi))*1.0
    y=h+a*(np.cos(t)*-.5+.5)**1.35*1.0; y=h+a*(1-(np.cos(t)*-.5+.5))**1.6
    P=[(float(q),float(r)) for q,r in zip(x,y) if -w<=q<=w]; return Polygon([(-w,0)]+P+[(w,0)]).buffer(0)
def destroyer(L=1.):
    s=L/100; hull=Polygon([(2,0),(0,6.6),(20,6.8),(60,7.2),(82,8.4),(100,11.8),(94,0)])
    sup=unary_union([Polygon([(20,6.7),(20.6,12.6),(33,12.6),(33.6,7)]),Polygon([(33,7),(33.4,15.2),(38.6,15.8),(39.4,7)]),Polygon([(42,7),(43,16.5),(48.8,17.2),(49.6,7)]),Polygon([(48,7),(49,20.5),(58,20.5),(60.5,17),(64.5,16.6),(67.5,12.2),(71.5,12),(72.4,7.6)])])
    det=unary_union([Polygon([(49.6,20.3),(50.8,34),(51.9,34),(54.6,20.3)]),box(46.8,28.4,56,29.1),box(48,31.4,54.4,31.9),box(50.9,34,51.4,40),Point(56.6,22.4).buffer(2.3,24),Polygon([(33.8,15.6),(34.6,21),(36.8,21),(37.6,15.7)]),box(35.4,21,35.8,26),Polygon([(75,8),(75.6,11),(80.4,11.4),(81.6,8.4)]),Polygon([(80,10.4),(89,12.4),(89.1,11.9),(80.2,9.6)]),box(25,12.6,29,14.2)])
    return [aff.scale(aff.translate(g,-50,0),s,s,origin=(0,0)) for g in (hull,sup,det)]
def carrier(L=1.):
    s=L/100; hull=Polygon([(6,0),(-1,8.6),(3,10.6),(78,10.8),(90,12.4),(101,17),(98.6,11),(92,0)])
    sup=unary_union([Polygon([(50,10.6),(50.6,16.8),(54.4,17),(54.8,21.6),(57.6,21.8),(58,26),(62.4,26),(63,20.4),(67.6,20),(68.2,15),(71,14.6),(71.3,10.7)])])
    det=unary_union([box(59.6,26,60.4,38),box(56.6,31.6,63.4,32.3),box(57.8,34.6,62.2,35.1),Point(66,21.8).buffer(1.9,24)]+[Polygon([(x,10.7),(x+1,12),(x+5,12.3),(x+7.6,11.4),(x+5,10.9)]) for x in (12,22,32,41)]+[Polygon([(x+.2,11.8),(x-.6,14.4),(x+.8,14.4),(x+2.4,12)]) for x in (12,22,32,41)])
    return [aff.scale(aff.translate(g,-50,0),s,s,origin=(0,0)) for g in (hull,sup,det)]
def dhow(L=1.):
    s=L/60; hull=Polygon([(4,0),(0,9),(3,9.6),(10,6.6),(40,6),(52,9.6),(62,16),(64,15.4),(54,0)]).buffer(-.6).buffer(.6)
    def sail(x,y,w,h,b): 
        t=np.linspace(0,1,24); a=[(x+w*q, y+h*(q**.9)) for q in t]; c=[(x+w*(1-q)*(1)+b*math.sin(math.pi*q)*.9-w*0*q, y+h*(1-q)) for q in t]; return Polygon(a+[(x+w*.98+b*math.sin(math.pi*q),y+h*(1-q)) for q in t]).buffer(0)
    s1=sail(8,12,20,34,9); s2=sail(33,13,13,23,6); masts=unary_union([Polygon([(27,6),(28.2,48),(29,48),(28.8,6)]),Polygon([(45.4,6),(46,37),(46.7,37),(47,6)])]); fl=Polygon([(28.6,48),(28.6,44.6),(20,44.8),(23,46.4),(19.4,48.4)])
    return [aff.scale(aff.translate(g,-30,0),s,s,origin=(0,0)) for g in (hull,masts,unary_union([s1,s2]),fl)]
def jet(mat,L=.62,accent=None):
    """Folded-paper delta-canard fighter, nose along +Y."""
    k=L/1.9; V_=lambda *p:tuple(q*k for q in p); obs=[]
    def plate(pts,th=.016,m=mat):
        n=len(pts); a=V(pts[0]); nn=(V(pts[1])-a).cross(V(pts[2])-a).normalized()*th*k/2*1.6; vs=[V(p)*k+nn for p in pts]+[V(p)*k-nn for p in pts]
        f=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]; obs.append(mesh(vs,f,m,'plate'))
    for s in (1,-1):
        plate([(0,1.0,.03),(s*.085,.34,-.02),(0,.40,.155)]); plate([(0,.40,.155),(s*.085,.34,-.02),(s*.115,-.80,-.02),(0,-.78,.115)]); plate([(0,1.0,.03),(s*.085,.34,-.02),(0,.30,-.085)]); plate([(0,.30,-.085),(s*.085,.34,-.02),(s*.115,-.80,-.02),(0,-.80,-.075)])
        plate([(s*.085,.30,-.012),(s*.36,-.26,.004),(s*.36,-.72,.004),(s*.112,-.72,-.012)]); plate([(s*.36,-.26,.004),(s*.70,-.60,.036),(s*.70,-.72,.036),(s*.36,-.72,.004)])
        plate([(s*.06,.60,.05),(s*.29,.36,.075),(s*.29,.30,.075),(s*.075,.36,.05)])
    plate([(0,-.12,.13),(0,-.70,.47),(0,-.88,.47),(0,-.80,.11)])
    o=obs[0]; 
    with bpy.context.temp_override(active_object=o,selected_editable_objects=obs,selected_objects=obs): bpy.ops.object.join()
    o.name='jet'; return o
def ribbon_mesh(mat,n=90,name='ribbon'):
    v=[(0,0,0)]*(4*(n+1)); f=[]
    for i in range(n):
        a=4*i; b=a+4; f+=[(a,a+1,b+1,b),(a+2,b+2,b+3,a+3),(a,b,b+2,a+2),(a+1,a+3,b+3,b+1)]
    o=mesh([(i*.001,j*.001,0) for i in range(n+1) for j in range(4)],f,mat,name)
    for p in o.data.polygons: p.use_smooth=False
    o['n']=n; return o
def ribbon_set(o,path,s0,s1,width,bank=lambda s:0.,th=.006,flutter=0.,ph=0.):
    """path: s -> Vector. Lay the ribbon between s0 and s1."""
    n=o['n']; co=np.empty((4*(n+1),3)); 
    if s1-s0<1e-3: o.hide_render=True; return
    o.hide_render=False; up=V((0,0,1))
    for i in range(n+1):
        s=lerp(s0,s1,i/n); p=path(s); q=path(s+.004)-path(s-.004); t=q.normalized(); side=t.cross(up); side=side.normalized() if side.length>1e-4 else V((1,0,0)); nn=side.cross(t).normalized()
        a=bank(s)+flutter*math.sin(s*17+ph); sd=side*math.cos(a)+nn*math.sin(a); nm=nn*math.cos(a)-side*math.sin(a); w=width*(ss(0,.03,i/n)*.35+.65)/2
        co[4*i]=p-sd*w+nm*th/2; co[4*i+1]=p+sd*w+nm*th/2; co[4*i+2]=p-sd*w-nm*th/2; co[4*i+3]=p+sd*w-nm*th/2
    o.data.vertices.foreach_set('co',co.ravel()); o.data.update()
def sheet(w,h,mat,nx=14,ny=18,name='sheet',back=None,th=.004):
    """A sheet of paper that can be curled per frame."""
    v=[];uv=[];f=[]
    for z in (th/2,-th/2):
        for j in range(ny+1):
            for i in range(nx+1): v.append((lerp(-w/2,w/2,i/nx),lerp(-h/2,h/2,j/ny),z)); uv.append((i/nx,j/ny))
    m=(nx+1)*(ny+1)
    for j in range(ny):
        for i in range(nx):
            a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1)); f.append((a+m,a+m+nx+1,a+m+nx+2,a+m+1))
    ring=[i for i in range(nx+1)]+[j*(nx+1)+nx for j in range(1,ny+1)]+[ny*(nx+1)+i for i in range(nx-1,-1,-1)]+[j*(nx+1) for j in range(ny-1,0,-1)]
    for a,b in zip(ring,ring[1:]+ring[:1]): f.append((a,a+m,b+m,b))
    o=mesh(v,f,mat,name,uv); 
    if back:
        o.data.materials.append(back); 
        for k,p in enumerate(o.data.polygons): p.material_index=1 if (k<2*nx*ny and k%2==1) else 0
    for p in o.data.polygons: p.use_smooth=True
    smooth(o,40); o['w']=w;o['h']=h; o['base']=[c for q in v for c in q]; return o
def curl(o,r,ang,off=0.,wob=0.,ph=0.):
    """Bend the sheet around a cylinder of radius r whose axis is turned by ang."""
    b=np.array(o['base']).reshape(-1,3); c,s=math.cos(ang),math.sin(ang); X=b[:,0]*c+b[:,1]*s-off; Y=-b[:,0]*s+b[:,1]*c; Z=b[:,2]
    if abs(r)>1e-3: a=X/r; X2=np.sin(a)*(r-Z); Z2=r-np.cos(a)*(r-Z)
    else: X2,Z2=X,Z
    Z2=Z2+wob*np.sin(Y*3.1/o['h']*2+ph)*np.cos(X*2.2/o['w']+ph*.7); X2=X2+off
    q=np.stack([X2*c-Y*s,X2*s+Y*c,Z2],1); o.data.vertices.foreach_set('co',q.ravel().astype('f')); o.data.update()
def evenodd(rings,area=.5):
    g=None
    for r in sorted((Polygon(q).buffer(0) for q in rings if len(q)>3),key=lambda p:-p.area):
        if r.area<area: continue
        g=r if g is None else g.symmetric_difference(r)
    return g.buffer(0)
