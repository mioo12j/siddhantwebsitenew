"""Who is in the poems, and how they stand."""
from folk import *
C=lambda c,**k:fold(c,**k)
d=lambda *v:np.array(v,float)
OG,OGD,PARKA,SNOW,HELM,PACK,STRAP,BOOT,SKIN,WOOD,STEEL,RED='#7f8c5f','#5d6a49','#8d8f6a','#e6ebe9','#66745a','#6d7354','#4a5140','#4a4038','#8f684b','#8a5a36','#3c474e','#c9452f'
def arm(p,**k): return dict(to=p,**k)
def sentry():
    s=Man(dict(root=(0,0,-.012),pelvis=(2,0,-4),spine=d(0,-.05,1),neck=(d(.0,-.16,1),0),head=(d(.0,-.05,1),16),
        legL=dict(d=(d(.05,-.09,-1),d(.0,.09,-1)),end=d(.18,-1,-.36)),legR=dict(d=(d(-.05,.03,-1),d(-.02,.15,-1)),end=d(-.32,-1,-.36)),
        armR=dict(to=(-.085,-.30,1.10),pole=(-.75,.10,.95),end=d(.55,-.55,.35)),armL=dict(to=(.175,-.36,1.27),pole=(.75,-.05,.85),end=d(-.35,-.55,.65)),gripL=1.0,gripR=1.1))
    coat=C(PARKA); s.trousers(C('#59666a'),.028,150,.022,.20); s.boots(C(BOOT),None,.15); s.jacket(coat,.040,.036,300,.94,more=s.skirt(.68,1.0,.042,3,.018)); s.belt(C(STRAP),1.055,.045,.050); s.hands(C('#5a4a3a'),.010); s.head(C(SKIN),160)
    s.wear(('head',),.030,C('#a3a57f'),130,lambda x,y,z:z>1.50 and not(y<-.115 and z>1.525 and z<1.68),.014,smooth=3,name='hood')
    s.wear(('neck','head','spine_03','clavicle'),.050,C(RED),90,lambda x,y,z:1.405<z<1.535 and abs(x)<.15,.016,smooth=3,name='scarf')
    s.ribbon(C(RED),[(.05,.10,1.46),(.13,.17,1.47),(.25,.21,1.52),(.36,.26,1.50),(.49,.27,1.58),(.62,.33,1.57),(.74,.33,1.65)],lambda t:.10+.03*math.sin(t*9),.7); s.ribbon(C(RED),[(.05,.10,1.44),(.12,.19,1.42),(.22,.25,1.43),(.33,.28,1.39),(.44,.33,1.43)],lambda t:.09,-.6)
    s.helmet(C(HELM),.128,.150,.140,1.632,-.045,.14,6)
    s.pack(C(PACK),C(STRAP),.34,.42,.17,1.27); s.add(folded([s.on2('spine_03',tube([(-.21,.225,1.53),(.21,.225,1.53)],.062,8))],C('#b7a77a'),0,None,'roll'))
    g=s.P.tip('hand_r'); h=s.P.tip('hand_l'); s.add(gun('slr',np.array(g)+[.0,.012,-.02],h-g,(0,0,1),WOOD,STEEL)); return s
def wader(i):
    """1971: across the water, rifles held clear of it."""
    q=((.10,.0,.0),(-.06,.05,.02),(.02,-.04,.05))[i]; hi=(1.80,1.74,1.70)[i]
    s=Man(dict(pelvis=(7,0,0),spine=d(q[0]*.3,-.20-q[1],1),neck=(d(0,-.24,1),0),head=(d(0,-.10,1),(0,-22,16)[i]),
        legL=dict(d=((d(.06,-.52,-1),d(.05,.05,-1)),(d(.06,.22,-1),d(.02,.42,-1)),(d(.06,-.38,-1),d(.03,.12,-1)))[i],end=d(.1,-1,-.3)),legR=dict(d=((d(-.06,.26,-1),d(-.02,.45,-1)),(d(-.06,-.46,-1),d(-.02,.10,-1)),(d(-.06,.20,-1),d(-.02,.40,-1)))[i],end=d(-.1,-1,-.3)),
        armR=dict(to=(-.27,-.26,hi+q[2]),pole=(-.95,-.15,1.35),end=d(.1,-.15,1)),armL=dict(to=(.27,-.28,hi-.03),pole=(.95,-.15,1.35),end=d(-.1,-.15,1)),gripL=1.15,gripR=1.15))
    og=C((OG,'#77855a','#88935f')[i]); s.trousers(C(OGD),.028,150,.016,.20); s.boots(C(BOOT),None,.14); s.jacket(og,.030,.026,300,.90,more=s.skirt(.84,1.0,.034,2,.012)); s.belt(C(STRAP),1.04,.05,.044); s.hands(C(SKIN),.0); s.head(C(SKIN),170); s.helmet(C(HELM),.122,.146,.138,1.622,-.05,.17,4,C('#50604a')); s.straps(C(STRAP)); s.pack(C(PACK),C(STRAP),.29,.32,.14,1.27)
    a,b=s.P.tip('hand_r'),s.P.tip('hand_l'); m=(a+b)/2; s.add(gun('slr',a+(b-a)*.12+[0,0,.02],b-a,(0,-.5,-1) if i!=1 else (0,.6,1),WOOD,STEEL)); return s
