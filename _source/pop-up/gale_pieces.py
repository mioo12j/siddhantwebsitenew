"""Pieces of the Guardians journey.  python gale_pieces.py name,name|all [--px 1] [--spp 14] [--out ../frames/gp] [--threads n] [--mod i/n] [--az a --el e]"""
import sys,time,argparse,random; sys.path.insert(0,'.')
ap=argparse.ArgumentParser(); ap.add_argument('names'); ap.add_argument('--px',type=float,default=1.); ap.add_argument('--spp',type=int,default=14); ap.add_argument('--out',default='../frames/gp'); ap.add_argument('--threads',type=int,default=0); ap.add_argument('--mod',default='0/1'); ap.add_argument('--az',type=float); ap.add_argument('--el',type=float); ap.add_argument('--tag',default=''); ap.add_argument('--keep',action='store_true'); ar=ap.parse_args()
import os; os.environ.setdefault('PW','2.04'); from spreads import *
from folk import *
from gale_kit import *
from gale_land import *
from gale_home import *
P=lambda c,t=.05:paper(c,t)
UP=Matrix.Translation((0,1.3,.45))@Matrix.Rotation(math.radians(90),4,'X')
src=open('pieces.py').read(); a=src.index('sc=cam=None'); b=src.index('S_=lambda g,s'); exec(src[a:b])
_shot=shot
def shot(name,obs,px,az=0,el=6,box=None,dist=8.5,**k):
    if box is None: return _shot(name+ar.tag,obs,px,ar.az if ar.az is not None else az,ar.el if ar.el is not None else el,dist=dist,**k)
    bpy.context.view_layer.update(); x0,x1,z0,z1=box; look(cam,((x0+x1)/2,1.3,(z0+z1)/2),az,el,dist,60); cd=cam.data; cd.type='PERSP'; cd.sensor_fit='HORIZONTAL'; cd.sensor_width=36; cd.lens=36*dist/(x1-x0); cd.shift_x=cd.shift_y=0; cd.clip_end=100; W_=int(px*ar.px); H_=int(W_*(z1-z0)/(x1-x0)); sc.render.resolution_x=W_; sc.render.resolution_y=H_; fp=os.path.abspath(os.path.join(ar.out,name+ar.tag+'.png')); sc.render.filepath=fp; t=time.time(); bpy.ops.render.render(write_still=True); print(name,W_,H_,round(time.time()-t,1),'s',flush=True)
STAND=Matrix.Translation((0,1.3,-.25))
def light(key=None,fill=None,rim=None,top=None):
    for n,v in (('key',key),('fill',fill),('rim',rim),('top',top)):
        if v is not None:
            o=bpy.data.objects.get(n)
            if isinstance(v,(int,float)): o.data.energy=v
            else: o.data.energy=v[0]; o.data.color=srgb(v[1])[:3]
def do(n):
    stage(); r=globals()['g_'+n.rstrip('0123456789')]; num=n[len(n.rstrip('0123456789')):]; a=[int(num)] if num else []
    obs,k=r(*a); 
    if 'light' in k: light(**k.pop('light'))
    px=k.pop('px',900); shot(n,obs,px,**k)
BRIGHT=dict(key=1050,fill=230,rim=620,top=230)
def fig(m,**k): return m.show(STAND),dict(px=1200,light=dict(BRIGHT),**k)
def g_sentry(): return fig(sentry(),az=150,el=4)
def g_wade(i): return fig(wader(i),az=(-62,-70,-56)[i],el=5)
def g_climb(i): return fig(climber(i),az=(158,-128,172)[i],el=2)
def g_top(i): return fig(summit(i),az=(-90,-30,-78)[i],el=3)
def g_dive(i): return fig(diver(i),az=(-72,-40)[i],el=(-14,-8)[i])
def g_rope(i): return fig(roper(i),az=(-60,128,-100)[i],el=-4)
L0=Matrix.Translation((0,.4,0))
def put(obs,M=None):
    M=M or L0
    for o in obs: o.matrix_world=M@o.matrix_world
    return obs
