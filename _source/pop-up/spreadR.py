"""Researcher. The round Parliament rises out of its own plan, the Ashoka pillar climbs through the middle, and policy drafts fly up on red tape past the Constitution and a ballot box.
The pillar is the one that stood at Sarnath, with the great wheel above its lions; it is not a copy of the State Emblem."""
import random
from spreads import *
from book import *
SD=('#ecd3a4','#dcb981','#c79d62','#a97e48'); BRICK='#b4502e'; DK='#54341c'
Y0=1.66; R_=1.195; NC=72; HC=.50
T0=6.18
def lathe(prof,mat,n=64,flute=None,name='lathe'):
    """Turn a profile [(r,z)...] about the vertical. flute(z,a) scales the radius."""
    v=[];f=[];m=len(prof)
    for j in range(n):
        a=2*math.pi*j/n
        for r,z in prof: k=r*(flute(z,a) if flute else 1); v.append((k*math.cos(a),k*math.sin(a),z))
    for j in range(n):
        q=(j+1)%n
        for i in range(m-1): f.append((j*m+i,q*m+i,q*m+i+1,j*m+i+1))
    f.append(tuple(j*m for j in range(n))[::-1]); f.append(tuple(j*m+m-1 for j in range(n))); o=mesh(v,f,mat,name); smooth(o,40); return o
def share(o): q=bpy.data.objects.new(o.name,o.data); link(q); return q
def half(r0,r1,sd,seg=96):
    g=Point(0,0).buffer(r1,seg).difference(Point(0,0).buffer(r0,seg)); return g.intersection(box(.0015,-9,9,9) if sd>0 else box(-9,-9,-.0015,9))
def wall(r,h,n,sd,mats,th=.03):
    """Half a round wall, alternating masonry and doorway."""
    v=[];f=[];mi=[]; a0,a1=(-math.pi/2,math.pi/2) if sd>0 else (math.pi/2,3*math.pi/2); k=n*4
    for i in range(k+1):
        a=lerp(a0,a1,i/k); c,s=math.cos(a),math.sin(a)
        for rr in (r,r-th):
            for z in (0,h*.80,h): v.append((rr*c,rr*s,z))
    for i in range(k):
        p,q=i*6,(i+1)*6; door=i%4 in (1,2)
        for a,b,mt in ((0,1,1 if door else 0),(1,2,0)): f.append((p+a,q+a,q+b,p+b)); mi.append(mt)
        f.append((p+2,q+2,q+5,p+5)); mi.append(0); f.append((p+3,p+4,q+4,q+3)); mi.append(0); f.append((p+4,p+5,q+5,q+4)); mi.append(0)
    o=mesh(v,f,mats[0],'wall'); o.data.materials.append(mats[1])
    for p,m in zip(o.data.polygons,mi): p.material_index=m
    return o
def pages(M,aL,aR):
    out={}
    for sd in (-1,1):
        e=edir(aR) if sd>0 else edir(aL); u=e if sd>0 else -e; out[sd]=M@frame(u,G,u.cross(G),stackoff(aL,aR,sd))
    return out
