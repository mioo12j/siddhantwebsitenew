"""The letter, the door, the folded flag, the flame."""
from folk import *
from gale_kit import *
from gale_land import *
def writer():
    """'Dear ones, as I pen these lines by flickering light'"""
    s=Man(dict(root=(0,0,-.44),pelvis=(6,0,0),spine=d(.02,-.34,1),neck=(d(.02,-.62,1),0),head=(d(.02,-.72,1),0),legL=dict(d=(d(.16,-1,.02),d(.02,-.02,-1)),end=d(.15,-1,-.32)),legR=dict(d=(d(-.20,-1,.10),d(.10,.18,-1)),end=d(-.1,-1,-.32)),
        armL=dict(to=(.185,-.40,.655),pole=(.80,.05,.72),end=d(-.75,-.62,.02),tw2=60,tw3=80),armR=dict(to=(-.07,-.42,.80),pole=(-.80,.05,.80),end=d(.60,-.65,-.40)),gripL=.35,gripR=1.0))
    og=C(PARKA); s.trousers(C('#6a7568'),.026,160,.02,.20); s.boots(C(BOOT),None,.17); s.jacket(og,.040,.034,300,.88,more=s.skirt(.86,1.0,.044,1,.0)); s.hands(C(SKIN),.0); s.head(C(SKIN),200); s.wear(('head',),.018,C('#5b6a50'),110,lambda x,y,z:z>1.655 or (y>-.03 and z>1.56),.012,smooth=2,name='cap'); s.wear(('neck','head','spine_03','clavicle'),.050,C(RED),90,lambda x,y,z:1.405<z<1.525 and abs(x)<.15,.016,smooth=3,name='scarf')
    k=d(.035,-.44,.76); pad=lump([boxhull((k[0]+.02,k[1]-.015,k[2]-.075),(.24,.31,.018),.05,H.euler(-16,0,0)@np.eye(3)*1.)] ,C('#6b4a30')) if False else None
    c=k+d(.02,-.03,-.06); R=H.euler(12,0,4); q=lambda x,y,z:c+R@d(x,y,z); P_=C('#fff6e2',crease=.1,trans=.2); s.add(raw([q(-.12,-.16,.008),q(.12,-.16,.008),q(.12,.0,.016),q(-.12,.0,.016),q(-.12,.16,.004),q(.12,.16,.004)],[(0,1,2,3),(3,2,5,4)],P_,'letter')); s.add(raw([q(-.13,-.17,-.006),q(.13,-.17,-.006),q(.13,.17,-.006),q(-.13,.17,-.006)],[(0,1,2,3)],C('#6b4a30'),'board'))
    for i in range(7): y=.125-.036*i; s.add(raw([q(-.095,y,.0135+(.0 if abs(y)>.08 else .002)),q((.095,.09,.085,.095,.07,.09,.04)[i],y,.0135+(.0 if abs(y)>.08 else .002)),q((.095,.09,.085,.095,.07,.09,.04)[i],y+.006,.0137+(.0 if abs(y)>.08 else .002)),q(-.095,y+.006,.0137+(.0 if abs(y)>.08 else .002))],[(0,1,2,3)],C('#2c4a7a',crease=0),'ink'))
    h=s.P.tip('hand_r'); s.add(rod(h+d(.035,-.035,-.045),h+d(-.02,.055,.075),.006,C('#22333d')))
    s.add(folded([boxhull((0,.10,.215),(.62,.42,.43),.08)],C('#7b6a48'),0,None,'crate')); s.add(folded([boxhull((0,.10,.33),(.635,.435,.03),.05),boxhull((0,.10,.10),(.635,.435,.03),.05)],C('#4f4630'),0,None,'slat'))
    s.add(folded([dome((.62,.12,.0),.135,.155,.145,-.05,12,4,.16,H.euler(0,8,0))],C(HELM),0,None,'helmet')); L=d(-.60,-.26,.60); s.add(folded([boxhull((-.60,-.24,.15),(.40,.34,.30),.10)],C('#7b6a48'),0,None,'crate2')); s.add(folded([boxhull((-.60,-.25,.45),(.34,.30,.29),.10)],C('#8a7850'),0,None,'crate3')); g=C('#2e3a40'); s.add(folded([boxhull(tuple(L+d(0,0,.03)),(.17,.17,.06),.4)],g,0,None,'base')); s.add(folded([dome(tuple(L+d(0,0,.27)),.085,.085,.07,0,8,2)],g,0,None,'top'))
    for t in range(4): a=math.pi/4+t*math.pi/2; s.add(rod(L+d(.07*math.cos(a),.07*math.sin(a),.05),L+d(.07*math.cos(a),.07*math.sin(a),.28),.007,g,4))
    s.add(folded([(lambda v,f:(v,f))(*loft([(L+d(0,0,.075),.022,.022,d(1,0,0),d(0,1,0),2),(L+d(0,0,.12),.036,.036,d(1,0,0),d(0,1,0),2),(L+d(0,0,.215),.004,.004,d(1,0,0),d(0,1,0),2)],7))],C('#ffc75a',crease=0,emit=9.),0,None,'flame')); th=np.linspace(0,math.pi,9); v,f=tube([L+d(.085*math.cos(t),0,.30+.12*math.sin(t)) for t in th],.006,4); s.add(raw(v,f,g,'handle'))
    s.lamp=L+d(0,0,.16); return s