SN=lambda a,b,c,e:[C(a,crease=.12),C(b,crease=.12),C(c,crease=.18),C(e,crease=.18)]
def g_ridge(i):
    q=[(5,[(-4.2,1.05,1.9),(-2.4,1.45,2.0),(-.5,1.12,1.6),(1.5,1.72,2.2),(3.6,1.30,1.9),(5.2,1.0,1.6)],.55,3.0,46,SN('#dbe6ea','#b9cad2','#8ea6b2','#7c95a3'),.52,.55),
       (12,[(-5.,1.2,2.),(-3.1,.95,1.6),(-1.2,1.55,2.0),(.9,.98,1.7),(2.9,1.42,2.1),(4.9,1.7,1.9)],.35,3.0,56,SN('#e9f0f1','#c3d2d7','#6b8592','#567180'),.56,.30),
       (21,[(-4.8,1.35,2.2),(-2.6,.75,1.5),(0.2,.50,1.6),(2.4,.80,1.6),(4.7,1.5,2.1)],.18,2.6,62,SN('#f2f6f5','#d3dedf','#4b6470','#3a525f'),.60,.12)][i]
    s_,pk,b,dp,ce,pal,sn,ln=q; sun(-68,30,3.0); return put([ridge_(s_,pk,b,dp,ce,pal,sn,ln)]),dict(px=2400,az=0,el=9,ortho='strip',at=(0,1.6,.6))
def g_drift(i):
    pal=[C('#f4f7f6',crease=.1),C('#e2eaeb',crease=.1),C('#c6d4d9',crease=.1)]; h=[lambda x:.42+.16*np.sin(x*.55+.6),lambda x:.30+.20*np.sin(x*.42+2.4)][i]; sun(-72,22,3.0); return put([snow_(31+i*8,h,1.9,40,pal)]),dict(px=2400,az=0,el=16,ortho='strip',at=(0,1.3,.2))
def g_fence(): return put(fence(),Matrix.Translation((.2,.2,-.4))),dict(px=2400,az=-8,el=5,dist=9.5,light=dict(key=1300,fill=260,rim=500,top=230))
def g_cliff():
    pal=[C('#eef3f3',crease=.1),C('#cddadf',crease=.1),C('#7f929b',crease=.2),C('#5e737e',crease=.2),C('#43565f',crease=.2)]; prof=lambda t:np.interp(t,[0,.25,.5,.72,.88,.95,1.],[1.30,1.06,.88,.70,.50,.33,.15]); sun(-64,40,2.5,fill=260); return put([cliff_(8,2.0,7.6,17,44,prof,pal)],Matrix.Translation((0,1.0,-3.2))),dict(px=2400,az=0,el=2,dist=16)
def g_grove(): return put(grove()),dict(px=2400,az=0,el=5,ortho='strip',at=(0,1.2,.8),light=dict(key=900,fill=300,rim=300,top=300))
def g_reeds(i): return put(reeds((3,9)[i],(120,74)[i],(1.05,1.55)[i],(('#6f7f56','#86935f','#5a6b4c'),('#4b5b3f','#5e6d47','#3a4a37'))[i])),dict(px=2400,az=0,el=3,ortho='strip',at=(0,1.0,.6),light=dict(BRIGHT))
def g_water(i): return put(water((2,7,13)[i],[C(c,crease=.15) for c in (('#c9d4c8','#a5b6ab','#8ba096','#738b83'),('#a9bbb0','#87a097','#6b8780','#55736e'),('#86a199','#66857f','#4d6e6a','#3a5a58'))[i]],(58,50,40)[i],2.2,(.06,.075,.09)[i])),dict(px=2400,az=0,el=(13,16,20)[i],ortho='strip',at=(0,1.,.1),light=dict(BRIGHT))
def g_boat(): return put(boat(),Matrix.Translation((0,1.3,-.2))),dict(px=1500,az=-14,el=8,light=dict(BRIGHT))
def g_mi(i=0): return put(mi17() if i==0 else rotor(-10+24*(i-1)),Matrix.Translation((-.3,1.3,.2))@Matrix.Scale(.62,4)),dict(px=1700,az=24,el=-14,dist=9,box=(-2.75,3.15,-.92,1.72),light=dict(key=900,fill=260,rim=900,top=200))
def g_chute(i): return put(chute(i),Matrix.Translation((0,1.3,1.6))@Matrix.Rotation(math.radians((8,-10)[i]),4,'Y')@Matrix.Rotation(math.radians((-52,28)[i]),4,'Z')@Matrix.Scale(.72,4)),dict(px=1300,az=0,el=(-16,-10)[i],dist=10,light=dict(BRIGHT))
def sun(az=-62,el=34,en=3.4,col='#fff1dc',fill=150,soft=.12):
    """One low sun instead of the studio lights, so every fold has a bright and a dark side."""
    for n in ('key','rim','top'): bpy.data.objects[n].hide_render=True
    bpy.data.objects['fill'].data.energy=fill; l=bpy.data.lights.new('sun','SUN'); l.energy=en; l.angle=soft; l.color=srgb(col)[:3]; o=bpy.data.objects.new('sun',l); link(o); a,e=math.radians(az),math.radians(el); v=V((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e))); o.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler(); return o