class Rotunda:
    sp=4; T=0
    def __init__(s):
        lt,md,dk,br=P(SD[0],.10),P(SD[1],.06),P(SD[2],.04),P(BRICK,.04); door=P('#6d4326',.0); s.o=[]; s.col=[]; s.half={-1:[],1:[]}
        def H(o,sd,z,lift): s.o.append(o); s.half[sd].append((o,z,lift))
        for sd in (-1,1):
            H(card(half(.70,R_+.085,sd),br,.05,'plinth',.004),sd,.0,0.); H(card(half(.72,R_+.055,sd),md,.03,'step',.003),sd,.05,0.)
            H(wall(.88,HC,17,sd,(md,door)),sd,.08,.5)
            H(card(half(.70,R_+.045,sd),md,.035,'beam',.004),sd,.08,1.); H(card(half(.70,R_+.105,sd),lt,.018,'eave',.003),sd,.115,1.); H(card(half(.70,R_+.02,sd),lt,.035,'roof',.004),sd,.133,1.)
            H(wall(1.06,.15,22,sd,(lt,dk)),sd,.168,1.); H(card(half(.70,1.085,sd),lt,.022,'top',.003),sd,.318,1.); H(card(half(.70,.74,sd),md,.05,'kerb',.003),sd,.335,1.)
        sh=lathe([(.026,0),(.030,.012),(.030,.03),(.0205,.042),(.0195,.90),(.022,.915),(.029,.93),(.030,1.)],lt,14,name='col'); 
        for i in range(NC): a=(i+.5)/NC*2*math.pi; o=sh if i==0 else share(sh); s.o.append(o); s.col.append((o,R_*math.cos(a),R_*math.sin(a)))
    def lift(s,T,ph,y):
        """Roof height as a share of full height: the back goes up first, then the front."""
        f=(y+R_)/(2*R_); return max(back(clamp((T-(6.60+.13*(1-f)))/.34),.55),.0)*ss(.42,.96,ph)
    def update(s,M,aL,aR):
        ph=(aL-aR)/math.pi; F=pages(M,aL,aR); h0,h1=s.lift(s.T,ph,-R_),s.lift(s.T,ph,R_); hc=(h0+h1)/2; tilt=math.atan((h1-h0)*HC/(2*R_)); g=ss(.30,.75,ph)
        for sd in (-1,1):
            for o,z,l in s.half[sd]:
                if l==1.: L=Matrix.Translation((0,Y0,.085+hc*HC+(z-.08)*max(.05,g)))@Matrix.Rotation(tilt,4,'X')
                elif l==.5: L=Matrix.Translation((0,Y0,.08*g))@Matrix.Scale(max(hc,.002),4,(0,0,1))
                else: L=Matrix.Translation((0,Y0,z*g+.002))
                o.matrix_world=F[sd]@L
        for o,x,y in s.col:
            h=max(lerp(h0,h1,(y+R_)/(2*R_)),.002)*HC; o.matrix_world=F[1 if x>0 else -1]@Matrix.Translation((x,Y0+y,.08*g))@Matrix.Diagonal((1,1,h,1))
def smoothpoly(p,k=3):
    p=[np.array(q,float) for q in p]
    for _ in range(k):
        q=[]
        for a,b in zip(p,p[1:]+p[:1]): q+=[a*.75+b*.25,a*.25+b*.75]
        p=q
    return Polygon(p).buffer(0)
def petal(cx,cy,a,r0,r1,w):
    """One lock of mane, pointing away from the face."""
    L=r1-r0; g=Polygon([(r0,-w*.62),(r0+L*.55,-w),(r0+L*.86,-w*.62),(r1,0),(r0+L*.86,w*.62),(r0+L*.55,w),(r0,w*.62)]); g=smoothpoly(list(g.exterior.coords)[:-1],2); return aff.translate(aff.rotate(g,math.degrees(a),origin=(0,0)),cx,cy)
