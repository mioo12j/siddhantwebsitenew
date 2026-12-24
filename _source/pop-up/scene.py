"""Pop-up book. python scene.py --fmt desk|phone --from T --to T --n N --res WxH --spp S --out dir   (or --at T,T,T)"""
import sys,time,argparse; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)) if '__file__' in globals() else '.') if False else sys.path.insert(0,'.')
from spreads import *
from spreadCD import C
ap=argparse.ArgumentParser(); ap.add_argument('--fmt',default='desk'); ap.add_argument('--at'); ap.add_argument('--from',dest='a',type=float,default=0); ap.add_argument('--to',dest='b',type=float,default=7.7); ap.add_argument('--n',type=int,default=277); ap.add_argument('--res',default='480x300'); ap.add_argument('--spp',type=int,default=10); ap.add_argument('--out',default='../shots/f'); ap.add_argument('--skip',type=int,default=0); ap.add_argument('--mod',default='0/1'); ap.add_argument('--threads',type=int,default=0); ar=ap.parse_args()
w,h=map(int,ar.res.split('x')); sc,cam,li,gr=setup(w,h,ar.spp,catch=False)
if ar.threads: sc.render.threads_mode='FIXED'; sc.render.threads=ar.threads
bk=Book(); items=[]; free=[]
def tag(sp):
    for f in free:
        if not hasattr(f,'sp'): f.sp=sp
A(bk,items,free); tag(0); B(bk,items,free); tag(1); C(bk,items,free); tag(2); D(bk,items,free); tag(3); E(bk,items,free); tag(4)
SH=[0,.78,1.08,1.08,1.17]
objs=lambda it:[o for o,_ in it.o] if isinstance(it,VFold) else (it.o if isinstance(it.o,list) else [it.o])
TURN=[(.10,.98),(2.30,3.00),(3.80,4.50),(5.05,5.75),(6.18,6.80)]
def leaf(i,T): a,b=TURN[i]; return math.pi*eio((T-a)/(b-a),2.6) if T<b else math.pi
def key(T,ks):
    if T<=ks[0][0]: return ks[0][1:]
    for p,q in zip(ks,ks[1:]):
        if T<=q[0]: e=ss(0,1,(T-p[0])/(q[0]-p[0])); return [lerp(x,y,e) for x,y in zip(p[1:],q[1:])]
    return ks[-1][1:]
#        T    az   el  dist  tx   ty   tz
CAMS=dict(desk=[(0,0,13,11.6,0,1.3,.62),(.42,-3,20,13.0,0,1.38,.86),(.9,-5,25,10.6,0,1.35,.72),(1.45,5,23,10.2,0,1.35,.80),(2.0,0,20,9.9,0,1.25,.92),(2.3,-1,19,9.9,0,1.25,.92),(3.0,-3,17,9.7,0,1.3,.90),(3.8,3,15,9.5,0,1.3,.94),(4.5,9,20,9.7,0,1.25,.84),(5.03,-2,17,9.5,0,1.25,.88),(5.75,4,17,9.9,0,1.3,.92),(6.18,-3,16,9.7,0,1.3,.95),(6.88,0,38,10.7,0,1.35,.82),(7.7,2,44,10.0,0,1.25,1.1)],
 phone=[(0,0,13,11.8,0,1.3,.62),(.42,-3,22,16.4,0,1.38,.86),(.9,-6,30,14.6,0,1.35,.80),(1.45,6,28,14.2,0,1.35,.86),(2.0,0,24,13.9,0,1.25,.95),(2.3,-1,23,13.9,0,1.25,.95),(3.0,-4,21,13.8,0,1.3,.90),(3.8,4,19,13.7,0,1.3,.94),(4.5,10,23,13.0,0,1.25,.92),(5.03,-2,20,12.9,0,1.25,.96),(5.75,4,20,13.8,0,1.3,.98),(6.18,-3,19,13.7,0,1.3,1.0),(6.88,0,42,15.0,0,1.35,1.0),(7.7,2,48,14.0,0,1.25,1.3)])