def cap(s,top,band,visor,z=1.665,y=-.045):
    R=H.euler(4); c=d(0,y,z); r=lambda a,b,h:[c+R@d(a*math.cos(t),b*math.sin(t)*1.0,h+(.022*(-math.sin(t)) if h>.05 else 0)) for t in np.linspace(0,2*math.pi,14,endpoint=False)]
    s.add(folded([s.on2('head',hull(np.array(r(.104,.122,.0)+r(.106,.124,.045))))],band,0,None,'band')); s.add(folded([s.on2('head',hull(np.array(r(.106,.124,.045)+r(.148,.166,.092)+r(.120,.138,.118))))],top,0,None,'cap')); s.add(folded([s.on2('head',hull(np.array([c+R@d(x,y_,h) for x,y_,h in ((-.10,-.075,.004),(.10,-.075,.004),(-.075,-.155,-.026),(.075,-.155,-.026),(0,-.185,-.036),(-.10,-.07,.012),(.10,-.07,.012),(0,-.18,-.028))])))],visor,0,None,'visor')); return s
def officer(i):
    """'Two figures stood still.'"""
    P=dict(pelvis=(0,0,0),spine=d(0,-.02,1),neck=(d(0,-.14,1),0),head=(d(0,(-.16,-.24)[i],1),(-6,5)[i]),legL=dict(d=(d(.035,-.02,-1),d(-.03,.03,-1)),end=d(.25,-1,-.32)),legR=dict(d=(d(-.035,-.02,-1),d(.03,.03,-1)),end=d(-.25,-1,-.32)),armL=dict(d=(d(.17,.03,-1),d(-.03,-.14,-1)),end=d(-.02,-.06,-1)),armR=dict(d=(d(-.17,.03,-1),d(.03,-.14,-1)),end=d(.02,-.06,-1)),gripL=.5,gripR=.5)
    if i==1: P.update(armL=dict(to=(.09,-.27,1.10),pole=(.8,.15,.9),end=d(-.8,-.35,.05)),armR=dict(to=(-.07,-.28,1.07),pole=(-.8,.15,.9),end=d(.8,-.35,.05)))
    s=Man(P); og=C('#6d6c49'); dk=C('#57573a'); s.trousers(dk,.022,150,.0,.085); s.boots(C('#241f1c'),None,.07); s.jacket(og,.026,.022,300,.92,more=s.skirt(.80,1.0,.030,2,.012)); s.belt(C('#5a3a24'),1.045,.045,.040); s.hands(C(SKIN),.0); s.head(C(SKIN),190); s.wear(('head',),.008,C('#1f1a17'),90,lambda x,y,z:y>-.03 and 1.555<z<1.69,.010,smooth=1,name='hair')
    v=[s.on('spine_03',np.array(p,float)) for p in ((-.115,.155,1.05),(-.075,.158,1.05),(.150,.075,1.47),(.115,.070,1.475))]; o=raw(v,[(0,1,2,3)],C('#5a3a24'),'cross'); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.012; so.offset=0; s.add(facets(settle(o,1)))
    for q in (1,-1): s.add(folded([s.on2('spine_03',boxhull((q*.150,-.012,1.452),(.115,.055,.018),.4,H.euler(0,q*17,0)))] if False else [ (lambda vf:(s.on('spine_03',vf[0]),vf[1]))(boxhull((q*.150,-.012,1.468),(.12,.06,.02),.4))],C('#c9a24a'),0,None,'epaulette'))
    return cap(s,og,C('#8e1f2b'),C('#1f1a17'))