def climber(i):
    """Tiger Hill, at night, with the rock in front of them."""
    P=[dict(root=(0,0,.0),pelvis=(-6,4,0),spine=d(.10,-.12,1),neck=(d(.05,.10,1),0),head=(d(.05,.22,1),-10),legL=dict(d=(d(.55,-.75,-.12),d(.05,.30,-1)),end=d(.1,-1,-.1)),legR=dict(d=(d(-.18,-.05,-1),d(-.05,.18,-1)),end=d(-.2,-1,.2)),armL=dict(to=(.40,-.30,1.98),pole=(.95,.1,1.4),end=d(0,-.5,1)),armR=dict(to=(-.36,-.36,1.46),pole=(-.8,.1,.9),end=d(.0,-.8,.7)),gripL=.9,gripR=.9),
       dict(root=(0,0,.0),pelvis=(-22,0,0),spine=d(0,.18,1),neck=(d(0,.12,1),0),head=(d(0,.36,1),0),legL=dict(d=(d(.22,-.72,-.62),d(.05,-.35,-1)),end=d(.1,-.9,.5)),legR=dict(d=(d(-.22,-.50,-.85),d(-.04,-.40,-1)),end=d(-.1,-.9,.5)),armL=dict(to=(.05,-.44,1.52),pole=(.75,-.1,1.0),end=d(-.1,-.2,1)),armR=dict(to=(-.03,-.42,1.28),pole=(-.8,-.05,.8),end=d(.1,-.2,1)),gripL=1.2,gripR=1.2),
       dict(root=(0,0,.0),pelvis=(-4,-5,0),spine=d(-.12,-.14,1),neck=(d(-.05,.02,1),0),head=(d(-.06,.12,1),22),legR=dict(d=(d(-.50,-.80,-.25),d(-.02,.28,-1)),end=d(-.1,-1,-.1)),legL=dict(d=(d(.16,.0,-1),d(.05,.20,-1)),end=d(.2,-1,.2)),armR=dict(to=(-.42,-.32,1.84),pole=(-.95,.1,1.3),end=d(0,-.5,1)),armL=dict(to=(.40,-.34,1.24),pole=(.85,.1,.8),end=d(.1,-.8,.6)),gripL=.9,gripR=.9)][i]
    s=Man(P); sn=C(SNOW,crease=.25); s.trousers(sn,.032,170,.015,.18); s.boots(C(BOOT),None,.15,C('#c9cfca')); s.jacket(sn,.040,.034,300,.90,more=s.skirt(.82,1.02,.044,2,.01)); s.belt(C('#c9813a'),1.02,.05,.054); s.hands(C('#3f474b'),.010); s.head(C('#3f474b'),160)
    s.wear(('head',),.026,sn,120,lambda x,y,z:z>1.50 and not(y<-.115 and z>1.525),.014,smooth=3,name='hood'); s.helmet(C('#d5dbd8'),.126,.148,.140,1.628,-.045,.08,(-8,-20,-10)[i]); s.straps(C('#8f9a92')); s.pack(C('#9aa79c'),C('#7c897f'),.33,.44,.18,1.27); s.add(folded([s.on2('spine_03',tube([(-.20,.24,1.53),(.20,.24,1.53)],.058,8))],C('#d9a441'),0,None,'roll'))
    a=s.on('spine_03',d(-.20,.36,1.02)); b=s.on('spine_03',d(.12,.36,1.62)); s.add(gun('slr',a+(b-a)*.35,b-a,s.on('spine_03',d(-.6,.36,1.3))-a,WOOD,STEEL)); return s
