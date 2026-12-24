"""New single objects: python solo2.py inspire|walk|look|still [--at i,i] --res WxH --spp N --threads n --out dir [--mod i/n]"""
import sys,time,argparse; sys.path.insert(0,'.')
from spreadCD import *
ap=argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('--at'); ap.add_argument('--res',default='480x400'); ap.add_argument('--spp',type=int,default=8); ap.add_argument('--threads',type=int,default=0); ap.add_argument('--out',default='../shots/solo'); ap.add_argument('--mod',default='0/1'); ar=ap.parse_args()
w,h=map(int,ar.res.split('x')); sc,cam,li,gr=setup(w,h,ar.spp,catch=False); W_=ar.what; I4=Matrix.Identity(4); cam.data.clip_end=200
if ar.threads: sc.render.threads_mode='FIXED'; sc.render.threads=ar.threads
N_=dict(inspire=44,walk=24,look=24)[W_]
if W_ in ('walk','look'):
    R=rw.build(1/100.); STR=36.
    def frame_(i):
        t=i/N_
        if W_=='walk':
            b=2*math.pi*t; rw.pose(R,I4,h=rw.STAND+1.6*math.cos(2*b),pitch=.012*math.sin(2*b+.5),roll=.022*math.sin(b),shift=(0,1.6*math.sin(b)),feet=rw.gait(t,stride=STR,lift=19),head=.10*math.sin(b))
        else:
            e=ss(.04,.26,t)*(1-ss(.86,.98,t)); f={}; r=rw.rest('FR'); sw=.26*math.sin(2*math.pi*t*4); up=V((38+92*math.cos(.50+sw),-30-92*math.sin(.50+sw),164)); q=V((r.x,r.y,0)).lerp(up,ss(.30,.46,t)*(1-ss(.74,.90,t))); f['FR']=q; rw.pose(R,I4,h=rw.STAND-3*e,pitch=-.05*ss(.30,.46,t)*(1-ss(.74,.90,t)),feet=f,head=-.95*e)
        look(cam,(.02,0,.98),-20,9,6.4,62)
