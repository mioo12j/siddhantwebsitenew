/* Sham No Varunah: the book opens, the tide comes in, four ships pass, the anchor goes down, and the rope begins. */
(function(){
'use strict';
const S=window.SK,d=document,$=(q,r=d)=>r.querySelector(q),$$=(q,r=d)=>[...r.querySelectorAll(q)],{clamp,lerp,ss,span,hump}=S;
const tall=()=>(innerWidth<700||innerWidth<900&&innerWidth<=innerHeight*1.5);

/* ================= the surface ================= */
const sail=$('.sail'),stage=$('.sail .stage');
if(sail&&!S.reduce){
  const N=79,open=S.book($('.bk'),'varunah',N),bk=$('.bk'),title=$('.title'),sa=$('.sa'),sun=$('.sun'),cl=$$('.cl'),under=$('.under'),drop=$('.drop'),letgo=$('.letgo');
  const wv=[['.w0',.60,.10,0],['.w1',.645,.17,.5],['.w2',.70,.30,1.1],['.w3',.755,.46,2.0],['.w5',.825,.70,.7],['.w7',.90,1,1.6]].map(([q,y,v,p])=>({e:$(q),y,v,p}));
  const legs=$$('.leg').map(e=>({e,h:$('h2',e),p:$('p',e),ship:$('.ship:last-of-type',e)})),plan=$('.plan');
  /* [enters, in place, leaves, gone] in screens of scroll */
  const L=[[3.0,3.5,4.05,4.5],[4.35,4.9,6.05,6.5],[6.35,6.85,7.4,7.85],[7.7,8.15,8.7,9.1]],LEN=10.6;
  const SKY=[[0,'#f0e2c3'],[2.4,'#f0e2c3'],[3.4,'#f3cfa0'],[4.6,'#efe3c8'],[6.2,'#cfe0dc'],[7.2,'#e9c9a2'],[8.4,'#e2917a'],[9.4,'#c96f63']];
  let sky='';
  S.pin(sail,LEN,(x,t)=>{ const W=innerWidth,H=innerHeight,T=tall(),tw=T?940:1500;
    open(span(.12,2.15,x)*(N-1));
    const c=S.tint(SKY,x); if(c!==sky){ sky=c; sail.style.setProperty('--sky',c) }
    S.bar(x>9.25?'paper':'ink');
    /* the tide, and later the dive */
    const dive=ss(9.0,10.55,x)*1.9*H; let i=0;
    for(const w of wv){ const up=ss(1.7+i*.1,2.75+i*.1,x),run=(x*.62*W*w.v+t*(10+26*w.v)+i*317)%tw; w.e.style.transform=`translate3d(${-run.toFixed(1)}px,${(H*(w.y+(1-up)*.62)-dive*(.62+w.v*.5)+Math.sin(t*.9+w.p*2.1)*H*.006*(1+w.v)).toFixed(1)}px,0)`; i++ }
    /* the book floats, then drifts away */
    const fl=ss(1.95,2.6,x),go=span(2.5,3.55,x),g=go*go; bk.style.transform=`translate(-50%,-50%) translate3d(${(-g*W*1.5).toFixed(1)}px,${((1-ss(.1,1.0,x))*H*(T?.045:.19)+fl*(Math.sin(t*1.1)*H*.010-H*(T?.02:.035))+g*H*.05).toFixed(1)}px,0) rotate(${(fl*Math.sin(t*.8)*.9-g*7).toFixed(2)}deg) scale(${(T?1:lerp(.84,1,ss(.1,1.0,x))).toFixed(4)})`; bk.style.visibility=go<1?'':'hidden';
    title.style.transform=`translate3d(${(-g*W*.5).toFixed(1)}px,0,0)`; title.style.opacity=(1-ss(2.45,2.95,x)).toFixed(3); title.style.visibility=x<3?'':'hidden';
    /* weather */
    const day=span(2.7,9.2,x); sun.style.opacity=ss(2.6,3.2,x)*(1-ss(9.2,9.7,x)); sun.style.transform=`translate3d(${(T?W*(.60-day*.42):W*(.70-day*.17)).toFixed(1)}px,${(H*(T?.67-Math.sin(day*Math.PI)*.18:.62-Math.sin(day*Math.PI)*.30)-dive*.6).toFixed(1)}px,0)`;
    cl.forEach((e,k)=>{ e.style.opacity=ss(2.9,3.5,x)*(1-ss(9.1,9.6,x)); e.style.transform=`translate3d(${(W*(1.05+k*.7)-((x-2.6)*W*(.17+k*.05)+t*(4+k*3))%(W*2.1)).toFixed(1)}px,${(H*(T?.47+k*.055:.33+k*.10)-dive*.55).toFixed(1)}px,0)` });
    /* four ships */
    legs.forEach((l,k)=>{ const [a,b,m,n]=L[k],on=x>a-.05&&x<n+.6; l.ship.style.visibility=on?'':'hidden'; if(k===1)plan.style.visibility=on?'':'hidden'; if(!on){ l.h.style.opacity=l.p.style.opacity=0; return }
      const o=Math.min(ss(a+.12,b,x),1-ss(m,m+.3,x)); l.h.style.opacity=l.p.style.opacity=o.toFixed(3); l.h.style.transform=`translate3d(${((1-ss(a+.1,b,x))*W*.10-ss(m,n,x)*W*.12).toFixed(1)}px,0,0)`; l.p.style.transform=`translate3d(${((1-ss(a+.15,b+.05,x))*W*.16-ss(m,n,x)*W*.18).toFixed(1)}px,0,0)`;
      const sw=l.ship.offsetWidth,sh=l.ship.offsetHeight,home=(W-sw)*(T?.5:.42),from=-sw*1.15,to=W+sw*.2,e1=ss(a-.05,b+.1,x),e2=span(m-.05,n+.35,x),px=k===1?home+e2*e2*(to-home):lerp(from,home,e1)+e2*e2*(to-home);
      const line=H*(T?.72:.735),sink=k===3?.62:k===0?.90:.86,bob=Math.sin(t*1.05+k*1.7)*H*.007,roll=Math.sin(t*.83+k)*(k===0?2.2:k===3?5:.8)+(k===0?-1:0); let py=line-sh*sink+bob-dive*.72;
      if(k===1){ /* drawn first, then built, then launched */ const dr=ss(a-.1,b,x),bu=ss(5.15,5.62,x),la=ss(5.55,6.0,x); py=lerp(H*(T?.455:.29),line-sh*sink+bob,la); const ps=l.ship.offsetWidth/1400*1.12; plan.style.opacity=(dr*(1-ss(5.3,5.72,x))).toFixed(3); plan.style.clipPath=`inset(0 ${((1-dr)*100).toFixed(2)}% 0 0)`; plan.style.transform=`translate3d(${(px-60/1400*sw).toFixed(1)}px,${(py-60/1400*sw).toFixed(1)}px,0)`;
        l.ship.style.opacity=bu.toFixed(3); l.ship.style.transform=`translate3d(${px.toFixed(1)}px,${py.toFixed(1)}px,0) perspective(1400px) rotateX(${((1-bu)*46).toFixed(2)}deg) rotate(${(roll*la).toFixed(2)}deg)`; return }
      l.ship.style.transform=`translate3d(${px.toFixed(1)}px,${py.toFixed(1)}px,0) rotate(${roll.toFixed(2)}deg)` });
    /* let go the anchor */
    const ld=Math.min(ss(9.0,9.25,x),1-(T?ss(9.55,9.8,x):ss(9.42,9.6,x))); letgo.style.opacity=ld.toFixed(3); letgo.style.transform=`translate3d(0,${(-dive*(T?.35:.18)).toFixed(1)}px,0)`;
    const fall=span(9.1,10.6,x),dh=drop.offsetHeight; drop.style.transform=`translate(-50%,${(lerp(-dh*1.3,H*.36,ss(9.05,9.8,x))+ss(9.75,10.6,x)*(H*.64+dh*.12)).toFixed(1)}px) rotate(${(Math.sin(t*1.3)*2.4*(1-fall)).toFixed(2)}deg)`; drop.style.transformOrigin='50% -60vh';
    under.style.opacity=ss(9.35,10.05,x).toFixed(3) })
}

/* where the anchor's rope comes down right through the menu, the menu makes way */
if(!S.reduce){ const sail=$('.sail'),bar=$('.bar'); if(sail&&bar)S.follow(()=>{ const r=sail.getBoundingClientRect(),q=$('nav a',bar),hit=tall()||!q||!q.offsetWidth||q.getBoundingClientRect().left<innerWidth/2+24; bar.classList.toggle('gone',hit&&-r.top>innerHeight*9.05&&r.bottom>40); return false }) }

/* ================= the rope ================= */
const des=$('.descent'),cv=$('.rope');
if(des&&cv){
  const rope=S.pic('sea/rope.webp'),knots=S.pic('sea/knots.webp'),KW=291,KH=408,RW=69,RH=466; let ks=[],end=0,ax=0,vel=0,py=scrollY,amp=0,tm=0,g0=1e9,g1=1e9;
  const lay=()=>{ const o=des.getBoundingClientRect().top; ks=$$('.knot',des).map((e,i)=>{ const h=$('h3',e).getBoundingClientRect(),r=e.getBoundingClientRect(); return {y:(tall()?h.top+h.height*.5:r.top+r.height*.5)-o,k:(i*7+((i*i)%5))%5,f:i%3===1} }); const a=$('.anchor',des).getBoundingClientRect(),g=$('.khukri',des).getBoundingClientRect(); /* on a phone the rope would cross the words of this section, so it stops before it and starts again after it */ g0=tall()?g.top-o+innerHeight*.26:1e9; g1=tall()?g.bottom-o:1e9; end=a.top-o+a.height*.07; ax=a.left+a.width*(tall()?.44:.455)-cv.getBoundingClientRect().left };
  lay(); addEventListener('resize',lay); addEventListener('load',lay); d.fonts&&d.fonts.ready.then(lay); S.when(des,lay,'600px');
  S.follow((y,dt)=>{ const r=des.getBoundingClientRect(); if(r.bottom<-40||r.top>innerHeight+40){ py=y; return false }
    const {c,w,h}=S.fit(cv,2),T=tall(),sc=(T?23:30)/RW,tile=RH*sc,cx=T?w*.155:w/2,box=cv.getBoundingClientRect(),off=box.top-r.top; if(!S.reduce)tm+=dt/1000;
    vel=lerp(vel,clamp((y-py)/dt*16,-60,60),.12); py=y; amp=lerp(amp,Math.abs(vel),.06);
    const A=(T?3.4:8)+amp*(T?.10:.30),sway=q=>{ const calm=ss(0,h*.7,q)*(1-ss(end-h*.6,end-40,q)); return calm*A*(Math.sin(q*.0041+tm*.62)*.62+Math.sin(q*.0017-tm*.37)*.8)+(ax-cx)*ss(end-(T?300:240),end,q) };
    c.clearRect(0,0,w,h); if(!rope.complete||!knots.complete||!rope.naturalWidth)return true;
    const st=7,y0=Math.max(0,-off); for(let q=y0;q<h&&q+off<end;q+=st){ const Y=q+off; if(Y>g0&&Y<g1)continue; const sy=(Y%tile)/sc,n=Math.min(st+.8,h-q,end-Y),sh=n/sc; const x=cx+sway(Y)-RW*sc/2; if(sy+sh<=RH)c.drawImage(rope,0,sy,RW,sh,x,q,RW*sc,n); else{ const a=RH-sy; c.drawImage(rope,0,sy,RW,a,x,q,RW*sc,a*sc); c.drawImage(rope,0,0,RW,sh-a,x,q+a*sc,RW*sc,n-a*sc) } }
    if(g1<1e8&&g1-off<h&&g1-off+h*.14>0){ const a=g1-off,g=c.createLinearGradient(0,a,0,a+h*.14); g.addColorStop(0,'#000'); g.addColorStop(1,'transparent'); c.globalCompositeOperation='destination-out'; c.fillStyle=g; c.fillRect(0,a-8,w,h*.14+8); c.globalCompositeOperation='source-over' }
    const kw=KW*sc*1.10,kh=KH*sc*1.10; for(const k of ks){ const q=k.y-off; if(q<-kh||q>h+kh)continue; const x=cx+sway(k.y),tw=(sway(k.y+30)-sway(k.y-30))/60; c.save(); c.translate(x,q); c.rotate(-Math.atan(tw)); if(k.f)c.scale(-1,1); c.drawImage(knots,k.k*KW,0,KW,KH,-kw/2,-kh/2,kw,kh); c.restore() }
    return !S.reduce });
  if(!S.reduce){ const io=new IntersectionObserver(es=>{ for(const e of es)if(e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target) } },{rootMargin:'0px 0px -14% 0px'}); $$('.knot').forEach(e=>io.observe(e)) }
}

/* ================= one hundred and ninety-four lights ================= */
const kh=$('.khukri'),lc=kh&&$('canvas',kh);
if(kh){
  let pts=[],key=''; const N=194;
  const spread=(w,h,T)=>{ let s=1947; const R=()=>(s=(s*16807)%2147483647)/2147483647,ct=$('.black-copy',kh).offsetTop,top=h*(S.reduce?.03:.09),bot=S.reduce?h*.97:T?h*.56:h*.94,a=[]; const ok=(x,y)=>y>top&&y<bot&&x>w*.03&&x<w*.97&&(S.reduce||T||!(x<Math.min(w*.46+28,w*.03+600)&&y>Math.min(h*.44,ct-16))); let area=0; for(let i=0;i<4000;i++)if(ok(R()*w,R()*h))area++; let g=Math.sqrt(area/4000*w*h/N)*.86; for(let k=0;a.length<N&&k<90000;k++){ const x=R()*w,y=R()*h; if(!ok(x,y))continue; let c=true; for(const p of a)if((p.x-x)**2+(p.y-y)**2<g*g){ c=false; break } if(c)a.push({x,y,o:R(),f:R()*6.28}); else if(k%700===699)g*=.965 } a.sort((p,q)=>p.o-q.o); return a };
  S.follow((y,dt)=>{ const r=kh.getBoundingClientRect(); if(r.bottom<0||r.top>innerHeight)return false; const {c,w,h}=S.fit(lc,2),T=tall(),k=w+'x'+h; if(k!==key){ key=k; pts=spread(w,h,T) }
    const p=S.reduce?1:clamp((-r.top+innerHeight*.10)/(r.height-innerHeight*1.35)),t=S.reduce?0:performance.now()/1000,lit=p*(N+6); c.clearRect(0,0,w,h); c.globalCompositeOperation='lighter';
    for(let i=0;i<pts.length;i++){ const on=clamp(lit-i,0,1); if(!on)break; const q=pts[i],x=q.x+Math.sin(t*.4+q.f)*1.6,yy=q.y+Math.sin(t*.7+q.f*2)*1.8,fl=.86+.14*Math.sin(t*2.1+q.f*3),R=T?12:20; const g=c.createRadialGradient(x,yy,0,x,yy,R); g.addColorStop(0,`rgba(255,226,170,${(on*.95).toFixed(3)})`); g.addColorStop(.13,`rgba(255,196,110,${(on*.62*fl).toFixed(3)})`); g.addColorStop(.42,`rgba(226,120,50,${(on*.17*fl).toFixed(3)})`); g.addColorStop(1,'rgba(180,70,20,0)'); c.fillStyle=g; c.fillRect(x-R,yy-R,R*2,R*2); c.fillStyle=`rgba(255,244,220,${on})`; c.beginPath(); c.arc(x,yy,T?1.4:2.1,0,6.3); c.fill();
      /* its reflection on the water */ c.fillStyle=`rgba(255,190,110,${(on*.10*fl).toFixed(3)})`; for(let m=1;m<4;m++)c.fillRect(x-4+Math.sin(t*1.7+m+q.f)*1.5,yy+R*.5+m*4,8-m*1.4,1) }
    return !S.reduce })
}
})();