def locks(cx,cy,r0,r1,n,a0,a1,w): return unary_union([petal(cx,cy,math.radians(lerp(a0,a1,(i+.5)/n)),r0,r1,w) for i in range(n)])
def capital_layers():
    """[(shape, shade, depth)] seen from the front; depth grows towards the reader. Base of the lions at 0."""
    out=[]; m=lambda g:aff.scale(g,-1,1,origin=(0,0))
    # the two lions looking left and right
    body=smoothpoly([(-.02,0),(-.215,0),(-.222,.05),(-.206,.10),(-.212,.19),(-.236,.25),(-.226,.33),(-.18,.40),(-.02,.42)],2)
    leg=smoothpoly([(-.150,0),(-.246,0),(-.258,.022),(-.240,.046),(-.214,.056),(-.206,.12),(-.204,.24),(-.160,.26),(-.152,.12)],2)
    head=Polygon([(-.140,.505),(-.190,.503),(-.220,.486),(-.244,.466),(-.284,.455),(-.299,.441),(-.296,.424),(-.290,.402),(-.262,.397),(-.226,.393),(-.247,.372),(-.276,.364),(-.283,.346),(-.264,.328),(-.222,.318),(-.170,.326),(-.136,.350)]).buffer(-.004).buffer(.007,8)
    gape=Polygon([(-.284,.402),(-.220,.396),(-.226,.372),(-.274,.362)])
    A=[(body,2,-.055),(locks(-.140,.415,.07,.172,10,14,276,.031),3,-.050),(locks(-.146,.417,.06,.142,9,24,270,.028),2,-.036),(leg,1,-.030),(unary_union([aff.scale(Point(q,.018).buffer(.017,20),1.1,1.1) for q in (-.238,-.214,-.190)]),0,-.022),(locks(-.152,.420,.04,.114,8,32,262,.025),1,-.022),(gape,8,-.014),(head,0,-.008),(petal(-.262,.340,math.radians(-100),0,.050,.016),1,-.002),(Point(-.262,.420).buffer(.026,24),1,.000),
       (smoothpoly([(-.150,.478),(-.178,.518),(-.142,.522),(-.126,.486)],2),1,-.002),(aff.scale(Point(-.226,.457).buffer(.0095,16),1.25,.75),9,.006),(aff.rotate(box(-.246,.468,-.206,.477),-22),2,.008),(Polygon([(-.302,.443),(-.285,.458),(-.266,.452),(-.280,.434),(-.296,.430)]).buffer(.002),9,.008)]
    for g,c,d in A: out.append((g,c,d)); out.append((m(g),c,d))
    # the lion facing the reader
    out.append((smoothpoly([(-.125,0),(.125,0),(.130,.10),(.145,.22),(.13,.36),(-.13,.36),(-.145,.22),(-.130,.10)],2),2,.03))
    for x in (-1,1):
        out.append((smoothpoly([(x*.030,.03),(x*.032,.22),(x*.098,.22),(x*.102,.03)],2),1,.075)); out.append((unary_union([aff.scale(Point(x*q,.020).buffer(.0195,20),1,1.15) for q in (.036,.066,.096)]),0,.088))
    for k,(y,n,w,c) in enumerate(((.135,4,.030,3),(.175,5,.030,1),(.215,6,.031,2),(.255,7,.031,1),(.290,6,.034,2))): out.append((unary_union([petal((i-(n-1)/2)*.040,y+.03,-math.pi/2,-.02,.062,w*.72) for i in range(n)]),c,.082+.008*k))
    out+=[(locks(0,.408,.05,.172,18,0,360,.027),3,.118),(locks(0,.408,.05,.146,16,11,371,.026),2,.130),(locks(0,.408,.04,.118,14,0,360,.024),1,.142)]
    for x in (-1,1): out.append((Point(x*.070,.482).buffer(.024,24),0,.146)); out.append((Point(x*.070,.482).buffer(.011,24),3,.158))
    out.append((smoothpoly([(-.060,.470),(-.076,.425),(-.064,.372),(-.036,.330),(.036,.330),(.064,.372),(.076,.425),(.060,.470),(.024,.492),(-.024,.492)],2),0,.158))
    out.append((smoothpoly([(-.036,.352),(-.026,.330),(.026,.330),(.036,.352),(.018,.362),(-.018,.362)],2),9,.168)); out.append((smoothpoly([(-.016,.334),(.016,.334),(.013,.346),(-.013,.346)],2),8,.172))
    for x in (-1,1):
        out.append((Point(x*.0205,.376).buffer(.0235,24),1,.172)); out.append((aff.rotate(aff.scale(Point(x*.036,.424).buffer(.0125,20),1.25,.72),x*14),9,.168)); out.append((aff.rotate(box(x*.036-.021,.440,x*.036+.021,.449),x*16),2,.172))
    out.append((smoothpoly([(-.022,.404),(.022,.404),(.010,.386),(0,.380),(-.010,.386)],1),9,.182)); out.append((Polygon([(-.010,.404),(.010,.404),(.014,.452),(-.014,.452)]),0,.166))
    return out