def summit(i):
    """The top. One holds the pole, one lifts his rifle, one kneels."""
    P=[dict(pelvis=(6,0,0),spine=d(0,-.18,1),neck=(d(0,-.05,1),0),head=(d(0,.18,1),0),legL=dict(d=(d(.10,-.55,-1),d(.0,.08,-1)),end=d(0,-1,-.3)),legR=dict(d=(d(-.08,.25,-1),d(-.02,.42,-1)),end=d(-.1,-1,-.4)),armL=dict(to=(.0,-.46,1.58),pole=(.7,-.1,1.1),end=d(-.3,-.4,.6)),armR=dict(to=(.0,-.46,1.20),pole=(-.8,-.05,.8),end=d(.3,-.6,.5)),gripL=1.25,gripR=1.25),
       dict(pelvis=(-3,0,0),spine=d(0,.06,1),neck=(d(0,.05,1),0),head=(d(0,.22,1),0),legL=dict(d=(d(.18,-.10,-1),d(.06,.10,-1)),end=d(.3,-1,-.3)),legR=dict(d=(d(-.18,.10,-1),d(-.05,.18,-1)),end=d(-.4,-1,-.3)),armR=dict(d=(d(-.42,-.12,1),d(-.10,-.05,1)),end=d(0,0,1)),armL=dict(d=(d(.75,-.20,.75),d(.30,-.15,1)),end=d(0,-.1,1)),gripL=1.3,gripR=1.3),
       dict(root=(0,0,-.42),pelvis=(4,0,0),spine=d(0,-.10,1),neck=(d(0,-.08,1),0),head=(d(0,.08,1),0),legL=dict(d=(d(.10,-1,-.10),d(.0,.06,-1)),end=d(0,-1,-.3)),legR=dict(d=(d(-.08,.05,-1),d(-.03,1,-.18)),end=d(0,.1,-1)),armR=dict(to=(-.13,-.23,1.22),pole=(-.8,-.3,1.05),end=d(.25,-.15,1)),armL=dict(to=(.16,-.42,.80),pole=(.6,.1,.6),end=d(0,-1,-.1)),gripL=.8,gripR=.1)][i]
    s=Man(P); sn=C(SNOW,crease=.25); s.trousers(sn,.032,170,.015,.18); s.boots(C(BOOT),None,.15,C('#c9cfca')); s.jacket(sn,.040,.034,300,.90,more=s.skirt(.82,1.02,.044,2,.01)); s.belt(C('#c9813a'),1.02,.05,.054); s.hands(C('#3f474b'),.010); s.head(C(SKIN),160)
    s.wear(('head',),.026,sn,120,lambda x,y,z:z>1.50 and not(y<-.115 and z>1.525),.014,smooth=3,name='hood')
    if i!=1: s.helmet(C('#d5dbd8'),.126,.148,.140,1.628,-.045,.08,0)
    s.straps(C('#8f9a92')); 
    if i!=1: s.pack(C('#9aa79c'),C('#7c897f'),.31,.38,.16,1.27)
    if i==1: h=s.P.tip('hand_r'); s.add(gun('slr',h+[0,0,-.02],(-.12,-.05,1),(0,-1,0),WOOD,STEEL))
    return s