def lamp(p,en,col='#ffb45a',r=.06):
    l=bpy.data.lights.new('lamp','POINT'); l.energy=en; l.color=srgb(col)[:3]; l.shadow_soft_size=r; o=bpy.data.objects.new('lamp',l); link(o); o.location=p; return o
def world(k):
    w=bpy.context.scene.world; [setattr(n.inputs[1],'default_value',k) for n in w.node_tree.nodes if n.type=='BACKGROUND']
def g_writer():
    s=writer(); M=Matrix.Translation((0,1.3,-.1)); p=M@V(tuple(s.lamp)); lamp(p,40); world(.30); return s.show(M),dict(px=1200,az=-22,el=19,light=dict(key=(260,'#9fc6e6'),fill=60,rim=(420,'#9fc6e6'),top=(60,'#9fc6e6')))
def g_boy():
    s=boy(); return s.show(Matrix.Translation((0,1.3,.1))),dict(px=900,az=212,el=4,light=dict(key=300,fill=200,rim=700,top=160))
def g_altar(): return put(altar(),Matrix.Translation((0,1.3,0))),dict(px=1300,az=0,el=9,light=dict(BRIGHT))
def g_door(i=0,n=20):
    t=i/(n-1); k=ss(.10,1.,t); obs,leaf=door(k); a=ss(.05,.5,t); hx,hy,hz=(leaf@V((-.66,.06,1.02)))[:]; mx,my=.10,.62; m=mother((hx-mx,hy-my,hz-.32),0.); obs+=m.show(Matrix.Translation((mx,my,.32)))
    for q,x in ((0,-.60),(1,.60)): obs+=officer(q).show(Matrix.Translation((x,-1.62,-.02))@Matrix.Rotation(math.radians(180+(4,-4)[q]),4,'Z'))
    for o in obs: o.matrix_world=Matrix.Translation((0,1.3,0))@o.matrix_world
    world(.34); lamp((0,1.3+1.5,2.75),190,'#ffb765',.25); lamp((.0,1.3-.36,2.79),7,'#ffb45a',.05); return obs,dict(px=1500,az=0,el=2.5,dist=7.6,box=(-3.4,3.4,-.12,4.13),light=dict(key=(330,'#8fb4d6'),fill=(110,'#8fb4d6'),rim=0,top=(60,'#8fb4d6')))
def g_fold(i=0,n=34):
    t=i/(n-1); k=clamp((t-.08)/.70); tip=ss(.72,.92,t); s=bearer(); obs=s.show(Matrix.Translation((0,1.3,0))); K=.335; hz=1.128; o=flagfold(k,.8*(1-ss(0,.10,t)),t*30.)
    o.matrix_world=Matrix.Translation((0,1.3-lerp(.80,.565,tip),lerp(1.37,hz+.074,tip)))@Matrix.Rotation(math.radians(lerp(86,8,tip)),4,'X')@Matrix.Scale(K,4); obs.append(o); world(.5)
    return obs,dict(px=1400,az=0,el=lerp(10,17,ss(.4,.95,t)),dist=5.2,box=(-.86,.86,.62,1.90),light=dict(key=760,fill=170,rim=620,top=190))
os.makedirs(ar.out,exist_ok=True); ALL=[k[2:] for k in globals() if k.startswith('g_')]; L=ALL if ar.names=='all' else ar.names.split(','); m,k=map(int,ar.mod.split('/'))
for j,n in enumerate(L):
    if j%k==m and not (ar.keep and os.path.exists(os.path.join(ar.out,n+ar.tag+'.png'))): do(n)
