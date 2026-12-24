"""The four real books. python books.py gale|varunah|sky|armies [--at T,T] [--res WxH] [--spp n] [--mod i/n] [--out dir]"""
import os,sys,time,argparse,random
ap=argparse.ArgumentParser(); ap.add_argument('k'); ap.add_argument('--at'); ap.add_argument('--res',default='480x320'); ap.add_argument('--spp',type=int,default=8); ap.add_argument('--out',default='../shots/b'); ap.add_argument('--mod',default='0/1'); ap.add_argument('--threads',type=int,default=0); ap.add_argument('--step',type=float,default=.030); ar=ap.parse_args(); K=ar.k
os.environ['PW']='1.925' if K=='armies' else '2.04'; os.environ['BWX']=str(3.02*dict(gale=874/1241,varunah=864/1225,sky=630/893,armies=648/972)[K]); sys.path.insert(0,'.')
from spreads import *; import book as _b; SP=2; TX=lambda n:os.path.join(TEX,n); G_=V((0,1,0)); END=dict(gale=2.35,varunah=2.35,sky=2.45,armies=2.25)[K]
class RealBook(Book):
    def __init__(s,img,spine,col):
        b=plain(col,.5,spec=.4); s.front=rbox(BW,BH,BT,.012,b,'front'); s.backb=rbox(BW,BH,BT,.012,b,'backb'); s._uv(s.front,printed(img),top=True); s.sp=rbox(.42,BH,BT,.014,b,'spine'); s._uv(s.sp,printed(spine),top=False); s.leaves=[]; s.prints={}; e=paper('#efe6d2',.1)
        for i in range(NL+1): s.leaves.append(rbox(W,H,.03,.004,e,'leaf%d'%i,seg=1))
def join(obs):
    o=obs[0]
    with bpy.context.temp_override(active_object=o,selected_editable_objects=obs,selected_objects=obs): bpy.ops.object.join()
    return o
def T_(o,m): o.data.transform(m); return o
YZ=Matrix(((0,0,1,0),(1,0,0,0),(0,1,0,0),(0,0,0,1)))   # side view card (x forward, y up) -> along Y
def fromrings(R,h,sc,x0,mode='xor'): g=evenodd(R,3.) if mode=='xor' else R; return aff.scale(aff.translate(g,-x0,-h),sc,-sc,origin=(0,0))
def biplane(m,m2,dk):
    f=T_(card(Polygon([(.44,.03),(.41,.10),(.16,.125),(.08,.10),(-.5,.065),(-.54,.02),(-.12,-.055),(.38,-.055)]),m,.085,'bp',.012),YZ); o=[f]; wing=lambda c,sp:card(box(-sp,-c/2,sp,c/2).buffer(-.045,12).buffer(.045,12),m2,.012,'w')
    o+=[T_(wing(.21,.52),Matrix.Translation((0,.20,.185))),T_(wing(.20,.48),Matrix.Translation((0,.13,-.045))),T_(wing(.12,.18),Matrix.Translation((0,-.48,.06))),T_(card(Polygon([(-.38,.05),(-.46,.19),(-.555,.18),(-.56,.03)]),m2,.012,'fin'),YZ)]
    for x in (-.36,-.13,.13,.36):
        for y in (.10,.24): o.append(parts.cyl(.0055,.23,dk,'Z',(x,y,.07),8,0,'st'))
    for x in (-.10,.10): o.append(parts.cyl(.045,.02,dk,'X',(x,.24,-.155),20,.003,'wh')); o.append(parts.cyl(.005,.11,dk,'Z',(x*.8,.22,-.10),8,0,'lg'))
    o.append(T_(card(box(-.15,-.013,.15,.013).buffer(.006),dk,.008,'prop'),Matrix.Translation((0,.455,.03))@Matrix.Rotation(math.pi/2,4,'X')@Matrix.Rotation(.5,4,'Z'))); return join(o)
def heli(m,m2,dk):
    b=T_(card(Polygon([(.42,-.02),(.40,.08),(.28,.17),(.02,.20),(-.18,.15),(-.30,.09),(-.88,.10),(-.98,.27),(-1.06,.26),(-1.02,.05),(-.34,-.06),(-.16,-.12),(.26,-.13)]).buffer(-.012).buffer(.012),m,.17,'he',.03),YZ); w=T_(card(Polygon([(.385,.075),(.275,.150),(.10,.150),(.10,.03),(.37,.02)]),m2,.178,'win',.02),YZ); s=[parts.cyl(.010,.34,dk,'Y',(x,.02,-.19),10,.002,'sk') for x in (-.12,.12)]; h=parts.cyl(.018,.09,dk,'Z',(0,.02,.23),14,.003,'hub'); body=join([b,w,h]+s)
    r=join([T_(card(box(.02,-.022,.62,.022),dk,.006,'bl'),Matrix.Rotation(i*math.pi/2,4,'Z')) for i in range(4)]); return body,r
