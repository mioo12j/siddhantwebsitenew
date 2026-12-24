/* siddhantkumar.in: what every page shares. The scroll loop, the frame player that turns the paper books, and the contents page. No libraries, no trackers. */
(function(){
'use strict';
const d=document,root=d.documentElement,S=window.SK={};
const me=d.currentScript;
S.base=me?me.src.replace(/assets\/site\.js.*$/,''):'./'; S.home=me&&me.dataset.home||S.base;
/* the device can ask for less motion, or for less data. The visitor can overrule it with the switch at the foot of the page, and the browser remembers. */
let wish=null; try{ wish=localStorage.getItem('motion') }catch(e){}
const calm=matchMedia('(prefers-reduced-motion: reduce)').matches,saving=!!(navigator.connection&&navigator.connection.saveData);
S.reduce=wish==='on'?false:wish==='off'||calm||saving;
const TALL=matchMedia('(max-aspect-ratio:112/100),(max-width:699px)'); S.tall=()=>TALL.matches;
/* live 3D is only for a device whose graphics chip can draw it. Where the browser would have to fake one, the pictures take over. */
let chip; S.gpu=()=>{ if(chip===undefined){ chip=!!window.__shot; if(!chip)try{ const g=d.createElement('canvas').getContext('webgl2',{failIfMajorPerformanceCaveat:true}); if(g){ let n=String(g.getParameter(g.RENDERER)); if(n==='WebKit WebGL'){ const i=g.getExtension('WEBGL_debug_renderer_info'); if(i)n=String(g.getParameter(i.UNMASKED_RENDERER_WEBGL)) } chip=!/swiftshader|llvmpipe|softpipe|software|basic render/i.test(n); const x=g.getExtension('WEBGL_lose_context'); if(x)x.loseContext() } }catch(e){} } return chip };
S.clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x;
S.lerp=(a,b,t)=>a+(b-a)*t;
S.ss=(a,b,x)=>{x=S.clamp((x-a)/(b-a));return x*x*(3-2*x)};
S.keys=(ks,x)=>{ if(x<=ks[0][0])return ks[0].slice(1); for(let i=1;i<ks.length;i++) if(x<=ks[i][0]){const p=ks[i-1],q=ks[i],t=S.ss(p[0],q[0],x);return p.slice(1).map((v,k)=>S.lerp(v,q[k+1],t))} return ks[ks.length-1].slice(1)};
S.hex=h=>[1,3,5].map(i=>parseInt(h.slice(i,i+2),16));
S.tint=(ks,x)=>{ if(x<=ks[0][0])return ks[0][1]; for(let i=1;i<ks.length;i++) if(x<=ks[i][0]){const p=ks[i-1],q=ks[i],t=(x-p[0])/(q[0]-p[0]),a=S.hex(p[1]),b=S.hex(q[1]);return 'rgb('+a.map((v,k)=>Math.round(S.lerp(v,b[k],t))).join()+')'} return ks[ks.length-1][1]};
root.classList.add('js'); if(S.reduce)root.classList.add('still');

/* ---- one loop for everything that follows the scroll; it sleeps when nothing moves ---- */
const subs=[]; let raf=0,last=0;
function loop(t){ raf=0; const dt=last?Math.min(60,t-last):16; last=t; let more=false; for(const f of subs) if(f(scrollY,dt)) more=true; if(more)S.kick(); else last=0 }
S.kick=()=>{ if(!raf)raf=requestAnimationFrame(loop) };
S.follow=f=>{ subs.push(f); S.kick(); return f };
S.near=(a,b,dt,k=.13)=>{ const n=a+(b-a)*(1-Math.pow(1-k,dt/16.7)); return Math.abs(b-n)<.0004?b:n };
addEventListener('scroll',S.kick,{passive:true}); addEventListener('resize',S.kick); addEventListener('load',S.kick);
/* how far an element has travelled: 0 when its top meets the top of the window, 1 when its bottom meets the bottom */
S.pass=el=>{ const r=el.getBoundingClientRect(); return r.height-innerHeight>1?S.clamp(-r.top/(r.height-innerHeight)):(r.top<=0?1:0) };
/* 0 as an element enters from below, 1 as it leaves above */
S.cross=el=>{ const r=el.getBoundingClientRect(); return S.clamp((innerHeight-r.top)/(innerHeight+r.height)) };
S.seen=(el,m=0)=>{ const r=el.getBoundingClientRect(); return r.bottom>-m&&r.top<innerHeight+m };
S.when=(el,fn,margin='0px',once=true)=>{ const o=new IntersectionObserver(es=>{ for(const e of es) if(e.isIntersecting){ fn(el); if(once)o.disconnect() } else if(!once) fn(el,true) },{rootMargin:margin}); o.observe(el); return o };

/* ---- frame player: transparent pictures on a canvas, coarse to fine, decoded only around where you are ---- */
S.Frames=class{
  constructor(cv,o){ this.cv=cv; this.c=cv.getContext('2d'); this.dir=o.dir; this.n=o.n; this.step=o.step||1; this.keep=o.keep||20; this.want=0; this.at=-1; this.way=1; this.blobs=[]; this.maps=new Map(); this.busy=new Set(); this.on=false; this.first=o.first; cv.width=o.w; cv.height=o.h }
  url(i){ return this.dir+String(i*this.step).padStart(4,'0')+'.webp' }
  start(){ if(this.on)return this; this.on=true; const c=navigator.connection||{}; this.thin=!!c.saveData||/2g|3g/.test(c.effectiveType||''); this.got=new Uint8Array(this.n); this.jobs=0; this.wake(); return this }
  /* what to fetch next: the picture being looked at, a loose set across the whole book, then everything a little ahead of the reader.
     Pages nobody scrolls to are never downloaded. */
  next(){ const w=this.want,far=this.thin?16:this.went?52:26,L=this.went&&!this.thin?4:8; let b=-1,bs=1e9;
    for(let i=0;i<this.n;i++){ if(this.got[i])continue; const d=(i-w)*this.way,q=d<0?-d*2:d; const s=q<=10?q:i%L===0||i===this.n-1?12+q*.05:q<=far?30+q+(i%2?8:0):1e9; if(s<bs){ bs=s; b=i } } return b }
  wake(){ while(this.jobs<(this.at<0?3:6)){ const i=this.next(); if(i<0)return; this.got[i]=1; this.jobs++; this.pull(i) } }
  async pull(i,again){ try{ const r=await fetch(this.url(i),{priority:this.at<0&&i===this.want?'high':'low'}); if(!r.ok)throw 0; this.blobs[i]=await r.blob(); if(Math.abs(i-this.want)<this.keep/2||this.at<0)this.decode() }catch(e){ if(!again)setTimeout(()=>this.pull(i,1),1500) } if(!again){ this.jobs--; this.wake() } }
  near(i){ for(let k=0;k<this.n;k++){ if(this.blobs[i-k])return i-k; if(this.blobs[i+k])return i+k } return -1 }
  decode(){ const a=[this.near(this.want)]; for(const k of [0,1,2,-1,3,4,-2,5,6,-3,7,8])a.push(this.want+k*this.way);
    for(const i of a){ if(this.busy.size>3)break; if(i<0||i>=this.n||!this.blobs[i]||this.maps.has(i)||this.busy.has(i))continue; this.busy.add(i);
      this.open(this.blobs[i]).then(m=>{ this.maps.set(i,m); this.trim(); this.paint() }).catch(()=>{}).finally(()=>{ this.busy.delete(i); if(this.maps.size<this.keep)this.decode() }) } }
  open(b){ if(self.createImageBitmap)return createImageBitmap(b); const m=new Image(); m.src=URL.createObjectURL(b); return m.decode().then(()=>m) }
  trim(){ while(this.maps.size>this.keep){ let f=-1,fd=-1; for(const k of this.maps.keys()){ const q=Math.abs(k-this.want); if(q>fd){fd=q;f=k} } const m=this.maps.get(f); this.maps.delete(f); m.close&&m.close() } }
  go(x){ const i=S.clamp(Math.round(x),0,this.n-1); if(i!==this.want){ this.way=i>this.want?1:-1; this.want=i; if(i>1)this.went=true } if(this.on){ this.decode(); this.paint(); this.wake() } }
  paint(){ let b=-1,bd=1e9; for(const k of this.maps.keys()){ const q=Math.abs(k-this.want); if(q<bd){bd=q;b=k} } if(b<0||b===this.at)return; this.at=b; const {cv,c}=this; c.clearRect(0,0,cv.width,cv.height); c.drawImage(this.maps.get(b),0,0,cv.width,cv.height); if(this.first){ const f=this.first; this.first=null; f() } }
};
/* play a run of frames in time rather than by scroll */
S.play=(fr,to,ms,ease=t=>1-Math.pow(1-t,2.2))=>{ const a=fr.pos||0,t0=performance.now(); fr.run=(fr.run||0)+1; const id=fr.run; const tick=t=>{ if(fr.run!==id)return; const e=S.clamp((t-t0)/ms); fr.pos=S.lerp(a,to,ease(e)); fr.go(fr.pos); if(e<1)requestAnimationFrame(tick) }; requestAnimationFrame(tick) };

/* ---- send a letter through FormSubmit; true only when it says the letter arrived ---- */
S.post=async f=>{ const c=self.AbortController?new AbortController():null,t=setTimeout(()=>c&&c.abort(),20000); try{ const r=await fetch(f.action.replace('formsubmit.co/','formsubmit.co/ajax/'),{method:'POST',headers:{Accept:'application/json'},body:new FormData(f),signal:c&&c.signal}); const a=await r.json(); return r.ok&&String(a.success)==='true' }catch(e){ return false }finally{ clearTimeout(t) } };

/* ---- arrivals ---- */
const io=new IntersectionObserver(es=>{ for(const e of es) if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target) } },{rootMargin:'0px 0px -12% 0px'});
S.arrive=(r=d)=>r.querySelectorAll('[data-in],.pop').forEach(e=>io.observe(e));

