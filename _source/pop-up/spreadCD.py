"""The two remade openings: RescueWeaver coming out of a collapsed building, and the Inspire Talent Hub emblem."""
import random
from book import *
import parts, rw
from emblem import Emblem
P=lambda c,t=.06: paper(c,t)
CONC=('#bdb7ac','#aaa499','#959085','#7f7a71'); RUST='#8f4a2a'
def rough(g,seed,amp=.02,step=.055,keep=None):
    """Break an edge the way concrete breaks: short straight facets, no curves. keep(x,y) -> True leaves the point alone."""
    r=random.Random(seed); out=[]
    for p in polys(g):
        def ring(c):
            L=LineString(c); n=max(6,int(L.length/step)); q=[]
            for i in range(n):
                a=L.interpolate((i+r.uniform(-.35,.35))/n*L.length); x,y=a.x,a.y
                if keep and keep(x,y): a=L.interpolate(i/n*L.length); q.append((a.x,a.y)); continue
                b=amp*(1 if r.random()<.75 else 2.1); q.append((x+r.uniform(-b,b),y+r.uniform(-b,b)))
            return q
        out.append(Polygon(ring(p.exterior.coords),[ring(i.coords) for i in p.interiors]).buffer(0))
    return unary_union(out)
def slab(w,h,seed): return rough(Polygon([(-w/2,0),(w/2,0),(w/2*.94,h*.9),(w*.12,h),(-w/2,h*.82)]),seed,.016,.07,keep=lambda x,y:y<.01)
ORDER=(('bottom_plate',0),('battery',.08),('xt60',.08),('sled',.12),('top_plate',.16),('switch',.2),('skid',.72),('nose',.42),('plow',.66),('arm_',.24),('yaw_servo',.20),('hip_servo',.34),('femur',.42),('knee_servo',.52),('tibia',.62),('boot',.74),('deck',.36),('tray',.46),('fc_',.5),('mpu',.55),('brain',.66),('pca',.62),('ubec',.6),('dropbox',.44),('door',.54),('ring',.6),('neck',.5),('pan_servo',.58),('head',.72),('camera',.80),('vl53',.82),('headlight',.88),('ldr',.86),('w_',.7))
def order(n):
    for k,u in ORDER:
        if n.startswith(k): return u
    return .5
