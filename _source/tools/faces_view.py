"""faces_view.py out.jpg cell name…  how the traced faces look, red and navy on paper"""
import sys,json
from PIL import Image,ImageDraw
S='work/faces/'; out,c=sys.argv[1],int(sys.argv[2]); N=sys.argv[3:]; k=3; W=c*len(N); H=int(c*4/3); im=Image.new('RGB',(W*k,H*k),'#f3f1ec'); d=ImageDraw.Draw(im)
for i,n in enumerate(N):
    j=json.load(open(S+n+'.json')); s=c*k/j['w']; f=lambda q:[(i*c*k+x*s,y*s) for x,y in q]; d.polygon(f(j['o']),fill='#a81f1b' if i%2==0 else '#143c6e'); [d.polygon(f(q),fill='#f3f1ec') for q in j['c']]
im.resize((W,H),Image.LANCZOS).save(out,quality=90); print(W,H)
