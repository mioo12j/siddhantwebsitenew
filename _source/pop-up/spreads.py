import lib; from lib import _M
from book import *; from shapes import *; import spreadA, rover
P=lambda c,t=.14,**k:paper(c,t,**k)
WHITE='#fbf6ec'
class Free:
    """Anything that flies. fn(T) -> (matrix, visible)"""
    def __init__(s,o,fn): s.o=o if isinstance(o,list) else [o]; s.fn=fn
    def update(s,T):
        m,v=s.fn(T)
        for o in s.o:
            o.hide_render=not v
            if v: o.matrix_world=m
def catmull(pts):
    p=[V(q) for q in pts]; n=len(p)-1
    def f(s):
        s=s*n; i=int(clamp(math.floor(s),0,n-1)); t=s-i; a,b,c,d=p[max(i-1,0)],p[i],p[i+1],p[min(i+2,n)]
        return .5*((2*b)+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t) if 0<=s<=n else (b+(c-b)*t if s>n else a+(b-a)*s)
    return f
ASSET='/home/user/siddhantwebsitenew/assets/'
COVERS=dict(gale=(ASSET+'book-cover.jpg',874/1241,'#0a0c0d'),varunah=(os.path.join(TEX,'cover-varunah.png'),1341/1902,'#f4ecdb'),sky=(os.path.join(TEX,'cover-sky.png'),1341/1902,'#0b0b0c'),armies=(ASSET+'book-pages/armies-cover.jpg',648/972,'#f6f4ef'))
def minibook(k,h=1.25,th=.13):
    """One of his real books, closed: actual cover on the front board, matching spine, cream pages. Local XY, front facing +Z."""
    img,ar,sp=COVERS[k]; w=h*ar; m=printed(img); c=plain(sp,.55,spec=.4); pg=paper('#efe6d2',.05); bt=.016*h/1.25
    f=rbox(w,h,bt,.004,c,'mbf',seg=2,loc=(0,0,th/2)); me=f.data; me.materials.append(m); uv=me.uv_layers.new(name='uv')
    for p in me.polygons:
        if p.normal.z>.9:
            p.material_index=1
            for li in p.loop_indices: q=me.vertices[me.loops[li].vertex_index].co; uv.data[li].uv=(q.x/w+.5,q.y/h+.5)
    b=rbox(w,h,bt,.004,c,'mbb',seg=2,loc=(0,0,-th/2)); s=rbox(bt,h,th+bt,.004,c,'mbs',seg=2,loc=(-w/2+bt/2,0,0)); g=rbox(w-.05,h-.05,th-bt*.6,.003,pg,'mbp',seg=1,loc=(-.008,0,0)); return [f,b,s,g]
