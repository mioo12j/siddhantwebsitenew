"""Single paper pieces for the book pages, each on a clear background.  python pieces.py name,name|all [--px 1200] [--spp 14] [--out ../frames/pieces] [--threads n] [--mod i/n]"""
import sys,time,argparse,random; sys.path.insert(0,'.')
ap=argparse.ArgumentParser(); ap.add_argument('names'); ap.add_argument('--px',type=float,default=1.); ap.add_argument('--spp',type=int,default=14); ap.add_argument('--out',default='../frames/pieces'); ap.add_argument('--threads',type=int,default=0); ap.add_argument('--mod',default='0/1'); ar=ap.parse_args()
import os; os.environ.setdefault('PW','2.04'); from spreads import *
src=open('books.py').read(); a=src.index('def join(obs):'); b=src.index('# ------------------------------------------------ Guardians'); TX=lambda n:os.path.join(TEX,n); SP=2; exec(src[a:b])
UP=Matrix.Translation((0,1.3,.45))@Matrix.Rotation(math.radians(90),4,'X'); JS=lambda k:json.load(open('%s.json'%k)); import json
sc=cam=None
def stage(sun=False):
    global sc,cam; import lib; lib._M.clear()
    sc,cam,li,gr=setup(400,400,ar.spp,catch=False); sc.cycles.adaptive_threshold=.02
    if ar.threads: sc.render.threads_mode='FIXED'; sc.render.threads=ar.threads
    if sun:
        for l in li.values(): l.hide_render=True
        l=bpy.data.lights.new('sun','SUN'); l.energy=2.7; l.angle=.16; l.color=srgb('#fff1dc')[:3]; o=bpy.data.objects.new('sun',l); link(o); o.rotation_euler=V((.55,.62,-1.)).to_track_quat('-Z','Y').to_euler()
def stand(layers,gap=.045,m=UP,th=.014,t=.05,bev=.0024):
    """Cut shapes standing one in front of the other, the first at the back."""
    obs=[]
    for i,l in enumerate(layers):
        g,c=l[0],l[1]; z=l[2] if len(l)>2 else i*gap; o=card(g,P(c,t) if isinstance(c,str) else c,th,'pc',bev); o.matrix_world=m@Matrix.Translation((0,0,z)); obs.append(o)
    return obs
def shot(name,obs,px,az=-9,el=9,dist=8.5,margin=.02,ortho=None,at=None):
    bpy.context.view_layer.update(); dg=bpy.context.evaluated_depsgraph_get(); P3=[]
    for o in obs:
        e=o.evaluated_get(dg); me=e.to_mesh(); n=len(me.vertices); co=np.empty(n*3); me.vertices.foreach_get('co',co); M=np.array(o.matrix_world); P3.append((M[:3,:3]@co.reshape(-1,3).T).T+M[:3,3]); e.to_mesh_clear()
    P3=np.concatenate(P3); c=(P3.min(0)+P3.max(0))/2 if at is None else np.array(at); look(cam,tuple(c),az,el,dist,62); inv=np.array(cam.matrix_world.inverted()); q=(inv[:3,:3]@P3.T).T+inv[:3,3]; cd=cam.data; cd.sensor_fit='HORIZONTAL'; cd.sensor_width=36; cd.clip_end=100
    if ortho: x,y=q[:,0],q[:,1]
    else: x,y=q[:,0]/-q[:,2],q[:,1]/-q[:,2]
    if ortho=='strip': x0,x1=-5.,5.
    else: x0,x1=x.min(),x.max()
    y0,y1=y.min(),y.max(); w,h=(x1-x0)*(1+2*margin*(ortho!='strip')),(y1-y0)*(1+2*margin); cx,cy=(x0+x1)/2,(y0+y1)/2
    if ortho: cd.type='ORTHO'; cd.ortho_scale=w; cd.shift_x,cd.shift_y=cx/w,cy/w
    else: cd.type='PERSP'; cd.lens=36/w; cd.shift_x,cd.shift_y=cx/w,cy/w
    W_=int(px*ar.px*(1 if w>=h or ortho else w/h)); H_=max(8,int(W_*h/w)); sc.render.resolution_x=W_; sc.render.resolution_y=H_; fp=os.path.abspath(os.path.join(ar.out,name+'.png')); sc.render.filepath=fp; t=time.time(); bpy.ops.render.render(write_still=True); print(name,W_,H_,round(time.time()-t,1),'s',flush=True)
