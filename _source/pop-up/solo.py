"""Single paper objects for the sections after the book. python solo.py theatre|peacock|globe|walk|look [--at i,i] --res WxH --spp N --threads n --out dir [--mod i/n]"""
import sys,time,argparse; sys.path.insert(0,'.')
from spreads import *
ap=argparse.ArgumentParser(); ap.add_argument('what'); ap.add_argument('--at'); ap.add_argument('--res',default='480x400'); ap.add_argument('--spp',type=int,default=8); ap.add_argument('--threads',type=int,default=0); ap.add_argument('--out',default='../shots/solo'); ap.add_argument('--mod',default='0/1'); ar=ap.parse_args()
w,h=map(int,ar.res.split('x')); sc,cam,li,gr=setup(w,h,ar.spp,catch=False); W_=ar.what; I4=Matrix.Identity(4)
if ar.threads: sc.render.threads_mode='FIXED'; sc.render.threads=ar.threads
N_=dict(theatre=26,peacock=30,globe=30,walk=24,look=24)[W_]
if W_ in ('walk','look'):
    R=rover.build(); cam.data.clip_end=200
    def frame_(i):
        t=i/N_
        if W_=='walk':
            s_=.30; f=[]
            for ph in (0,.5,.5,0):
                p=(t+ph)%1.
                if p<.5: f.append((lerp(s_,-s_,p/.5),0.))
                else: q=(p-.5)/.5; f.append((lerp(-s_,s_,ss(0,1,q)),.24*math.sin(math.pi*q)))
            b=2*math.pi*t; rover.pose(R,h=1.20+.022*math.cos(2*b),pitch=.018*math.sin(2*b+.6),roll=.028*math.sin(b),feet=f,head=(.10*math.sin(b),-.03+.035*math.sin(2*b),0),tail=(.45*math.sin(2*b),.40+.06*math.sin(b)),ears=(.10*math.sin(2*b),.10*math.sin(2*b+1)))
        else:
            e=ss(.04,.36,t); wag=math.sin(2*math.pi*t*4)*ss(.2,.45,t); bl=1-math.exp(-((t-.60)/.030)**2)-math.exp(-((t-.72)/.026)**2)*.9
            rover.pose(R,h=1.20-.02*e,pitch=.0,feet=[(.04,0),(-.05,0),(.03,0),(-.04,0)],head=(-1.02*e,-.10*e,.20*e),tail=(.75*wag,.40+.22*e),blink=clamp(bl),ears=(.16*e,.10*e),neck=-.10*e)
        look(cam,(.05,0,1.10),-14,7,7.0,62)