def wheel(r,n,rim=.16,hub=.17,w=.030):
    o=Point(0,0).buffer(r,96); g=o.difference(Point(0,0).buffer(r*(1-rim),96)); sp=[aff.rotate(Polygon([(r*hub*.8,-r*w*.8),(r*.52,-r*w*.45),(r*(1-rim*.5),-r*w),(r*(1-rim*.5),r*w),(r*.52,r*w*.45),(r*hub*.8,r*w*.8)]),i*360/n,origin=(0,0)) for i in range(n)]; return unary_union([g,Point(0,0).buffer(r*hub,48)]+sp).difference(Point(0,0).buffer(r*hub*.35,24))
class RoofFlag:
    """The tricolour, flying from the roof."""
    sp=4; T=0
    def __init__(s,rot,x=.82,y=.62,h=.74,w=.50):
        s.rot,s.x,s.y,s.hh=rot,x,y,h; s.f=spreadA.flagmesh(w,w*2/3); s.w=w; s.p=lathe([(.011,0),(.009,1.)],plain('#e9e3d2',.4),12,name='mast'); s.k=lathe([(.0,0),(.020,.012),(.020,.024),(.0,.036)],foil('#d9a23c',.3),16,name='knob'); s.o=[s.f,s.p,s.k]
    def update(s,M,aL,aR):
        ph=(aL-aR)/math.pi; F=pages(M,aL,aR)[1]; T=s.T; h=s.rot.lift(T,ph,s.y); z=.085+h*HC+.26*min(h,1); k=max(back(clamp((T-6.90)/.26),.5)*ss(.6,.98,ph),.002); B=F@Matrix.Translation((s.x,Y0+s.y,z)); s.p.matrix_world=B@Matrix.Diagonal((1,1,s.hh*k,1)); s.k.matrix_world=B@Matrix.Translation((0,0,s.hh*k)); spreadA.flagwave(s.f,T*8,.05); g=max(back(clamp((T-7.00)/.24),.6)*ss(.7,.98,ph),.002); s.f.matrix_world=B@Matrix.Translation((.010,0,s.hh*k-s.w*2/3-.01))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Scale(g,4)