TINT=[(0,'#0e2b2c'),(.9,'#1b4d74'),(2.35,'#1b4d74'),(2.95,'#e6dfd0'),(3.85,'#e6dfd0'),(4.45,'#f5b81f'),(5.1,'#f5b81f'),(5.7,'#f2b8a6'),(6.25,'#f2b8a6'),(6.95,'#a3201a'),(7.7,'#a3201a')]
def apply(T):
    ang=[leaf(i,T) for i in range(5)]+[0.]; open_=ss(.0,.86,T)
    yaw,tilt,roll=lerp(-24,0,open_),lerp(74,0,open_),lerp(-5,0,open_); piv=V((lerp(1.17,0,ss(.12,.95,T)),lerp(1.5,1.45,open_),lerp(-.16,0,open_))); at=V((0,lerp(1.2,1.45,open_),lerp(.62,.0,open_)+.18*math.sin(math.pi*open_)))
    drift=math.radians(1.2)*math.sin(T*2.1); M=Matrix.Translation(at)@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')@Matrix.Rotation(math.radians(roll)+drift*open_,4,'Y')@Matrix.Translation(-piv); bk.update(M,ang)
    for it in items:
        s=it.sp; aL=ang[s]; aR=ang[s+1] if s+1<len(ang) else 0.; vis=(aL-aR)>(.30 if type(it).__name__=='Flap' else .10 if type(it).__name__ in ('VFold','FlagOn') and not getattr(it,'sink',False) else .52)
        for o in objs(it): o.hide_render=not vis
        if vis: it.T=T-SH[s]; it.ph=T*11; it.update(M,aL,aR)
    for f in free: f.update(T-SH[f.sp])
    az,el,d,tx,ty,tz=key(T,CAMS[ar.fmt]); look(cam,(tx,ty,tz),az,el,d,62)
    for p,q in zip(TINT,TINT[1:]):
        if p[0]<=T<=q[0]: e=(T-p[0])/(q[0]-p[0]); c=[lerp(x,y,e) for x,y in zip(srgb(p[1]),srgb(q[1]))]; break
    else: c=srgb(TINT[-1][1])
    li['fill'].data.energy=120*(1+2.6*ss(6.28,6.98,T)); li['top'].data.energy=120*(1+1.0*ss(6.28,6.98,T)); ramp=[n for n in sc.world.node_tree.nodes if n.type=='VALTORGB'][0].color_ramp; ramp.elements[0].color=[lerp(x,y,.42) for x,y in zip(srgb('#8a94a3'),c)]; bpy.context.view_layer.update()
os.makedirs(ar.out,exist_ok=True)
if ar.at: Ts=[(('t%04d'%round(float(x)*100)),float(x)) for x in ar.at.split(',')]
else:
    ACT=[(0,1.45),(1.5,2.0),(2.2,3.35),(3.7,5.75),(6.1,7.05)]; Ts=[]; t=0.; st=.030 if ar.fmt=='desk' else .046
    while t<7.7: Ts.append(t); t+=st if any(a<=t<b for a,b in ACT) else st*1.7
    Ts=[('%04d'%i,t) for i,t in enumerate(Ts)]
    if ar.n==0: print(len(Ts),'frames'); json.dump([round(t,3) for _,t in Ts],open(os.path.join(ar.out,'times.json'),'w')); sys.exit()
m,k=map(int,ar.mod.split('/'))
for i,(nm,T) in enumerate(Ts):
    if i<ar.skip or i%k!=m: continue
    if os.environ.get('ONLYT') and not float(os.environ['ONLYT'].split(',')[0])<=T<float(os.environ['ONLYT'].split(',')[1]): continue
    fp=os.path.abspath(os.path.join(ar.out,nm+'.png'))
    if not ar.at and os.path.exists(fp): continue
    apply(T); sc.render.filepath=fp; t=time.time(); bpy.ops.render.render(write_still=True); print(nm,'T=%.2f'%T,round(time.time()-t,1),'s',flush=True)