else:
    # a certificate folder that opens, the emblem that rises out of it, and what comes with it
    navy=cloth('#12305c','cert-cover.png','#e9b64a','folder'); navyp=paper('#0f2a52',.0,var=.04); cream=paper('#fff8e8',.03,var=.03); gd=foil('#eab13c',.27); gd2=foil('#c98a22',.34); W1,H1=1.62,2.16
    back_=rbox(W1,H1,.05,.018,navyp,'back'); cov=rbox(W1,H1,.05,.018,navyp,'cover'); co=mesh([(-W1/2+.004,-H1/2+.004,0),(W1/2-.004,-H1/2+.004,0),(W1/2-.004,H1/2-.004,0),(-W1/2+.004,H1/2-.004,0)],[(0,1,2,3)],navy,'coverprint',[(0,0),(1,0),(1,1),(0,1)])
    lin=mesh([(-W1/2+.03,-H1/2+.03,0),(W1/2-.03,-H1/2+.03,0),(W1/2-.03,H1/2-.03,0),(-W1/2+.03,H1/2-.03,0)],[(3,2,1,0)],paper('#e7d9b8',.0,var=.05),'lining',[(1,0),(0,0),(0,1),(1,1)])
    cert=mesh([(-W1/2+.09,-H1/2+.09,0),(W1/2-.09,-H1/2+.09,0),(W1/2-.09,H1/2-.09,0),(-W1/2+.09,H1/2-.09,0)],[(0,1,2,3)],paper('#ffffff',.03,img='cert.png',var=.02),'cert',[(0,0),(1,0),(1,1),(0,1)])
    E=Emblem(1.72)
    # medals on ribbons
    def medal(rib,mt):
        r=.17; a=card(Point(0,0).buffer(r,56),mt,.035,'m',.006); b=card(Point(0,0).buffer(r*.80,56).difference(Point(0,0).buffer(r*.72,56)),gd2,.045,'m2',.003); s_=card(Polygon([((r*.55 if k%2==0 else r*.23)*math.sin(k*math.pi/5),(r*.55 if k%2==0 else r*.23)*math.cos(k*math.pi/5)) for k in range(10)]),gd2,.05,'m3',.003); l=card(Polygon([(-.020,r*.9),(.020,r*.9),(.16,r+.40),(.05,r+.40)]),rib,.012,'rb'); q=card(Polygon([(.020,r*.9),(-.020,r*.9),(-.16,r+.40),(-.05,r+.40)]),rib,.012,'rb'); q['dz']=-.012; return [a,b,s_,l,q]
    # eight arenas, eight small paper signs
    def atom(): o=unary_union([aff.rotate(aff.scale(Point(0,0).buffer(.17,56),1,.40).difference(aff.scale(Point(0,0).buffer(.150,56),1,.345)),a,origin=(0,0)) for a in (0,60,120)]+[Point(0,0).buffer(.034,24)]); return o,'#1f8a83'
    def pi_(): return unary_union([box(-.15,.09,.16,.135),Polygon([(-.09,.10),(-.045,.10),(-.06,-.15),(-.115,-.15)]),LineString([(.06,.10),(.055,-.08),(.075,-.13),(.13,-.12)]).buffer(.024),LineString([(-.15,.112),(-.185,.06)]).buffer(.020)]),'#c8402c'
    def pen(): return unary_union([Polygon([(0,-.19),(.075,-.02),(.052,.10),(-.052,.10),(-.075,-.02)]).difference(LineString([(0,-.17),(0,-.02)]).buffer(.006)).difference(Point(0,.0).buffer(.018)),box(-.045,.115,.045,.20)]),'#2b4fa8'
    def pal(): return aff.scale(Point(0,0).buffer(.18,56),1,.80).difference(Point(.075,-.055).buffer(.036)).difference(unary_union([Point(-.09,.045).buffer(.026),Point(-.02,.09).buffer(.026),Point(.06,.075).buffer(.026),Point(-.10,-.035).buffer(.026)])),'#d98324'
    def code(): return unary_union([LineString([(-.09,.10),(-.18,0),(-.09,-.10)]).buffer(.022,cap_style=1),LineString([(.09,.10),(.18,0),(.09,-.10)]).buffer(.022),LineString([(.035,.13),(-.035,-.13)]).buffer(.020)]),'#2f7d4a'
    def quiz(): return unary_union([LineString([(-.075+0*k,.06) for k in range(1)]+[(-.075,.06),(-.06,.125),(0,.155),(.065,.125),(.08,.06),(.045,.005),(0,-.03),(0,-.075)]).buffer(.026),Point(0,-.145).buffer(.031,24)]),'#7a3fa0'
    def gear_():
        pts=[]
        for i in range(9):
            for a,r in ((-.30,.125),(-.17,.175),(.17,.175),(.30,.125)): t=(i+a)*2*math.pi/9; pts.append((r*math.cos(t),r*math.sin(t)))
        return Polygon(pts).buffer(0).difference(Point(0,0).buffer(.058,32)),'#5b6673'
    def mic(): return unary_union([box(-.055,.0,.055,.12).buffer(.02),Point(0,.12).buffer(.075,24),Point(0,.02).buffer(.075,24),LineString([(-.115,.05),(-.105,-.03),(-.05,-.085),(.05,-.085),(.105,-.03),(.115,.05)]).buffer(.013),box(-.013,-.17,.013,-.08),box(-.075,-.19,.075,-.162)]),'#b02a4a'
    G8=[atom,pi_,pen,pal,code,quiz,gear_,mic]; signs=[]
    for f in G8:
        g,c=f(); disc=card(Point(0,0).buffer(.265,64),cream,.020,'disc',.003); rim=card(Point(0,0).buffer(.285,64).difference(Point(0,0).buffer(.262,64)),gd,.026,'rim',.003); ic=card(g,paper(c,.0,var=.04),.020,'ic',.002); signs.append([(disc,0),(rim,0),(ic,.021)])
    M1=[(medal(paper('#1c4fa0',.05),gd),1),(medal(paper('#c23a2b',.05),foil('#d9dde2',.25)),-1)]
    # one big star burst of thin gold strips behind it all
    rays=[card(Polygon([(-.004,.0),(.004,.0),(.030,1.),(-.030,1.)]),foil('#f0c05a',.3),.006,'ray',.0012) for _ in range(22)]
    conf=[]; rnd=random.Random(4)
    for i in range(34): c_=rnd.choice(('#eab13c','#1c4fa0','#f4ecd8','#eab13c','#c23a2b')); o=card(box(-.030,-.014,.030,.014),foil('#eab13c',.3) if c_=='#eab13c' else paper(c_,.05),.004,'conf',.0008); a=rnd.uniform(0,6.28); conf.append((o,V((math.cos(a)*rnd.uniform(.5,1.9),-.2-rnd.uniform(0,.8),rnd.uniform(1.3,3.2))),V((rnd.uniform(-1,1),rnd.uniform(-1,1),rnd.uniform(-1,1))).normalized(),rnd.uniform(5,14),rnd.uniform(0,.12)))
    def show(o,v): o.hide_render=not v
    def frame_(i):
        t=i/(N_-1); lie=Matrix.Translation((.0,.0,0)); op=eio(clamp((t-.05)/.42),2.4); a=math.pi*op*.985
        # the folder lies on the ground, hinge on the left; the cover swings over to the left
        x0=lerp(0,.80,op); base=Matrix.Translation((x0-.0,0,0)); hx=-W1/2; back_.matrix_world=base@Matrix.Translation((0,0,.025)); cert.matrix_world=base@Matrix.Translation((0,0,.0535)); show(cert,op>.02)
        hinge=base@Matrix.Translation((hx,0,.055))@Matrix.Rotation(-a,4,'Y')@Matrix.Translation((-hx,0,.028)); cov.matrix_world=hinge; co.matrix_world=hinge@Matrix.Translation((0,0,.0256)); lin.matrix_world=hinge@Matrix.Translation((0,0,-.0256)); show(lin,op>.02)
        up=lambda x,y,z,yaw=0,tilt=90:Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')
        e=clamp((t-.26)/.50); E.place(up(.02,.30,.06,lerp(-14,4,t)),e,t*3.); [show(o,not o.hide_render and e>.01) for o in E.o]
        for k,o in enumerate(rays):
            q=ss(.56+.004*k,.76+.004*k,t); ang=-104+208*k/(len(rays)-1); o.matrix_world=up(.02,.74,.90)@Matrix.Rotation(math.radians(ang+2*math.sin(t*5)),4,'Z')@Matrix.Translation((0,.62,0))@Matrix.Diagonal((1,max(q,.01)*(.62 if k%2 else .84),1,1)); show(o,q>.02)
        n=len(signs)
        for k,s_ in enumerate(signs):
            q=clamp((t-.38-.022*((k*5)%n))/.30); g=back(q,.7); th=math.radians(188-196*k/(n-1)); r1=1.60+.09*math.sin(k*2.4); p=V((.02,.18,.40)).lerp(V((.02+r1*math.cos(th),.02+.10*math.cos(k*3.),1.17+r1*.74*math.sin(th)+.04*math.sin(t*7+k))),g); m=Matrix.Translation(p)@Matrix.Rotation(math.radians(12*math.sin(k*1.7+t*3)),4,'Z')@Matrix.Rotation(math.radians(74),4,'X')@Matrix.Rotation((1-eo(q))*5.,4,'Y')@Matrix.Scale(lerp(.2,1.,clamp(q*1.8)),4)
            for o,dz in s_: o.matrix_world=m@Matrix.Translation((0,0,dz)); show(o,q>.01)
        for k,(ms,sd) in enumerate(M1):
            q=clamp((t-.54-.06*k)/.30); g=back(q,1.7); m=Matrix.Translation(V((.3*sd,.1,.4)).lerp(V((.93*sd+.02,-.60,.27+.02*math.sin(t*9+k))),g))@Matrix.Rotation(math.radians(-16*sd+6*math.sin(t*6+k)),4,'Z')@Matrix.Rotation(math.radians(82),4,'X')@Matrix.Rotation(math.radians(-7*sd+(1-eo(q))*160),4,'Z')@Matrix.Scale(1.10*lerp(.2,1.,clamp(q*1.8)),4)
            for o in ms: o.matrix_world=m@Matrix.Translation((0,0,o.get('dz',0.))); show(o,q>.01)
        for o,vel,ax,w_,t0 in conf:
            u=(t-.60-t0)*3.0; vis=0<u<1.35; show(o,vis)
            if vis: k=1-math.exp(-u*2.6); o.matrix_world=Matrix.Translation(V((.02,.2,.9))+V((vel.x*k*1.25,vel.y*k,vel.z*k*.62-1.05*u*u)))@Matrix.Rotation(w_*u+t0*40,4,ax)
        look(cam,(lerp(.0,.02,op),.10,lerp(.42,.98,ss(.18,.62,t))),lerp(-20,5,t),lerp(34,11,ss(.12,.66,t)),lerp(6.7,7.9,ss(.1,.6,t)),62)
os.makedirs(ar.out,exist_ok=True); idx=[int(x) for x in ar.at.split(',')] if ar.at else list(range(0,N_,2))+list(range(1,N_,2)); m_,k_=map(int,ar.mod.split('/'))
for j,i in enumerate(idx):
    if j%k_!=m_: continue
    fp=os.path.abspath(os.path.join(ar.out,('%s-%04d.png'%(W_,i)) if ar.at else '%04d.png'%i))
    if not ar.at and os.path.exists(fp): continue
    frame_(i); bpy.context.view_layer.update(); sc.render.filepath=fp; t0=time.time(); bpy.ops.render.render(write_still=True); print(W_,i,round(time.time()-t0,1),'s',flush=True)