class Gull:
    def __init__(s,fn,m,sz): 
        w=lambda k:T_(card(aff.scale(Polygon([(0,.075),(.13,.105),(.26,.075),(.44,-.03),(.27,.012),(.13,.010),(0,-.075)]).buffer(-.004).buffer(.004),k*sz,sz,origin=(0,0)),m,.008*1.2,'wing'),Matrix.Identity(4)); s.o=[w(1),w(-1),T_(card(aff.scale(Polygon([(0,.20),(.030,.08),(.026,-.12),(.06,-.24),(-.06,-.24),(-.026,-.12),(-.030,.08)]),sz,sz,origin=(0,0)),m,.02,'gb'),Matrix.Identity(4))]; s.fn=fn
    def update(s,T):
        m,v,fl=s.fn(T)
        for o,k in zip(s.o,(1,-1,0)):
            o.hide_render=not v
            if v: o.matrix_world=m@Matrix.Rotation(-k*fl,4,'Y')
def dirframe(p,f,bank=0.,up=V((0,0,1))): f=f.normalized(); s=f.cross(up).normalized(); u=s.cross(f); X=s*math.cos(bank)+u*math.sin(bank); return frame(X,f,X.cross(f),p)
class BigFlag:
    """The tricolour on a leaning pole behind the soldier."""
    def __init__(s,layer,w,h,L,x,y,lean): s.l=layer; s.sp=SP; s.p=card(box(-.017,-.1,.017,L),plain('#6d5236',.6),.03,'pole',.006); s.k=ballcap(.038,(0,L+.02,0)); s.f=spreadA.flagmesh(w,h,64,34); s.o=[s.p,s.k,s.f]; s.x,s.y,s.L,s.lean=x,y,L,lean; s.h=h
    def update(s,M,aL,aR):
        m=[ob for ob,sd in s.l.o if sd<0][0].matrix_world@Matrix.Translation((s.x,s.y,.09))@Matrix.Rotation(math.radians(s.lean),4,'Z'); k=max(ss(.35,.95,(aL-aR)/math.pi),.02); s.p.matrix_world=m@Matrix.Diagonal((1,k,1,1)); s.k.matrix_world=m@Matrix.Translation((0,s.L*(k-1),0)); w=max(ss(.60,1.,(aL-aR)/math.pi),.02); s.f.matrix_world=m@Matrix.Translation((.018,(s.L-s.h-.03)*k+s.h*(k-1)*0,0))@Matrix.Diagonal((w,k,w,1)); spreadA.flagwave(s.f,s.ph*.9,.085)
def ballcap(r,loc): return parts.ball(r,foil('#d9a441',.3),loc,name='finial')
def teardrop(x,y,L,h,bend=.10,n=26):
    t=np.linspace(0,1,n); w=h*2.1*np.sqrt(t)*(1-t)**.85; c=y+L*bend*t*t; X=x+L*t; return Polygon(list(zip(X,c+w))+list(zip(X[::-1],(c-w*.7)[::-1]))).buffer(0)
def storm(w,h,seed,dip=.0,n=15):
    """Cloud bank torn sideways by the wind."""
    r=random.Random(seed); f=lambda x:h*(.60+.24*math.sin(x*1.7+seed)+.10*math.sin(x*3.9+seed*2))*(1-dip*math.exp(-(x/.8)**2)); X=np.linspace(-w,w,80); g=[Polygon([(-w,0)]+[(x,f(x)*.86) for x in X]+[(w,0)])]
    for i in range(n): x=lerp(-w*1.06,w*.72,(i+.5)/n)+r.uniform(-.08,.08); L=r.uniform(.55,1.15); g.append(teardrop(x,f(x)*r.uniform(.78,1.04),L*1.15,r.uniform(.09,.15)*h**.6,r.uniform(.10,.34)))
    return unary_union(g).buffer(-.008).buffer(.016).buffer(-.008).intersection(box(-w,0,w,h*1.6))
def fort():
    cren=lambda a,b,y,s=.05:[box(x,y,x+s*.62,y+s*.7) for x in np.arange(a,b-s*.5,s)]; g=[box(-.62,0,.55,.20)]+cren(-.62,.55,.20)
    for x,r,h in ((-.62,.10,.30),(-.18,.09,.27),(.22,.12,.38),(.55,.09,.27)): g+=[Polygon([(x-r,0),(x-r*.86,h),(x+r*.86,h),(x+r,0)])]+cren(x-r*.92,x+r*.92,h,.046)
    g+=[box(-.02,.2,.12,.31)]+cren(-.02,.12,.31,.045); return unary_union(g).difference(unary_union([box(.17,0,.27,.12),Point(.22,.12).buffer(.05)]))