class Weaver:
    """The robot as an item on the spread. Assembles itself, stands, looks about, raises a front leg, then springs out past the reader."""
    sp=2
    def __init__(s,at=(.04,1.12),scale=1/150.):
        s.T=0; s.R=R=rw.build(scale); s.o=list(R['o'].values()); s.at=at; rnd=random.Random(5); s.k={}
        for n,o in R['o'].items():
            v=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); c=V((v.min(0)+v.max(0))/2); a=rnd.uniform(0,6.28); w=R['off'][n]; burst=V((w.x*2.4+math.cos(a)*55,w.y*2.4+math.sin(a)*48,w.z*1.7+rnd.uniform(40,130))); s.k[n]=(order(n),c,burst,V((rnd.uniform(-1,1),rnd.uniform(-1,1),rnd.uniform(-1,1))).normalized(),rnd.choice((-1,1))*rnd.uniform(3.,7.),rnd.uniform(-.02,.02))
    def part(s,T):
        def f(n):
            u,c,b,ax,w,j=s.k[n]; q=(T-(2.96+.27*u+j))/.33
            if q<=0: return ((0,0,-40),0.)
            if q>=1: return None
            p=V((0,0,-46)).lerp(b,eo(clamp(q/.55),2.2)); e=ss(.42,1.,q); p=p*(1-e)*(1+.0*e); r=(1-ss(.18,.96,q))*w; return (tuple(p),lerp(.30,1,ss(0,.22,q)),(ax,r,c))
        return f
    def update(s,M,aL,aR):
        T=s.T; x,y=s.at; R=s.R; land=ss(3.50,3.565,T); sq=math.exp(-((T-3.585)/.035)**2); look_=ss(3.60,3.70,T)*(1-ss(3.80,3.88,T)); hand=ss(3.66,3.76,T)*(1-ss(3.90,3.97,T)); h=rw.STAND-22*sq; z=.24*(1-land); yaw=-58+7*ss(3.58,3.8,T); feet={}; r=rw.rest('FL'); sw=.26*math.sin((T-3.70)*40); up=V((38+92*math.cos(.56+sw),30+92*math.sin(.56+sw),164)); 
        q=V((r.x,r.y,0)).lerp(up,hand); q.z+=0; feet['FL']=q; j=clamp((T-3.95)/.50); pitch=-.055*hand; roll=-.03*hand; joints=None; head=lerp(0,.62,look_)*math.cos((T-3.6)*11) if look_>0 else 0.
        rx,ry,rz=x,y,z
        if j>0:
            cr=ss(0,.10,j)*(1-ss(.10,.18,j)); g=ss(.08,.24,j); rx=x+2.5*max(j-.08,0)**1.12; ry=y-5.6*max(j-.08,0)**1.12; rz=1.75*math.sin(math.pi*min(max(j-.08,0)*1.15,1.))-1.4*max(j-.55,0); h=rw.STAND-26*cr; pitch=-.30*ss(.05,.2,j)+.55*ss(.25,.85,j); feet={}
            if g>0:
                joints={}
                for L in rw.LEGS:
                    f,a,k=rw.ik(L,rw.rest(L)); fw=L[0]; t=dict(F=(-.55,-.10,.55),M=(.0,-.35,.95),R=(.45,.25,.35))[fw]; sd=1 if L[1]=='L' else -1; joints[L]=(lerp(f,f+sd*t[0]*.55,g),lerp(a,t[1],g),lerp(k,t[2],g))
        root=M@Matrix.Translation((rx,ry,.012+rz))@Matrix.Rotation(math.radians(yaw),4,'Z')
        if joints: rw.pose(R,root,h=h,pitch=pitch,roll=roll,joints=joints,head=0,part=s.part(T))
        else: rw.pose(R,root,h=h,pitch=pitch,roll=roll,feet=feet,head=head,part=s.part(T) if T<3.62 else None)
class Chunks:
    """Small rubble glued to both pages; it swells into place as they open."""
    sp=2; T=0
    def __init__(s,n=24,seed=7):
        r=random.Random(seed); s.o=[]; s.k=[]
        for i in range(n):
            sd=r.choice((-1,1)); x=r.uniform(.25,1.95); y=r.choice((r.uniform(.16,.62),r.uniform(1.75,2.62),r.uniform(1.5,2.6)))
            if x<1.05 and .55<y<1.75: x+=.95
            if y<.66 and x>.62: x=r.uniform(.30,.60)
            w=r.uniform(.05,.20); o=rbox(w,w*r.uniform(.6,1.),w*r.uniform(.35,.8),.012,P(r.choice(CONC),.0),'chunk',seg=1); s.o.append(o); s.k.append((sd,x,y,w*.25,r.uniform(0,6.28),r.uniform(-.35,.35),r.uniform(-.3,.3),r.uniform(0,.2)))
    def update(s,M,aL,aR):
        ph=(aL-aR)/math.pi
        for o,(sd,x,y,z,a,b,c,d) in zip(s.o,s.k):
            e=edir(aR) if sd>0 else edir(aL); n=edir(aR+math.pi/2) if sd>0 else edir(aL-math.pi/2); g=ss(.45+d,.82+d*.8,ph); u=e if sd>0 else -e; o.matrix_world=M@frame(u,G,u.cross(G),e*x+G*y+n*(z+.01)+stackoff(aL,aR,sd))@Matrix.Rotation(a,4,'Z')@Matrix.Rotation(b,4,'X')@Matrix.Rotation(c,4,'Y')@Matrix.Scale(max(g,.001),4)
