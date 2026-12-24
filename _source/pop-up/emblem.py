"""The Inspire Talent Hub emblem as a standing sculpture of card and gold foil. Local space: x right, y up, z towards the reader, height 1, foot at the origin."""
from lib import *
E_=json.load(open(os.path.join(HERE,'emblem.json')))
def shapes():
    s={}
    for o in E_:
        g=Polygon(o['pts']).buffer(0); b=g.bounds
        if o['n']=='head': g=Point((b[0]+b[2])/2,(b[1]+b[3])/2).buffer((b[2]-b[0]+b[3]-b[1])/4,48)
        if o['n']=='star':
            cx=(b[0]+b[2])/2; R=(b[3]-b[1])/(1+math.cos(math.pi/5)); cy=b[3]-R; g=Polygon([((R if k%2==0 else R*.40)*math.sin(k*math.pi/5)+cx,(R if k%2==0 else R*.40)*math.cos(k*math.pi/5)+cy) for k in range(10)])
        s[o['n']]=(g,o['col'])
    return s
Z=dict(arcL=-.050,pillar0=.0,pillar1=.0,pillar2=.0,glint=.035,arcR=.030,figure=.085,head=.105,star=.085,spark=.05)
class Emblem:
    def __init__(s,scale=1.,th=.040,navy='#123a6b',gold='#eab13c',edge=None):
        s.k=scale; nv=paper(navy,.02,var=.04); nv2=paper('#0d2c55',.02,var=.04); gd=foil(gold,.27); gd2=foil('#c98a22',.34); s.p={}
        for n,(g,c) in shapes().items():
            q=aff.scale(g,scale,scale,origin=(0,0)); t=th*scale*(1.25 if n in('figure','head','star') else 1.); a=card(q,gd if c=='gold' else nv,t*.36,n,.0035*scale); b=card(q.buffer(-.0045*scale) if n not in ('glint','spark') else q,gd2 if c=='gold' else nv2,t*.64,n+'b',.002*scale); bb=q.bounds; ob=[(a,t*.32),(b,-t*.18)]
            if edge: ob.append((card(q.buffer(.021*scale,12),paper(edge,.0,var=.03),t*.45,n+'e',.002*scale),-t*.62))
            s.p[n]=dict(o=ob,c=V(((bb[0]+bb[2])/2,(bb[1]+bb[3])/2,0)),b=bb)
        s.o=[a for v in s.p.values() for a,_ in v['o']]
    def place(s,M,t,time=0.):
        """t: 0 flat and hidden .. 1 complete. The column rises, the ring closes, the figure jumps, the star lights."""
        k=s.k
        for n,v in s.p.items():
            c=v['c']; m=Matrix.Translation((0,0,Z[n]*k)); vis=True
            if n.startswith('pillar'): g=back(clamp((t-.02-.05*('pillar2','pillar1','pillar0').index(n))/.32),1.2); vis=t>.02; m=m@Matrix.Diagonal((lerp(.5,1,clamp(g)),max(g,.01),1,1))
            elif n=='arcL': g=eo(clamp((t-.20)/.36)); vis=g>.01; cc=V((0,.42*k,0)); m=m@Matrix.Translation(cc)@Matrix.Rotation(math.radians(-128*(1-g)),4,'Z')@Matrix.Scale(lerp(.55,1,g),4)@Matrix.Translation(-cc)
            elif n=='arcR': g=eo(clamp((t-.30)/.36)); vis=g>.01; cc=V((0,.42*k,0)); m=m@Matrix.Translation(cc)@Matrix.Rotation(math.radians(-128*(1-g)),4,'Z')@Matrix.Scale(lerp(.55,1,g),4)@Matrix.Translation(-cc)
            elif n in ('figure','head'):
                u=clamp((t-.44)/.34); g=eo(u,2.4); vis=t>.44; ft=V((-.20*k,.0,0)); hop=.10*k*math.sin(math.pi*u); m=m@Matrix.Translation((-.24*k*(1-g),-.40*k*(1-g)+hop,.10*k*math.sin(math.pi*u)))@Matrix.Translation(ft)@Matrix.Rotation(math.radians(46*(1-g)-5*math.sin(math.pi*u)),4,'Z')@Matrix.Scale(lerp(.35,1,clamp(u*2.2)),4)@Matrix.Translation(-ft)
            else:
                t0=dict(star=.72,glint=.62,spark=.80)[n]; u=clamp((t-t0)/.22); g=back(u,2.6); vis=u>.01; m=m@Matrix.Translation(c)@Matrix.Rotation((1-eo(u))*-3.4+(.0 if n=='star' else .10*math.sin(time*5+c.x*9)),4,'Y')@Matrix.Scale(max(g,.01)*(1+(.05*math.sin(time*7+c.x*20) if u>=1 else 0)),4)@Matrix.Translation(-c)
            for o,dz in v['o']: o.matrix_world=M@m@Matrix.Translation((0,0,dz)); o.hide_render=not vis