def breaker(w,h,x0,sz,seed):
    """A sea layer whose crest curls over on itself."""
    r=random.Random(seed); X=np.linspace(-w,w,260); y=h+sz*.95*np.exp(-((X-x0)/(sz*1.55))**2)+.05*np.sin(X*5.2+seed)+.03*np.sin(X*9.1+seed); b=Polygon([(-w,0)]+list(zip(X,y))+[(w,0)]); c=Point(x0-sz*.10,h+sz*.98).buffer(sz*.62,48); i=Point(x0-sz*.34,h+sz*.80).buffer(sz*.50,48); hook=c.difference(i); i2=Point(x0-sz*.40,h+sz*.62).buffer(sz*.47,48); g=unary_union([b.difference(i2),hook]).buffer(-.012).buffer(.02).buffer(-.008); drops=[Point(x0-sz*q,h+sz*z).buffer(sz*s_,16) for q,z,s_ in ((.86,1.30,.045),(1.02,1.08,.03),(.72,1.50,.03),(.98,1.42,.022),(1.14,1.26,.018))]; return g,unary_union(drops)
P_=P
# ------------------------------------------------ Guardians in the Gale
def gale(bk,items,free):
    bk.print_page(0,-1,'endg.png'); bk.print_page(1,1,'g1.png'); bk.print_page(1,-1,'g1.png'); bk.print_page(2,1,'g1.png'); bk.print_page(2,-1,'gL.png'); bk.print_page(3,1,'gR.png'); lay=[]
    for y,w,h,sd,c,dip in ((2.72,2.0,2.95,3,'#e4dcb8',.0),(2.58,2.02,2.48,8,'#b3bdac',.10),(2.44,2.02,2.02,15,'#7f9c9d',.26),(2.30,2.03,1.52,21,'#4d7480',.42),(2.14,2.03,.98,34,'#2c505d',.40)): v=VFold(SP,storm(w,h,sd,dip),P(c,.14),y,84,1,.012); items.append(v); lay.append(v)
    bolt=Polygon([(-1.02,2.12),(-1.30,1.56),(-1.13,1.60),(-1.42,1.02),(-1.21,1.08),(-1.46,.52),(-1.02,1.24),(-1.20,1.19),(-.93,1.74),(-1.08,1.70),(-.84,2.12)]); items.append(VFold(SP,bolt,plain('#ffe6a6',.4,emit=1.5),2.50,84,1,.012))
    r=random.Random(5); rain=unary_union([Polygon([(x,y),(x+.012,y),(x-l*.42,y-l),(x-l*.42-.008,y-l)]) for x,y,l in ((r.uniform(-1.8,2.0),r.uniform(.7,2.25),r.uniform(.16,.42)) for _ in range(120))]).intersection(box(-2,.05,2,2.3)); items.append(VFold(SP,rain,paper('#dfeaea',.45),2.02,84,1,.005))
    items.append(BigFlag(lay[3],1.74,1.16,2.42,-.60,.02,13))
    J=json.load(open(HERE+'/armies.json')); fig=max(polys(unary_union(polys(evenodd(J['figure'],3.))).intersection(box(278,668,372,812))),key=lambda p:p.area); f=aff.scale(aff.translate(fig,-324.5,-811.5),1,-1,origin=(0,0)); far=unary_union([aff.translate(aff.scale(f,k,k,origin=(0,0)),x,.20) for x,k in ((1.16,.0036),(1.46,.0043),(1.74,.0036))]); rd,_=mountain(2.03,.40,12,.5,8,((1.5,.85,.5),(-1.4,1.,.6),(0,.4,.6))); items.append(VFold(SP,unary_union([far,rd]).buffer(0),P('#1b3640',.05),1.86,84,1,.012))
    S_=json.load(open(HERE+'/soldier.json')); sc_=2.02/S_['h']
    for i,l in enumerate(S_['layers']): items.append(VFold(SP,fromrings(l['r'],S_['h'],sc_,560),P(('#0b161b','#17343c','#2d5653','#667a50','#c0a25c','#fbdf98')[i],.0),1.20,85,-1,.013,off=.021*i,clear=.125))
    rf,_=mountain(2.03,.27,44,.62,9,((-1.5,1.,.55),(1.6,.9,.5),(.2,.5,.7)),.35); items.append(VFold(SP,rf,P('#0a1519',.0),1.10,84,1,.012))
    for i in range(21):
        o=sheet(.46,.65,paper('#ffffff',.22,img='poem%d.png'%(i%6),var=.02),10,14,'poem',None,.0035); a0=i*2.39996; rr=r.uniform(.85,1.25); ph=r.uniform(0,6.28); zz=r.uniform(.75,1.2)
        def fn(T,i=i,a0=a0,rr=rr,ph=ph,o=o,zz=zz):
            u=(T-.86-.022*i)/1.35
            if u<=0 or u>1.12: return Matrix.Identity(4),False
            e=eo(clamp(u),1.7); a=a0*.35-2.2-5.4*e; R_=rr*(.35+1.75*e); x=.15+R_*math.cos(a)+2.3*max(u-.45,0)**1.5; y=1.32+R_*.72*math.sin(a)-.5*e; z=.25+zz*(2.05*e+.35*u); z+=1.35*ss(1.05,.15,abs(x-.05))*ss(1.30,.80,y)*ss(.25,.55,e); curl(o,(.55+.35*math.sin(ph))*(1 if i%2 else -1),ph*.5,0.,.05,ph+T*9); s_=lerp(.1,1.,ss(0,.22,u)); return Matrix.Translation((x,y,z))@Matrix.Rotation(a*.5+ph,4,'Z')@Matrix.Rotation(math.radians(62)+.7*math.sin(ph+T*5.2),4,'X')@Matrix.Rotation(.6*math.cos(ph*1.7+T*4.3),4,'Y')@Matrix.Scale(s_,4),True
        free.append(Free(o,fn))