def mother(hand,look_=0.):
    """At the door, one hand on it. hand: where she holds the leaf, in her own space."""
    s=Man(dict(pelvis=(0,0,0),spine=d(0,-.05,1),neck=(d(0,-.20,1),0),head=(d(0,-.10,1),look_),legL=dict(d=(d(.05,-.05,-1),d(.0,.06,-1)),end=d(.1,-1,-.3)),legR=dict(d=(d(-.05,.02,-1),d(.0,.08,-1)),end=d(-.1,-1,-.3)),armR=dict(to=tuple(hand),pole=(-.8,.3,.9),end=d(-.25,-.55,.55)),armL=dict(to=(.045,-.24,1.23),pole=(.8,.1,.8),end=d(-.75,-.25,.55)),gripL=.4,gripR=.6),gender='female',age='old')
    sa=C('#c98f3e'); sb=C('#7d2430'); sk=C('#8f6246'); k=s.V0[:,2].max()/1.725; s.k=k
    s.jacket(sb,.012,.010,240,.98*k); s.hands(sk,.0,130); s.head(sk,220)
    s.add(folded(s.skirt(.03,1.02*k,.030,6,.055),sa,190,.016,'sari',2)); s.add(folded([s.band(('foot','calf'),.02,.10,.075,lambda x,y,z:abs(x)<.3)],sb,60,None,'hem'))
    s.wear(('head','neck'),.030,sa,150,lambda x,y,z:z>1.38*k and (y>-.085 or z>1.70*k),.014,smooth=3,name='pallu'); s.add(folded([hull(np.concatenate([s.pts(('spine','clavicle'),lambda x,y,z:1.02*k<z<1.46*k and x>-.16+.30*(1.46*k-z)/.44 and abs(x)<.21,.030)]))],sa,120,.014,'drape',2))
    return s
