"""Pieces of the Guardians journey -> book 1/assets/journey/*.webp and a smaller set for phones in journey/s/.
Takes the final render (frames/gpf) and, while that is not there yet, the small proof (frames/gp).   gale_assets.py [names…]"""
import os, sys, glob
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
S='work/'; O='site/book 1/assets/journey/'
STRIP='cornice ridge0 ridge1 ridge2 drift0 drift1 fence grove reeds0 reeds1 water0 water1 water2'.split()
FIG='sentry wade0 wade1 wade2 climb0 climb1 climb2 top0 top1 top2 dive0 dive1 rope0 rope1 rope2 writer boy boat altar chute0 chute1 mi0 mi1 mi2 mi3 cliff'.split()
OLD={'soldier':(0,1200),'bank0':(2000,0),'bank1':(2000,0),'bank2':(2000,0),'bank3':(2000,0),'bank4':(2000,0),'bank5':(2000,0),'transport':(900,0),'cloud0':(900,0),'cloud1':(900,0),'cloud2':(900,0),'cloud3':(900,0),'destroyer':(1000,0)}
def src(n):
    for d in ('gpf','gp','pieces'):
        p=S+'frames/%s/%s.png'%(d,n)
        if os.path.exists(p): return p,d
    raise SystemExit('no '+n)
def save(im,p,q,aq=86): im.save(p,quality=q,alpha_quality=aq,method=5); return os.path.getsize(p)
def one(n):
    p,d=src(n); im=Image.open(p).convert('RGBA'); w,h=im.size
    if n in STRIP: W,H=2400,round(h*2400/w); k=.66
    elif n in OLD: a,b=OLD[n]; W,H=(a,round(h*a/w)) if a else (round(w*b/h),b); k=.62
    elif n=='cliff': H=2200; W=round(w*H/h); k=.55
    else: m={'mi0':1500,'mi1':1500,'mi2':1500,'mi3':1500,'boat':1200,'altar':1300,'dive0':1100,'writer':1100}.get(n); W,H=(m,round(h*m/w)) if m else (round(w*1100/h),1100); k=.6
    a=save(im.resize((W,H),Image.LANCZOS),O+n+'.webp',82); b=save(im.resize((round(W*k),round(H*k)),Image.LANCZOS),O+'s/'+n+'.webp',78); return '%s%s %dx%d %d+%d'%(n,'' if d!='gp' else '(proof)',W,H,a//1024,b//1024),a,b
def seq(n):
    """door: a full picture, phones get the middle; fold: cut out, same frame every time"""
    p,d=src(n); im=Image.open(p).convert('RGBA'); door=n.startswith('door'); i=int(n[4:]); os.makedirs(O+n[:4],exist_ok=True); os.makedirs(O+'s/'+n[:4],exist_ok=True); f='/%04d.webp'%i
    if door:
        im=im.convert('RGB').resize((1440,900),Image.LANCZOS,box=(0,0,im.width,im.height)); a=save(im,O+n[:4]+f,74); w=600; x0=round(1440*.462-w/2); b=save(im.crop((x0,0,x0+w,900)),O+'s/'+n[:4]+f,72)
    else: a=save(im.resize((1200,893),Image.LANCZOS),O+n[:4]+f,78,80); b=save(im.resize((760,566),Image.LANCZOS),O+'s/'+n[:4]+f,72,76)
    return '%s%s %d+%d'%(n,'' if d!='gp' else '(proof)',a//1024,b//1024),a,b
def flag():
    im=Image.open(S+'pop/tex/flag.png').convert('RGB'); print('flag texture',im.size); im=im.resize((900,600),Image.LANCZOS); a=save(im,O+'flag.webp',88); im.resize((600,400),Image.LANCZOS).save(O+'s/flag.webp',quality=86,method=5); return a
if __name__=='__main__':
    A=sys.argv[1:] or STRIP+FIG+list(OLD)+['door%d'%i for i in range(20) if glob.glob(S+'frames/gp*/door%d.png'%i)]+['fold%d'%i for i in range(34) if glob.glob(S+'frames/gp*/fold%d.png'%i)]
    with ThreadPoolExecutor(3) as ex: R=list(ex.map(lambda n: seq(n) if n[:4] in('door','fold') else one(n),A))
    print('  '.join(r[0] for r in R)); print('computer %d KB, phone %d KB'%(sum(r[1] for r in R)//1024,sum(r[2] for r in R)//1024))
    if not sys.argv[1:]: flag()
