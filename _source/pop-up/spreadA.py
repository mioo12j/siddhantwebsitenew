from book import *
def build(bk,items):
    P=lambda c,t=.16:paper(c,t)
    white='#f6f1e6'
    # back: a pale sun and high cloud
    items.append(VFold(0,Point(-.34,1.62).buffer(.44,64),foil('#e3b04b',.34),2.52,82,1,.010))
    far,fx=mountain(2.05,1.72,5,.56,8,((.55,1.,.62),(-.62,.72,.55),(1.35,.55,.5),(-1.5,.42,.5)))
    items.append(VFold(0,far,P('#c9d9de'),2.36,82,1)); sn=snow(far,fx,.50,9); items.append(VFold(0,sn,P(white,.1),2.36,82,1,off=.024))
    c1=unary_union([aff.translate(cloud(1.25,.42,3),-1.35,.95),aff.translate(cloud(.95,.32,8),1.42,1.22)]); items.append(VFold(0,c1,P(white,.24),2.24,82,1,lift=0))
    mid,mx=mountain(2.1,1.18,21,.55,8,((-.78,1.,.5),(.42,.62,.42),(1.5,.72,.5),(-1.75,.6,.5))); midv=VFold(0,mid,P('#6f93a3'),2.10,81,1); items.append(midv); items.append(VFold(0,snow(mid,mx,.62,4,.2),P('#eef1ec',.1),2.10,81,1,off=.022))
    hill,_=mountain(2.12,.66,33,.5,8,((-1.35,1.,.5),(.95,.86,.55),(-.2,.45,.5))); items.append(VFold(0,hill,P('#2c4f55'),1.86,81,1))
    # sea: five cut layers, each with its foam line
    sea=[(1.58,.40,.13,.62,'#8fc3cf',2),(1.34,.34,.13,.56,'#4e9bb4',7),(1.10,.28,.14,.60,'#23749a',11),(.86,.21,.14,.54,'#15527b',17),(.62,.13,.13,.58,'#0f3a5e',23)]
    for i,(y,h,a,per,col,sd) in enumerate(sea):
        w=2.13-.02*i; g=wave(w,h,a,per,sd*.7,sd); foam=unary_union([g.intersection(aff.translate(g,0,-.034)).buffer(0),g]); 
        items.append(VFold(0,aff.translate(g,0,.030),P(white,.12),y+.012,80,1,.008,off=.0)); items.append(VFold(0,g,P(col),y,80,1,.012))
    def flap(gs,cols,side,x,y,**k):
        obs=[]
        for i,(g,c) in enumerate(zip(gs,cols)):
            o=card(g,c if hasattr(c,'name') else P(c,.05),.012,'ship'); o['dz']=i*.03; obs.append(o)
        f=Flap(0,obs,side,x,y,**k); items.append(f); return f
    flap(destroyer(1.42),('#5b6872','#8e9aa3','#c3cacd'),1,1.12,1.22,z=.20,t0=.2)
    flap(carrier(1.10),('#6d7a84','#97a3ab','#c9d0d2'),-1,1.14,1.46,z=.27,t0=.2)
    flap([g for g in dhow(.62)],('#7a4326','#5a3220','#f0dfc0','#e4761f'),-1,.96,.98,z=.15,t0=.3)
    # the flag, planted on the ridge so it folds away with the mountain
    pole=card(box(-.011,-.06,.011,.98),plain('#e9dcc0',.4),.018,'pole'); fl=flagmesh(.56,.373); items.append(FlagOn(midv,pole,fl,.98,.46,float(np.interp(.46,*mx))-.03))
    return items
def flagmesh(w,h,nx=36,ny=20):
    m=paper('#ffffff',.22,img='flag.png',var=.02); v=[];uv=[];f=[]
    for j in range(ny+1):
        for i in range(nx+1): u,t=i/nx,j/ny; v.append((u*w,t*h,0)); uv.append((u,t))
    for j in range(ny):
        for i in range(nx): a=j*(nx+1)+i; f.append((a,a+1,a+nx+2,a+nx+1))
    o=mesh(v,f,m,'flag',uv); [setattr(p,'use_smooth',True) for p in o.data.polygons]; md=o.modifiers.new('s','SOLIDIFY'); md.thickness=.004; o['w']=w; o['h']=h; o['base']=[c for q in v for c in q]; return o
def flagwave(o,ph,amp=.05):
    b=np.array(o['base']).reshape(-1,3); u=b[:,0]/o['w']; b[:,2]=amp*np.sin(u*7.2-ph+b[:,1]*1.6)*u**.8; b[:,1]+=-.030*np.sin(u*4.2-ph*.8)*u-.02*u*u; b[:,0]*=.965; o.data.vertices.foreach_set('co',b.ravel().astype('f')); o.data.update()
class FlagOn:
    def __init__(s,layer,pole,o,top,x,y): s.l=layer; s.o=[pole,o]; s.top=top; s.x,s.y=x,y; s.sp=layer.sp
    def update(s,M,aL,aR):
        m=[ob for ob,sd in s.l.o if sd>0][0].matrix_world@Matrix.Translation((s.x,s.y,.035)); k=max(ss(.30,.92,(aL-aR)/math.pi),.02); pole,o=s.o; pole.matrix_world=m@Matrix.Diagonal((1,k,1,1)); o.matrix_world=m@Matrix.Translation((.012,(s.top-o['h']-.02)*k,0))@Matrix.Diagonal((k,k,k,1)); flagwave(o,getattr(s,'ph',0.))