S_=lambda g,s:aff.scale(g,s,s,origin=(0,0))
# ---- new shapes
def submarine(L):
    s=L/100; t=np.linspace(-math.pi/2,math.pi/2,24); hull=Polygon([(0,4.7),(6,5.6),(26,8.7),(40,9.2),(92,9.2)]+[(92+8.2*math.cos(a),4.6+4.6*math.sin(a)) for a in t[::-1]]+[(92,0),(40,0),(26,.7),(6,3.8)]).buffer(-.8).buffer(.8)
    sail=Polygon([(50,8),(52.4,17.6),(65.4,17.6),(69.4,8)]).buffer(-.9).buffer(.9); mast=unary_union([box(55.6,16,56.5,23.5),box(58.6,16,59.5,27),box(61.4,16,62.,21.6),box(58.2,26.4,60.6,27.6)])
    fins=unary_union([Polygon([(3.4,5),(1.4,13),(6.4,13),(11,6)]),Polygon([(3.4,4.4),(2,-3),(6,-3),(11,3.2)])]); prop=aff.scale(Point(-1.1,4.7).buffer(4.6,24),.19,1,origin=(-1.1,4.7)); plane=unary_union([box(54.6,12.4,63.6,13.5),box(78,5.4,85,6.3)]); belly=hull.intersection(box(-2,-1,102,3.3)); slots=unary_union([box(x,6.7,x+2.2,7.3) for x in range(30,48,4)]+[box(x,6.7,x+2.2,7.3) for x in range(72,90,4)]+[Point(97,5.4).buffer(1.1,16)])
    return [S_(aff.translate(g,-50,0),s) for g in (unary_union([mast,prop]),fins,sail,hull,belly,unary_union([plane,slots]))]
def anchor():
    ring=Point(0,1.0).buffer(.13,40).difference(Point(0,1.0).buffer(.085,40)); shank=Polygon([(-.035,.90),(.035,.90),(.055,0),(-.055,0)]); stock=unary_union([box(-.33,.70,.33,.755),Point(-.33,.7275).buffer(.05,20),Point(.33,.7275).buffer(.05,20)])
    t=np.linspace(math.radians(200),math.radians(340),50); arc=Polygon([(.54*math.cos(a),.50+.54*math.sin(a)) for a in t]+[(.44*math.cos(a),.47+.40*math.sin(a)) for a in t[::-1]]); fl=[Polygon([(k*.60,.44),(k*.36,.30),(k*.52,.16),(k*.60,.10)]) for k in (1,-1)]; crown=Polygon([(-.10,.0),(0,-.09),(.10,.0),(0,.12)])
    return ring,unary_union([shank,arc,crown]).buffer(-.008).buffer(.008),unary_union(fl),stock
def buoy():
    o,i=.50,.285; ann=Point(0,0).buffer(o,80).difference(Point(0,0).buffer(i,80)); sect=lambda a0,a1:Polygon([(0,0)]+[(2*math.cos(a),2*math.sin(a)) for a in np.linspace(math.radians(a0),math.radians(a1),12)]); bands=unary_union([ann.intersection(sect(a-17,a+17)) for a in (45,135,225,315)]); rope=Point(0,0).buffer(.565,80).difference(Point(0,0).buffer(.545,80)); knots=unary_union([Polygon([(.47*math.cos(a+d),.47*math.sin(a+d)) if q else (.585*math.cos(a+d),.585*math.sin(a+d)) for q,d in ((1,-.06),(0,-.05),(0,.05),(1,.06))]) for a in (math.radians(x) for x in (45,135,225,315))]); return rope,ann,bands,knots
def transport():
    f=Polygon([(2,9.5),(10,14.2),(18,16),(70,16),(88,14.2),(97,10.4),(99,7.4),(96,5.6),(88,4.4),(34,4.4),(18,7)]).buffer(-1).buffer(1); tail=Polygon([(3,13),(-1.5,30),(6.5,30),(17,15.6)]); ttop=Polygon([(-9,29.4),(-3,32.2),(8,31.6),(9.4,29.6)]); wing=Polygon([(66,15.4),(44,15.4),(12,1.6),(17,.6),(30,3.4)]); wing2=Polygon([(62,15.6),(50,15.6),(43,22.8),(47,23.4)]); eng=unary_union([aff.translate(box(0,0,10.5,4.2).buffer(-1.4).buffer(1.4),x,y) for x,y in ((40,5.2),(28.5,-.6))]); win=unary_union([Polygon([(88.6,12.4),(92.6,11.4),(93.6,10.2),(88.8,11)]),box(20,11.4,84,12.0)])
    return wing2,tail,ttop,f,win,eng,wing