/* ---- the bar takes the colour of whatever is under it: put data-bar="ink" or "paper" on a section ---- */
S.bar=c=>{ if(S.bar.c!==c){ S.bar.c=c; root.style.setProperty('--bar',c==='ink'?'#16191d':c==='paper'?'#f6eedf':c) } };

/* ---- the contents page ---- */
const TOC=[['books','Guardians in the Gale','Poems, 2025','https://guardians.siddhantkumar.in/'],['','Sham No Varunah','Navy poems','sham-no-varunah/'],['','The Sky Remembers Their Names','Air Force poems','the-sky-remembers-their-names/'],['','Between the Two Armies','Nonfiction','between-the-two-armies/'],['','RescueWeaver','A rescue robot','projects/rescueweaver.html'],['in','124 build guides','IoT and AI','projects/'],['','Inspire Talent Hub','For students','index.html#inspire'],['','Peacock One','Business software','ventures/peacock-one.html'],['','Geo Terminal','Markets and geopolitics','ventures/geo-terminal.html'],['','Accolades','On record','index.html#accolades'],['in','27 letters','In full','index.html#letters'],['','Write to me','','contact/']];
function toc(){ const g=d.createElement('dialog'); g.className='toc'; g.setAttribute('aria-label','Contents');
  const link=h=>/^https?:/.test(h)?h:S.home+h.replace(/^index\.html#/,S.home.startsWith('file')?'index.html#':'#');
  g.innerHTML='<div class="toc-page"><div class="toc-top"><h2>Contents</h2><button type="button">Close</button></div><ol>'+TOC.map(t=>`<li><a class="${t[0]==='in'?'in':''}" href="${link(t[3])}">${t[1]}<span>${t[2]}</span></a></li>`).join('')+`</ol><div class="toc-side"><p>Siddhant Kumar. Poet, author, engineer, founder and researcher, from New Delhi.</p><p><a href="mailto:sid@siddhantkumar.in">sid@siddhantkumar.in</a></p></div></div>`;
  d.body.append(g); const shut=()=>{ if(!g.open)return; if(S.reduce)return g.close(); g.classList.add('shut'); setTimeout(()=>{ g.close(); g.classList.remove('shut') },330) };
  g.querySelector('button').onclick=shut; g.addEventListener('cancel',e=>{e.preventDefault();shut()}); g.addEventListener('click',e=>{ if(e.target.closest('a'))g.close() });
  d.querySelectorAll('[data-toc]').forEach(b=>b.addEventListener('click',e=>{ e.preventDefault(); g.showModal() })) }

/* ---- the motion switch ---- */
function motion(){ const mk=(tag,text,cls)=>{ const e=d.createElement(tag); if(cls)e.className=cls; e.textContent=text; return e },flip=()=>{ try{ localStorage.setItem('motion',S.reduce?'on':'off') }catch(e){} scrollTo({top:0,behavior:'instant'}); location.reload() };
  const end=d.querySelector('.foot-end'); if(end){ const b=mk('button',S.reduce?'Turn motion on':'Turn motion off'); b.type='button'; b.onclick=flip; end.append(b) }
  if(!S.reduce||wish==='off'||d.querySelector('main .doc'))return; const slip=mk('div','','slip'),b=mk('button','Play the full show','go'); b.type='button'; b.onclick=flip; slip.setAttribute('role','region'); slip.setAttribute('aria-label','Motion'); slip.append(mk('p',calm?'Motion is switched off on this device, so this is the quiet version.':'This browser is saving data, so this is the quiet version.'),b); const bar=d.querySelector('.bar'); bar?bar.after(slip):d.body.prepend(slip); S.follow(y=>{ slip.hidden=y>innerHeight*.5; return false }) }

/* over a full-screen scene (data-stage) the bar is clear. Anywhere else it leaves while you read down and returns as a strip when you scroll back up. */
function boot(){ toc(); motion(); S.arrive(); const bar=d.querySelector('.bar'),bars=[...d.querySelectorAll('[data-bar]')]; if(!bar||!bars.length)return; let was=scrollY,run=0;
  S.follow(y=>{ const dy=y-was; was=y; let at=null; for(let i=bars.length-1;i>=0;i--){ const r=bars[i].getBoundingClientRect(); if(r.top<=34&&r.bottom>34){ at=bars[i]; break } } if(!at)at=bars[0];
    const v=at.dataset.bar,calm=root.classList.contains('still'); if(v!=='own')S.bar(v); else if(calm)S.bar(at.dataset.calm||'paper'); run=dy*run>0?run+dy:dy; const clear=!calm&&'stage' in at.dataset&&at.getBoundingClientRect().bottom>innerHeight-22||y<24;
    if(clear)bar.classList.remove('up','strip'); else if(run>6&&!(bar.contains(d.activeElement)&&d.activeElement.matches(':focus-visible')))bar.classList.add('up'); else if(run<-14||run>6){ bar.classList.remove('up'); bar.classList.add('strip') } }) }
d.readyState==='loading'?d.addEventListener('DOMContentLoaded',boot):boot();
})();
