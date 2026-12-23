import numpy as np
from PIL import Image, ImageDraw
rng=np.random.default_rng(7); n=384
fy,fx=np.meshgrid(np.fft.fftfreq(n)*n,np.fft.fftfreq(n)*n,indexing='ij'); r=np.hypot(fx,fy)
def noise(lo,hi,sd):
    a=rng.standard_normal((n,n)); F=np.fft.fft2(a)*np.exp(-((r-lo)/hi)**2); b=np.fft.ifft2(F).real; return b/b.std()*sd
g=noise(0,9,.9)+noise(60,45,1.5)+noise(150,60,1.7)
# fibres that wrap round the edges
im=Image.new('L',(n*3,n*3),0); d=ImageDraw.Draw(im)
for _ in range(230):
    x,y=rng.uniform(0,n,2); a=rng.uniform(0,np.pi*2); L=rng.uniform(8,34); c=rng.uniform(-.05,.05); pts=[]
    for k in range(int(L)): pts.append((x,y)); x+=np.cos(a); y+=np.sin(a); a+=c
    v=int(rng.uniform(50,130))
    for ox in range(3):
        for oy in range(3): d.line([(p[0]+ox*n,p[1]+oy*n) for p in pts],fill=v,width=1)
fb=np.asarray(im.crop((n,n,2*n,2*n)),float)/255
o=250+g*1.7-fb*11; o=np.clip(o,0,255).astype('uint8'); Image.fromarray(o).convert('RGB').save('/home/user/siddhantwebsitenew/assets/grain.webp',quality=52,method=6)
import os; print(os.path.getsize('/home/user/siddhantwebsitenew/assets/grain.webp'),o.min(),o.max(),o.mean())