def door(t):
    """The house at dawn. t 0 shut, 1 open."""
    wall=C('#a99a80',crease=.25); wall2=C('#94866d',crease=.25); wd=C('#5a3a26',crease=.4); wd2=C('#6e4a30',crease=.4); st=C('#8d8574',crease=.3); gr=C('#6f6a5d',crease=.25); fr=C('#4a3020',crease=.4); ins=C('#e2b06a',crease=.2); obs=[]
    def plane(x0,x1,z0,z1,y,mat,seed,nx,nz,amp=.02):
        xz=scatter(x0,x1,z0,z1,nx,nz,seed,.36); m=(xz[:,0]>x0-.001)&(xz[:,0]<x1+.001); xz=xz[m]; xz=np.concatenate([xz,[(x0,z0),(x1,z0),(x0,z1),(x1,z1)],[(x0,z) for z in np.linspace(z0,z1,nz)],[(x1,z) for z in np.linspace(z0,z1,nz)]]); e=np.minimum(np.minimum(xz[:,0]-x0,x1-xz[:,0]),np.minimum(xz[:,1]-z0,z1-xz[:,1])); yy=y-amp*np.clip(e/.2,0,1)*(1+2*fbm(xz[:,0]*2,xz[:,1]*2,seed,2)); o=sheet_(xz,np.column_stack([xz[:,0],yy,xz[:,1]]),[mat],lambda c,n:0,flip=True); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.18; so.offset=-1; return facets(settle(o,1))
    dw,dh,z0=.70,2.18,.32
    obs+=[plane(-7,-dw,0,3.3,0,wall,3,16,7),plane(dw,1.55,0,3.3,0,wall,4,3,7,.012),plane(1.55,2.75,0,1.05,0,wall,5,4,3,.012),plane(1.55,2.75,2.25,3.3,0,wall,6,4,3,.012),plane(2.75,7,0,3.3,0,wall,7,10,7),plane(-dw,dw,z0+dh,3.3,0,wall,8,4,3,.012)]
    obs.append(lump([boxhull((0,-.10,3.38),(14.4,.75,.16),.2)],wall2)); obs.append(lump([boxhull((-4,-.03,.16),(6.6,.16,.32),.1),boxhull((4,-.03,.16),(6.6,.16,.32),.1)],wall2))
    for x in (-dw-.04,dw+.04): obs.append(lump([boxhull((x,-.03,z0+dh/2),(.12,.26,dh+.06),.1)],fr))
    obs.append(lump([boxhull((0,-.03,z0+dh+.05),(2*dw+.24,.28,.14),.1)],fr)); obs.append(lump([boxhull((0,-.28,.235),(2.3,.62,.17),.12),boxhull((0,-.52,.08),(2.7,.95,.16),.12)],st))
    a1,a2=math.radians(4+88*t),math.radians(2+26*t)
    for s_,an in ((1,a1),(-1,a2)):
        M=Matrix.Translation((s_*dw,.06,z0))@Matrix.Rotation(-s_*an if s_>0 else an,4,'Z'); w=dw-.012; x0=-s_*w/2; q=[lump([boxhull((x0,0,dh/2),(w,.055,dh-.02),.06)],wd)]
        for zz,h_ in ((.42,.56),(1.10,.62),(1.78,.52)): q.append(lump([boxhull((x0,-.032,zz),(w*.70,.03,h_),.25)],wd2)); q.append(lump([boxhull((x0,.032,zz),(w*.70,.03,h_),.25)],wd2))
        q.append(lump([boxhull((-s_*(w-.07),-.06,1.05),(.035,.06,.20),.5)],C('#c9a24a')))
        for o in q: o.matrix_world=M
        obs+=q
    # the room behind it
    obs.append(raw([(-2.6,2.6,z0),(2.6,2.6,z0),(2.6,2.6,3.2),(-2.6,2.6,3.2)],[(0,1,2,3)],ins,'back')); obs.append(raw([(-2.6,.2,z0),(2.6,.2,z0),(2.6,2.6,z0),(-2.6,2.6,z0)],[(0,1,2,3)],C('#8a5a3a'),'floor')); obs.append(raw([(-2.6,.2,3.2),(2.6,.2,3.2),(2.6,2.6,3.2),(-2.6,2.6,3.2)],[(0,3,2,1)],ins,'ceil'))
    for x in (-2.6,2.6): obs.append(raw([(x,.2,z0),(x,2.6,z0),(x,2.6,3.2),(x,.2,3.2)],[(0,1,2,3)],ins,'side'))
    obs.append(lump([boxhull((-.36,2.56,1.95),(.42,.05,.54),.08)],fr)); obs.append(lump([boxhull((-.36,2.53,1.95),(.32,.03,.44),.05)],C('#f4e2bd'))); b=Man(dict(armL=dict(d=(d(.17,.03,-1),d(-.03,-.1,-1))),armR=dict(d=(d(-.17,.03,-1),d(.03,-.1,-1))))); bu=[hull(b.pts(('spine_03','clavicle','upperarm'),lambda x,y,z:z>1.22 and abs(x)<.23,.02)),hull(b.pts(('head','neck'),None,.004))]; obs.append(lump([((v-d(0,0,1.40))*[.62,.08,.62]+d(-.36,2.49,1.90),f) for v,f in bu],C('#5f6b4a')))
    # window
    obs.append(raw([(1.55,.12,1.05),(2.75,.12,1.05),(2.75,.12,2.25),(1.55,.12,2.25)],[(0,1,2,3)],C('#f0b45c',crease=.0,emit=.75),'glow'))
    cu=[]; xs=np.linspace(1.55,2.75,15)
    for i,x in enumerate(xs): cu+=[(x,.09+(.05 if i%2 else 0),1.05),(x,.09+(.05 if i%2 else 0),2.25)]
    obs.append(raw(cu,[(2*i,2*i+2,2*i+3,2*i+1) for i in range(14)],C('#e79a55',trans=.6,crease=.2),'curtain'))
    for x in np.linspace(1.55,2.75,7): obs.append(rod((x,-.03,1.05),(x,-.03,2.25),.013,fr,5))
    for z in (1.05,1.65,2.25): obs.append(lump([boxhull((2.15,-.04,z),(1.30,.10,.07 if z!=1.65 else .035),.2)],fr))
    # lamp, tulsi
    v,f=tube([(0,-.05,2.92),(0,-.34,2.98),(0,-.36,2.90)],.014,5); obs.append(raw(v,f,fr,'arm')); obs.append(lump([hull(np.array([(.05*math.cos(a),-.36+.05*math.sin(a),2.90) for a in np.linspace(0,6.28,9)]+[(.17*math.cos(a),-.36+.17*math.sin(a),2.80) for a in np.linspace(0,6.28,11)]))],C('#33423f')))
    obs.append(lump([boxhull((-2.35,-.85,.36),(.58,.58,.72),.12)],C('#b86a45'))); obs.append(lump([boxhull((-2.35,-.85,.75),(.72,.72,.10),.3)],C('#d9c3a0'))); r=random.Random(2); lv=[C('#5f7a4a',trans=.2),C('#4c6640',trans=.2)]
    for i in range(46): a=r.uniform(0,6.28); q=r.uniform(.0,.24); obs.append(blade((-2.35+q*math.cos(a)*.4,-.85+q*math.sin(a)*.4,.78),r.uniform(.25,.62),r.uniform(.03,.05),r.uniform(.02,.2),a,lv[i%2],4,.5))
    xy=scatter(-7.2,7.2,-6.5,.0,26,14,6); obs.append(sheet_(xy,np.column_stack([xy,.03*fbm(xy[:,0]*1.4,xy[:,1]*1.4,3,2)-.02]),[gr],lambda c,n:0)); return join_(obs),M