# ------------------------------------------------ Sham No Varunah
def varunah(bk,items,free):
    bk.print_page(0,-1,'endv.png'); bk.print_page(1,1,'v1.png'); bk.print_page(1,-1,'v1.png'); bk.print_page(2,1,'v1.png'); bk.print_page(2,-1,'vL.png'); bk.print_page(3,1,'vR.png'); white='#fbf6ea'
    items.append(VFold(SP,unary_union([aff.translate(cloud(1.35,.46,3),-1.2,1.36),aff.translate(cloud(1.1,.36,8),1.28,1.52),aff.translate(cloud(.8,.24,5),.2,1.86)]),P(white,.24),2.74,84,1,.010))
    h1,_=mountain(2.02,1.18,9,.52,8,((-1.5,1.,.62),(-.55,.66,.5),(.35,.30,.5))); items.append(VFold(SP,h1,P('#8fb3c9'),2.64,84,1)); h2,_=mountain(2.02,.92,31,.55,8,((-1.65,1.,.55),(-.95,.80,.42),(.0,.32,.4))); items.append(VFold(SP,h2,P('#4d7f7a'),2.54,84,1)); h3,_=mountain(2.02,.72,17,.6,8,((-1.35,1.,.42),(-.55,.42,.3),(1.3,.12,.3))); items.append(VFold(SP,h3,P('#c8662f'),2.44,84,1))
    ft=aff.translate(fort(),-1.18,.62); dh=Polygon([(-.955,1.0),(-.955,1.34),(-.945,1.34),(-.945,1.0)]); items.append(VFold(SP,ft.union(dh),P('#e9c48e',.05),2.48,84,1,.012)); items.append(VFold(SP,Polygon([(-.945,1.34),(-.66,1.27),(-.76,1.235),(-.66,1.18),(-.945,1.20)]),P('#f0681c',.2),2.48,84,1,.008))
    sea=[(2.30,.34,.10,.52,'#a5d6da',2),(2.12,.33,.11,.56,'#6dbccb',7),(1.94,.31,.12,.60,'#3a9cb8',11),(1.76,.29,.13,.62,'#207da3',17),(1.58,.27,.14,.60,'#15608b',23)]
    for i,(y,h,a,per,c,sd) in enumerate(sea):
        g=wave(2.02,h,a,per,sd*.7,sd); foam=unary_union([g.intersection(aff.translate(g,0,-.034)).buffer(0),g]); items.append(VFold(SP,aff.translate(foam,0,.028),P(white,.12),y+.012,84,1,.008)); items.append(VFold(SP,g,P(c),y,84,1,.012))
    for y,h,x0,sz,c,sd in ((1.42,.17,1.52,.44,'#0f4672',5),(1.22,.10,.86,.26,'#0a2f55',9)):
        g,dr=breaker(2.02,h,x0,sz,sd); items.append(VFold(SP,unary_union([aff.translate(g,-.012,.034),g]),P(white,.12),y+.012,84,1,.008)); items.append(VFold(SP,g,P(c),y,84,1,.012)); items.append(VFold(SP,dr,P(white,.12),y-.01,84,1,.010))
    def flap(gs,cols,side,x,y,**k):
        obs=[]
        for i,(g,c) in enumerate(zip(gs,cols)): o=card(g,P(c,.05),.012,'ship'); o['dz']=i*.03; obs.append(o)
        items.append(Flap(SP,obs,side,x,y,**k))
    flap(carrier(1.0),('#7d8d98','#a5b2b9','#cfd6d8'),1,1.40,2.24,z=.42,t0=.2); flap(destroyer(1.22),('#4e5c67','#8492 9c'.replace(' ',''),'#d3d9da'),1,.68,1.90,z=.38,t0=.2); flap(dhow(.88),('#7a4326','#5a3220','#f7e7c8','#f0681c'),-1,.47,1.55,z=.27,t0=.3)
    J=json.load(open(HERE+'/shivaji.json')); s_=1.78/J['h']; g=aff.scale(aff.translate(Polygon(J['r'][0]).buffer(0),0,-J['h']),s_,-s_,origin=(0,0)); m=paper('#ffffff',.04,img='shivaji.png',var=.02); o=card(g,m,.016,'shivaji',.002,uvbox=(0,0,J['w']*s_,J['h']*s_)); o['dz']=.0
    rs=random.Random(4); top=lambda x:.40-.30*ss(.95,1.72,x)
    def wall(x0,x1,hf,c,dz):
        g=[]; y=0.; row=0
        while y<.46:
            hh=rs.uniform(.060,.088); x=x0-rs.uniform(0,.08)
            while x<x1:
                w_=rs.uniform(.10,.21)
                if y+hh*.6<hf(x+w_/2): g.append(box(max(x,x0),y,min(x+w_,x1)-.008,y+hh-.007).buffer(-.012).buffer(.012))
                x+=w_
            y+=hh
        base=unary_union([Polygon([(q,0),(q,max(hf(q)-.05,.02)),(q+.06,max(hf(q+.06)-.05,.02)),(q+.06,0)]) for q in np.arange(x0,x1-.05,.055)]); o=[]
        for i,(cc,d2) in enumerate(c): q=card(base if i==0 else unary_union([k for j,k in enumerate(g) if j%(len(c)-1)==i-1]),P(cc,.0),.030 if i else .012,'stone',.007); q['dz']=dz+d2; o.append(q)
        return o
    w1=wall(1.0,1.82,top,[('#3d1c12',-.012),('#a4552f',0),('#8a4527',.004),('#c0713f',-.003)],-.05); w2=wall(0.,1.62,lambda x:.17-.09*ss(1.1,1.6,x),[('#2c130c',-.012),('#7a3b22',0),('#5f2c1a',.004),('#935030',-.003)],.075); items.append(Flap(SP,[o]+w1+w2,-1,2.02,1.20,1,88,.25,.95,z=.0))
    r=random.Random(8); gm=P('#fffaf0',.25)
    for i in range(17):
        a=r.uniform(-.2,3.4); sp_=r.uniform(.8,1.25); t0=.84+.045*i; ph=r.uniform(0,6.28); near=i%4==0; pts=[(r.uniform(-.3,.9),1.9,.35),(r.uniform(-.8,1.2),1.6,1.1),(1.5*math.cos(a),1.2-.4*sp_,1.75+.35*math.sin(ph)),((3.1 if math.cos(a)>0 else -3.1)*sp_,-.3-(2.6 if near else 0),2.4+.5*math.sin(ph))]; path=catmull(pts)
        def fn(T,path=path,t0=t0,ph=ph,sp_=sp_):
            u=(T-t0)/1.25*sp_
            if u<=0 or u>1.05: return Matrix.Identity(4),False,0
            p=path(u); d=path(u+.01)-path(u-.01); return dirframe(p,d,.5*math.sin(u*5+ph))@Matrix.Scale(lerp(.2,1.,ss(0,.2,u)),4),True,.18+.62*math.sin(T*26+ph)
        free.append(Gull(fn,gm,r.uniform(.62,.95)))
