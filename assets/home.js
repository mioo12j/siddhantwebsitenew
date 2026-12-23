/* The home page. Everything here follows the scroll or the hand; nothing here is needed to read the words. */
(function(){
'use strict';
const S=window.SK,d=document,$=(q,r=d)=>r.querySelector(q),$$=(q,r=d)=>[...r.querySelectorAll(q)],F=S.base+'assets/frames/';

/* ================= the book ================= */
/* T is the book's own clock: 0 closed, 7.7 the last letter in the air. Each picture was made at one of these moments. */
const TIMES=(end,acts,st)=>{ const a=[]; let t=0; while(t<end){ a.push(t); t+=acts.some(([x,y])=>x<=t&&t<y)?st:st*1.7 } return a };
const ACT=[[0,1.45],[1.5,2.0],[2.2,3.35],[3.7,5.75],[6.1,7.05]];
/* [windows of scroll, from T, to T] */
const RUN=[[.30,0,.05],[1.15,.05,1.0],[.85,1.0,1.45],[1.15,1.45,2.26],[.62,2.26,3.04],[1.0,3.04,3.82],[.55,3.82,4.5],[.85,4.5,4.97],[.5,4.97,5.42],[.35,5.42,5.78],[.95,5.78,6.18],[.55,6.18,6.8],[1.05,6.8,7.67],[.3,7.67,7.67]];
const TINT=[[0,'#0e2b2c'],[.12,'#0e2b2c'],[.9,'#1b4d74'],[2.35,'#1b4d74'],[2.95,'#e6dfd0'],[3.85,'#e6dfd0'],[4.45,'#ee6a1f'],[5.1,'#ee6a1f'],[5.7,'#f2b8a6'],[6.25,'#f2b8a6'],[6.9,'#a3201a'],[7.7,'#a3201a']];
/* where the book sits: T, across (vw), down (vh), size */
const WIDE=[[0,0,8.5,.86],[.45,3,4,.84],[1,11,4.5,.87],[2.3,10.5,3.5,.885],[3,10,3,.90],[3.82,10,3,.90],[4.5,11.5,3.5,.88],[4.97,11.5,3.5,.88],[5.42,2,0,1.03],[5.8,9.5,3.5,.90],[6.18,9.5,3.5,.91],[6.6,12,2,.88],[7.25,14,-8.5,.85],[7.7,14,-8.5,.84]];
const TALL=()=>{ const f=S.clamp(innerWidth/Math.max(innerWidth,innerHeight*.5625)*1.05,.84,1.02); return [[0,0,6.5,1.0],[.45,0,2,.98],[1,0,0,1.0],[1.6,0,0,1.02],[2.05,0,1,f],[2.32,0,1,f],[2.8,0,0,1.02],[7.7,0,0,1.03]] };
/* word: rises, stands, folds */
const WORD={1:[.72,1.02,2.30,2.52],2:[2.80,3.12,3.80,4.02],3:[4.26,4.56,5.00,5.20],4:[5.52,5.80,6.17,6.38],5:[6.52,6.92,9,9.1]};
const COPY=[['.hero .copy',-1,.22],['.poet [data-c=a]',.98,1.56],['.poet [data-c=b]',1.86,2.38],['.author .copy',3.02,3.88],['.engineer .copy',4.44,5.06],['.founder .copy',5.72,6.26],['.dear .copy',6.78,99]];

const life=$('.life'),stage=$('.stage'),cv=$('.book'),bar=$('.bar');
if(!S.reduce){
  const tall=matchMedia('(max-aspect-ratio:112/100),(max-width:699px)'); let fr,ts,keys;
  const pick=()=>{ if(tall.matches){ ts=TIMES(7.7,ACT,.046); keys=TALL(); fr=new S.Frames(cv,{dir:F+'volume-tall/',n:ts.length,w:720,h:1280,keep:16,first:()=>stage.classList.add('ready')}) } else { ts=TIMES(7.7,ACT,.030); keys=WIDE; fr=new S.Frames(cv,{dir:F+'volume/',n:ts.length,w:1440,h:900,keep:20,first:()=>stage.classList.add('ready')}) } fr.start(); S.kick() };
  pick(); tall.addEventListener('change',pick); let iw=innerWidth; addEventListener('resize',()=>{ if(innerWidth!==iw){ iw=innerWidth; if(tall.matches)keys=TALL() } });
  const total=RUN.reduce((a,r)=>a+r[0],0); life.style.height=`calc(${(total+1)*100}vh)`;
  const clock=p=>{ let x=p*total; for(const [w,a,b] of RUN){ if(x<=w)return S.lerp(a,b,x/w); x-=w } return 7.67 };
  const frameAt=T=>{ let a=0,b=ts.length-1; while(a<b){ const m=(a+b)>>1; if(ts[m]<T)a=m+1; else b=m } return a>0&&T-ts[a-1]<ts[a]-T?a-1:a };
  const words=Object.entries(WORD).map(([k,v])=>[$(`[data-b="${k}"] .word`),v]), hero=$('.hero .word'), copies=COPY.map(([q,a,b])=>[$(q),a,b]);
  let T=0,mx=0,my=0,px=0,py=0,colour='';
  if(matchMedia('(hover:hover)').matches)addEventListener('pointermove',e=>{ mx=e.clientX/innerWidth-.5; my=e.clientY/innerHeight-.5; if(S.seen(stage))S.kick() },{passive:true});
  const set=(e,k,v)=>e.style.setProperty(k,v);
  S.follow((y,dt)=>{
    const r=life.getBoundingClientRect(); bar.classList.toggle('on',r.top<-innerHeight*.35);
    if(r.bottom<-50){ bar.classList.remove('gone'); return false }
    const want=clock(S.clamp(-r.top/(r.height-innerHeight))); T=S.near(T,want,dt,.16); px=S.near(px,mx,dt,.06); py=S.near(py,my,dt,.06);
    fr.go(frameAt(T));
    const [x,yy,s]=S.keys(keys,T); set(stage,'--x',(x-px*.9).toFixed(3)); set(stage,'--y',(yy-py*.9).toFixed(3)); set(stage,'--s',s.toFixed(4));
    set(stage,'--sh',S.keys([[0,.42],[.9,1],[7.7,1]],T)[0].toFixed(3)); set(stage,'--so',S.keys([[0,.75],[2.6,.75],[3,.34],[3.9,.34],[4.4,.5],[7.7,.5]],T)[0].toFixed(3));
    const c=S.tint(TINT,T); if(c!==colour){ colour=c; set(life,'--now',c) }
    if(r.bottom>40){ S.bar(T>2.72&&T<6.62?'ink':'paper'); bar.classList.toggle('gone',!tall.matches&&T>6.9) } else bar.classList.remove('gone');
    hero.style.transform=(tall.matches?'':'translateX(-50%) ')+`translate3d(${(px*1.6).toFixed(2)}vw,${(-S.ss(.08,.62,T)*34).toFixed(2)}vh,0)`; hero.style.opacity=1-S.ss(.34,.62,T);
    for(const [e,[a,b,m,n]] of words){ const up=S.ss(a,b,T),dn=S.ss(m,n,T),o=S.clamp(up*4)*(1-S.clamp(dn*1.4)); e.style.opacity=o.toFixed(3); if(o>0){ const over=Math.sin(up*Math.PI)*8*(up>.6?1:0); e.style.transform=`perspective(1400px) translate3d(${(px*2.2).toFixed(2)}vw,${((1-up)*9-dn*7).toFixed(2)}vh,0) rotateX(${((up-1)*82+over-dn*-64).toFixed(2)}deg)` } }
    for(const [e,a,b] of copies)e.classList.toggle('on',T>a&&T<b);
    return Math.abs(T-want)>.0004||Math.abs(px-mx)>.002||Math.abs(py-my)>.002;
  });
  /* pressing the closed book opens it */
  cv.addEventListener('click',()=>{ if(T<.2)scrollTo({top:life.offsetTop+innerHeight*1.75,behavior:'smooth'}) });
}

/* ================= the small paper pieces inside the sentence ================= */
const pics=$$('.pic img');
if(!S.reduce)S.follow(()=>{ for(const p of pics){ const r=p.parentNode.getBoundingClientRect(); if(r.top>innerHeight*1.3||r.bottom<-100)continue; const u=S.ss(innerHeight*.96,innerHeight*.66,r.top); p.style.setProperty('--r',((u-1)*88+Math.sin(u*Math.PI)*-10).toFixed(1)+'deg'); p.style.opacity=S.clamp(u*5) } });

/* ================= accolades: pages lift off the pad ================= */
const acc=$('.acc'),pad=$('.pad'),leaves=$$('.leaf');
if(!S.reduce){ let p=0; const n=leaves.length-1;
  S.follow((y,dt)=>{ if(!S.seen(acc,innerHeight*.6)){ return false }
    const want=S.pass(acc)*n; p=S.near(p,want,dt,.18);
    leaves.forEach((l,i)=>{ const f=S.clamp((p-i-.38)/.62), e=f*f*(3-2*f), on=S.clamp((p-i+.62)/.62);        // f: this page lifting. on: this page being uncovered
      l.style.transform=f>0?`rotateX(${(e*112).toFixed(2)}deg)`:''; l.style.visibility=(f>=1||p<i-1)?'hidden':''; l.style.setProperty('--dim',(i===0?0:(1-on)*.55+e*.22).toFixed(3));
      const s=i===0?1:S.ss(.30,1,on); l.style.setProperty('--up',((s-1)*88).toFixed(1)+'deg') });
    const top=Math.min(n,Math.floor(p+.45)); if(acc.getBoundingClientRect().top<=34&&acc.getBoundingClientRect().bottom>34)S.bar(leaves[top].dataset.ink);
    pad.style.setProperty('--under',p>n-.7?'#efe7d8':'#111'); return Math.abs(p-want)>.0005 });
}

/* ================= letters: their own handwriting, written again ================= */
const hands=$('.hands');
S.when(hands,async()=>{ try{ const h=await (await fetch(S.base+'assets/hand.json')).json(); let id=0;
    for(const k of ['parnaik','sarin','kalaiselvan','apsingh']){ const v=h[k],m='hm'+id++,e=d.createElement('div'); e.className='hand';
      e.innerHTML=`<svg viewBox="0 0 ${v.w} ${v.h}"><mask id="${m}" maskUnits="userSpaceOnUse" x="-20" y="-20" width="${v.w+40}" height="${v.h+40}">${v.s.map(([l,p])=>`<path d="${p}" fill="none" stroke="#fff" stroke-width="${v.t}" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="${l+6} ${l+40}" stroke-dashoffset="${l+6}"/>`).join('')}</mask><path d="${v.d}" fill="${v.c}" fill-rule="evenodd" mask="url(#${m})"/></svg>`; hands.append(e);
      const ps=[...e.querySelectorAll('mask path')],sum=v.s.reduce((a,q)=>a+q[0],0),dur=S.reduce?1:2600; let t=S.reduce?0:id*420;
      S.when(e,()=>ps.forEach((p,i)=>{ const q=Math.max(30,v.s[i][0]/sum*dur); p.animate([{strokeDashoffset:v.s[i][0]+6},{strokeDashoffset:0}],{duration:q,delay:t,fill:'forwards',easing:'ease-in-out'}); t+=q+12 }),'0px 0px -12% 0px') } }catch(e){} },'600px');
$$('.letter').forEach(l=>l.addEventListener('toggle',()=>{ if(l.open)$$('.letter[open]').forEach(o=>{ if(o!==l)o.open=false }); if(l.open){ const r=l.getBoundingClientRect(); if(r.top<70)scrollTo({top:scrollY+r.top-90,behavior:S.reduce?'auto':'smooth'}) } }));

/* ================= the four books ================= */
const shelf=$('.shelf'),vols=$$('.vol'),HOV=matchMedia('(min-width:900px) and (hover:hover)');
const N=23; // the first 23 pictures of each opening
const vf=vols.map(v=>{ const c=$('canvas',v); return new S.Frames(c,{dir:F+'shelf/'+v.dataset.k+'/',n:N,step:2,w:900,h:600,keep:N}) });
S.when(shelf,()=>vf.forEach(f=>f.start()),'120% 0px');
if(S.reduce)vf.forEach(f=>f.want=0);
else{
  const act=v=>{ if(!HOV.matches)return; vols.forEach((o,i)=>{ const on=o===v; if(on!==o.classList.contains('open')){ o.classList.toggle('open',on); S.play(vf[i],on?N-1:0,on?1150:700) } }); shelf.classList.toggle('any',!!v) };
  vols.forEach(v=>{ v.addEventListener('pointerenter',e=>e.pointerType!=='touch'&&act(v)); v.addEventListener('focusin',()=>act(v)) }); shelf.addEventListener('pointerleave',()=>act(null));
  S.follow(()=>{ if(HOV.matches)return; vols.forEach((v,i)=>{ if(S.seen(v,200)){ const r=$('canvas',v).getBoundingClientRect(); vf[i].go(S.clamp((innerHeight*.86-r.top)/(innerHeight*.62))*(N-1)) } }) });
}

/* ================= Rover walks along his own build log and stops where the work has got to ================= */
const walkway=$('.walkway'),dog=$('.dog'),wst=$('.walk-stage'),steps=$$('.steps li');
{ const w=new S.Frames(dog,{dir:F+'walk/',n:24,w:800,h:672,keep:24}),l=new S.Frames(d.createElement('canvas'),{dir:F+'look/',n:24,w:800,h:672,keep:24});
  S.when(walkway,()=>{ w.start(); l.start() },'150% 0px');
  const spot=()=>{ const v=dog.clientWidth/innerWidth*100; return S.tall()?(100-v)/2:62.5-v*.53 };            // he stops with his feet in the third column
  if(S.reduce){ wst.style.setProperty('--d',spot()); steps[2].style.setProperty('--p',.5); w.want=0 }
  else{ let x=-60,mode='',t0=0; const c=dog.getContext('2d');
    S.follow((y,dt)=>{ if(!S.seen(walkway,80))return false; const p=S.pass(walkway),tl=S.tall(),v=dog.clientWidth/innerWidth*100,end=spot(),want=S.lerp(-v-6,end,S.clamp((p+.04)/.74)); x=S.near(x,want,dt,.12);
      const cyc=v*.279,nose=x+v*.62;                                                                      // one full stride covers cyc vw, so his feet hold the ground
      wst.style.setProperty('--d',x.toFixed(3));
      steps.forEach((li,i)=>{ if(i<3){ const q=tl?S.clamp((p*1.36-i*.3)/.3):S.clamp((nose-i*25)/25); li.style.setProperty('--p',(i===2?Math.min(q,.5):q).toFixed(3)) } });
      const still=p>.70&&Math.abs(want-x)<.25;
      if(!still){ mode='walk'; l.want=0; w.at=-1; const f=((x/cyc)%1+1)%1*24; w.go(Math.floor(f)%24); return Math.abs(want-x)>.02 }
      if(mode!=='look'){ mode='look'; t0=performance.now() }
      const k=(performance.now()-t0)/1000,i=k<1.1?k/1.1*10:10+((k-1.1)*9)%13; l.go(i); if(l.maps.size&&l.at>=0){ c.clearRect(0,0,800,672); c.drawImage(l.cv,0,0) } return true }) }
}

/* ================= ventures ================= */
const VN={theatre:[26,1000,840],peacock:[30,1200,1000],globe:[30,1000,840]};
$$('.v').forEach(v=>{ const [n,w,h]=VN[v.dataset.k],c=$('canvas',v),f=new S.Frames(c,{dir:F+v.dataset.k+'/',n,w,h,keep:n}); let p=0; S.when(v,()=>f.start(),'120% 0px'); if(S.reduce){ f.want=n-1; return }
  S.follow((y,dt)=>{ if(!S.seen(c,100))return false; const want=S.ss(innerHeight*.92,innerHeight*.10,c.getBoundingClientRect().top)*(n-1); p=S.near(p,want,dt,.12); f.go(p); return Math.abs(p-want)>.02 }) });

/* ================= the end: the book closes ================= */
{ const c=$('.last canvas'),f=new S.Frames(c,{dir:F+'volume/',n:14,step:1,w:1440,h:900,keep:14}); S.when($('.last'),()=>f.start(),'120% 0px'); if(!S.reduce){ let p=13; S.follow((y,dt)=>{ if(!S.seen(c,100))return false; const r=$('.last').getBoundingClientRect(),want=(1-S.ss(innerHeight*1.02,innerHeight*.42,r.top))*13; p=S.near(p,want,dt,.12); f.go(p); return Math.abs(p-want)>.02 }) } }

/* ================= the form ================= */
const form=$('.note');
form.addEventListener('submit',async e=>{ e.preventDefault(); const b=$('button',form),s=$('.sent',form); b.disabled=true; b.textContent='Sending'; try{ const r=await fetch(form.action,{method:'POST',headers:{Accept:'application/json'},body:new FormData(form)}); if(!r.ok)throw 0; form.reset(); b.textContent='Sent'; s.hidden=false }catch(x){ b.disabled=false; b.textContent='Send the letter'; form.submit() } });
})();