def diver(i):
    P=[dict(pelvis=(48,0,0),spine=d(0,-.95,.55),neck=(d(0,-.8,.8),0),head=(d(0,-.55,1),0),legL=dict(d=(d(.06,.62,-1),d(.03,.95,-.75)),end=d(0,.8,-.8)),legR=dict(d=(d(-.06,1,-.62),d(-.02,.80,-1)),end=d(0,.55,-1)),armL=dict(d=(d(.35,-1,.05),d(-.20,-1,.45)),end=d(-.1,-1,.35)),armR=dict(d=(d(-.45,-.75,-.55),d(.35,-1,.25)),end=d(.1,-1,.3)),gripL=1.1,gripR=1.1),
       dict(pelvis=(30,0,14),spine=d(.12,-.62,.9),neck=(d(.1,-.45,1),0),head=(d(.1,-.25,1),-14),legL=dict(d=(d(.10,.15,-1),d(.03,.75,-.85)),end=d(0,.75,-.9)),legR=dict(d=(d(-.08,.72,-.85),d(-.02,.55,-1)),end=d(0,.4,-1)),armL=dict(d=(d(.5,-.75,.75),d(.05,-.45,1)),end=d(0,-.3,1)),armR=dict(d=(d(-.55,-.45,-.75),d(.45,-1,.0)),end=d(.3,-1,.1)),gripL=.3,gripR=1.1)][i]
    s=Man(P); su=C('#2f4a57'); s.trousers(su,.010,170,.0,.10); s.jacket(su,.012,.010,300,.94); s.hands(C('#22333d'),.004); s.head(C('#2f4a57'),180); s.belt(C('#c9b078'),1.03,.055,.024)
    s.wear(('head',),.016,C('#18242b'),70,lambda x,y,z:y<-.075 and 1.60<z<1.685,.010,smooth=1,name='mask'); s.add(folded([s.on2('head',boxhull((0,-.168,1.645),(.150,.035,.070),.45))],C('#7fd3ee',crease=.6,emit=.12),0,None,'glass'))
    s.add(folded([s.on2('spine_03',boxhull((0,-.200,1.24),(.25,.11,.30),.5))],C('#4d6672'),0,None,'lung')); 
    for x in (-.05,.05): s.add(folded([s.on2('spine_03',tube([(x*1.3,-.24,1.36),(x*1.5,-.27,1.46),(x*1.0,-.20,1.565)],.017,6))],C('#1e2c34'),0,None,'hose'))
    s.add(folded([s.on2('spine_03',tube([(0,.17,1.02),(0,.17,1.36)],.075,9)),s.on2('spine_03',dome((0,.17,1.36),.075,.075,.05,0,9,2))],C('#c9b078'),0,None,'tank')); s.straps(C('#1e2c34'),.03)
    for q in 'lr':
        x=.199 if q=='l' else -.199; f=[(x-.05,.03,.03),(x+.05,.03,.03),(x+.055,-.12,.02),(x-.055,-.12,.02),(x+.105,-.52,-.02),(x-.105,-.52,-.02),(x,-.55,-.02)]; V=[(a,b,c+k) for k in (.012,-.012) for a,b,c in f]; s.add(folded([s.on2('foot_'+q,hull(np.array(V)))],C('#c9b078'),0,None,'fin')); s.add(folded([hull(s.pts(('foot_'+q,'ball_'+q),None,.010))],C('#22333d'),60,None,'shoe'))
    g=s.P.tip('hand_r'); a=s.P.tip('hand_l'); s.add(gun('mp',g,(a-g) if i==0 else d(.45,-1,.42),(0,.3,1),'#1e2c34','#1e2c34',1.05)); return s
def roper(i):
    """Down the rope from the helicopter, hand under hand."""
    k=(0,.10,-.06)[i]
    P=dict(pelvis=(-4,0,0),spine=d(0,-.04+k,1),neck=(d(0,-.1,1),0),head=(d(0,(-.30,-.02,-.36)[i],1),(0,14,-10)[i]),legL=dict(d=((d(.02,-.52,-1),d(-.12,.10,-1)),(d(.02,-.85,-.7),d(-.12,-.05,-1)),(d(.02,-.30,-1),d(-.12,-.06,-1)))[i],end=d(-.2,-.8,-.7)),legR=dict(d=((d(-.02,-.40,-1),d(.12,-.02,-1)),(d(-.02,-.70,-.8),d(.12,-.15,-1)),(d(-.02,-.20,-1),d(.12,-.14,-1)))[i],end=d(.2,-.8,-.7)),
        armL=dict(to=(.0,-.34,(1.86,1.80,1.70)[i]),pole=(.7,-.05,1.35),end=d(-.1,-.1,1)),armR=dict(to=(.0,-.34,(1.62,1.52,1.94)[i]),pole=(-.8,-.05,1.2),end=d(.1,-.1,1)),gripL=1.3,gripR=1.3)
    s=Man(P); ca=C('#5f7175'); s.trousers(C('#52646a'),.024,160,.012,.20); s.boots(C('#2d3438'),None,.17); s.jacket(ca,.026,.022,300,.92,more=s.skirt(.88,1.0,.030,1,.0)); s.hands(C('#2d3438'),.008); s.head(C('#3a4a52'),160)
    s.wear(('spine','clavicle'),.050,C('#46575c'),110,lambda x,y,z:1.08<z<1.42 and abs(x)<.17,.016,smooth=2,name='vest'); s.helmet(C('#46575c'),.120,.142,.140,1.622,-.045,.02,0); s.add(folded([s.on2('head',boxhull((0,-.175,1.650),(.165,.05,.072),.5))],C('#7fd3ee',crease=.6,emit=.18),0,None,'glass'))
    s.pack(C('#4d5f64'),C('#3a4a50'),.28,.34,.13,1.28); s.belt(C('#3a4a50'),1.03,.05,.040); a=s.on('spine_03',d(.21,-.02,1.02)); b=s.on('spine_03',d(.20,.06,.62)); s.add(gun('mp',a,b-a,s.on('spine_03',d(.21,-1,1.0))-a,'#1e2a30','#1e2a30',1.05)); return s