# ------------------------------------------------ The Sky Remembers Their Names
def sky(bk,items,free):
    bk.print_page(0,-1,'ends.png'); bk.print_page(1,1,'s1.png'); bk.print_page(1,-1,'s1.png'); bk.print_page(2,1,'s1.png'); bk.print_page(2,-1,'sL.png'); bk.print_page(3,1,'sR.png'); white='#ffffff'
    m0,x0=mountain(2.02,1.42,5,.56,8,((.62,1.,.55),(-.35,.74,.5),(1.55,.70,.5),(-1.5,.52,.5))); items.append(VFold(SP,m0,P('#b9cfe2'),2.66,84,1)); items.append(VFold(SP,snow(m0,x0,.44,9),P(white,.1),2.66,84,1,off=.024,clear=.035)); items.append(VFold(SP,unary_union([aff.translate(cloud(1.25,.42,3),-1.28,1.02),aff.translate(cloud(1.0,.32,8),1.40,1.18)]),P(white,.28),2.58,84,1,.010))
    m1,x1=mountain(2.02,1.02,21,.55,8,((-.95,1.,.5),(.25,.66,.42),(1.30,.86,.5))); items.append(VFold(SP,m1,P('#6f98c2'),2.46,84,1)); items.append(VFold(SP,snow(m1,x1,.56,4,.2),P('#f4f8fb',.1),2.46,84,1,off=.022,clear=.035)); items.append(VFold(SP,unary_union([aff.translate(cloud(1.0,.30,14),.55,.46),aff.translate(cloud(.8,.24,6),-1.5,.52)]),P(white,.28),2.36,84,1,.010))
    m2,_=mountain(2.02,.54,33,.5,8,((-1.35,1.,.5),(1.05,.82,.55),(0,.45,.5))); items.append(VFold(SP,m2,P('#2f619a'),2.20,84,1)); tr,_=mountain(2.02,.20,71,.75,9,((-1.5,1.,.7),(1.2,.9,.7)),.55); items.append(VFold(SP,tr,P('#17355a'),2.04,84,1))
    def pc(g,c,dz,th=.014,m=None): o=card(g,m or P(c,.05),th,'bld'); o['dz']=dz; return o
    items.append(Flap(SP,[pc(unary_union([Polygon([(-.07,0),(-.055,.62),(.055,.62),(.07,0)]),box(-.30,0,-.05,.20),box(-.30,.20,-.05,.225)]),'#e8d9bd',0),pc(Polygon([(-.10,.62),(-.14,.80),(.14,.80),(.10,.62)]),'#2b4a63',.02),pc(unary_union([box(-.155,.80,.155,.835),box(-.115,.60,.115,.625),box(-.006,.83,.006,1.02),box(-.05,.92,.05,.93)]),'#c8512b',.035)],1,1.62,1.74,1,90,.25,.95,z=0)); ar=aff.scale(Point(0,0).buffer(.34,40),1,.72,origin=(0,0)).intersection(box(-1,0,1,1)); items.append(Flap(SP,[pc(ar,'#c9b38f',0),pc(aff.scale(ar,.80,.80,origin=(0,0)),'#33475a',.02),pc(ar.difference(aff.scale(ar,.90,.90,origin=(0,0))),'#efe2c8',.03)],1,.98,1.80,1,90,.3,.95,z=0))
    J=json.load(open(HERE+'/pilot.json')); s_=1.62/J['h']; g=evenodd(J['r'],40.); g=max(polys(g),key=lambda p:p.area); g=aff.scale(aff.translate(g,-J['w']/2,-J['h']+14),s_,-s_,origin=(0,0)); o=card(g,paper('#ffffff',.04,img='pilot.png',var=.02),.016,'pilot',.002,uvbox=(-J['w']/2*s_,-14*s_,J['w']/2*s_,(J['h']-14)*s_)); o['dz']=0.; items.append(Flap(SP,[o],-1,1.30,1.58,1,88,.25,.95,z=0))
    cream,silver,dk=P('#f3e6c6',.05),P('#dfe5e6',.05),plain('#2a2f36',.6)
    for k,(dx,dy,dz) in enumerate(((0,0,0),(-.52,-.34,-.10),(.52,-.34,-.10),(0,-.70,-.16))):
        o=biplane(silver,cream,dk); path=catmull([(.1,1.75,.25),(.6,1.5,.85),(.5,.9,1.45),(-.4,.8,1.85),(-1.15,1.1,2.12),(-1.75,1.3,2.42),(-2.5,1.6,2.8)])
        def fn(T,path=path,dx=dx,dy=dy,dz=dz):
            u=(T-.80)/1.90
            if u<=0 or u>1.: return Matrix.Identity(4),False
            f=path(u+.01)-path(u-.01); f.normalize(); s=f.cross(V((0,0,1))).normalized(); sp_=ss(0,.35,u); p=path(u)+(s*dx+f*dy+V((0,0,dz)))*.92*sp_; return dirframe(p,f,-.42*math.sin(u*3.4)+.03*math.sin(T*8+dx*9))@Matrix.Scale(.78*lerp(.1,1,ss(0,.22,u)),4),True
        free.append(Free(o,fn))
    pearl=P('#eef1f2',.05); base=[(.10,1.85,.12),(-.34,1.30,.46),(-.02,.62,.92),(.78,.28,1.56),(1.26,.62,2.32),(1.64,1.0,2.86)]
    for k,(dx,dy,dz,lag,col,wd) in enumerate(((0,0,0,0.,'#fbf7ec',.21),(-.60,.10,-.14,.085,'#ff7418',.21),(.40,.10,-.50,.085,'#0f8a48',.21))):
        path=catmull([(x+dx*min(i/3,1),y+dy*min(i/3,1),z+dz*min(i/3,1)) for i,(x,y,z) in enumerate(base)]); j=jet(pearl,.96 if k==0 else .74); r=ribbon_mesh(P(col,.3),130); S=lambda T:lerp(-.02,.985,eo(clamp((T-1.18)/1.12),1.9))
        def fn(T,path=path,lag=lag,S=S):
            s=S(T)-lag; f=(path(s+.008)-path(s-.008)).normalized(); return dirframe(path(s),f,-.75*math.sin(s*3.0)+.25),s>.03
        free.append(Free(j,fn))
        class R:
            def __init__(q,r,path,lag,k,wd,S): q.r,q.path,q.lag,q.k,q.wd,q.S=r,path,lag,k,wd,S
            def update(q,T): s=q.S(T)-q.lag; ribbon_set(q.r,q.path,.03,s-.055,q.wd,lambda s:.9*math.sin(s*3.6+q.k*.5),.006,.16,q.k*2.1+T*2)
        free.append(R(r,path,lag,k,wd,S))
    b,ro=heli(P('#8b9aa4',.05),P('#26455e',.0),dk); hp=catmull([(-.3,2.0,.5),(-.95,1.7,1.2),(-.70,1.35,1.66),(-.78,1.3,1.74)])
    def hf(T): u=clamp((T-.95)/1.3); p=hp(eo(u,1.8)); return Matrix.Translation(p+V((0,0,.02*math.sin(T*7))))@Matrix.Rotation(math.radians(-58+16*u),4,'Z')@Matrix.Rotation(-.10,4,'X')@Matrix.Scale(.50*lerp(.1,1,ss(0,.25,u)),4),u>0
    free.append(Free(b,hf)); free.append(Free(ro,lambda T:((lambda m,v:(m@Matrix.Translation((0,.02,.28))@Matrix.Rotation(T*31,4,'Z'),v))(*hf(T)))))