def puff(seed,w=1.7,h=.62):
    a=cloud(w,h,seed,8); b=aff.translate(cloud(w*.78,h*.72,seed+7,6),w*.10,0); c=aff.translate(cloud(w*.5,h*.46,seed+13,5),-w*.16,0); return a,b,c
SEA=['#a9d9dc','#6dbccb','#3a9cb8','#207da3','#17678f','#12547c','#0e4267','#0b3353','#082540','#06192d']
# ---- every piece
def do(n):
    stage(sun=n.startswith(('sea','bank')))
    if n=='dhow': h,m,s,f=dhow(1.7); shot(n,stand([(m,'#5a3220',0),(s,'#f7e7c8',.05),(f,'#f0681c',.06),(h,'#7a4326',.10)]),1000)
    elif n=='carrier': h,s,d=carrier(2.6); shot(n,stand([(s,'#a5b2b9',0),(h,'#6f808b',.07),(d,'#dfe5e6',.12)]),1500,el=6)
    elif n=='destroyer': h,s,d=destroyer(2.4); shot(n,stand([(s,'#8a99a4',0),(d,'#dfe5e6',.05),(h,'#5a6975',.10)]),1400,el=6)
    elif n=='submarine': m,f,s,h,b,d=submarine(2.6); shot(n,stand([(m,'#7e8b95',0),(f,'#22313d',.03),(s,'#2f4150',.06),(h,'#3d5263',.11),(b,'#7c2f26',.128),(d,'#a9b6bf',.145)]),1500,el=4)
    elif n=='anchor': r,b,f,s=anchor(); shot(n,stand([(r,'#39444d',0),(b,'#4b5963',.04),(f,'#39444d',.08),(s,'#7b5a38',.10)]),1000,az=-12)
    elif n=='buoy': r,a,b,k=buoy(); shot(n,stand([(r,'#e8dcc0',.0),(a,'#f7f1e4',.03),(b,'#e4551b',.075),(k,'#efe4cb',.10)],th=.03,bev=.008),900,az=-14)
    elif n.startswith('gull'):
        i=int(n[4:]); g=Gull(lambda T:(Matrix.Translation((0,1.3,.9))@Matrix.Rotation(math.radians((-62,-105,-84)[i]),4,'Z')@Matrix.Rotation(math.radians((14,-6,8)[i]),4,'X')@Matrix.Rotation(math.radians((-18,22,-8)[i]),4,'Y'),True,(.62,-.30,.18)[i]),P('#fffaf0',.2),1.2); g.update(0); shot(n,g.o,620,az=-6,el=(24,30,38)[i])
    elif n.startswith('sea'):
        i=int(n[3:]); r=random.Random(i*7+3); g=wave(5.4,.34,.13+.02*r.random(),.74+.12*r.random(),r.uniform(0,6),i*5+2,vary=.42); foam=unary_union([aff.translate(g,0,.030),g]); shot(n,stand([(foam,'#fbf6ea',0),(g,SEA[i],.014)],th=.010,bev=.0016),2400,az=0,el=7,ortho='strip',at=(0,1.3,.6))
    elif n=='shivaji':
        J=JS('shivaji'); s_=1.78/J['h']; g=S_(Polygon(J['r'][0]).buffer(0),1.); g=aff.scale(aff.translate(g,0,-J['h']),s_,-s_,origin=(0,0)); o=card(g,paper('#ffffff',.04,img='shivaji.png',var=.02),.016,'shivaji',.002,uvbox=(0,0,J['w']*s_,J['h']*s_)); o.matrix_world=UP; shot(n,[o],1100)
    elif n.startswith('cloud'):
        a,b,c=puff(int(n[5:])*11+3,(1.7,2.1,1.3,1.9)[int(n[5:])],(.62,.56,.58,.70)[int(n[5:])]); shot(n,stand([(a,'#dfe9f1',0),(b,'#f1f6f9',.08),(c,'#ffffff',.16)],t=.2),1100,el=4)
    elif n=='jet': j=jet(P('#f4f5f4',.05),1.8); j.matrix_world=Matrix.Translation((0,1.3,.6)); shot(n,[j],900,az=0,el=80)
    elif n=='jetside': j=jet(P('#f4f5f4',.05),1.8); j.matrix_world=Matrix.Translation((0,1.3,.6))@Matrix.Rotation(math.radians(-68),4,'Z')@Matrix.Rotation(math.radians(20),4,'X')@Matrix.Rotation(math.radians(-24),4,'Y'); shot(n,[j],1100,az=0,el=18)
    elif n.startswith('biplane'):
        i=int(n[7:] or 0); b=biplane(P('#dfe5e6',.05),P('#f3e6c6',.05),plain('#2a2f36',.6)); b.matrix_world=Matrix.Translation((0,1.3,.6))@Matrix.Rotation(math.radians((58,40)[i]),4,'Z')@Matrix.Rotation(math.radians((8,14)[i]),4,'X')@Matrix.Rotation(math.radians((14,24)[i]),4,'Y')@Matrix.Scale(1.7,4); shot(n,[b],1000,az=0,el=14)
    elif n.startswith('heli'):
        i=int(n[4:]); b,ro=heli(P('#7f93a0',.05),P('#26455e',.0),plain('#2a2f36',.6)); m=Matrix.Translation((0,1.3,.6))@Matrix.Rotation(math.radians(-62),4,'Z')@Matrix.Rotation(math.radians(-7),4,'X')@Matrix.Scale(1.4,4); b.matrix_world=m; ro.matrix_world=m@Matrix.Translation((0,.02,.28))@Matrix.Rotation(math.radians(22.5*i+8),4,'Z'); disc=card(Point(0,0).buffer(.62,40),P('#ffffff',0),.004,'d'); disc.matrix_world=m@Matrix.Translation((0,.02,.28)); disc.hide_render=True; shot(n,[b,disc],1000,az=0,el=12)
    elif n=='transport': w2,t,tt,f,wi,e,w=(S_(aff.translate(g,-46,-8),2.6/100) for g in transport()); shot(n,stand([(w2,'#7c8994',0),(t,'#8d9aa4',.04),(tt,'#a4b0b8',.06),(f,'#aab6bd',.10),(wi,'#33475a',.118),(e,'#5e6c78',.15),(w,'#c3ccd1',.19)]),1400,el=5)
    elif n in ('red','navy'):
        J=JS('armies'); keep=lambda ps,c:[q for q in ps if not (max(y for x,y in q)>205 and c(sum(x for x,y in q)/len(q)))]; g=evenodd(keep(J['redF'],lambda x:x>240),6.) if n=='red' else evenodd(keep(J['navyF'],lambda x:x<400),6.); s=3.84/648; k_=-1 if n=='red' else 1; o=[]
        for i,(k,push,cr,cn) in enumerate(((1.06,0.,'#5f0f15','#101c33'),(.86,.34,'#861419','#182d50'),(.67,.68,'#ad2025','#24446f'),(.48,.98,'#d03530','#36609a'))):
            q=aff.translate(aff.scale(aff.translate(g,-324,0),s*k,s*k,origin=(0,0)),k_*push,0).intersection(box(-1.92,.004,-.02,3) if n=='red' else box(.02,.004,1.92,3)); o.append((q,cr if n=='red' else cn,i*.14))
        shot(n,stand(o,t=.06),1300,az=0,el=8)
    elif n=='figure':
        J=JS('armies'); fig=max(polys(unary_union(polys(evenodd(J['figure'],3.))).intersection(box(278,668,372,812))),key=lambda p:p.area); shot(n,stand([(aff.scale(aff.translate(fig,-324.5,-811.5),.0076,-.0076,origin=(0,0)),'#101114')]),620)
    elif n.startswith('arrow'):
        r=n.endswith('r'); wood=plain('#3a2c22',.6); steel=plain('#9aa0a8',.3,1.); m=P('#c22a2a' if r else '#2b5088',.05); a=join([parts.cyl(.0062,.44,wood,'Y',(0,0,0),8,0,'sh'),card(Polygon([(0,.285),(.022,.215),(.006,.225),(-.006,.225),(-.022,.215)]),steel,.006,'hd',.001)]+[T_(card(Polygon([(.004,-.215),(.030,-.235),(.030,-.185),(.004,-.130)]),m,.003,'fl',.0005),Matrix.Rotation(q,4,'Y')) for q in (0.,2.1,4.2)]); a.matrix_world=Matrix.Translation((0,1.3,.6))@Matrix.Rotation(math.radians(-90 if r else 90),4,'Z')@Matrix.Rotation(.5,4,'Y')@Matrix.Scale(4.,4); shot(n,[a],900,az=0,el=14)
    elif n=='soldier':
        J=JS('soldier'); s_=2.02/J['h']; shot(n,stand([(fromrings(l['r'],J['h'],s_,560),('#0b161b','#17343c','#2d5653','#667a50','#c0a25c','#fbdf98')[i],i*.024) for i,l in enumerate(J['layers'])],t=.0,th=.013),1500,az=-10,el=6)
    elif n.startswith('bank'):
        i=int(n[4:]); c=('#e4dcb8','#b3bdac','#7f9c9d','#4d7480','#2c505d','#16323c')[i]; g=storm(5.4,(1.25,1.15,1.05,.95,.80,.62)[i],(3,8,15,21,34,40)[i],0,26); g=unary_union([p for p in polys(g) if p.area>.02]).intersection(box(-5.4,0,5.4,4)); shot(n,stand([(g,c,0)],t=.12),2400,az=0,el=6,ortho='strip',at=(0,1.3,.8))
    elif n.startswith('flag'):
        i=int(n[4:]); f=spreadA.flagmesh(1.5,1.0,64,34); b=np.array(f['base']).reshape(-1,3); u=b[:,0]/1.5; p=2*math.pi*i/16; b[:,2]=.13*np.sin(u*7.0-p+b[:,1]*1.3)*u**.7+.03*np.sin(u*13.-2*p)*u; b[:,1]+=-.035*np.sin(u*4.2-p)*u-.05*u*u; b[:,0]*=.955; f.data.vertices.foreach_set('co',b.ravel().astype('f')); f.data.update(); pole=card(box(-.024,-1.05,0.,1.10),plain('#6d5236',.6),.035,'pole',.008); k=ballcap(.045,(-.012,1.12,0)); m=UP@Matrix.Rotation(math.radians(-6),4,'Z'); [setattr(o,'matrix_world',m) for o in (f,pole)]; k.matrix_world=m; fr=[pole,k]; gx=card(box(0,-.12,1.5,1.09),P('#ffffff',0),.32,'g'); gx.matrix_world=m; gx.hide_render=True; shot(n,fr+[gx,f],900,az=-14,el=4)
    elif n.startswith('page'):
        i=int(n[4:]); o=sheet(.9,1.27,paper('#ffffff',.22,img='poem%d.png'%i,var=.02),16,22,'poem',None,.005); curl(o,(.95,-.8,1.3)[i%3],(.5,.9,.2)[i%3],0.,.04,i*1.7); o.matrix_world=Matrix.Translation((0,1.3,.6))@Matrix.Rotation(math.radians((62,48,75)[i%3]),4,'X')@Matrix.Rotation(math.radians((18,-24,8)[i%3]),4,'Z')@Matrix.Rotation(math.radians((22,-18,-34)[i%3]),4,'Y'); shot(n,[o],760,az=0,el=10)
ALL=['dhow','carrier','destroyer','submarine','anchor','buoy','gull0','gull1','gull2']+['sea%d'%i for i in range(10)]+['shivaji']+['cloud%d'%i for i in range(4)]+['jet','jetside','biplane0','biplane1','transport','heli0','heli1','heli2','heli3','red','navy','figure','arrowr','arrown','soldier']+['bank%d'%i for i in range(6)]+['page0','page1','page2']+['flag%02d'%i for i in range(16)]
os.makedirs(ar.out,exist_ok=True); L=ALL if ar.names=='all' else ar.names.split(','); m,k=map(int,ar.mod.split('/'))
for j,n in enumerate(L):
    if j%k!=m or (ar.names=='all' and os.path.exists(os.path.join(ar.out,n+'.png'))): continue
    do(n)
