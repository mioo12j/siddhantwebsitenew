"""Find the shape of a real knot by pulling it tight: a rope that cannot pass through itself.  python knot.py -> knots.json"""
import numpy as np, json
def relax(P,R=1.,H=17.,n=210,it=7000):
    """The ends are held; the rope is made shorter everywhere at once until the knot will not close any further."""
    P=P.astype(float).copy(); P[:,2]*=1; L=np.linalg.norm(np.diff(P,axis=0),axis=1).mean(); n=len(P)
    P[0]=[0,0,P[0,2]]; P[-1]=[0,0,P[-1,2]]; D=2*R*1.01; best=None; m=n-1
    for k in range(it):
        # bring the ends to their place
        P[0]+=np.clip(np.array([0,0,H])-P[0],-.02,.02); P[-1]+=np.clip(np.array([0,0,-H])-P[-1],-.02,.02)
        d=P[1:]-P[:-1]; l=np.linalg.norm(d,axis=1); st=l.mean()/L
        if k%4==0 and st<1.035: L*=.9985
        for _ in range(8):
            for o in (0,1):
                d=P[1+o::2]-P[o:-1:2][:len(P[1+o::2])]; l=np.linalg.norm(d,axis=1,keepdims=True); c=d*(1-L/l)*.5; P[o:-1:2][:len(d)]+=c; P[1+o::2]-=c
        P[0,:2]=0; P[-1,:2]=0
        q=(P[:-2]+P[2:])/2-P[1:-1]; P[1:-1]+=q*.12
        gap=int(np.ceil(np.pi*R*.95/L))+1; I,J=np.triu_indices(n,k=gap)
        for _ in range(2):
            d=P[J]-P[I]; q2=(d*d).sum(1); h=q2<D*D
            if not h.any(): break
            i,j,dd=I[h],J[h],d[h]; ll=np.sqrt(q2[h]); u=dd/ll[:,None]*((D-ll)*.5)[:,None]; C=np.zeros(n); np.add.at(C,i,1); np.add.at(C,j,1); w=1/np.maximum(1,C**.6)
            np.add.at(P,i,-u*w[i][:,None]); np.add.at(P,j,u*w[j][:,None])
    d=P[J]-P[I]; print('rope',round(L*m,1),'stretch',round(st,3),'closest',round(float(np.sqrt((d*d).sum(1)).min()),3)); return P
relax.z=0
def overhand(n=170):
    # a loose overhand knot along z, from a trefoil opened at one place
    t=np.linspace(-1,1,n); a=t*np.pi*1.5
    x=4.6*np.sin(a*1.0)*np.exp(-(t/.86)**6); y=3.4*np.sin(a*2.0)*np.exp(-(t/.86)**6)
    P=np.stack([x,y,-t*3],1); return P
def trefoil(n=190):
    # trefoil knot (closed), cut open and its ends led away up and down
    u=np.linspace(0,2*np.pi,400,endpoint=False); K=np.stack([np.sin(u)+2*np.sin(2*u),np.cos(u)-2*np.cos(2*u),-np.sin(3*u)*1.2],1)*2.1
    k=np.argmax(K[:,1]); K=np.roll(K,-k,0)[6:-6]
    a,b=K[0],K[-1]; up=np.array([0,0,1.]); 
    if a[2]<b[2]: K=K[::-1]; a,b=K[0],K[-1]
    A=[a+np.array([0,1.0,0])*s*3+up*(s**2)*26 for s in np.linspace(1,0,60)[:-1]]; Bm=[b+np.array([0,1.0,0])*s*3-up*(s**2)*26 for s in np.linspace(0,1,60)[1:]]
    P=np.vstack([A,K,Bm]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=np.linspace(0,d[-1],n); return np.stack([np.interp(s,d,P[:,i]) for i in range(3)],1)
def eight(n=230):
    # figure-eight knot, the one sailors tie at the end of a line
    u=np.linspace(0,2*np.pi,500,endpoint=False); K=np.stack([(2+np.cos(2*u))*np.cos(3*u),(2+np.cos(2*u))*np.sin(3*u),np.sin(4*u)*1.15],1)*2.6
    k=np.argmax(np.hypot(K[:,0],K[:,1])); K=np.roll(K,-k,0)[5:-5]; a,b=K[0],K[-1]; o=K[0]*[1,1,0]; o/=np.linalg.norm(o); up=np.array([0,0,1.])
    if a[2]<b[2]: K=K[::-1]; a,b=K[0],K[-1]
    A=[a+o*s*3+up*(s**2)*30 for s in np.linspace(1,0,60)[:-1]]; Bm=[b+o*s*3-up*(s**2)*30 for s in np.linspace(0,1,60)[1:]]
    P=np.vstack([A,K,Bm]); d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; s=np.linspace(0,d[-1],n); return np.stack([np.interp(s,d,P[:,i]) for i in range(3)],1)
if __name__=='__main__':
    out={}
    for nm,f in (('overhand',trefoil),('eight',eight)):
        P=relax(f()); out[nm]=np.round(P-[0,0,(P[0,2]+P[-1,2])/2],4).tolist(); relax.z=-1e9
        r=np.hypot(P[:,0],P[:,1]); print(nm,'wide',round(float(np.ptp(P[:,0])),2),round(float(np.ptp(P[:,1])),2),'knot height',round(float(np.ptp(P[r>.6][:,2])) if (r>.6).any() else 0,2))
    json.dump(out,open('knots.json','w'))
    from PIL import Image,ImageDraw
    im=Image.new('RGB',(1200,900),'#123'); d=ImageDraw.Draw(im)
    for q,nm in enumerate(out):
        P=np.array(out[nm])
        for v,(ax,x0) in enumerate((((0,1),0),((1,0),1))):
            cx=150+300*(q*2+v); o=np.argsort(P[:,ax[1]])
            Q=np.vstack([np.stack([np.interp(np.linspace(0,len(P)-1,1400),np.arange(len(P)),P[:,c]) for c in range(3)],1)]); o=np.argsort(Q[:,ax[1]])
            for p,g in ((Q[i],i) for i in o): s=int(110+90*(p[ax[1]]+4)/8); s=max(40,min(255,s)); X=cx+p[ax[0]]*24; Y=450-p[2]*24; d.ellipse([X-24,Y-24,X+24,Y+24],fill=(s,int(s*.8),int(s*.5)),outline=(30,20,10) if g%28==0 else None)
    im.save('../shots/knots.png')
