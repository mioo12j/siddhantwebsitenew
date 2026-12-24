/* Between the Two Armies: the book opens, you end up in the middle, and then you have to pick. */
(function(){
'use strict';
const S=window.SK,d=document,$=(q,r=d)=>r.querySelector(q),$$=(q,r=d)=>[...r.querySelectorAll(q)],{clamp,lerp,ss,span}=S;
const tall=()=>(innerWidth<700||innerWidth<900&&innerWidth<=innerHeight*1.5),AR=S.pic('field/arrowr.webp'),AN=S.pic('field/arrown.webp'),rnd=s=>{ let a=s; return ()=>(a=(a*16807)%2147483647)/2147483647 };

/* ================= the middle ================= */
const mid=$('.mid');
if(mid&&!S.reduce){
  const N=76,open=S.book($('.bk',mid),'armies',N),bk=$('.bk',mid),title=$('.title'),disc=$('.disc',mid),L=$('.army.l'),R=$('.army.r'),fig=$('.fig'),g1=$('.grass:not(.far)'),g2=$('.grass.far'),cv=$('.volley'),cl=$$('.asked span');
  const C0=3.2,CS=.84,END=C0+cl.length*CS,LEN=END+.7;
  /* how far apart the armies stand: 1 is out of sight, 0 is as close as they get */
  const GAP=[[2.35,1.12],[3.1,.42],[C0+CS*1,.34],[C0+CS*2,.10],[C0+CS*3,0],[C0+CS*4,.05],[C0+CS*5,.30],[C0+CS*6,.46],[C0+CS*7,.86],[LEN,1.15]];
  const Q=rnd(1863),AW=Array.from({length:46},(_,i)=>({l:i%2===0,s:Q()*.62,v:.72+Q()*.34,y:.50+Q()*.24,h:.30+Q()*.42,z:.62+Q()*.55,e:Q()*.12}));
  S.pin(mid,LEN,(x,t)=>{ const W=innerWidth,H=innerHeight,T=tall(); open(span(.10,2.05,x)*(N-1));
    /* we go into the book */
    const z=ss(2.1,3.05,x),z2=z*z; bk.style.transform=`translate(-50%,-50%) translate3d(${(z*W*(T?0:-.05)).toFixed(1)}px,${((1-ss(.1,1.0,x))*H*(T?.02:.07)+z2*H*.10).toFixed(1)}px,0) scale(${((T?1:lerp(.9,1,ss(.1,1.0,x)))*(1+z2*1.7)).toFixed(4)})`; bk.style.opacity=(1-ss(2.5,2.8,x)).toFixed(3); bk.style.visibility=x<2.82?'':'hidden';
    title.style.opacity=(1-ss(2.05,2.45,x)).toFixed(3); title.style.transform=`translate3d(0,${(-ss(2.05,2.7,x)*H*.12).toFixed(1)}px,0)`; title.style.visibility=x<2.5?'':'hidden';
    /* its sun and its soldier stay when the paper goes */
    const su=ss(2.66,3.3,x),bw=bk.offsetWidth,bh=bk.offsetHeight,sc=1+z2*1.7,bx=W*(T?.5:.57)+z*W*(T?0:-.05),by=H*(T?.515:.57)+z2*H*.10,X=f=>bx+bw*(f-.5)*sc,Y=f=>by-bh/2+bh*(.62+(f-.62)*sc),on=ss(2.40,2.52,x).toFixed(3);
    const dw=disc.offsetWidth,cy=H*(T?.135:.095)+dw/2; disc.style.opacity=on; disc.style.transform=`translate3d(${(-dw/2+lerp(X(.5)-W/2,0,su)).toFixed(1)}px,${(lerp(Y(.2526),cy,su)-dw/2).toFixed(1)}px,0) scale(${(lerp(.157*bw*sc/dw,1,su)+ss(C0+CS*3,C0+CS*4.4,x)*.16).toFixed(4)})`;
    const fh=fig.offsetHeight,ff=fig.offsetTop+fh; fig.style.opacity=on; fig.style.transformOrigin='46% 100%'; fig.style.transform=`translate3d(-46%,0,0) translate3d(${lerp(X(.5)-W/2,0,su).toFixed(1)}px,${lerp(Y(.746)-ff,0,su).toFixed(1)}px,0) scale(${lerp(.2705*bh*sc/fh,1,su).toFixed(4)})`;
    const g=S.keys(GAP,x)[0],sw=Math.sin(t*.8)*.006; const lw=L.offsetWidth,rw=R.offsetWidth,k=T?lerp(.30,1.05,g):lerp(-.02,1.05,g); L.style.transform=`translate3d(${(-lw*(k+sw)).toFixed(1)}px,0,0)`; R.style.transform=`translate3d(${(rw*(k-sw)).toFixed(1)}px,0,0)`;
    const u=ss(2.5,3.1,x); g1.style.transform=`translate3d(${((x-5)*-W*.012).toFixed(1)}px,${((1-u)*105).toFixed(1)}%,0)`; g2.style.transform=`translate3d(${((x-5)*-W*.005).toFixed(1)}px,${((1-u)*105-34).toFixed(1)}%,0)`;
    /* the question, a piece at a time */
    cl.forEach((e,i)=>{ const v=(x-C0-i*CS)/CS,last=i===cl.length-1,o=Math.min(ss(.02,.26,v),last?1:1-ss(.80,1.0,v)); e.style.opacity=o.toFixed(3); if(o)e.style.transform=`translate3d(-50%,${((1-ss(0,.34,v))*H*.05-(last?0:ss(.74,1.02,v)*H*.05)).toFixed(1)}px,0)` });
    /* arrows. They stop when you stop. */
    const a0=C0+CS*1.72,a1=a0+1.9,{c,w,h}=S.fit(cv,T?2:1.5); c.clearRect(0,0,w,h); if(x>a0&&x<a1&&AR.complete&&AN.complete&&AR.naturalWidth){ const n=T?30:46; for(let i=0;i<n;i++){ const a=AW[i],p=(x-a0-a.s)/a.v; if(p<=0||p>=1)continue; const len=(T?128:250)*a.z,x0=a.l?-len:w+len,x1=a.l?w+len:-len,px=lerp(x0,x1,p),y0=a.y*h,py=y0-Math.sin(p*Math.PI)*a.h*h*1.25+p*p*h*.10,dx=(x1-x0),dy=-Math.cos(p*Math.PI)*Math.PI*a.h*h*1.25+2*p*h*.10,an=Math.atan2(dy,dx)+(a.l?0:Math.PI)+Math.sin(t*7+i)*.004; c.save(); c.translate(px,py); c.rotate(an); c.drawImage(a.l?AR:AN,-len/2,-len*.051,len,len*.102); c.restore() } }
  })
}

/* ================= pick a side ================= */
const mine=[],picks=$$('.pick'),wk=$('.walked');
const words=(k,s)=>$(`.side.${s} button`,picks[k]).textContent;
picks.forEach((p,k)=>$$('.side button',p).forEach(b=>b.addEventListener('click',()=>{ const s=b.parentElement.classList.contains('l')?'l':'r'; if(p.dataset.c===s){ p.removeAttribute('data-c'); mine[k]=null } else{ p.dataset.c=s; mine[k]=s; shoot(p,s) } $$('.side button',p).forEach(q=>q.setAttribute('aria-pressed',String(p.dataset.c===(q.parentElement.classList.contains('l')?'l':'r')))); path() })));
/* the other side answers: first with arrows, then with a reason */
function shoot(p,s){ $$('.shot',p).forEach(e=>e.remove()); if(S.reduce||!d.body.animate)return; const f=$('.field',p),W=f.clientWidth,H=f.clientHeight,Q=rnd(97+picks.indexOf(p)*31+(s==='l'?5:0)),to=s==='l'?1:-1; for(let i=0;i<8;i++){ const m=new Image(); m.src=(s==='l'?AN:AR).src; m.className='shot'; m.alt=''; f.append(m); const T=tall(),len=T?86:Math.min(272,Math.max(128,W*.17)),h=len*.102,edge=W*(s==='l'?(T?.25:.32):(T?.75:.68)),y=H*(.07+.86*(i+Q()*.6)/8),lean=(.5-y/H)*W*.052,x=edge+lean-(s==='l'?len*(.26+Q()*.12):len*(.74-Q()*.12)),r=(Q()-.5)*9,dl=130+i*42+Q()*90;
    m.style.width=len+'px'; const end=`translate(${x.toFixed(1)}px,${(y-h/2).toFixed(1)}px) rotate(${r.toFixed(2)}deg)`; m.animate([{transform:`translate(${(x+to*W*.95).toFixed(1)}px,${(y-h/2-H*.16).toFixed(1)}px) rotate(${(r-to*7).toFixed(2)}deg)`,opacity:1},{transform:end,opacity:1}],{duration:300,delay:dl,easing:'cubic-bezier(.4,.1,.8,.7)',fill:'both'}).finished.then(()=>m.animate([{transform:end+' rotate(0deg)'},{transform:end+' rotate(2.6deg)'},{transform:end+' rotate(-1.8deg)'},{transform:end+' rotate(.8deg)'},{transform:end+' rotate(0deg)'}],{duration:420,easing:'ease-out'})).catch(()=>{}) } }

/* ================= the way you went ================= */
const svg=wk&&$('svg',wk),line=wk&&$('.mine',wk),ol=wk&&$('ol',wk),h2=wk&&$('h2',wk),say=wk&&$('p',wk),again=wk&&$('button',wk);
function path(){ if(!wk)return; const n=picks.length,done=mine.filter(Boolean).length,P=[[500,0]]; ol.textContent=''; for(let k=0;k<n;k++){ const y=1000*(k+.75)/(n+.5),s=mine[k]; P.push([s==='l'?95:s==='r'?905:500,y]); if(s){ const li=d.createElement('li'); li.className=s; li.textContent=words(k,s); li.style.top=y/10+'%'; ol.append(li) } } P.push([500,1000]);
  let D=`M${P[0]}`; for(let i=1;i<P.length;i++){ const a=P[i-1],b=P[i],m=(a[1]+b[1])/2; D+=`C${a[0]} ${m} ${b[0]} ${m} ${b[0]} ${b[1]}` } line.setAttribute('d',D); again.hidden=!done;
  const left=mine.filter(s=>s==='l').length; if(!done){ h2.textContent='You didn’t pick a side.'; say.textContent='That’s a choice too.' } else if(done<n){ h2.textContent='You’re halfway across.'; say.textContent=`${done} of six so far. The straight bits are the ones you walked past.` } else{ h2.textContent='That’s your way across.'; say.textContent=`Six choices make 64 different paths through this field. This one is yours: ${left===6?'red, every time':left===0?'navy, every time':left+' red, '+(6-left)+' navy'}. Someone sitting next to you probably walked another.` } }
if(wk){ again.addEventListener('click',()=>{ mine.length=0; picks.forEach(p=>{ p.removeAttribute('data-c'); $$('.shot',p).forEach(e=>e.remove()); $$('button',p).forEach(b=>b.setAttribute('aria-pressed','false')) }); path(); $('.picks').scrollIntoView({behavior:S.reduce?'auto':'smooth'}) }); path() }

/* ================= two ways to lose everything ================= */
if(!S.reduce){ const lo=$('.lose'),hl=$('.half.l'),hr=$('.half.r'),me=$('.you'),ti=$('h2',lo); S.pin(lo,1.25,x=>{ const a=ss(.10,.78,x),b=1-a,hit=S.hump(.74,.98,x,.05)*Math.sin(clamp((x-.76)*4.2)*Math.PI); hl.style.transform=`translate3d(${(-b*101).toFixed(2)}%,0,0)`; hr.style.transform=`translate3d(${(b*101).toFixed(2)}%,0,0)`; ti.style.transform=`translate3d(0,${(b*innerHeight*.075).toFixed(1)}px,0)`; me.style.transform=`translate3d(-46%,0,0) scale(${(lerp(.80,1,a)-hit*.012).toFixed(4)})` }) }

/* ================= the argument: one shadow turns into the next ================= */
const rk=$('.ranks');
if(rk){ const li=$$('li',rk),TONE=[['#a81f1b','#841814','#5f110f'],['#143c6e','#0f2e56','#0a203d']]; let F=null,pat=null; const grain=S.pic('grain.webp'),buf=[0,1,2,3,4,5].map(()=>new Float32Array(722));
  const papers=c=>{ if(pat)return pat; if(!grain.naturalWidth)return TONE; const mk=k=>{ const q=d.createElement('canvas'); q.width=q.height=360; const x=q.getContext('2d'); x.fillStyle=k; x.fillRect(0,0,360,360); x.globalCompositeOperation='multiply'; x.drawImage(grain,0,0,360,360); return c.createPattern(q,'repeat') }; return pat=TONE.map(t=>t.map(mk)) };
  const run=(c,a)=>{ c.moveTo(a[0],a[1]); for(let i=2;i<a.length;i+=2)c.lineTo(a[i],a[i+1]); c.closePath() };
  /* one side: pair a turning into pair b by m[layer]; lines cut in by `cut`; lean pushes it towards the other */
  function shade(c,dv,side,a,b,m,cut,ox,oy,k,T){ const p=papers(c)[side],A=F[a*2+side],B=F[b*2+side],sg=side?1:-1; for(let i=2;i>=0;i--){ const t=m[i],q=buf[side*3+i]; let o; if(t<=0)o=A.o; else if(t>=1)o=B.o; else{ for(let j=0;j<722;j++)q[j]=A.m[j]+(B.m[j]-A.m[j])*t; o=q }
      const s=k*(1+i*(T?.062:.11)),bx=i*k*(T?90:210); c.setTransform(dv*sg*s,0,0,dv*s,dv*(ox+sg*bx),dv*(oy-i*k*30+(s-k)*560)); c.shadowColor='rgba(12,14,18,.42)'; c.shadowBlur=(T?9:16)*dv; c.shadowOffsetX=sg*(T?3:6)*dv; c.shadowOffsetY=4*dv; c.fillStyle=p[i]; c.beginPath(); run(c,o); c.fill() }
    c.shadowColor='transparent'; if(cut>0){ const L=(m[0]>.5?B:A).c,n=L.length; c.fillStyle='#f6f1e6'; c.setTransform(dv*sg*k,0,0,dv*k,dv*ox,dv*oy); L.forEach((e,i)=>{ const v=clamp(cut*1.9-i/n*.9); if(!v)return; c.globalAlpha=v; c.beginPath(); run(c,e); c.fill() }); c.globalAlpha=1 } c.setTransform(dv,0,0,dv,0,0) }
  const load=f=>S.when(rk,()=>fetch(S.base+'assets/field/faces.json').then(r=>r.json()).then(j=>{ F=j; f() }).catch(()=>{}),'120% 0px');
  if(S.reduce)load(()=>li.forEach((e,i)=>{ const cv=d.createElement('canvas'); cv.setAttribute('aria-hidden','true'); $('h3',e).after(cv); const go=()=>{ const {c,w,h,d:dv}=S.fit(cv),k=h/2900; c.clearRect(0,0,w,h); c.save(); c.beginPath(); c.rect(0,0,w,h); c.clip(); for(const s of [0,1])shade(c,dv,s,i,i,[1,1,1],1,w/2+(s?1:-1)*k*70,h*.66,k,(innerWidth<700||innerWidth<900&&innerWidth<=innerHeight*1.5)); c.restore() }; go(); grain.complete||grain.addEventListener('load',go); addEventListener('resize',go) }));
  else{ const n=li.length,Q=1.12,IN=.42,LEN=IN+n*Q+.05,cv=$('.shade',rk),disc=$('.disc',rk),me=$('.you',rk),st=$('.stage',rk),bd=$('.band',rk); let lx=-1,lw=0,lh=0; load(()=>{ lx=-1 });
    const tx=li.map(e=>[$('h3',e),$('.l',e),$('.r',e)]);
    S.pin(rk.querySelector('.stage').parentElement===rk?wrap():rk,LEN,x=>{ const W=cv.clientWidth,H=cv.clientHeight,T=tall(); if(!F||(Math.abs(x-lx)<2e-4&&W===lw&&H===lh&&pat))return; lx=x; lw=W; lh=H; const {c,d:dv}=S.fit(cv,T?2:1.5); c.setTransform(1,0,0,1,0,0); c.clearRect(0,0,cv.width,cv.height); c.save(); c.beginPath(); c.rect(0,0,cv.width,Math.ceil((H-bd.offsetHeight+2)*dv)); c.clip();
      const u=(x-IN)/Q,i=clamp(Math.floor(u+.18),0,n-1),v=u-i,m=[0,1,2].map(j=>i?ss(-.17+j*.035,.10+j*.035,v):1),far=1-ss(-.05,IN,x),turn=i?S.hump(-.20,.17,v,.14):0,cut=i&&m[0]<.5?1-ss(-.20,-.12,v):ss(.10,.30,v)*(1);
      const k=T?Math.min(H*.160,W*.258)/1000:Math.min(H*.218,W*.15)/1000,ny=H*(T?.380:.475),lean=[S.hump(.12,.42,v,.12),S.hump(.42,.74,v,.12)];
      for(const s of [0,1]){ const g=k*(T?46:88)+far*W*.52+turn*k*190-lean[s]*k*(T?24:62); shade(c,dv,s,Math.max(0,i-1),i,m,cut,W/2+(s?1:-1)*g,ny-lean[s]*k*18,k,T) } c.restore();
      disc.style.transform=`translateX(-50%) scale(${(1+turn*.07-far*.12).toFixed(4)})`; me.style.transform=`translate3d(-46%,0,0) scale(${(1+turn*.02).toFixed(4)})`;
      tx.forEach((q,j)=>{ const z=u-j,on=[S.hump(j?.0:-.34,j===n-1?9:.86,z,.12),S.hump(.10,j===n-1?9:.87,z,.12),S.hump(.38,j===n-1?9:.88,z,.12)]; q.forEach((e,r)=>{ const o=on[r]; e.style.opacity=o.toFixed(3); if(o)e.style.transform=r?`translate3d(${((1-o)*(r===1?-1:1)*W*.05).toFixed(1)}px,0,0)`:`translate3d(0,${((1-o)*-H*.02).toFixed(1)}px,0)` }) }) },.2);
    function wrap(){ const q=d.createElement('div'); q.className='shades'; st.before(q); q.append(st); return q } } }
})();
