"""Turn the black paper portraits into vectors: one outline and the white knife cuts inside it. -> faces/<name>.json  {o:[[x,y]..], c:[[[x,y]..]..], w, h}"""
import sys, json, numpy as np
from PIL import Image
from scipy import ndimage as nd
from skimage.measure import find_contours, approximate_polygon
S='work/faces/'
def area(p): x,y=p[:,0],p[:,1]; return .5*np.sum(x*np.roll(y,-1)-y*np.roll(x,-1))
def trace(n,sig=1.1,mincut=26):
    im=np.asarray(Image.open(S+n+'.png').convert('L'),float)/255; ink=1-im; k=2; ink=nd.zoom(ink,k,order=1); ink=nd.gaussian_filter(ink,sig*k/2)
    solid=ink>.5; lab,m=nd.label(solid); sz=nd.sum(solid,lab,range(1,m+1)); main=lab==(1+int(np.argmax(sz))); keep=nd.binary_dilation(main,iterations=3); f=np.where(keep,ink,0.)
    P=np.pad(f,2); C=[c[:,::-1]/k-2/k for c in find_contours(P,.5)]; C.sort(key=lambda c:-abs(area(c))); out=C[0]; o=approximate_polygon(out,.55); cuts=[]
    for c in C[1:]:
        a=abs(area(c)); 
        if a<mincut: continue
        q=approximate_polygon(c,.42)
        if len(q)>=4: cuts.append(q)
    return o,cuts,im.shape
if __name__=='__main__':
    for n in sys.argv[1:]:
        o,c,(h,w)=trace(n); json.dump(dict(w=w,h=h,o=[[round(float(x),1),round(float(y),1)] for x,y in o],c=[[[round(float(x),1),round(float(y),1)] for x,y in q] for q in c]),open(S+n+'.json','w')); print(n,'outline',len(o),'cuts',len(c),'points',sum(len(q) for q in c), 'box',o.min(0).round(),o.max(0).round())
