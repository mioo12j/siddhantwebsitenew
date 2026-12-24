/* The shadow theatre on the Armies page. Every puppet is a few thousand points; the page cuts them out of paper and the scroll moves them. */
(function(){
'use strict';
const S=window.SK,d=document,$=(q,r=d)=>r.querySelector(q),$$=(q,r=d)=>[...r.querySelectorAll(q)],{clamp,lerp,ss,span,hump}=S;
const stage=$('.play'),wish=$('.wish'); if(S.reduce||!window.Path2D||!window.DOMMatrix||(!stage&&!wish))return;
const tall=()=>(innerWidth<700||innerWidth<900&&innerWidth<=innerHeight*1.5),PI=Math.PI;

/* ================= outlines ================= */
const IX=new Int16Array(128); for(let c=35,i=0;c<127;c++)if(c!==92)IX[c]=i++;
/* one letter for each step between two points; metres, y down */
function read(t,u){ const p=new Path2D(),n=t.length; let x=0,y=0,i=0,up=true,x0=1e9,x1=-1e9,y0=1e9,y1=-1e9; const at=()=>IX[t.charCodeAt(i++)],num=()=>t.charCodeAt(i)!==32?at()-45:(i++,at()*8100+at()*90+at()-364500);
  while(i<n){ if(t.charCodeAt(i)===33){ i++; p.closePath(); up=true; continue } x+=num(); y+=num(); const X=x/u,Y=-y/u; up?p.moveTo(X,Y):p.lineTo(X,Y); up=false; if(X<x0)x0=X; if(X>x1)x1=X; if(Y<y0)y0=Y; if(Y>y1)y1=Y } return {p,b:[x0,y0,x1,y1]} }

/* ================= paper ================= */
const INK='#17181c',RED='#a81f1b',NAV='#143c6e',BRZ='#8f4a12',CRM='#f3ece1',OCH='#e3a535',grain=S.pic('grain.webp'),pats=new Map();
function paper(c,k){ let p=pats.get(k); if(p)return p; if(!grain.naturalWidth)return k; const q=d.createElement('canvas'); q.width=q.height=360; const x=q.getContext('2d'); x.fillStyle=k; x.fillRect(0,0,360,360); x.globalCompositeOperation='multiply'; x.drawImage(grain,0,0,360,360); p=c.createPattern(q,'repeat'); pats.set(k,p); return p }

/* ================= a sheet is cut once for its size, then moved about ================= */
const kept=new Map(); let area=0; const LIM=()=>tall()?9e6:42e6;
grain.addEventListener('load',()=>{ kept.clear(); area=0; S.kick() });
function sheet(set,n,f,k,dv,o){ const g=set.f[n],q=g?g.f[f]:set.p[n],own=o.own||INK,key=n+f+'|'+own+'|'+Math.round(k*8)+'|'+(o.only??'')+(o.flat?'f':'')+(o.bot??'')+(o.brz||''); let s=kept.get(key); if(s){ kept.delete(key); kept.set(key,s); return s }
  const u=(g||q).u,L=(q.L||(q.L=Object.keys(q.y).map(c=>[+c,read(q.y[c],u)]))).filter(l=>o.only==null||o.only.includes(l[0])),b=[0,1,2,3].map(i=>(i<2?Math.min:Math.max)(...L.map(l=>l[1].b[i]))),bot=o.bot!=null?Math.min(b[3],o.bot):b[3],pad=Math.ceil((o.flat?3:15)*dv),cv=d.createElement('canvas'),K=k*dv;
  cv.width=Math.max(1,Math.ceil((b[2]-b[0])*K)+pad*2); cv.height=Math.max(1,Math.ceil((bot-b[1])*K)+pad*(o.bot!=null?1:2)); const c=cv.getContext('2d'),M=new DOMMatrix([K,0,0,K,pad-b[0]*K,pad-b[1]*K]),P=L.map(l=>{ const z=new Path2D(); z.addPath(l[1].p,M); return [l[0],z] }),all=new Path2D(); P.forEach(z=>all.addPath(z[1]));
  if(!o.flat){ c.shadowColor='rgba(24,14,4,.42)'; c.shadowBlur=8*dv; c.shadowOffsetX=2.5*dv; c.shadowOffsetY=4.5*dv; c.fillStyle=own; c.fill(all,'evenodd'); c.shadowColor='transparent' }
  c.save(); c.translate(-.55*dv,-.8*dv); c.fillStyle='rgba(255,240,205,.62)'; c.fill(all,'evenodd'); c.restore();
  const C=[own,RED,NAV,o.brz||BRZ,CRM,BRZ,INK]; for(const [i,z] of P){ c.fillStyle=paper(c,C[i]); c.fill(z,'evenodd') }
  s={cv,ox:pad-b[0]*K,oy:pad-b[1]*K,w:cv.width,h:cv.height}; kept.set(key,s); area+=s.w*s.h; for(const [a,z] of kept){ if(area<LIM()||a===key)break; kept.delete(a); area-=z.w*z.h; z.cv.width=0 } return s }

/* ================= the sheets of one play ================= */
const files={}; function get(k){ return files[k]||(files[k]={wait:fetch(S.base+'assets/field/play/'+k+'.json').then(r=>r.json()).then(j=>{ files[k].set=j; S.kick() }).catch(()=>{ delete files[k] })}) }

/* what every act draws with: x,y in metres from the middle of its floor */
class Act{ constructor(c,dv,W,H,T,set,g){ Object.assign(this,{c,dv,W,H,T,set},g) }
  X(x){ return this.cx+x*this.k } Y(y){ return this.gy-y*this.k }
  put(n,f,x,y,o={}){ const c=this.c,s=sheet(this.set,n,f,this.k*(o.k||1),this.dv,o); c.save(); c.translate(this.X(x)*this.dv,this.Y(y)*this.dv); if(o.r)c.rotate(o.r); if(o.z)c.scale(o.z,o.z); if(o.m)c.scale(-1,1); if(o.a!=null)c.globalAlpha=o.a; c.drawImage(s.cv,-s.ox,-s.oy); c.restore() }
  /* an endless strip of ground: every second tile is turned round so the joins meet */
  strip(n,x,y,own,o={}){ const {c,dv}=this,k=this.k*(o.k||1),s=sheet(this.set,n,0,k,dv,{own,bot:.62,...o}),q=set2(this.set.p[n]),w=(q[1]-q[0])*k*dv,cut=Math.ceil(17*dv),W=this.W*dv,top=this.Y(y)*dv,at=(this.X(x))*dv+q[0]*k*dv; let i=Math.floor(-at/w); if(top-s.oy>this.H*dv)return; if(o.lo!=null||o.hi!=null){ c.save(); c.beginPath(); const l=o.lo!=null?this.X(o.lo)*dv:0,r=o.hi!=null?this.X(o.hi)*dv:W; c.rect(l,0,r-l,this.H*dv); c.clip() }
    for(;at+i*w<W;i++){ const X=Math.round(at+i*w),X2=Math.round(at+(i+1)*w); c.save(); if(i&1){ c.translate(X2,0); c.scale(-1,1) } else c.translate(X,0); c.drawImage(s.cv,cut,0,s.w-cut*2,s.h,0,top-s.oy,X2-X+.7,s.h); c.restore() }
    if(o.lo!=null||o.hi!=null)c.restore(); const b=top-s.oy+s.h-1; if(!o.open&&b<this.H*dv){ c.fillStyle=paper(c,own); c.fillRect(0,b,W,this.H*dv-b) } } }
const set2=p=>p.w||(p.w=(()=>{ const b=(p.L||(p.L=Object.keys(p.y).map(c=>[+c,read(p.y[c],p.u)])))[0][1].b; return [b[0],b[2]] })());
const at=(g,n,f)=>g.set.f[n].f[f].a, fr=(a,b,v,n)=>Math.round(span(a,b,v)*(n-1));

function sun(c,dv,x,y,r,col,o={}){ if(r<1)return; c.save(); c.translate(x*dv,y*dv); c.beginPath(); c.arc(0,0,r*dv,0,PI*2); c.shadowColor='rgba(70,42,0,.30)'; c.shadowBlur=10*dv; c.shadowOffsetY=3*dv; c.shadowOffsetX=1.5*dv; c.fillStyle=col; c.fill(); c.shadowColor='transparent'; if(o.lit){ const g=c.createRadialGradient(0,0,0,0,0,r*dv); g.addColorStop(0,`rgba(255,236,170,${o.lit})`); g.addColorStop(.75,'rgba(255,226,150,0)'); c.fillStyle=g; c.fill() }
  if(o.a){ c.save(); c.clip(); c.rotate(o.r); c.strokeStyle='rgba(120,66,6,.62)'; c.lineCap='round'; c.lineWidth=Math.max(1,r*.018)*dv; c.globalAlpha=o.a; for(const q of CRACK){ c.beginPath(); q.forEach((p,i)=>i?c.lineTo(p[0]*r*dv,p[1]*r*dv):c.moveTo(p[0]*r*dv,p[1]*r*dv)); c.stroke() } c.restore() }
  if(grain.naturalWidth){ c.globalCompositeOperation='multiply'; c.fillStyle=paper(c,'#ffffff'); c.beginPath(); c.arc(0,0,r*dv,0,PI*2); c.fill() } c.restore() }
const CRACK=[[[-.95,-.1],[-.55,-.02],[-.38,-.2],[-.08,-.12]],[[-.38,-.2],[-.3,-.52]],[[.2,-.95],[.28,-.6],[.1,-.42],[.22,-.18]],[[.95,.2],[.6,.12],[.44,.32],[.16,.3]],[[.44,.32],[.52,.62]],[[-.2,.96],[-.24,.6],[-.02,.46]],[[-.7,.62],[-.5,.4],[-.56,.2]],[[.55,-.42],[.78,-.36]]];

/* ================= the seven plays =================
   box: how many metres wide and high; sun(v): x, y, radius, colour. v runs from 0 to 1 over the act and a little past both ends. */
const rise=(v,a,h,last)=>-(1-ss(a+.06,a+.22,v)+(last?0:ss(.925,1.08,v)))*h;
const RING=[[1.36,17,1],[1.94,24,-1],[2.52,31,1]],BED=[[-.62,-.05],[-.47,.07],[-.33,-.03],[-.20,.10],[-.06,-.08],[.07,.03],[.19,-.04],[.33,.09],[.47,-.06],[.60,.04],[.73,-.03],[-.54,.10],[-.12,.02],[.26,-.09],[.40,.02],[.66,-.08],[-.26,-.10]];
const ACTS=[
{ key:'field',box:[3.2,3.72],sun:v=>[-.05,1.86,1.30,OCH],
  draw(g,v,t){ const D=4.6*(1-Math.pow(1-span(-.30,.33,v),2)),go=1-span(.05,.33,v),y=rise(v,-.10,4.3),low=rise(v,-.16,1.2); g.k0=g.k;
    g.strip('hostr',-3.05-D*.05,low*.9+.05,RED,{k:.30,hi:-.15,open:1}); g.strip('hostn',3.6-D*.05,low*.9+.05,NAV,{k:.30,lo:.15,open:1}); g.strip('grass1',-D*.42,low+.07,'#4a3a26',{k:.8});
    const jolt=v>.33?-.016*Math.exp(-(v-.33)*26)*Math.sin((v-.33)*62):0,bob=go>0?Math.sin(D*9)*.010*go:0,c=g.c; c.save(); c.translate(g.X(0)*g.dv,g.Y(y)*g.dv); c.rotate(jolt); c.translate(-g.X(0)*g.dv,-g.Y(y)*g.dv);
    const Y=y+bob,fa=fr(.38,.62,v,16),fk=fr(.56,.78,v,14),A=at(g,'arjuna',fa),K=at(g,'krishna',fk),ax=-.70,kx=.60; g.put('chariot',0,0,Y,{only:[0]});
    /* his flag */
    { const w=g.k*g.dv,X=g.X(-.609)*g.dv,Yy=g.Y(Y+3.50)*g.dv,q=(s,b)=>[X-s*.86*w,Yy+(b*.27+.035*Math.sin(s*7-t*3.4)*s*(1+go)+s*.05)*w]; c.beginPath(); for(let i=0;i<=10;i++)c[i?'lineTo':'moveTo'](...q(i/10,0)); c.lineTo(...q(.74,.5)); for(let i=10;i>=0;i--)c.lineTo(...q(i/10,1)); c.closePath(); c.save(); c.shadowColor='rgba(24,14,4,.4)'; c.shadowBlur=6*g.dv; c.shadowOffsetY=3*g.dv; c.fillStyle=paper(c,RED); c.fill(); c.restore() }
    g.put('seat',0,ax-.10,Y+.70,{k:.92}); g.put('arjuna',fa,ax,Y+.70); g.put('krishna',fk,kx,Y+.70,{own:NAV});
    /* the bow: in his hand, then not */
    const F=.505,h=at(g,'arjuna',fr(.38,.62,Math.min(v,F),16)).hand,p=span(F,.57,v),b=span(.57,.69,v),bx=lerp(ax+h[0],.02,p),by=lerp(.70+h[1],.895,p*p)+Math.abs(Math.sin(b*PI*2))*.075*(1-b),ba=lerp(-.10,PI/2,Math.pow(p,1.4))+(b>0&&b<1?Math.sin(b*PI*4)*.05*(1-b):0); g.put('bow0',0,bx,Y+by,{r:-ba});
    g.put('chariot',0,0,Y,{only:[1]});
    /* reins */
    { const X=g.X(kx+K.rein[0]),Z=g.Y(Y+.70+K.rein[1]); c.strokeStyle=INK; c.lineWidth=Math.max(1,g.k*.0075)*g.dv; for(const e of [0,.05]){ c.beginPath(); c.moveTo(X*g.dv,Z*g.dv); c.quadraticCurveTo(g.X(2.2)*g.dv,(g.Y(Y+1.30-e-.10*(1-go)))*g.dv,g.X(4.6)*g.dv,g.Y(Y+1.86-e*2)*g.dv); c.stroke() } }
    c.restore(); g.put('wheel',0,-.06,y+.50,{r:D/.5,flat:1}); g.strip('grass0',-D,low,INK) } },
{ key:'bed',box:[3.3,2.75],sun:v=>[.1,lerp(1.62,.62,ss(-.05,.95,v)),1.06,S.tint([[0,'#e09a30'],[.35,'#d5741f'],[.7,'#bf3f1a'],[1,'#a82a1a']],clamp(v))],
  draw(g,v,t){ const low=rise(v,-.10,1.1),n=BED.length,L=.92; g.strip('grass3',.3,low+.08,'#5a1c12',{k:.8});
    g.put('wheel',0,g.T?1.62:1.84,low+.14,{r:.5,k:1.1}); let hit=0; const fly=(x,y,a,p,nm,k,j)=>{ if(p<=0)return; const e=p*p*(3-2*p),q=1-e,w=p>=1?Math.sin((v*240)+j)*.05*Math.exp(-(v-(j*.027+.20))*60):0,X=x+q*2.9,Y=y+q*2.2+Math.sin(p*PI)*.25; g.put(nm,0,X,Y+low,{r:lerp(PI*.5+a,PI-.62,Math.min(1,q*2.6))+(p>=1?clamp(w,-.05,.05):0),k}) };
    const down=y=>y; BED.forEach(([x,a],j)=>{ const s=.10+j*.027,p=span(s,s+.10,v); if(p>=1)hit++; fly(x*1.15,L*.5-.05,a,p,'arrowr',1,j) });
    /* three more, from Arjuna, for a pillow */
    [[-.86,.24],[-.70,-.22],[-.78,.02]].forEach(([x,a],j)=>{ const s=.60+j*.035,p=span(s,s+.09,v); fly(x,.235,a,p,'arrown',.56,j+19) });
    const e=ss(.08,.56,v),by=rise(v,-.02,2.2),tilt=(1-e)*.40+Math.sin(hit*2.4)*.006; g.put('bhishma',0,.05,lerp(.62,.50,e)-.98+by+low*.2,{r:0,piv:1,...(tilt?{r:tilt}:{})}); g.strip('grass2',0,low,'#1d0f0d') } },
{ key:'sand',box:[4.5,2.95],sun:v=>[.35,2.42,.46,S.tint([[0,'#e3a535'],[.4,'#f0b93c'],[1,'#e8a733']],clamp(v))],
  draw(g,v,t){ const low=rise(v,-.12,1.1); g.strip('dune1',.6,low+.26,'#c98f3a',{k:1.1}); const n=g.T?3:4,ax=g.T?1.12:1.48,gap=g.T?.60:.53,x0=ax-1.70;
    for(let j=n-1;j>=0;j--){ const s=.52+j*.055,f=fr(s,s+.12,v,8),y=rise(v,-.06+j*.02,2.2)+.05*(j%2),x=x0-j*gap,h=at(g,'trooper',f).hand,a=lerp(.15,.012,span(s,s+.12,v)); g.put('spear',0,x+h[0]+Math.tan(a)*h[1]-.02,y,{r:-a,k:.86}); g.put('trooper',f,x,y) }
    /* the helmet is the only cup they have */
    const f=fr(.24,.44,v,12),A=at(g,'alexander',f),y=rise(v,-.08,2.3),tip=ss(.26,.44,v),hx=ax+A.helm[0]-.03,hy=y+A.helm[1]+.10,lx=hx-.20,ly=hy-.035; const p1=span(.35,.45,v),p2=span(.60,.71,v);
    if(p1>0&&p2<1){ const c=g.c,dv=g.dv,q=u=>{ const Y=lerp(ly,low+.03,u*u*.55+u*.45); return [g.X(lx-.10*Math.sqrt(u)-.02*Math.sin(u*9-t*7)*u)*dv,g.Y(Y)*dv,(.040-.018*u+.005*Math.sin(u*14-t*11))*g.k*dv] },N=18,a=p2,b=p1; if(b>a){ c.save(); c.beginPath(); for(let i=0;i<=N;i++){ const z=q(a+(b-a)*i/N); c[i?'lineTo':'moveTo'](z[0]-z[2],z[1]) } for(let i=N;i>=0;i--){ const z=q(a+(b-a)*i/N); c.lineTo(z[0]+z[2],z[1]) } c.closePath(); c.shadowColor='rgba(24,14,4,.38)'; c.shadowBlur=5*dv; c.shadowOffsetY=2*dv; c.fillStyle=paper(c,'#a9c3cf'); c.fill(); c.restore();
        if(b>=1)for(let i=0;i<7;i++){ const u=(t*1.5+i*.143)%1,s=(i%2?1:-1)*(.05+.03*i),z=q(1); c.beginPath(); c.arc(z[0]+s*u*g.k*dv*1.6,z[1]-Math.sin(u*PI)*(.05+.018*(i%3))*g.k*dv,Math.max(.8,.010*g.k)*dv,0,7); c.fillStyle='#a9c3cf'; c.fill() } } }
    g.put('helmet',0,hx,hy,{r:PI-tip*1.32,k:1.12}); g.put('alexander',f,ax,y); g.strip('dune0',0,low,'#8a4a1c');
    const w=span(.45,.71,v); if(w>0){ const c=g.c; c.save(); c.globalAlpha=.8*w*(1-ss(.92,1,v)); c.fillStyle='#4f230c'; c.beginPath(); c.ellipse(g.X(lx-.11)*g.dv,g.Y(low+.012)*g.dv,(.10+.24*w)*g.k*g.dv,(.018+.030*w)*g.k*g.dv,0,0,7); c.fill(); c.restore() } } },
{ key:'head',box:[1.02,.80],sun:v=>[.03,.44,.36,OCH],
  draw(g,v,t){ const low=rise(v,-.10,.34),y=rise(v,-.04,.95),K=1.16,ox=.07,oy=-1.196*K+.03+y; const a=at(g,'slater',0),b=v*9+t*.22,w=[ox+(a.brain[0]+.018)*K,oy+(a.brain[1]+.006)*K];
    /* the machinery goes in first, and his head goes over it */
    const G=[[0,0,.0,1,'gear2',24],[-.0600,.0470,.13,-1,'gear0',16],[-.0540,-.0385,.02,-1,'gear1',11],[.0400,-.0465,.2,-1,'gear3',9]]; for(const [x,z,o,s,n,T] of G)g.put(n,0,w[0]+x*K,w[1]+z*K,{r:s*b*24/T*.5+o,k:K,flat:1,...(n==='gear2'?{own:'#2a2420'}:{})});
    g.put('slater',0,ox,oy,{k:K}); g.strip('sea1',.4+Math.sin(t*.5)*.012,low+.055+Math.sin(t*.7)*.003,'#2a5a86',{k:.20});
    const s=ss(.02,1.04,v),sx=lerp(g.T?.62:.95,g.T?-.42:-.36,s); g.put('ship',0,sx,low+.052+Math.sin(t*1.1)*.004,{k:.215,r:Math.sin(t*.9+1)*.035}); g.strip('sea0',-.2-Math.sin(t*.45)*.014,low+Math.sin(t*.8+2)*.003,NAV,{k:.25}) } },
{ key:'ring',box:[6.16,6.16],mid:1,sun:v=>[0,-.02,1.28,OCH],
  draw(g,v,t){ const n=g.T&&g.H<330?2:3,shut=ss(.36,.48,v),out=ss(.92,1.08,v),c=g.c; for(let j=n-1;j>=0;j--){ const [r0,m,s]=RING[j],e=ss(-.10+(n-1-j)*.05,.14+(n-1-j)*.05,v),r=r0*(1+(1-e)*.5+out*.35)*(1-.035*ss(.46,.66,v)),al=e*(1-out); if(al<=0)continue; const gap=lerp(.74-j*.11,2*PI/m*.0,shut),turn=s*(-(1-ss(-.1,.34,v))*2.4+ss(.38,1,v)*1.1)+(shut>0?s*t*.05*shut:0)*0,g0=-PI*.5+turn,step=(2*PI-gap)/m,f=((Math.floor((Math.abs(turn)*r0/.30*1.1+t*1.1)*6/1.0)%6)+6)%6;
      c.save(); c.globalAlpha=al; c.strokeStyle=RED; c.lineWidth=.036*g.k*g.dv; c.beginPath(); c.arc(g.cx*g.dv,g.gy*g.dv,r*g.k*g.dv,g0-PI/2+gap/2,g0-PI/2-gap/2+2*PI); c.stroke(); c.restore();
      for(let i=0;i<m;i++){ const a=g0+gap/2+(i+.5)*step; g.put('march',(f+i)%6,Math.sin(a)*r,Math.cos(a)*r,{r:a,m:s<0,k:.302,own:j===1?'#7d1512':RED,a:al,brz:'#e0a23a'}) } }
    /* he hops in through the gaps, the way puppets walk */
    const Z=1.22,h=span(-.02,.36,v),x=lerp(-3.1,0,1-Math.pow(1-h,1.4)),hop=h<1?Math.abs(Math.sin(h*PI*5))*.10*(1-h*.4):0,f=fr(.48,.72,v,12),A=at(g,'abhimanyu',f).wheel,u=span(.48,.72,v),y=-1.10-out*3,sh=ss(-.02,.06,v)*(1-out);
    if(sh>0){ const wx=lerp(lerp(1.05,.60,ss(.36,.45,v)),A[0]+lerp(.10,.0,u),ss(.46,.51,v)),wy=lerp(.5,A[1]+lerp(-.32,.36,ss(.1,1,u)),ss(.48,.55,v)); g.put('wheel',0,wx*Z*(v<.5?1:1),y+wy*Z,{k:Z*.92,r:.2+u*1.2,a:ss(.02,.12,v)*(1-out),flat:0}); g.put('abhimanyu',f,x-.06,y+hop,{k:Z,r:h<1?Math.sin(h*PI*5+.6)*.035*(1-h):0,a:sh}) } } },
{ key:'hall',box:[5.1,3.45],sun:v=>[.28,1.50,.98,OCH],
  draw(g,v,t){ const low=rise(v,-.12,1),top=-rise(v,-.10,1.4),wood='#b8812f',M=g.T; for(const x of M?[-2.22,2.30]:[-2.26,2.72])g.put('pillar',0,x,low*3.6,{own:wood,k:1.05}); g.put('beam',0,M?0:.60,3.13+top,{own:wood,k:1.02});
    for(const [x,q] of M?[[-1.0,0],[1.35,2]]:[[-.78,0],[1.50,2]])g.put('lamp',0,x,2.12+top,{r:Math.sin(t*.8+q)*.025,k:.95});
    (M?[['elder0',-1.78,0],['elder1',-.92,1]]:[['elder0',-1.72,0],['elder2',-1.0,1],['elder1',-.28,2]]).forEach(([n,x,j])=>{ const y=rise(v,-.08+j*.03,2),f=fr(.16+j*.07,.32+j*.07,v,6); g.put('seat',0,x,y,{k:.93}); g.put(n,f,x,y) });
    const f=fr(.44,.68,v,12),y=rise(v,.0,2),vx=M?1.62:2.0; g.put('seat',0,vx+.02,y,{k:1.24}); g.put('vikarna',f,vx-lerp(0,.18,span(.44,.68,v)),y,{own:NAV}); g.put('draupadi',0,M?.38:.72,rise(v,-.04,2.1)); g.strip('floor',.1,low,INK);
    /* the dice that started it */
    const q=ss(.02,.30,v); [[M?.55:.86,-.36,.10],[M?1.02:1.33,-.43,-.16]].forEach(([x,z,a],i)=>g.put('die',0,x+(1-q)*2.4,low+z+Math.abs(Math.sin(q*PI*3))*(1-q)*.42,{r:a+(1-q)*(9+i*2),k:.82})) } },
{ key:'hill',box:[4.5,3.5],last:1,sun(v,g){ const s=Math.tan(17*PI/180),R=.66,up=ss(-.04,.50,v),x=lerp(-.20,1.52,up),back=span(.58,.80,v),X=x-back*back*2.94+(v>.80?.075*Math.abs(Math.sin((v-.80)*58))*Math.exp(-(v-.80)*34):0),n=[-Math.sin(17*PI/180),Math.cos(17*PI/180)]; return [X+n[0]*R,.62+X*s+n[1]*R,R,OCH,X/R] },
  draw(g,v,t){ const s=Math.tan(17*PI/180),low=rise(v,-.14,1.8,1),up=ss(-.04,.50,v),bx=lerp(-.20,1.52,up),x=bx-1.42,hold=v>.50&&v<.58?Math.sin(v*900)*.004:0;
    if(v<.645){ const f=((Math.round((x+9)/.80*12)%12)+12)%12,e=span(.575,.645,v); g.put('push',f,x-e*.10+hold,.62+(x-e*.10)*s+low+rise(v,-.10,2.4,1),{z:1,a:1,...(e?{r:-e*.10}:{})}) }
    else{ const p=span(.70,1.02,v),wx=x-.10-p*.66,f=((Math.round((9-wx)/1.05*12)%12)+12)%12; g.put('walk',p>0?f:((Math.round((9-(x-.1))/1.05*12)%12)+12)%12,wx,.62+wx*s+low) }
    g.put('stone',0,-2.14,.62-2.14*s+low); g.strip2('slope',0,.62+low,INK) } }
];
/* a hillside does not repeat; it just goes on */
Act.prototype.strip2=function(n,x,y,own){ this.put(n,0,x,y,{own,k:1.06}) };

function place(a,W,H,T,cx0){ const [w,h]=a.box; let gy=H*(T?.885:.872),k,cx=cx0; if(a.mid){ const up=T?0:62; k=Math.min((H-up)*(T?.965:.965)/h,(T?W*.985:(W-cx)*2-14)/w); gy=up+(H-up)*.5-(T?2:4) } else k=Math.min((gy-(T?8:58))/h,(T?W*.97:W*.615)/w); return {cx,gy,k} }

if(stage){ const N=ACTS.length,Q=1.5,cv=$('canvas',stage),scr=$('.screen',stage),tx=$$('.seven',stage),q=$('.play-note',stage); let X=null,lx=-9,lt=0,sz='';
  /* the words of each question keep clear of the menu above and of the ground below: in a low window they first use the free width beside the picture, then move closer together */
  const LOW=[.72,.83,.74,.80,.95,.865,.93],WIDE=[.46,.48,.352,.455,.41,.327,.37];
  const words=()=>{ const H=innerHeight,rem=parseFloat(getComputedStyle(d.documentElement).fontSize); tx.forEach((e,j)=>{ const s=e.style,b=$('.seven-in',e); for(const k of ['width','padding-top','align-content','--f','--g'])s.removeProperty(k); e.classList.remove('slim','slimmer'); if(tall()||!b)return;
    const top=3.75*rem,low=LOW[j]*H-.5*rem; let h=b.offsetHeight; if(h>low-top){ s.width=(lerp(.325,WIDE[j],ss(1.6,1.9,innerWidth/H))*100).toFixed(1)+'vw'; h=b.offsetHeight } for(let q=1;h>low-top&&q<11;q++){ s.setProperty('--f',(1-.018*q).toFixed(3)); s.setProperty('--g',(1-.065*q).toFixed(2)); h=b.offsetHeight }
    for(const k of ['slim','slimmer'])if(h>low-top){ e.classList.add(k); h=b.offsetHeight }
    s.alignContent='start'; s.paddingTop=Math.max(top,Math.min(4.4*rem+(H*.83-4.4*rem-h)/2,low-h)).toFixed(1)+'px' }) };
  const size=()=>{ stage.style.height=tall()?'':(N*Q+1)*100+'vh'; stage.toggleAttribute('data-stage',!tall()); words() }; size(); addEventListener('resize',size); if(d.fonts)d.fonts.ready.then(words);
  S.when(stage,()=>get('field'),'150% 0px');
  S.follow((y,dt)=>{ const r=stage.getBoundingClientRect(),vh=innerHeight,T=tall(); if(r.bottom<-40||r.top>vh+40)return false; let x;
    if(T){ const sb=scr.offsetHeight,Lh=sb+(vh-sb)*.86; x=N; const b=tx.map(e=>e.getBoundingClientRect()); if(Lh<b[0].top)x=(Lh-b[0].top)/b[0].height; else for(let i=0;i<N;i++){ const e=i<N-1?b[i+1].top:b[i].bottom; if(Lh<e){ x=i+(Lh-b[i].top)/(e-b[i].top); break } } }
    else x=-r.top/(Q*vh);
    if(window.__act!=null)x=window.__act; X=X===null||window.__act!=null?x:S.near(X,x,dt,.16); const t=window.__shot?3.2:performance.now()/1000,W=cv.clientWidth,H=cv.clientHeight,key=W+'x'+H; if(Math.abs(X-lx)<4e-5&&key===sz&&performance.now()-lt<30)return true; lx=X; lt=performance.now(); sz=key;
    const i=clamp(Math.floor(X+.0),0,N-1); get(ACTS[i].key); if(X-i>.25&&i<N-1)get(ACTS[i+1].key);
    const {c,d:dv}=S.fit(cv,T?2:1.6); c.setTransform(1,0,0,1,0,0); c.clearRect(0,0,cv.width,cv.height); const cx=T?W*.5:W*.683,G=j=>place(ACTS[j],W,H,T,cx);
    /* one sun for all seven */
    const u=X-i,to=u>.92&&i<N-1?1:u<0?0:u<.13&&i>0?-1:0,Z=j=>{ const g=G(j),v=X-j,s=ACTS[j].sun(v,g); return [g.cx+s[0]*g.k,g.gy-s[1]*g.k,s[2]*g.k,s[3],s[4]] },A=Z(i); let s=A; if(to){ const B=Z(i+to),mx=to>0?ss(.92,1.13,u):1-ss(-.08,.13,u); s=[0,1,2].map(k=>lerp(A[k],B[k],mx)); s.push(S.tint([[0,rgb(A[3])],[1,rgb(B[3])]],mx),A[4]) }
    const en=X<.02?ss(-.42,-.02,X):1; sun(c,dv,s[0],s[1]+(1-en)*H*.75,s[2],s[3],{lit:.30+.05*Math.sin(t*2.1)+.03*Math.sin(t*5.3),a:i===N-1?ss(.0,.12,u):0,r:s[4]||0});
    for(const j of X-i>.90&&i<N-1?[i,i+1]:X-i<.10&&i>0?[i-1,i]:[i]){ const f=files[ACTS[j].key]; if(!f||!f.set)continue; ACTS[j].draw(new Act(c,dv,W,H,T,f.set,G(j)),X-j,t) }
    if(T&&!window.__bare){ const b=Math.round(13*dv),y=cv.height-b,s=b*.30; c.fillStyle=INK; c.fillRect(0,y,cv.width,b); c.fillStyle='#e9d9b8'; c.beginPath(); for(let x=b*.7;x<cv.width;x+=b*1.4){ c.moveTo(x,y+b*.5-s); c.lineTo(x+s,y+b*.5); c.lineTo(x,y+b*.5+s); c.lineTo(x-s,y+b*.5); c.closePath() } c.fill() }
    if(!T)tx.forEach((e,j)=>{ const v=X-j,o=hump(j?.045:-.20,j===N-1?9:.955,v,.08); e.style.opacity=o.toFixed(3); e.style.transform=o>0&&o<1?`translate3d(0,${((v<.5?1:-1)*(1-o)*H*.035).toFixed(1)}px,0)`:'' }); return true }) }
function rgb(c){ if(c[0]==='#')return c; const m=c.match(/\d+/g); return '#'+m.slice(0,3).map(v=>(+v).toString(16).padStart(2,'0')).join('') }

/* ================= he picks it up again ================= */
if(wish&&$('.bowman',wish)){ const cv=$('.bowman',wish),sec=wish,st=$('.stage',wish),h=$$('h2 span',wish),sa=$('.sa',wish),LEN=1.75,REL=1.02; S.when(wish,()=>get('bow'),'130% 0px');
  const pin=$('.wish-pin',wish); S.pin(pin,LEN,(x,t)=>{ if(window.__wish!=null)x=window.__wish; if(window.__shot)t=3.2; const W=cv.clientWidth,H=cv.clientHeight,T=tall(),f=files.bow; const {c,d:dv}=S.fit(cv,T?2:1.6),still=window.__bare; c.setTransform(1,0,0,1,0,0); c.clearRect(0,0,cv.width,cv.height);
    const gy=H*(T?.925:.88),k=still?H*.80/2.45:T?Math.min(H*.405/2.3,W*.64/1.9):Math.min(H*.68/2.45,W*.36/1.9),cx=still?W*.44:T?W*.34:W*.225,hit=x>REL?Math.exp(-(x-REL)*9)*Math.sin((x-REL)*46):0; const sr=still?H*.40:T?Math.min(W*.50,H*.31):Math.min(H*.385,W*.27),sx=T?W*.5:W*.70,sy=still?H*.46:T?H*.065+sr:H*.455; sun(c,dv,sx,sy,sr*(1+hit*.02),OCH,{lit:.34+.04*Math.sin(t*2.1)});
    h[0].style.opacity=ss(.05,.28,x).toFixed(3); sa.style.opacity=ss(-.1,.14,x).toFixed(3); h[1].style.opacity=ss(REL+.02,REL+.14,x).toFixed(3); h[1].style.transform=`translate3d(0,${((1-ss(REL,REL+.16,x))*H*.02).toFixed(1)}px,0)`;
    if(!f||!f.set)return; const g=new Act(c,dv,W,H,T,f.set,{cx,gy,k}),fi=x<REL?Math.round(span(.12,.88,x)*13):Math.min(17,14+Math.round(span(REL,REL+.12,x)*3)),a=at(g,'archer',fi); g.put('archer',fi,0,0);
    const L=.92,q=a.ang[0]; const far=span(REL,REL+(T?.55:.40),x),n=fi<14?a.nock:at(g,'archer',13).nock,ax=n[0]+Math.cos(q)*L/2,ay=n[1]+Math.sin(q)*L/2; if(T&&!still&&far<1){ const go=Math.pow(far,.9)*Math.hypot(W,H)/k*1.15; g.put('arrowr',0,ax+Math.cos(q)*go,ay+Math.sin(q)*go-go*go*.012,{r:-q+go*.02}) }
    /* on a wide screen it gets smaller and smaller until the sun has it */
    else if(far<1){ const e=1-Math.pow(1-far,1.8),tx=(sx-sr*.04-cx)/k,ty=(gy-sy+sr*.74)/k; g.put('arrowr',0,lerp(ax,tx,e),lerp(ay,ty,e)+Math.sin(e*PI)*.52,{r:-q-.18*(1-e)+e*.30,z:lerp(1,.07,Math.pow(e,.85)),a:1-ss(.88,1,far)}) }
    g.strip('grass4',0,0,INK) }) }
})();