# ------------------------------------------------ Between the Two Armies
def armies(bk,items,free):
    bk.print_page(0,-1,'endt.png'); bk.print_page(1,1,'t1.png'); bk.print_page(1,-1,'t1.png'); bk.print_page(2,1,'t1.png'); bk.print_page(2,-1,'tL.png'); bk.print_page(3,1,'tR.png'); J=json.load(open(HERE+'/armies.json')); keep=lambda ps,c:[q for q in ps if not (max(y for x,y in q)>205 and c(sum(x for x,y in q)/len(q)))]
    red=evenodd(keep(J['redF'],lambda x:x>240),6.); nav=evenodd(keep(J['navyF'],lambda x:x<400),6.); s=3.84/648; f=lambda g,k=1.:aff.scale(aff.translate(g,-324,0),s*k,s*k,origin=(0,0))
    for y,k,push,cr,cn in ((2.60,1.06,0.,'#5f0f15','#101c33'),(2.24,.86,.34,'#861419','#182d50'),(1.88,.67,.68,'#ad2025','#24446f'),(1.54,.48,.98,'#d03530','#36609a')): items.append(VFold(SP,aff.translate(f(red,k),-push,0).intersection(box(-1.92,.004,-.02,3)),P(cr,.06),y,84,1,.011)); items.append(VFold(SP,aff.translate(f(nav,k),push,0).intersection(box(.02,.004,1.92,3)),P(cn,.06),y,84,1,.011))
    items.append(VFold(SP,Point(0,1.66).buffer(.52,96),foil('#e0a93f',.30),2.74,85,1,.012)); fig=max(polys(unary_union(polys(evenodd(J['figure'],3.))).intersection(box(278,668,372,812))),key=lambda p:p.area); items.append(VFold(SP,aff.scale(aff.translate(fig,-324.5,-811.5),.0076,-.0076,origin=(0,0)),P('#101114',.0),1.22,86,-1,.014))
    r=random.Random(21); wood=plain('#3a2c22',.6); steel=plain('#9aa0a8',.3,1.); mr,mn=P('#c22a2a',.05),P('#2b5088',.05)
    def arrow(m): return join([parts.cyl(.0062,.44,wood,'Y',(0,0,0),8,0,'sh'),card(Polygon([(0,.285),(.022,.215),(.006,.225),(-.006,.225),(-.022,.215)]),steel,.006,'hd',.001)]+[T_(card(Polygon([(.004,-.215),(.030,-.235),(.030,-.185),(.004,-.130)]),m,.003,'fl',.0005),Matrix.Rotation(a,4,'Y')) for a in (0.,2.1,4.2)])
    pro={1:arrow(mr),-1:arrow(mn)}
    for i in range(112):
        sd=1 if i%2 else -1; o=pro[sd] if i<2 else bpy.data.objects.new('arr',pro[sd].data)
        if i>1: link(o)
        a=V((-sd*r.uniform(.75,1.75),r.uniform(1.6,2.55),r.uniform(.35,.95))); q=r.random()**.75; b=V((-sd*lerp(.10,1.02,q)+sd*0,r.uniform(1.0,2.3),lerp(1.30,1.08,q)+r.uniform(0,.92)*(1-.45*q))); t0=1.02+r.uniform(0,.34); hh=r.uniform(.45,.95); j=r.uniform(0,6.28)
        def fn(T,a=a,b=b,t0=t0,hh=hh,sd=sd,j=j):
            u=(T-t0)/.86
            if u<=0: return Matrix.Identity(4),False
            e=eo(clamp(u),3.2); pos=lambda e:a.lerp(b,e)+V((0,0,hh*4*e*(1-e)*.8+.0)); p=pos(e); d=pos(min(e+.02,1.02))-pos(e-.02); d=d.lerp(V((sd,0,-.10))*d.length,ss(.80,1.,e)); return dirframe(p+V((0,0,.004*math.sin(T*24+j)*ss(.95,1.,e))),d)@Matrix.Scale(ss(0,.10,u)*.92+.08,4),True
        free.append(Free(o,fn))