def bend(s,n,r,phi):
    """A thick sheet bent backwards round radius r by phi, then straight on. s along it, n in front of it."""
    th=np.clip(s/r,0,phi) if phi>1e-6 else np.zeros_like(s); rest=np.maximum(0,s-r*phi); x=r*np.sin(th)+rest*np.cos(phi); z=-(r*(1-np.cos(th)))-rest*np.sin(phi); neg=s<0; x=np.where(neg,s,x); z=np.where(neg,0,z); return x+n*np.sin(th),z+n*np.cos(th)
def flagfold(k,wave=0.,ph=0.):
    """k 0..1: the colours fold behind the white, then the ends, until only the Chakra shows."""
    import spreadA; o=spreadA.flagmesh(3.,2.,150,100); b=np.array(o['base']).reshape(-1,3); x=b[:,0]-1.5; y=b[:,1]-1.; z=np.zeros(len(b)); f=lambda a,c:eio(clamp((k-a)/(c-a)),2.2)*math.pi; q=.333+.105
    p1=f(.0,.34); yy=np.abs(y)-q; m=yy>0; s2,z2=bend(yy,0*yy,.030,p1); y=np.where(m,np.sign(y)*(q+s2),y); z=np.where(m,z2-.004*(np.sign(b[:,1]-1.)>0),z)
    for x1,r,a,c in ((.985,.045,.32,.66),(.470,.085,.62,.98)):
        p=f(a,c); xx=np.abs(x)-x1; m=xx>0; s2,z2=bend(xx,z,r,p); sg=np.sign(x); y0=y; x=np.where(m,sg*(x1+s2),x); z=np.where(m,z2-.010*(sg>0)*(p/math.pi),z)
    if wave: u=b[:,0]/3.; z=z+wave*(.20*np.sin(u*7.-ph+b[:,1]*.7)+.06*np.sin(u*13-2*ph))
    o.data.vertices.foreach_set('co',np.stack([x,y,z],1).ravel().astype('f')); o.data.update(); return o