def printed(img):
    key=('printed',img)
    if key in _M: return _M[key]
    m,nt=nodes('printed'); L=nt.links.new; out=N(nt,'ShaderNodeOutputMaterial'); p=N(nt,'ShaderNodeBsdfPrincipled',_Roughness=.42); p.inputs['Specular IOR Level'].default_value=.35; im=N(nt,'ShaderNodeTexImage'); im.image=bpy.data.images.load(img,check_existing=True); im.interpolation='Cubic'; im.extension='EXTEND'; tc=N(nt,'ShaderNodeTexCoord'); L(tc.outputs['UV'],im.inputs['Vector']); L(im.outputs[0],p.inputs['Base Color']); L(im.outputs[0],p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value=.20; L(p.outputs[0],out.inputs[0]); _M[key]=m; return m
def face_cam(x,y,z,yaw,tilt,s=1.): return Matrix.Translation((x,y,z))@Matrix.Rotation(yaw,4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Scale(s,4)
# ---------------- A: land, sea, air ----------------
def A(bk,items,free):
    spreadA.build(bk,items); bk.print_page(0,-1,'aL.png'); bk.print_page(1,1,'aR.png')
    pearl=P('#eef0ee',.05); base=[(-.1,2.30,.25),(.15,2.55,1.15),(.95,2.35,2.05),(1.75,1.10,2.55),(1.25,-1.10,2.60),(-.9,-3.1,2.75),(-3.6,-4.6,3.1)]
    for k,(dx,dy,dz,lag,col) in enumerate(((0,0,0,0.,'#f6f1e6'),(.42,-.10,-.26,.055,'#ff7a1c'),(-.40,.16,.24,.055,'#0f8a48'))):
        path=catmull([(x+dx*(i/3 if i<3 else 1),y+dy,z+dz*(i/3 if i<3 else 1)) for i,(x,y,z) in enumerate(base)]); j=jet(pearl,.66); r=ribbon_mesh(P(col,.3),110); bank=lambda s:.55*math.sin(s*5.2)
        def fn(T,path=path,lag=lag):
            s=lerp(-.02,1.32,ss(.52,1.62,T)*.72+.28*clamp((T-.52)/1.10))-lag; p=path(s); f=(path(s+.006)-path(s-.006)).normalized(); sd=f.cross(V((0,0,1))).normalized(); up=sd.cross(f); b=-.9*math.sin(s*4.6-.4); X=sd*math.cos(b)+up*math.sin(b); Z=X.cross(f); return frame(X,f,Z,p),(s>.03 and s<1.22)
        free.append(Free(j,fn))
        class R:
            def __init__(q,r,path,lag,k): q.r,q.path,q.lag,q.k=r,path,lag,k
            def update(q,T):
                s=lerp(-.02,1.32,ss(.52,1.62,T)*.72+.28*clamp((T-.52)/1.10))-q.lag; tail=lerp(0,1.35,ss(1.02,1.92,T)); ribbon_set(q.r,q.path,max(tail,.02),min(s-.028,1.3),.15,lambda s:.5*math.sin(s*6+q.k),.006,.30,q.k*2.1)
        free.append(R(r,path,lag,k))
    for k,(nm,x,yw) in enumerate((('gale',-1.24,-.13),('varunah',0.,.02),('sky',1.24,.15))):
        def fn(T,k=k,x=x,yw=yw):
            t=(T-1.50-.10*k)/.46; out=ss(2.17+.03*k,2.52+.03*k,T)
            if t<=0 or out>=1: return Matrix.Identity(4),False
            e=back(clamp(t),1.1); r=eo(clamp(t),2.4); bob=.025*math.sin(T*9+k*1.9)*ss(1.8,2.1,T); return face_cam(lerp(x*.55,x,r)+x*.5*out,lerp(1.15,.20,r)-1.6*out,lerp(-.35,1.03,e)+bob+3.4*out*out,yw+(1-r)*(-3.6 if k!=1 else 3.6)+.9*out,lerp(88,71,r)-24*out,lerp(.35,1,ss(0,.5,t))),True
        free.append(Free(minibook(nm),fn))
# ---------------- B: between the two armies ----------------
def B(bk,items,free):
    bk.print_page(1,-1,'bL.png'); bk.print_page(2,1,'bR.png'); J=json.load(open(os.path.join(HERE,'armies.json')))
    keep=lambda ps,c:[q for q in ps if not (max(y for x,y in q)>205 and c(sum(x for x,y in q)/len(q)))]
    red=evenodd(keep(J['redF'],lambda x:x>240),6.); nav=evenodd(keep(J['navyF'],lambda x:x<400),6.); s=4.36/648; f=lambda g,k=1.:aff.scale(aff.translate(g,-324,0),s*k,s*k,origin=(0,0))
    rows=[(2.18,1.,0.,'#6e1218','#12213a'),(1.72,.80,.42,'#92191f','#1b3257'),(1.26,.62,.80,'#b8252a','#284a7c'),(.86,.45,1.14,'#d43a34','#3b659e')]
    for i,(y,k,push,cr,cn) in enumerate(rows):
        L=aff.translate(f(red,k),-push,0).intersection(box(-2.19,0.004,-.02,3)); R_=aff.translate(f(nav,k),push,0).intersection(box(.02,0.004,2.19,3))
        items.append(VFold(1,L,P(cr,.06),y,82,1,.011)); items.append(VFold(1,R_,P(cn,.06),y,82,1,.011))
    items.append(VFold(1,Point(0,1.60).buffer(.60,96),foil('#e0a93f',.30),2.44,84,1,.012))
    fig=evenodd(J['figure'],3.); fig=unary_union([p for p in polys(fig)]).intersection(box(278,668,372,812)); fig=max(polys(fig),key=lambda p:p.area); g=aff.scale(aff.translate(fig,-324.5,-811.5),1,-1,origin=(0,0)); items.append(VFold(1,aff.scale(g,.0072,.0072,origin=(0,0)),P('#101114',.0),.60,86,-1,.014))
    def fn(T):
        t=(T-2.20)/.44; out=ss(2.98,3.30,T)
        if t<=0 or out>=1: return Matrix.Identity(4),False
        e=back(clamp(t),1.0); r=eo(clamp(t),2.4); return face_cam(0,lerp(1.2,1.72,r)-1.6*out,lerp(-.2,1.66,e)+.018*math.sin(T*9)+3.*out*out,(1-r)*3.4+.7*out,lerp(88,80,r)-20*out,lerp(.3,1,ss(0,.5,t))),True
    free.append(Free(minibook('armies',.88,.10),fn))
# ---------------- C: Rover ----------------
def gear(R,n,depth=.075,hub=.2,spokes=6):
    pts=[]
    for i in range(n):
        for a,r in ((-.30,R-depth),(-.17,R),(.17,R),(.30,R-depth)): t=(i+a)*2*math.pi/n; pts.append((r*math.cos(t),r*math.sin(t)))
    g=Polygon(pts).buffer(0); ring=Point(0,0).buffer(R*.74,64).difference(Point(0,0).buffer(R*.30,48)); arms=unary_union([aff.rotate(box(0,-R*.075,R,R*.075),k*360/spokes,origin=(0,0)) for k in range(spokes)]); return g.difference(ring.difference(arms).buffer(-.012).buffer(.012)).difference(Point(0,0).buffer(R*hub*.5,32))
def C(bk,items,free,R):
    bk.print_page(2,-1,'cL.png'); bk.print_page(3,1,'cR.png')
    class G:
        def __init__(s,o,x,y,z,ratio,ph,side): s.o=o if isinstance(o,list) else [o]; s.x,s.y,s.z,s.ratio,s.ph,s.side=x,y,z,ratio,ph,side; s.sp=2; s.T=0
        def update(s,M,aL,aR):
            f=(aL-aR)/math.pi; psi=math.radians(90)*ss(.25,.96,f); u=V((1,0,0)) if s.side>0 else -edir(aL); n=edir(aR+math.pi/2) if s.side>0 else edir(aL-math.pi/2)
            if s.side>0: u=edir(aR)
            up=G_*math.cos(psi)*-1+n*math.sin(psi); zz=u.cross(up); o=u*s.x+G_*s.y+n*.01+stackoff(aL,aR,s.side); m=M@frame(u,up,zz,o)@Matrix.Translation((0,s.z,0))@Matrix.Rotation(s.ratio*s.T+s.ph,4,'Z')
            for k,ob in enumerate(s.o): ob.matrix_world=m@Matrix.Translation((0,0,k*.02))
    G_=V((0,1,0))
    specs=[(1.02,30,-.92,2.42,1.10,1.,'#f3ead9',-1),(.60,18,.62,2.36,1.38,-30/18,'#f0501b',1),(.46,14,1.52,2.30,.86,30/14,'#23262b',1),(.34,10,-1.86,2.18,.50,-3.,'#f0501b',-1)]
    for R0,n,x,y,z,ra,c,sd in specs:
        o=card(gear(R0,n),P(c,.05),.05,'gear',.006); h=card(Point(0,0).buffer(R0*.18,40).difference(Point(0,0).buffer(R0*.06,24)),P('#d9a441',.0),.03,'hub',.004); items.append(G([o,h],x,y,z,ra*1.1,0,sd))
    class Dog:
        sp=2; T=0
        def update(s,M,aL,aR):
            f=(aL-aR)/math.pi; T=s.T; rise=ss(3.05,3.52,T); sit=1-rise; w=clamp((T-3.45)/.45); wag=math.sin(T*46)*.42*ss(3.4,3.6,T); paw=ss(3.58,3.72,T)*(1-ss(3.92,4.05,T)); lift=.46*paw
            look_=ss(3.40,3.62,T); h=lerp(.36,1.20,rise)
            rover.pose(R,h=h,pitch=lerp(.10,0,rise)-.05*math.sin(rise*math.pi)-.05*paw,roll=.05*paw,feet=[(.36*paw,lift),(0,0),(0,0),(0,0)],head=(lerp(.35,-.30,look_)+.10*math.sin(T*9),lerp(.30,-.04,rise),.18*paw),neck=lerp(.35,0,rise),tail=(wag,lerp(.10,.34,rise)),blink=1. if not (3.55<T<3.575 or 3.80<T<3.825) else .12,ears=(.12*math.sin(T*23)*look_,.10*math.sin(T*19)*look_))
            k=.70*lerp(.02,1.,ss(.42,.80,f)); j=clamp((T-3.86)/.50); x,y,z,yaw=lerp(1.05,.02,ss(.50,1.,f)),1.18,.012,-62+10*look_
            if j>0:   # the page starts to lift, so he jumps clear of the book and past the reader
                k=.70; g=ss(0,.12,j); x+=3.1*j**1.15; y-=5.0*j**1.1; z+=1.55*math.sin(math.pi*min(j*1.18,1.))-.9*max(j-.6,0)*2; st=ss(.02,.22,j); rover.pose(R,h=lerp(1.20,1.02,st),pitch=lerp(0,-.34,ss(0,.2,j))+.62*ss(.25,.8,j),feet=[(.52*st,.42*st),(.60*st,.36*st),(-.52*st,.10*st),(-.62*st,.16*st)],head=(-.10,-.06,0),tail=(.12,.22),ears=(.25*st,-.25*st)); yaw=lerp(-52,-58,g)
            R['root'].matrix_world=M@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Diagonal((.70,.70,k,1))
    d=Dog(); d.o=[o for o in bpy.data.objects if o.name in R['_all']]; items.append(d)
    # loose hardware thrown up as he stands
    import random; rnd=random.Random(3); st=plain('#aab0b8',.24,1.); br=plain('#cfa04a',.28,1.); bl=plain('#1c1f24',.4); og=rover.pla('#f0501b')
    def nut(r,m): g=Polygon([(r*math.cos(a*math.pi/3),r*math.sin(a*math.pi/3)) for a in range(6)]).difference(Point(0,0).buffer(r*.55,24)); return [card(g,m,r*.75,'nut',.006)]
    def bolt(m): a=rover.cyl(.026,.20,m,'Z',(0,0,0),18,.004,'bolt'); b=rover.cyl(.050,.05,m,'Z',(0,0,.12),6,.005,'bhead'); return [a,b]
    def ring(m): g=Point(0,0).buffer(.11,40).difference(Point(0,0).buffer(.075,40)); g2=Point(0,0).buffer(.062,36).difference(Point(0,0).buffer(.035,30)); return [card(g,m,.05,'ring',.006),card(g2,m,.05,'ring',.006)]
    def servo(): a=rbox(.30,.15,.24,.02,bl,'servo'); b=rbox(.40,.15,.02,.006,bl,'tab',loc=(0,0,.05)); c=rover.cyl(.045,.05,og,'Z',(.07,0,.145),24,.006,'spl'); return [a,b,c]
    kinds=[lambda:nut(.07,st),lambda:bolt(st),lambda:ring(st),lambda:nut(.055,br),lambda:bolt(br),servo]
    for i in range(24):
        o=kinds[(i*5+i//6)%6 if i%8 else 5](); a=rnd.uniform(0,6.28); vx,vy,vz=math.cos(a)*rnd.uniform(.7,2.7),math.sin(a)*rnd.uniform(.5,2.2)-.35,rnd.uniform(3.6,6.0); t0=3.06+rnd.uniform(0,.12); ax=V((rnd.uniform(-1,1),rnd.uniform(-1,1),rnd.uniform(-1,1))).normalized(); w=rnd.uniform(6,16)*rnd.choice((-1,1))
        def fn(T,vx=vx,vy=vy,vz=vz,t0=t0,ax=ax,w=w):
            t=(T-t0)*1.55; 
            if t<=0 or t>1.45: return Matrix.Identity(4),False
            e=1-math.exp(-t*2.4); p=V((vx*e*.95,1.3+vy*e*.8,.25+vz*e*.62-1.9*t*t)); return Matrix.Translation(p)@Matrix.Rotation(w*t*.6+t0*9,4,ax)@Matrix.Scale(lerp(.3,1.,ss(0,.12,t)),4),p.z>-1.0
        free.append(Free(o,fn))
# ---------------- D: peacock, stage, globe ----------------
def feather(L):
    t=np.linspace(0,1,40); w=.022+.15*np.sin(np.pi*np.clip((t-.42)/.58,0,1))**.75*(t>.42)+.035*t; e=[(-a,L*q) for a,q in zip(w,t)]; g=Polygon(e+[(a,L*q) for a,q in zip(w[::-1],t[::-1])]).buffer(0)
    cut=[LineString([(s*.02,L*(q-.02)),(s*.24,L*(q+.045))]).buffer(.0035) for q in np.linspace(.46,.90,9) for s in (1,-1)]; return g.difference(unary_union(cut))
def D(bk,items,free):
    bk.print_page(3,-1,'dL.png'); bk.print_page(4,1,'dR.png'); G_=V((0,1,0))
    gold=foil('#c98f3a',.34); m1=[P('#1c6a55',.24),P('#257a5e',.24),P('#33906b',.24)]; teal=foil('#19b2ad',.32); cob=foil('#16349c',.3); brz=foil('#b8762c',.36)
    def share(o): q=bpy.data.objects.new(o.name,o.data); link(q); return q
    rings=[(2.10,19,2.02,0),(1.70,18,1.94,1),(1.30,15,1.86,2)]; feathers=[]
    for L,n,y,ci in rings:
        top=L*.865; protos=[(card(feather(L),m1[ci],.007,'fe',.0014),0),(card(aff.scale(Point(0,top).buffer(.112,40),1,1.28,origin=(0,top)),gold,.006,'e1',.0014),.010),(card(aff.scale(Point(0,top-.008).buffer(.080,40),1,1.22,origin=(0,top)),teal,.006,'e2',.0014),.018),(card(unary_union([aff.scale(Point(0,top-.022).buffer(.047,36),1,1.12,origin=(0,top)),aff.rotate(aff.scale(Point(-.019,top+.022).buffer(.026,24),1,1.5,origin=(-.019,top+.022)),18,origin=(-.019,top)),aff.rotate(aff.scale(Point(.019,top+.022).buffer(.026,24),1,1.5,origin=(.019,top+.022)),-18,origin=(.019,top))]),cob,.006,'e3',.0014),.026)]
        for i in range(n):
            obs=[(o if i==0 else share(o),dz) for o,dz in protos]; feathers.append((obs,(i+.5)/n,y+(.018 if i%2 else 0),ci))
    class Fan:
        sp=3; T=0; o=[o for f in feathers for o,_ in f[0]]
        def update(s,M,aL,aR):
            f0=(aL-aR)/math.pi
            for obs,t,y,ci in feathers:
                sway=.012*math.sin(s.T*16+t*9+ci)*ss(4.5,4.7,s.T); dl=lerp(.22,.04,ss(.72,1.,f0)); a=lerp(aR+dl,aL-dl,t)+sway; d=edir(a); lean=math.radians(7+2.5*ci)*ss(.4,1.,(aL-aR)/math.pi); dy=d*math.cos(lean)+G_*math.sin(lean); tn=edir(a-math.pi/2); z=tn.cross(dy); o=G_*y+edir((aL+aR)/2)*.02
                for ob,dz in obs: ob.matrix_world=M@frame(tn,dy,z,o+z*dz)
    items.append(Fan())
    blue=P('#1b3fb0',.05); blue2=P('#2a63d8',.05); tq=P('#1aa79c',.05)
    body=unary_union([aff.scale(Point(0,.42).buffer(.40,48),.80,1.02,origin=(0,.42)),Polygon([(-.26,.55),(-.13,1.02),(-.115,1.30),(.115,1.30),(.13,1.02),(.26,.55)]),aff.scale(Point(0,1.38).buffer(.155,40),1,.96,origin=(0,1.38))]).buffer(-.05).buffer(.10).buffer(-.05)
    items.append(VFold(3,body,blue,1.44,80,-1,.016,sink=True)); chest=unary_union([aff.scale(Point(0,.44).buffer(.27,40),.80,1.12,origin=(0,.44)),Polygon([(-.15,.6),(-.07,1.0),(-.06,1.2),(.06,1.2),(.07,1.0),(.15,.6)])]).buffer(-.03).buffer(.06).buffer(-.03); items.append(VFold(3,chest,blue2,1.44,80,-1,.014,sink=True,off=.028))
    scal=unary_union([Point(x,y).buffer(.050,20) for j,y in enumerate((.32,.40,.48,.56,.64)) for x in np.linspace(-.18+.03*abs(j-2),.18-.03*abs(j-2),5-(j%2))]).difference(unary_union([Point(x,y+.018).buffer(.046,20) for j,y in enumerate((.32,.40,.48,.56,.64)) for x in np.linspace(-.18+.03*abs(j-2),.18-.03*abs(j-2),5-(j%2))])); items.append(VFold(3,scal,tq,1.44,80,-1,.010,sink=True,off=.044))
    face=unary_union([aff.scale(Point(s_*.070,1.40).buffer(.048,24),1,.72,origin=(s_*.07,1.40)) for s_ in (1,-1)]); items.append(VFold(3,face,P(WHITE,.0),1.44,80,-1,.010,sink=True,off=.022)); items.append(VFold(3,unary_union([Point(s_*.072,1.402).buffer(.021,20) for s_ in (1,-1)]),P('#0b0c10',.0),1.44,80,-1,.010,sink=True,off=.034)); items.append(VFold(3,Polygon([(-.042,1.345),(.042,1.345),(0,1.225)]),foil('#d9a441',.3),1.44,80,-1,.014,sink=True,off=.036))
    crest=unary_union([LineString([(0,1.50),(.34*math.sin(a),1.50+.36*math.cos(a))]).buffer(.0065) for a in np.linspace(-.72,.72,7)]); tips=unary_union([aff.scale(Point(.36*math.sin(a),1.50+.38*math.cos(a)).buffer(.036,20),.9,1.2) for a in np.linspace(-.72,.72,7)]); items.append(VFold(3,crest,blue,1.455,80,-1,.010,sink=True)); items.append(VFold(3,tips,teal,1.455,80,-1,.010,sink=True,off=.01))
    # a small theatre for Inspire Talent Hub
    arch=box(-.50,0,.50,.80).difference(box(-.40,0,.40,.60)).difference(aff.scale(Point(0,.60).buffer(.40,48),1,.30,origin=(0,.60))).union(unary_union([aff.scale(Point(0,.80).buffer(.30,40),1,.42,origin=(0,.80))])); cur=lambda sd:unary_union([Polygon([(sd*.40,.02),(sd*.40,.68),(sd*(.42-.30),.68),(sd*.26,.40),(sd*.33,.02)]).buffer(-.02).buffer(.02)]); val=box(-.40,.60,.40,.73).difference(unary_union([Point(x,.585).buffer(.068,24) for x in np.linspace(-.333,.333,6)]))
    def pc(g,c,dz,th=.014): o=card(g,c,th,'th'); o['dz']=-dz; return o
    crim=P('#b01f2b',.1); star=Polygon([((.115 if k%2==0 else .048)*math.sin(k*math.pi/5),.36+(.115 if k%2==0 else .048)*math.cos(k*math.pi/5)) for k in range(10)])
    th=[pc(arch,P('#f3e3c0',.06),-.06),pc(cur(1),crim,-.02),pc(cur(-1),crim,-.02),pc(val,P('#c82f3a',.08),-.04),pc(star,foil('#e6b04a',.26),.09),pc(LineString([(0,0),(0,.28)]).buffer(.009),plain('#e9dcc0',.5),.09),pc(box(-.52,0,.52,.055),P('#d8b878',.0),-.09,.03),pc(box(-.40,0,.40,.70),P('#4a1424',.0),.13)]; items.append(Flap(3,th,-1,1.42,.80,1,90,.35,.97,yaw=9))
    # a paper globe with a moving market in front of it for Geo Terminal
    r=.40; merid=P('#123f78',.18); land=P('#f2b544',.1); slices=[card(Point(0,0).buffer(r,56),merid if k%2 else P('#1d5fae',.18),.008,'sl',.0014) for k in range(16)]; eq=card(Point(0,0).buffer(r+.055,64).difference(Point(0,0).buffer(r+.006,64)),foil('#d9a441',.3),.012,'eq'); stand=card(unary_union([box(-.014,0,.014,.16),box(-.17,0,.17,.03)]),P('#e8dcc4',.0),.03,'st')
    class Globe:
        sp=3; T=0; o=slices+[eq,stand]
        def update(s,M,aL,aR):
            f=ss(.40,.98,(aL-aR)/math.pi); n=edir(aR+math.pi/2); c=edir(aR)*1.46+G_*.98+n*(.02+(r+.14)*f)
            for k,o in enumerate(slices): a=math.pi*(k/len(slices))*f+s.T*1.3*f; x=edir(aR)*math.cos(a)+G_*math.sin(a); y=n if f>.05 else n; o.matrix_world=M@frame(x,y,x.cross(y),c)@Matrix.Diagonal((1,max(f,.02),1,1))
            eq.matrix_world=M@Matrix.Translation(c)@Matrix.Rotation(math.radians(20),4,'Y')@Matrix.Diagonal((max(f,.05),max(f,.05),1,1)); stand.matrix_world=M@frame(edir(aR),n,edir(aR).cross(n),edir(aR)*1.46+G_*.98)@Matrix.Diagonal((1,max(f,.02),1,1))
    items.append(Globe()); hs=[.16,.24,.20,.31,.27,.39,.35,.48,.56]; 
    for i,hh in enumerate(hs):
        up=i==0 or hh>hs[i-1]; o=card(unary_union([box(-.026,.05,.026,hh),box(-.004,0,.004,hh+.07)]),P('#49c08a' if up else '#e0523f',.08),.014,'bar'); o['dz']=0; items.append(Flap(3,[o],1,.86+i*.105,.56,1,90,.45+.02*i,.95,z=.0))
# ---------------- E: the letters ----------------
def E(bk,items,free):
    import random; rnd=random.Random(12); bk.print_page(4,-1,'eL.png'); bk.print_page(5,1,'eR.png'); LT=os.path.join(HERE,'../letters/'); names=['letter-3','letter-4','letter-7-part1','letter-harvard-engell','letter-1','letter-6','letter-stanford-miller','letter-5','letter-2','letter-7-part2']
    bk_=P('#f4efe4',.2); obs=[]
    for i in range(34):
        env=i%3==2
        if env: o=sheet(.86,.573,paper('#ffffff',.12,img='env%d.png'%(1+(i//3)%4),var=.02),12,8,'env',None,.010); sz=1.
        else:
            n=names[(i-i//3)%10]; im=os.path.join(LT,n+'-t.jpg'); from PIL import Image as I; w,h=I.open(im).size; o=sheet(.98*w/h,.98,paper('#ffffff',.22,img=im,var=.02),14,18,'let',None,.0035)
        a=i*2.39996+rnd.uniform(-.2,.2); obs.append((o,a,rnd.uniform(.35,1.),rnd.uniform(0,.42),rnd.uniform(0,6.28),rnd.choice((-1,1)),env,rnd.uniform(.8,1.25)))
    for k,(o,a,rad,lag,ph,sg,env,sp) in enumerate(obs):
        near=k%5==0
        def fn(T,o=o,a=a,rad=rad,lag=lag,ph=ph,sg=sg,env=env,sp=sp,near=near,k=k):
            t=(T-5.42-lag)/1.02*sp
            if t<=0: return Matrix.Identity(4),False
            e=eo(clamp(t),2.); r=rad*(2.5*e+.6*t); sw=a+1.5*e*sg*.6; x=math.cos(sw)*r*1.12; y=1.35+math.sin(sw)*r*.62-(3.6*max(t-.15,0)**1.6 if near else 1.0*t*t); z=.12+(2.0+1.5*rad*.4)*e+.9*t+(1.5*max(t-.2,0)**1.4 if near else 0); 
            c=lerp(.10,.9,ss(0,.35,t)); curl(o,(1.1+.8*math.sin(ph))*(1 if k%2 else -1),ph,0.,.05*(1-env),ph+T*7); face=Matrix.Rotation(math.radians(lerp(82,48,ss(.1,.8,t)))+.45*math.sin(ph+T*3.4),4,'X'); spin=Matrix.Rotation(.7*math.sin(ph*2+T*2.6)+.35*sg*(1-e),4,'Z'); tilt=Matrix.Rotation(.55*math.cos(ph+T*2.9),4,'Y'); s_=lerp(.12,1.,ss(0,.26,t)); return Matrix.Translation((x,y,z))@tilt@face@spin@Matrix.Diagonal((lerp(.05,1,ss(0,.2,t))*s_,s_,s_,1)),True
        free.append(Free(o,fn))
