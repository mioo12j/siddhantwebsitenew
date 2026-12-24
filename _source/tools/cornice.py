"""One strip of summit snow whose lower edge is torn as well: a drift on top, its underside below, met along a facet line."""
import random
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
S='work/frames/gpf/'; J='site/book 1/assets/journey/'
top=Image.open(S+'drift0.png').convert('RGBA'); und=Image.open(S+'drift1.png').convert('RGBA').transpose(Image.FLIP_TOP_BOTTOM).resize((top.width,int(top.width*259/Image.open(S+'drift1.png').width*1.05)))
W,h0,h1=top.width,top.height,und.height; lap=int(h0*.40); H=h0+h1-lap
r,g,b,a=und.split(); k=Image.linear_gradient('L').resize((W,h1)); sh=Image.merge('RGB',[c.point(lambda v:int(v*.86)) for c in (r,g,b)]); dk=Image.merge('RGB',[c.point(lambda v:int(v*.60)) for c in (r,g,b)]); und=Image.composite(dk,sh,k); und.putalpha(a)
out=Image.new('RGBA',(W,H),(0,0,0,0)); out.alpha_composite(und,(0,H-h1))
random.seed(5); n=26; y0=h0-lap*.55; pts=[(W*i/n,y0+random.uniform(-1,1)*lap*.40) for i in range(n+1)]; pts[-1]=(W,pts[0][1])
m=Image.new('L',(W*2,h0*2),0); ImageDraw.Draw(m).polygon([(0,0)]+[(x*2,min(y,h0-1)*2) for x,y in pts][:0]+[(W*2,0)]+[(x*2,y*2) for x,y in reversed(pts)],fill=255); m=m.resize((W,h0),Image.LANCZOS)
t=top.copy(); t.putalpha(Image.composite(top.getchannel('A'),Image.new('L',(W,h0),0),m)); out.alpha_composite(t,(0,0))
out.save('work/frames/gpf/cornice.png'); print(out.size)