class Pillar:
    """Grows out of the fold: shaft first, then the bell, the drum, the lions, and last the wheel, which keeps turning."""
    sp=4; T=0; HS=1.12
    def __init__(s):
        st=[P(c,.05) for c in SD]; gold=foil('#d9a23c',.28); ink=P(DK,.0); tong=P('#8a3526',.0); s.o=[]; s.sh=lathe([(.150,0),(.150,.03),(.128,.05),(.122,.06),(.104,1.),],st[1],64,name='shaft')
        s.neck=lathe([(.104,0),(.116,.012),(.116,.030),(.106,.040)],st[0],48,name='neck')
        s.bell=lathe([(.110,.0),(.170,.006),(.204,.030),(.206,.056),(.186,.092),(.164,.132),(.146,.175),(.132,.215),(.128,.236),(.150,.246),(.150,.262)],st[1],160,flute=lambda z,a:1+(.055*abs(math.cos(8*a))**.6-.03)*(1 if .02<z<.225 else 0),name='bell')
        s.drum=lathe([(.176,0),(.190,.010),(.190,.022),(.180,.030),(.180,.112),(.190,.120),(.190,.134),(.176,.142)],st[0],96,name='drum')
        # wheel and animals carved round the drum, bent to its curve
        s.rel=[]; hs=Polygon([(-.055,.036),(-.048,.046),(-.036,.044),(-.010,.040),(.010,.044),(.022,.058),(.030,.070),(.034,.066),(.046,.054),(.043,.049),(.032,.052),(.028,.040),(.026,.030),(.040,.020),(.046,.008),(.041,.006),(.034,.016),(.018,.024),(-.014,.022),(-.030,.024),(-.040,.012),(-.036,.002),(-.041,.0),(-.047,.012),(-.040,.028),(-.046,.034)]).buffer(.0016)
        bl=Polygon([(-.052,.044),(-.053,.014),(-.049,.014),(-.046,.034),(-.038,.024),(-.036,.0),(-.028,.0),(-.026,.022),(.016,.020),(.018,.0),(.026,.0),(.026,.026),(.034,.034),(.046,.034),(.048,.042),(.036,.050),(.036,.060),(.032,.062),(.028,.052),(.016,.050),(.004,.058),(-.010,.047),(-.044,.047)]).buffer(.0016)
        for g,a in ((wheel(.036,16,.2,.22,.05),-90),(aff.scale(hs,-1,1,origin=(0,0)),-128),(bl,-52),(wheel(.036,16,.2,.22,.05),-8),(wheel(.036,16,.2,.22,.05),-172)):
            o=card(g,st[3],.008,'rel',.0016); v=np.empty(len(o.data.vertices)*3); o.data.vertices.foreach_get('co',v); v=v.reshape(-1,3); off=.071 if g.bounds[1]<-.01 else .038; t=math.radians(a)+v[:,0]/.18; r=.1875+v[:,2]; o.data.vertices.foreach_set('co',np.stack([r*np.cos(t),r*np.sin(t),v[:,1]+off],1).ravel()); o.data.update(); s.rel.append(o)
        s.li=[]
        for g,c,d in capital_layers():
            if g.is_empty: continue
            s.li.append((card(g,ink if c==9 else tong if c==8 else st[c],.016,'lion',.0026),d))
        s.wh=[card(wheel(.235,24,.15,.135,.022),gold,.026,'dharma',.004)]; s.post=lathe([(.020,0),(.016,.06)],gold,16)
        s.o=[s.sh,s.neck,s.bell,s.drum,s.post]+s.rel+[o for o,_ in s.li]+s.wh
    def update(s,M,aL,aR):
        ph=(aL-aR)/math.pi; T=s.T; f=ss(.50,.99,ph); e=lambda a,b,k=.7:max(back(clamp((T-a)/b),k),0.)*f; u=max(e(6.66,.36,.35),.002); B=M@Matrix.Translation((0,Y0,.02)); turn=Matrix.Rotation(math.radians(-150*(1-eo(clamp((T-6.66)/.42),2.6))),4,'Z')
        s.sh.matrix_world=B@turn@Matrix.Diagonal((lerp(.6,1,u),lerp(.6,1,u),s.HS*u,1)); z=s.HS*u
        k=max(e(6.78,.26),.002); s.neck.matrix_world=B@turn@Matrix.Translation((0,0,z-.01))@Matrix.Scale(k,4); s.bell.matrix_world=B@turn@Matrix.Translation((0,0,z+.026*k))@Matrix.Scale(k,4); z+=.288*k
        k=max(e(6.84,.24),.002); D=B@Matrix.Rotation(math.radians(-120*(1-eo(clamp((T-6.84)/.34),2.6))),4,'Z')@Matrix.Translation((0,0,z))@Matrix.Scale(k,4); s.drum.matrix_world=D
        for o in s.rel: o.matrix_world=D
        z+=.140*k
        for o,d in s.li:
            q=max(back(clamp((T-(6.90+.16*(d+.06)))/.24),1.1),0.)*f; q=max(q,.002); o.matrix_world=B@Matrix.Translation((0,-d,z))@Matrix.Rotation(math.radians(90-78*(1-min(q,1))),4,'X')@Matrix.Diagonal((lerp(.5,1,min(q,1)),q,1,1))
        k=max(e(7.04,.26,1.2),.002); z+=.485*max(back(clamp((T-6.92)/.26),.6),0.)*f; s.post.matrix_world=B@Matrix.Translation((0,0,z))@Matrix.Scale(k,4)
        for o in s.wh: o.matrix_world=B@Matrix.Translation((0,.0,z+(.050+.235)*k))@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Rotation(T*2.2,4,'Z')@Matrix.Scale(k,4)