BG=dict(gale='#3a5c66',varunah='#0c4a5e',sky='#4d9bd6',armies='#e7e0d2')[K]; w,h=map(int,ar.res.split('x')); sc,cam,li,gr=setup(w,h,ar.spp,catch=False)
if ar.threads: sc.render.threads_mode='FIXED'; sc.render.threads=ar.threads
c_=COVERS[K]; bk=RealBook(c_[0],TX(dict(gale='gS',varunah='vS',sky='sS',armies='tS')[K]+'.png'),c_[2]); items=[]; free=[]; dict(gale=gale,varunah=varunah,sky=sky,armies=armies)[K](bk,items,free)
objs=lambda it:[o for o,_ in it.o] if isinstance(it,VFold) else (it.o if isinstance(it.o,list) else [it.o])
def leaf(i,T):
    if i>2: return 0.
    a,b=((.10,.92),(.17,.98),(.25,1.06))[i]; return math.pi*eio((T-a)/(b-a),2.5) if T<b else math.pi
def key(T,ks):
    if T<=ks[0][0]: return ks[0][1:]
    for p,q in zip(ks,ks[1:]):
        if T<=q[0]: e=ss(0,1,(T-p[0])/(q[0]-p[0])); return [lerp(x,y,e) for x,y in zip(p[1:],q[1:])]
    return ks[-1][1:]