else:
    bk=Book(); items=[]; free=[]; D(bk,items,free)
    for o in [bk.front,bk.backb,bk.sp]+bk.leaves+list(bk.prints.values()): o.hide_render=True
    fan=items[0]; bird=[i for i in items[1:] if isinstance(i,VFold)]; flaps=[i for i in items if isinstance(i,Flap)]; th=flaps[0]; bars=flaps[1:]; globe=[i for i in items if type(i).__name__=='Globe'][0]
    obs=lambda it:[o for o,_ in it.o] if isinstance(it,VFold) else it.o
    show=dict(theatre=[th],peacock=[fan]+bird,globe=[globe]+bars)[W_]
    for it in items:
        for o in obs(it): o.hide_render=it not in show
    if W_=='theatre':
        # accordion curtains that fold away, and a podium behind them
        crim=[P('#c02631',.12),P('#9c1826',.12)]; n=7; w0=.432/(n*math.cos(math.radians(14))); strips=[(card(box(0,.03,w0,.70),crim[k%2],.006,'pl'),sd,k) for sd in (1,-1) for k in range(n)]
        for o in th.o[1:3]+[th.o[5]]+[th.o[4],th.o[7]]: o.hide_render=True   # drawn-back curtains, stick and small star give way to these
        cream=P('#f3e3c0',.06); pod=[]
        for x0,x1,hh,z in ((-.27,-.09,.17,.02),(-.09,.09,.27,.0),(.09,.27,.115,.02)):
            pod.append((rbox(x1-x0-.004,hh,.13,.006,cream,'pod',seg=2),((x0+x1)/2,.055+hh/2,z)))
        gd=foil('#e6b04a',.26); st=card(Polygon([((.105 if k%2==0 else .045)*math.sin(k*math.pi/5),(.105 if k%2==0 else .045)*math.cos(k*math.pi/5)) for k in range(10)]),gd,.02,'st')
        sign=rover.text('Inspire Talent Hub',.080,.0035,P('#8d1a22',.0),font='nsd.ttf'); th.o.append(sign)
        dark=P('#4a1424',.0); backp=card(box(-.50,.0,.50,.76),dark,.010,'bk'); floor=card(box(-.47,-.20,.47,.0),P('#6b2a2e',.0),.010,'fl'); riser=card(box(-.47,.0,.47,.056),P('#6b2a2e',.0),.010,'ri')
        rays=[card(Polygon([(0,.0),(-.016,.30),(.016,.30)]),P('#e9a93c',.2),.004,'ray') for _ in range(9)]
    def upd(lst,T,f):
        aL,aR=math.pi*(.5+f/2),math.pi*(.5-f/2)
        for it in lst: it.T=T; it.ph=T*11; it.update(I4,aL,aR)
    def frame_(i):
        t=i/(N_-1)
        if W_=='peacock':
            f=lerp(.045,1.,eio(clamp((t-.04)/.80),2.0)); upd([fan],4.6+t*.42,f); upd(bird,4.6+t*.42,1.); look(cam,(0,1.78,lerp(1.12,.99,t)),lerp(-9,6,t),lerp(6,8,t),lerp(7.9,7.55,t),62)
        elif W_=='globe':
            for it in show: it.T=1.0+t*2.4
            f=lerp(.86,1.,ss(0,.30,t)); globe.update(I4,math.pi,0.) if f>.99 else globe.update(I4,math.pi*f,0.)
            for k,b in enumerate(bars): g=ss(.18+.05*k,.42+.05*k,t); b.T=0; b.update(I4,math.pi*max(g,.02),0.); [setattr(o,'hide_render',g<.03) for o in b.o]
            look(cam,(1.33,.8,.52),lerp(-15,9,t),lerp(8,11,t),2.75,62)
        else:
            th.o=[o for o in th.o if o is not sign]; th.update(I4,math.pi,0.); base=th.o[0].matrix_world.copy(); op=ss(.10,.72,t); a=math.radians(lerp(14,80,op))
            for o,sd,k in strips:
                x=sd*(.432-k*w0*math.cos(a)); z0=.0 if k%2==0 else w0*math.sin(a); z1=w0*math.sin(a) if k%2==0 else 0.
                p0=V((x,0,z0-.014-w0*math.sin(a))); d=V((-sd*math.cos(a),0,(z1-z0)/w0)); y=V((0,1,0)); o.matrix_world=base@frame(d,y,d.cross(y),p0)
            for (o,(x,y,z)) in pod: o.matrix_world=base@Matrix.Translation((x,y,z-.16))
            g=back(clamp((t-.62)/.34),2.2) if t>.62 else .001; st.matrix_world=base@Matrix.Translation((0,.43,-.16))@Matrix.Rotation(math.radians(lerp(-150,0,clamp((t-.62)/.34))),4,'Y')@Matrix.Scale(max(g,.001),4); st.hide_render=t<.63
            for k,o in enumerate(rays): q=ss(.70+.012*k,.95,t); o.matrix_world=base@Matrix.Translation((0,.43,-.225))@Matrix.Rotation(math.radians(-88+22*k),4,'Z')@Matrix.Diagonal((1,max(q,.01),1,1)); o.hide_render=q<.02
            backp.matrix_world=base@Matrix.Translation((0,0,-.245)); floor.matrix_world=base@Matrix.Translation((0,.052,-.04))@Matrix.Rotation(math.radians(90),4,'X')
            riser.matrix_world=base@Matrix.Translation((0,0,-.03))
            sign.matrix_world=base@Matrix.Translation((0,.815,.012))
            look(cam,(-1.42,.80,.455),lerp(-13,8,t),lerp(7,10,t),lerp(2.42,2.30,t),62)
os.makedirs(ar.out,exist_ok=True); idx=[int(x) for x in ar.at.split(',')] if ar.at else list(range(N_)); m,k=map(int,ar.mod.split('/'))
for j,i in enumerate(idx):
    if j%k!=m: continue
    fp=os.path.abspath(os.path.join(ar.out,'%04d.png'%i))
    if not ar.at and os.path.exists(fp): continue
    frame_(i); bpy.context.view_layer.update(); sc.render.filepath=fp; t0=time.time(); bpy.ops.render.render(write_still=True); print(W_,i,round(time.time()-t0,1),'s',flush=True)
