"""All twelve faces in one small file: noses at 0,0, looking towards -x... the page mirrors the left side.  -> assets/field/faces.json
Every outline is sampled between the same landmarks (front corner, chin, nose, brow, crown, nape, back corner) so one can turn into another."""
import json, os, sys, numpy as np
S='work/'; OUT='site/assets/field/faces.json'
# landmarks in picture pixels; d: +1 looks right, -1 looks left; f: height of the face from brow to under the chin
L={'kant':dict(d=1,f=298,p=[(681,997),(664,655),(723,537),(679,395),(405,156),(176,805),(120,998)]),
   'bentham':dict(d=-1,f=284,p=[(115,1047),(221,600),(183,470),(206,350),(390,112),(690,680),(786,1047)]),
   'chanakya':dict(d=1,f=272,p=[(758,1059),(667,670),(713,552),(682,430),(470,232),(335,610),(73,1060)]),
   'machiavelli':dict(d=-1,f=300,p=[(140,1051),(224,625),(149,490),(201,352),(437,135),(553,565),(771,1053)]),
   'suntzu':dict(d=1,f=250,p=[(810,1090),(627,740),(647,515),(633,403),(330,142),(345,575),(55,1090)])}
if os.path.exists(S+'faces/marks.json'): L.update(json.load(open(S+'faces/marks.json')))
ORDER=[('kant','bentham'),('chanakya','machiavelli'),('suntzu','clausewitz'),('nietzsche','stockdale'),('aristotle','rawls'),('camus','krishna')]
STAND={'clausewitz':'machiavelli','nietzsche':'kant','stockdale':'bentham','aristotle':'suntzu','rawls':'machiavelli','camus':'chanakya','krishna':'bentham'}
SEG=[54,44,26,64,112,58]
def along(q,n):
    s=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(q,axis=0).T))]); t=np.linspace(0,s[-1],n,endpoint=False); return np.stack([np.interp(t,s,q[:,k]) for k in (0,1)],1)
def pack(n):
    m=L[n]; j=json.load(open(S+'faces/%s.json'%n)); o=np.array(j['o'],float); o=o[:-1] if np.allclose(o[0],o[-1]) else o; P=np.array(m['p'],float); ix=[int(np.argmin(((o-p)**2).sum(1))) for p in P]
    o=np.roll(o,-ix[0],0); ix=[(i-ix[0])%len(o) for i in ix]
    if ix[2]>ix[4]: o=np.roll(o[::-1],1,0); ix=[(len(o)-i)%len(o) for i in ix]
    assert ix==sorted(ix),(n,ix); nose=o[ix[2]]; k=1000/m['f']; tr=lambda q:np.stack([(q[:,0]-nose[0])*-m['d']*k,(q[:,1]-nose[1])*k],1)
    r=np.concatenate([along(o[a:b+1],c) for a,b,c in zip(ix,ix[1:],SEG)]+[o[ix[-1]:ix[-1]+1]]); f=lambda q:[int(v) for v in np.rint(tr(q)).ravel()]
    g=lambda q:[q[0],q[1]+700]+q+[q[-2],q[-1]+700]; return dict(m=g(f(r)),o=g(f(o[:ix[-1]+1])),c=[f(np.array(c)) for c in j['c']])
A=[]; 
for a,b in ORDER:
    for n in (a,b): q=n if n in L and os.path.exists(S+'faces/%s.json'%n) else STAND[n]; A.append(dict(n=n,**pack(q))); print(n,'' if q==n else '(stand-in %s)'%q,len(A[-1]['m'])//2,len(A[-1]['o'])//2,len(A[-1]['c']))
json.dump(A,open(OUT,'w'),separators=(',',':')); print(os.path.getsize(OUT)//1024,'KB')