def tape(L,w,n):
    """Black and yellow barrier tape, as two layers."""
    b=box(-L/2,-w/2,L/2,w/2); s=unary_union([Polygon([(x,-w/2),(x+L/n*.5,-w/2),(x+L/n*.5+w*.8,w/2),(x+w*.8,w/2)]) for x in np.arange(-L/2-w,L/2,L/n)]).intersection(b); return b,s
def C(bk,items,free,R=None):
    bk.print_page(2,-1,'cL.png'); bk.print_page(3,1,'cR.png'); d3=P(CONC[3],.0); rust=plain(RUST,.7)
    # the back of the building: floors of dark windows, broken off along a diagonal
    front=Polygon([(-1.92,0),(1.86,0),(1.86,.86),(1.42,1.02),(1.16,1.34),(.62,1.42),(.38,1.74),(-.30,1.82),(-.62,2.06),(-1.30,2.10),(-1.92,1.94)]); wins=[]
    for r in range(4):
        for c in range(7): x,y=-1.62+c*.53,.30+r*.50; wins.append(box(x,y,x+.28,y+.29))
    fac=rough(front,4,.030,.09,keep=lambda x,y:y<.02 or abs(x)>1.84).difference(unary_union([w for w in wins])); items.append(VFold(2,fac,P('#d5cab5',.10),2.52,78,1,.03,uvbox=(-1.9,0,1.9,2.1)))
    dark=rough(front.buffer(-.05),9,.02,.1).intersection(box(-1.86,.02,1.8,2.6)); items.append(VFold(2,dark,P('#4a463f',.0),2.56,78,1,.012))
    bars=[LineString([(x,.0),(x,1.40-.26*abs(x-.1)+.08*math.sin(x*9)),(x+.10*math.sin(x*5),1.66-.34*abs(x-.1)+.11*math.sin(x*13))]).buffer(.0095) for x in np.arange(-1.30,1.35,.19)]+[LineString([(-1.32,y),(1.34,y+.02)]).buffer(.0095) for y in (.34,.66,.98)]; items.append(VFold(2,unary_union(bars),rust,2.16,80,1,.018))
    # the fallen wall in front, with the way in
    w=Polygon([(-1.86,0),(1.80,0),(1.80,.54),(1.34,.70),(1.02,1.08),(.66,1.16),(.30,1.32),(-.20,1.28),(-.52,1.06),(-.95,1.18),(-1.40,.96),(-1.86,1.00)]); hole=Polygon([(-.80,-.1),(.78,-.1),(.84,.40),(.56,.78),(.10,.94),(-.46,.80),(-.84,.42)]); wall=rough(w,11,.030,.085,keep=lambda x,y:y<.02).difference(rough(hole,13,.045,.10)); items.append(VFold(2,wall,P(CONC[1],.0),2.06,81,1,.06)); items.append(VFold(2,wall.difference(rough(hole.buffer(.13),17,.03,.09)).buffer(-.028).intersection(box(-1.8,.10,1.74,2)),P(CONC[0],.0),2.06,81,1,.045,off=.045))
    cr=[LineString([(-1.5,.9),(-1.32,.66),(-1.38,.46),(-1.16,.22)]).buffer(.008),LineString([(1.42,.62),(1.24,.44),(1.30,.24)]).buffer(.008),LineString([(-.98,1.15),(-.92,.88),(-1.04,.70)]).buffer(.007)]; items.append(VFold(2,unary_union(cr),P('#5a5348',.0),2.06,81,1,.010,off=.072))
    # slabs leaning at the sides, each with its steel showing
    for k,(sd,x,y,wd,hh,up,yaw) in enumerate(((-1,1.52,1.62,.92,.60,58,16),(-1,1.02,1.80,.58,.40,74,-12),(1,1.48,1.70,.86,.52,52,-18),(1,1.78,1.22,.62,.38,40,10),(-1,1.86,.96,.56,.34,36,-14),(1,1.06,1.86,.44,.34,78,14))):
        a=card(slab(wd,hh,31+k),P(CONC[k%3],.0),.075,'slab',.006); a['dz']=0.; b=[]
        for i in range(3): x0=-wd*.30+i*wd*.28; b.append(LineString([(x0,hh*.6),(x0+.01,hh+.06),(x0+.05*(i-1)+.03,hh+.13+.03*i)]).buffer(.0085))
        c=card(unary_union(b),rust,.017,'bar'); c['dz']=0.; items.append(Flap(2,[a,c],sd,x,y,1,up,.30+.03*k,.97,yaw=yaw))
    items.append(Chunks()); items.append(Weaver())
    # dust and grit thrown up as the parts arrive, and a few of the loose screws
    rnd=random.Random(3); st=plain('#aab0b8',.24,1.); br=plain('#cfa04a',.28,1.)
    from spreads import Free
    def nut(r,m): g=Polygon([(r*math.cos(a*math.pi/3),r*math.sin(a*math.pi/3)) for a in range(6)]).difference(Point(0,0).buffer(r*.55,24)); return [card(g,m,r*.75,'nut',.006)]
    def bolt(m): return [parts.cyl(.026,.20,m,'Z',(0,0,0),18,.004,'bolt'),parts.cyl(.050,.05,m,'Z',(0,0,.12),6,.005,'bhead')]
    def grit(): w=rnd.uniform(.05,.15); return [rbox(w,w*.8,w*.6,.010,P(rnd.choice(CONC),.0),'grit',seg=1)]
    for i in range(26):
        o=nut(.06,st) if i%6==1 else bolt(br if i%4 else st) if i%6==4 else grit(); a=rnd.uniform(0,6.28); vx,vy,vz=math.cos(a)*rnd.uniform(.9,2.8),math.sin(a)*rnd.uniform(.5,2.0)-.45,rnd.uniform(3.2,5.6); t0=2.98+rnd.uniform(0,.12); ax=V((rnd.uniform(-1,1),rnd.uniform(-1,1),rnd.uniform(-1,1))).normalized(); w=rnd.uniform(6,16)*rnd.choice((-1,1))
        def fn(T,vx=vx,vy=vy,vz=vz,t0=t0,ax=ax,w=w):
            t=(T-t0)*1.55
            if t<=0 or t>1.45: return Matrix.Identity(4),False
            e=1-math.exp(-t*2.4); p=V((vx*e*.95,1.3+vy*e*.8,.25+vz*e*.62-1.9*t*t)); return Matrix.Translation(p)@Matrix.Rotation(w*t*.6+t0*9,4,ax)@Matrix.Scale(lerp(.3,1.,ss(0,.12,t)),4),p.z>-1.0
        free.append(Free(o,fn))
class Stand:
    """The emblem standing on the left page: it lies flat until the page opens, then rises and comes to life."""
    sp=3
    def __init__(s,x=1.38,y=.60,scale=1.72,yaw=10): s.T=0; s.e=Emblem(scale,navy='#1c4a86',edge='#f7efdc'); s.o=s.e.o; s.f=Flap(3,[],-1,x,y,1,88,.34,.95,yaw=yaw)
    def update(s,M,aL,aR):
        f=s.f; ph=(aL-aR)/math.pi; psi=math.radians(f.up)*ss(f.t0,f.t1,ph); el=edir(aL); n=edir(aL-math.pi/2); u=-el; a=u*math.cos(f.yaw)+G*math.sin(f.yaw); bk=G*math.cos(f.yaw)-u*math.sin(f.yaw); up=bk*math.cos(psi)+n*math.sin(psi); o=el*f.x+G*f.y+n*.02+stackoff(aL,aR,-1)+n*(.10*math.cos(psi)); s.e.place(M@frame(a,up,a.cross(up),o),clamp((s.T-4.10)/.72),s.T)