#            T    az  el  dist  tx  ty   tz
CAM=dict(gale=[(0,0,12,11.2,0,1.3,.62),(.45,-3,20,13.0,0,1.35,.95),(1.02,-7,21,11.2,0,1.35,.98),(1.7,5,18,10.8,0,1.35,1.02),(2.4,9,17,10.6,0,1.35,1.02)],varunah=[(0,0,12,11.2,0,1.3,.62),(.45,-3,20,13.0,0,1.35,.95),(1.02,6,24,11.0,0,1.35,.80),(1.7,-3,22,10.5,0,1.35,.80),(2.4,-8,21,10.3,0,1.35,.80)],sky=[(0,0,12,11.2,0,1.3,.62),(.45,-3,20,13.0,0,1.35,.95),(1.02,-6,24,11.6,0,1.35,1.02),(1.7,4,21,11.6,0,1.3,1.12),(2.5,7,19,11.4,0,1.3,1.16)],armies=[(0,0,12,11.2,0,1.3,.62),(.45,-3,20,13.0,0,1.35,.95),(1.02,-5,20,10.7,0,1.35,.92),(1.7,2,17,10.2,0,1.35,.95),(2.3,0,16,10.0,0,1.35,.96)])[K]
def apply(T):
    ang=[leaf(i,T) for i in range(5)]+[0.]; o_=ss(.0,.92,T); yaw,tilt,roll=lerp(-20,0,o_),lerp(76,0,o_),lerp(-4,0,o_); piv=V((lerp(BW/2+.02,0,ss(.12,1.,T)),lerp(1.5,1.45,o_),lerp(-.16,0,o_))); at=V((0,lerp(1.2,1.45,o_),lerp(.62,.0,o_)+.18*math.sin(math.pi*o_))); M=Matrix.Translation(at)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Rotation(math.radians(roll),4,'Y')@Matrix.Translation(-piv); _b.LEFT[:]=[sum(x/math.pi for x in ang),SP+1]; bk.update(M,ang); aL,aR=ang[SP],ang[SP+1]
    for it in items:
        vis=(aL-aR)>(.30 if type(it).__name__=='Flap' else .10)
        for o in objs(it): o.hide_render=not vis
        if vis: it.T=T; it.ph=T*11; it.update(M,aL,aR)
    for f in free: f.update(T)
    az,el,d,tx,ty,tz=key(T,CAM); look(cam,(tx,ty,tz),az,el,d,62); [n for n in sc.world.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp.elements[0].color=[lerp(x,y,.42) for x,y in zip(srgb('#8a94a3'),srgb(BG))]; bpy.context.view_layer.update()
os.makedirs(ar.out,exist_ok=True)
if ar.at: Ts=[('t%04d'%round(float(x)*100),float(x)) for x in ar.at.split(',')]
else: n=int(END/ar.step)+1; Ts=[('%04d'%i,i*END/(n-1)) for i in range(n)]
m,k=map(int,ar.mod.split('/'))
for i,(nm,T) in enumerate(Ts):
    if i%k!=m: continue
    fp=os.path.abspath(os.path.join(ar.out,nm+'.png'))
    if not ar.at and os.path.exists(fp): continue
    hold=T<.06 or T>END-.35; sc.cycles.samples=ar.spp*(2 if hold else 1); sc.cycles.adaptive_threshold=.035 if hold else .06
    apply(T); sc.render.filepath=fp; t=time.time(); bpy.ops.render.render(write_still=True); print(K,nm,'T=%.2f'%T,round(time.time()-t,1),'s',flush=True)