def place(F,x,y,yaw=0.,tilt=0.,z=.0): return F@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(yaw),4,'Z')@Matrix.Rotation(math.radians(tilt),4,'X')
class Preamble:
    """The Constitution, open at its first words."""
    sp=4; T=0
    def __init__(s,x=1.62,y=.66,w=.50,h=.673):
        s.x,s.y,s.w,s.h=x,y,w,h; lea=plain('#3a1510',.45,spec=.45); pg=P('#efe3c8',.05); gold=foil('#d9a23c',.3); s.o=[]; s.p={}
        for sd,im in ((-1,'conL.png'),(1,'conR.png')):
            b=rbox(w+.03,h+.05,.022,.006,lea,'board',seg=2,loc=(sd*(w+.03)/2,0,.011)); r=rbox(w,h,.040,.006,pg,'block',seg=2,loc=(sd*w/2,0,.042)); n=16; v=[];f=[];uv=[]
            for i in range(n+1):
                t=i/n; zz=.064+.030*math.sin(math.pi*min(1.,t*1.25))**1.*(1-t)*1.5
                for yy in (-h/2,h/2): v.append((sd*w*t,yy,zz)); uv.append((t if sd>0 else 1-t,0. if yy<0 else 1.))
            for i in range(n): q=(i*2,i*2+2,i*2+3,i*2+1); f.append(q if sd>0 else q[::-1])
            m=printed(os.path.join(TEX,im)); o=mesh(v,f,m,'leafc',uv) ; smooth(o,60); s.p[sd]=[b,r,o]; s.o+=[b,r,o]
        s.tab=card(Polygon([(-.012,-h/2-.13),(.012,-h/2-.13),(.012,h/2),(-.012,h/2)]),P('#c0392b',.1),.003,'marker',.0008); s.o.append(s.tab)
    def update(s,M,aL,aR):
        ph=(aL-aR)/math.pi; F=pages(M,aL,aR)[1]; T=s.T; up=ss(.45,.98,ph)*eo(clamp((T-6.62)/.30),2.); op=back(clamp((T-6.80)/.34),.5)*ss(.4,.9,ph); B=place(F,s.x-.12,s.y,-13,40*up,.012+.24*up)
        for sd in (-1,1):
            a=lerp(168,7,clamp(op,0,1.08)) if sd<0 else 7*clamp(op); R=Matrix.Rotation(math.radians(a if sd<0 else -a),4,'Y')
            for o in s.p[sd]: o.matrix_world=B@R@Matrix.Scale(max(.02,ss(.18,.45,ph)),4)
        s.tab.matrix_world=B@Matrix.Translation((0,0,.066))@Matrix.Scale(max(.02,ss(.18,.45,ph)*clamp(op)),4)