def bearer():
    """He carries it on his palms, the way it has to be carried."""
    s=Man(dict(pelvis=(0,0,0),spine=d(0,.0,1),neck=(d(0,-.16,1),0),head=(d(0,-.40,1),0),legL=dict(d=(d(.035,-.02,-1),d(-.03,.03,-1)),end=d(.25,-1,-.32)),legR=dict(d=(d(-.035,-.02,-1),d(.03,.03,-1)),end=d(-.25,-1,-.32)),armL=dict(to=(.095,-.44,1.115),pole=(.75,.25,.70),end=d(-.02,-1,.0),tw2=70,tw3=96),armR=dict(to=(-.095,-.44,1.115),pole=(-.75,.25,.70),end=d(.02,-1,.0),tw2=-70,tw3=-96),gripL=-.12,gripR=-.12))
    og=C('#6d6c49'); s.trousers(C('#57573a'),.022,150,.0,.085); s.boots(C('#241f1c'),None,.07); s.jacket(og,.026,.022,340,.92,more=s.skirt(.80,1.0,.030,2,.012)); s.belt(C('#5a3a24'),1.045,.045,.040); s.hands(C('#f4f1ea'),.006,190); s.head(C(SKIN),230)
    v=[s.on('spine_03',np.array(p,float)) for p in ((.150,-.175,1.06),(.110,-.180,1.06),(-.125,-.135,1.46),(-.090,-.140,1.465))]; o=raw(v,[(0,1,2,3)],C('#5a3a24'),'cross'); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.012; so.offset=0; s.add(facets(settle(o,1)))
    for q in (1,-1): s.add(folded([(lambda vf:(s.on('spine_03',vf[0]),vf[1]))(boxhull((q*.150,-.012,1.468),(.12,.06,.02),.4))],C('#c9a24a'),0,None,'epaulette')); s.add(folded([(lambda vf:(s.on('spine_03',vf[0]),vf[1]))(boxhull((q*.052,-.128,1.455),(.050,.020,.040),.4))],C('#8e1f2b'),0,None,'tab'))
    r=[C('#c9452f'),C('#e8ddc4'),C('#2f6b52'),C('#22407a'),C('#d9a441')]
    for i in range(3):
        for j in range(3): s.add(folded([(lambda vf:(s.on('spine_03',vf[0]),vf[1]))(boxhull((.066+.030*i,-.168+.010*i,1.345+.013*j),(.028,.010,.011),.1))],r[(i*2+j*3)%5],0,None,'bar'))
    for z in (1.12,1.19,1.26,1.33): s.add(folded([(lambda vf:(s.on('spine_03',vf[0]),vf[1]))(dome((.0,-.172-(1.3-z)*.04,z),.010,.010,.010,0,6,2,0,H.euler(90)))],C('#d9a441'),0,None,'button'))
    return cap(s,og,C('#8e1f2b'),C('#1f1a17'))