class Ballot:
    sp=4; T=0
    def __init__(s,x=-1.70,y=.82):
        s.x,s.y=x,y; g=plain('#5b6b45',.42,.25,spec=.5); d=plain('#2a3320',.6); st=plain('#aeb4ad',.35,.8); lab=printed(os.path.join(TEX,'vote.png')); w,dp,h=.46,.34,.46; s.h=h
        body=rbox(w,dp,h,.018,g,'bbox',seg=3,loc=(0,0,h/2)); lid=rbox(w+.026,dp+.026,.045,.012,g,'blid',seg=3,loc=(0,0,h+.012)); slot=rbox(.25,.026,.008,.002,d,'slot',seg=1,loc=(0,0,h+.037)); l=mesh([(-.17,-dp/2-.0015,.10),(.17,-dp/2-.0015,.10),(.17,-dp/2-.0015,.36),(-.17,-dp/2-.0015,.36)],[(0,1,2,3)],lab,'vlab',[(0,0),(1,0),(1,1),(0,1)]); hasp=rbox(.05,.016,.07,.004,st,'hasp',seg=2,loc=(0,-dp/2-.016,h-.005))
        s.b=[body,lid,slot,l,hasp]; s.slip=card(box(-.105,0,.105,.30),P('#fbf8f0',.15),.006,'slip',.001); s.mark=card(unary_union([Point(0,.20).buffer(.036,32).difference(Point(0,.20).buffer(.026,32)),aff.rotate(box(-.004,.178,.004,.222),45,origin=(0,.20)),aff.rotate(box(-.004,.178,.004,.222),-45,origin=(0,.20))]),P('#4b2a86',.0),.008,'mark',.0008); s.o=s.b+[s.slip,s.mark]
    def update(s,M,aL,aR):
        ph=(aL-aR)/math.pi; F=pages(M,aL,aR)[-1]; T=s.T; k=max(back(clamp((T-6.64)/.30),.8)*ss(.45,.95,ph),.002); B=place(F,s.x,s.y,17,0)@Matrix.Diagonal((lerp(.3,1,min(k,1)),lerp(.3,1,min(k,1)),k,1))
        for o in s.b: o.matrix_world=B
        t=clamp((T-7.00)/.42); on=T>7.0 and ph>.9; z=lerp(1.05,s.h-.215,eio(t,2.4)); sw=.5*(1-ss(0,.7,t))
        for o in (s.slip,s.mark): o.matrix_world=(B@Matrix.Translation((sw*.35,0,z))@Matrix.Rotation(sw*.8,4,'Y')@Matrix.Rotation(math.radians(90),4,'X')@Matrix.Scale(ss(0,.18,t),4)) if on else Matrix.Translation((0,0,-50))
class File:
    """The buff government file the drafts come out of."""
    sp=4; T=0
    def __init__(s,x=-.98,y=.34,w=.42):
        s.x,s.y,s.w=x,y,w; h=w*1.38; s.h=h; buff=P('#c99a5b',.06); m=printed(os.path.join(TEX,'file.png')); ins=P('#f7f2e4',.1); s.back=rbox(w,h,.008,.002,buff,'fb',seg=1); s.stack=rbox(w*.94,h*.94,.020,.002,ins,'fs',seg=1); s.front=rbox(w,h,.008,.002,buff,'ff',seg=1); s.pr=mesh([(-w/2,-h/2,.0046),(w/2,-h/2,.0046),(w/2,h/2,.0046),(-w/2,h/2,.0046)],[(0,1,2,3)],m,'fp',[(0,0),(1,0),(1,1),(0,1)]); s.o=[s.back,s.stack,s.front,s.pr]
    def update(s,M,aL,aR):
        ph=(aL-aR)/math.pi; F=pages(M,aL,aR)[-1]; g=max(ss(.25,.6,ph),.02); B=place(F,s.x,s.y,14,0,.008)@Matrix.Scale(g,4); op=back(clamp((s.T-6.78)/.30),.6)*ss(.5,.95,ph); s.back.matrix_world=B; s.stack.matrix_world=B@Matrix.Translation((0,0,.014)); H=B@Matrix.Translation((0,s.h/2,.030))@Matrix.Rotation(math.radians(-150*op),4,'X')@Matrix.Translation((0,-s.h/2,0)); s.front.matrix_world=H; s.pr.matrix_world=H