def boy():
    """'I was merely a child': a son, with his father's medal."""
    s=Man(dict(pelvis=(0,0,0),spine=d(0,.0,1),neck=(d(0,-.10,1),0),head=(d(0,.16,1),0),legL=dict(d=(d(.03,-.04,-1),d(-.01,.04,-1)),end=d(.2,-1,-.32)),legR=dict(d=(d(-.03,.0,-1),d(.01,.05,-1)),end=d(-.2,-1,-.32)),armL=dict(d=(d(.14,.03,-1),d(-.02,-.10,-1)),end=d(0,-.05,-1)),armR=dict(d=(d(-.34,.0,-1),d(-.12,-.80,.42)),end=d(.05,-.8,.45)),gripL=.6,gripR=1.0),age='child')
    k=s.V0[:13380,2].max()/1.725; s.k=k; sh=C('#eee9dc'); na=C('#3a4c66'); sk=C('#8f6246'); J=s.J; hip=J['pelvis'][2]; kn=J['calf_l'][2]; nk=J['neck_01'][2]; an=J['foot_l'][2]
    s.wear(('foot','ball','calf','thigh'),.0,sk,150,lambda x,y,z:an<z<kn+.09,.008,name='legs'); s.add(*[folded([s.band(('calf_'+q,),an+.02,an+.12,.010)],C('#e9e4d6'),30,None,'sock') for q in 'lr'])
    for q in 'lr': s.add(folded([hull(s.pts(('foot_'+q,'ball_'+q),None,.010))],C('#241f1c'),60,None,'shoe'))
    s.wear(('thigh','pelvis','spine_01'),.020,na,130,lambda x,y,z:z>kn+.05 and z<hip+.10,.010,name='shorts'); s.wear(('pelvis','spine','clavicle','upperarm'),.016,sh,220,lambda x,y,z:hip+.02<z<nk and (abs(x)<J['upperarm_l'][0]+.10),.009,name='shirt')
    s.wear(('lowerarm','upperarm'),.0,sk,120,lambda x,y,z:abs(x)>J['upperarm_l'][0]+.05,.007,name='arms'); s.hands(sk,.0,120); s.head(sk,200); hz=s.V0[:13380,2].max(); s.wear(('head',),.012,C('#1b1715'),130,lambda x,y,z:z>hz-.062 or (y>-.02 and z>hz-.165),.008,smooth=1,name='hair')
    h=s.P.tip('hand_r'); s.ribbon(C('#4a2150'),[h+d(0,.0,.01),h+d(.004,-.004,-.05),h+d(.0,.0,-.11)],.036,.0,.004,up=(1,0,0)); v,f=tube([h+d(0,-.004,-.145),h+d(0,.004,-.145)],.034,14); s.add(raw(v,f,C('#b0793a',crease=.6),'medal')); return s
def altar():
    """Low steps and the bowl that never goes out."""
    st=C('#b0a596',crease=.3); s2=C('#988d7f',crease=.3); br=C('#4c3a2a',crease=.5); obs=[]
    for r,z0,h,c in ((2.3,0,.12,s2),(1.75,.12,.12,st),(1.2,.24,.14,s2),(.62,.38,.30,st)):
        n=16; V=[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for z in (z0,z0+h) for i in range(n)]; obs.append(lump([hull(np.array(V))],c))
    U,W_=d(1,0,0),d(0,1,0); obs.append(lump([loft([(d(0,0,.68),.16,.16,U,W_,2),(d(0,0,.74),.26,.26,U,W_,2),(d(0,0,.90),.44,.44,U,W_,2),(d(0,0,.93),.44,.44,U,W_,2),(d(0,0,.90),.36,.36,U,W_,2)],14)],br)); return obs