def R(bk,items,free):
    bk.print_page(4,-1,'rL.png'); bk.print_page(5,1,'rR.png'); rot=Rotunda(); items+=[rot,RoofFlag(rot),Pillar(),Preamble(),Ballot(),File()]
    # red tape: leaves the file, climbs round the pillar and runs off past the reader
    hx=[(-.98,.34,.05),(-1.10,.26,.40),(-1.42,.62,.86)]; n=11
    for i in range(n): a=math.radians(212+i*54); r=lerp(.86,.44,i/(n-1)); hx.append((r*math.cos(a),Y0+r*math.sin(a),lerp(.98,1.30,i/(n-1))))
    hx+=[(1.25,1.10,1.52),(1.95,.10,1.74),(2.45,-1.6,1.86),(3.1,-3.8,1.9)]; path=catmull(hx); rib=ribbon_mesh(P('#c4302b',.28),240)
    class Tape:
        def __init__(q): q.r=rib
        def update(q,T):
            s1=.985*ss(6.84,7.42,T)**.9; s0=lerp(0,1.0,ss(7.44,7.80,T)); q.r.hide_render=not(s1>.02 and s0<.97)
            if not q.r.hide_render: ribbon_set(q.r,path,min(s0,s1-.012),max(s1,.014),.085,lambda s:.35*math.sin(s*9),.004,.10,1.3+T*2)
    free.append(Tape())
    rnd=random.Random(8); names=['pap0','pap1','pap2','pap3']; bk_=P('#f4efe4',.2)
    spots=[(-.98,.95,2.12),(1.70,1.0,2.36),(-1.62,1.10,1.62),(2.36,1.0,1.66),(-1.72,1.35,2.36),(1.02,1.95,2.70),(-.86,1.95,2.62),(2.56,1.15,2.34),(-2.34,.95,2.02)]
    for k,(sx,sy,sz) in enumerate(spots):
        o=sheet(.44,.62,paper('#ffffff',.22,img=names[(k*3+k//4)%4]+'.png',var=.02),12,16,'pap',None,.0035); sg=1 if k%2 else -1; ph=rnd.uniform(0,6.28); lag=.026*k; ex=1 if sx>0 else -1
        mid_=[(-1.02,.36,.44),(-.55,.45,1.02),(.35,.62,1.30)] if sx>0 else [(-1.10,.34,.50),(-1.22,.55,1.05)]
        pts=[(-.98,.34,.05)]+mid_+[(sx*.82,sy-.10,lerp(1.2,sz,.72)),(sx,sy,sz),(sx*1.35+ex*.5,sy-2.2,sz+.30),(ex*2.9,-4.6,sz+.55)]; hold=(len(mid_)+2)/(len(pts)-1); pa=catmull(pts)
        def fn(T,o=o,pa=pa,ph=ph,sg=sg,lag=lag,k=k,hold=hold):
            t=(T-6.88-lag)/.50
            if t<=0: return Matrix.Identity(4),False
            s=lerp(0,hold,eo(clamp(t),1.9))+.02*max(0,min(T,7.5)-6.88-lag-.40)+lerp(0,1.02-hold,ss(7.46+.010*k,7.86+.010*k,T)**1.4)
            if s>=1.: return Matrix.Identity(4),False
            c=pa(s); curl(o,(1.0+.6*math.sin(ph))*sg,ph,0.,.05,ph+T*6); g=ss(0,.22,t); tilt=lerp(8,72,ss(.05,.5,t)); return Matrix.Translation(c)@Matrix.Rotation(.5*math.sin(ph+T*2.3)+(1-g)*1.2*sg,4,'Z')@Matrix.Rotation(math.radians(tilt)+.24*math.sin(ph*2+T*3.1),4,'X')@Matrix.Rotation(.34*math.cos(ph+T*2.6),4,'Y')@Matrix.Scale(lerp(.25,1.,g),4),True
        free.append(Free(o,fn))
