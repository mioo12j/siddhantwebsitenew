/* The Sky Remembers Their Names: one day in the sky. First light, the runway, names across the blue, dusk, 94 stars. */
(function(){
'use strict';
const S=window.SK,d=document,$=(q,r=d)=>r.querySelector(q),$$=(q,r=d)=>[...r.querySelectorAll(q)],{clamp,lerp,ss,span}=S;
const tall=()=>(innerWidth<700||innerWidth<900&&innerWidth<=innerHeight*1.5),TAU=Math.PI*2,rnd=s=>{ let a=s; return ()=>(a=(a*16807)%2147483647)/2147483647 };
const grain=S.pic('grain.webp');

/* ================= the sky is cut paper: rings around the sun ================= */
const RR=[.062,.165,.28,.41,.555,.72,.92],tints=ks=>Array.from({length:8},(_,i)=>ks.map(k=>[k[0],k[1][i]]));
function rings(c,w,h,cx,cy,k,cols){ const D=Math.hypot(w,h)*k; c.fillStyle=cols[7]; c.fillRect(0,0,w,h);
  for(let i=6;i>=0;i--){ const r=RR[i]*D; for(const [lw,a] of [[30,.030],[16,.045],[6,.07]]){ c.strokeStyle=`rgba(6,24,60,${a})`; c.lineWidth=lw; c.beginPath(); c.arc(cx,cy+4,r+1,0,TAU); c.stroke() }
    c.fillStyle=cols[i]; c.beginPath(); c.arc(cx,cy,r,0,TAU); c.fill(); c.strokeStyle='rgba(255,255,255,.3)'; c.lineWidth=1.25; c.beginPath(); c.arc(cx,cy,Math.max(0,r-.7),0,TAU); c.stroke() } }
/* the menu is cream on dark rings and navy on light ones. A link takes the ink that reads better on all it covers;
   the name and the button change ink exactly where the edge of a ring crosses them */
const NAVY='#041231',CREAM='#f8f3e8',bar=$('.bar'),bits=bar?$$('.bar-name,nav a,button',bar):[]; let at=[];
const place=()=>{ at=bits.map(e=>{ const r=e.getBoundingClientRect(); return r.width?[r.left,r.width]:null }) },ink=v=>v>.18?NAVY:CREAM; place(); addEventListener('resize',place); if(d.fonts)d.fonts.ready.then(place);
const lum=c=>{ const v=c[0]==='#'?S.hex(c):c.match(/\d+/g).map(Number),f=v.map(n=>(n/=255)<=.03928?n/12.92:((n+.055)/1.055)**2.4); return .2126*f[0]+.7152*f[1]+.0722*f[2] };
const menu=(w,h,sx,sy,sk,cols)=>{ const D=Math.hypot(w,h)*sk,ls=cols.map(lum),on=x=>{ const r=Math.hypot(x-sx*w,27-sy*h)/D; let i=0; while(i<7&&r>RR[i])i++; return ls[i] };
  bits.forEach((e,k)=>{ if(!at[k])return; const [l,W]=at[k]; let c,g='';
    if(e.closest('nav')){ const v=[.08,.5,.92].map(q=>on(l+W*q)); c=(Math.min(...v)+.05)/.0568>.949/(Math.max(...v)+.05)*(e._c===NAVY?.9:1.1)?NAVY:CREAM }
    else { const n=Math.ceil(W/2),s=[]; for(let j=0;j<=n;j++){ const q=ink(on(l+W*j/n)),z=s[s.length-1]; if(!z||z[0]!==q)s.push([q,j/n*100]) } c=ink(on(l+W/2)); if(s.length>1)g=`linear-gradient(90deg,${s.map(([q,a],i)=>`${q} ${a.toFixed(1)}% ${(i+1<s.length?s[i+1][1]:100).toFixed(1)}%`).join()})` }
    if(e._c!==c){ e._c=c; e.style.setProperty('--c',c) } if(e._g!==g){ e._g=g; e.style.setProperty('--two',g||'none'); e.classList.toggle('two',!!g) } }) };
/* there is a middle blue on which neither cream nor navy reads well: rings that would sit in it are taken a little deeper */
const rgb=c=>c[0]==='#'?S.hex(c):c.match(/\d+/g).map(Number),mixed=(v,z,a)=>'rgb('+v.map((n,k)=>Math.round(S.lerp(n,z[k],a))).join()+')',seen=new Map();
const tone=(c,k=1)=>{ k=Math.round(k*20)/20; const key=c+k; let o=seen.get(key); if(o)return o; const L=lum(c),v=rgb(c),A=S.lerp(.25,.21,k),B=S.lerp(.28,.24,k); o=c; if(L>.12&&L<B){ const T=S.lerp(.12+(L-.12)*.27,L,S.ss(A,B,L)),z=T<L?[8,42,86]:[226,240,250]; let a=0,b=1; for(let i=0;i<9;i++){ const m=(a+b)/2; if((lum(mixed(v,z,m))-T)*(T<L?1:-1)>0)a=m; else b=m } o=mixed(v,z,b) } if(seen.size>900)seen.clear(); seen.set(key,o); return o };
const deep=(c,a)=>mixed(rgb(c),[11,58,107],a);
if(bar)S.follow(()=>{ const on=!S.reduce&&[$('.fly'),$('.century')].some(e=>{ const r=e.getBoundingClientRect(); return r.top<30&&r.bottom>30 }); bar.classList.toggle('lit',on); if(!on)bar.classList.remove('gone'); return false });
function paper(c,w,h){ if(!grain.complete||!grain.naturalWidth)return false; const p=c._p||(c._p=c.createPattern(grain,'repeat')); c.globalCompositeOperation='multiply'; c.fillStyle=p; c.fillRect(0,0,w,h); c.globalCompositeOperation='source-over'; return true }

/* ================= first light to noon ================= */
const fly=$('.fly');
if(fly&&!S.reduce){
  const N=82,open=S.book($('.fly .bk'),'sky',N),air=$('.air',fly),ink=$('.ink',fly),bk=$('.bk',fly),title=$('.title',fly),n33=$('.first h2'),p33=$('.first p'),bi=$$('.bi'),gh=$('.ground h2'),gp=$('.ground>p'),tar=$('.tar'),puffs=$$('.puffs img'),f1=$('.f1'),f2=$('.f2'),jets=$$('.jet'),names=$$('.names li'),marble=$('.marble');
  const N0=11.0,ST=1.08,END=N0+names.length*ST,LEN=END+1.5;
  const COL=tints([[0,['#fff6dd','#ffe3ad','#ffcb99','#ecdcc6','#b5d3e5','#4489c6','#3079b8','#246eac']],[2.3,['#fff8e4','#ffedc6','#fbdfbb','#dbe3e4','#a9cfe8','#4489c6','#3079b8','#246eac']],[3.3,['#fff3cf','#7db7e1','#64a6d8','#4e95cc','#3b84bd','#2f77b1','#266ca6','#1f629b']],[9.6,['#fffaf0','#7db7e2','#62a4d7','#4891ca','#3782bc','#2c76b0','#236aa4','#1b6097']],[12,['#ffffff','#5fa3d6','#458ec7','#327eb8','#2872ab','#20679f','#1a5d93','#155486']]]);
  const SUN=[[0,.5,1.12,.75],[2.2,.5,1.10,.77],[3.3,.60,.135,.62],[4.6,.61,.135,.6],[5.5,.775,.135,.6],[7,.78,.14,.66],[9.6,.72,.02,.9],[12,.74,-.16,1.25],[19,.70,-.22,1.3]],SUNT=[[0,.5,1.12,1.02],[2.2,.5,1.03,1.10],[3.3,.50,.87,.66],[4.6,.52,.85,.62],[5.3,.84,.43,.40],[6.9,.84,.42,.42],[7.9,.84,.24,.72],[9.6,.8,.02,.9],[12,.74,-.16,1.25],[19,.70,-.22,1.3]];
  /* the runway and its paint. "33" for 1933. */
  const no=d.createElement('li'); no.setAttribute('aria-hidden','true'); no.textContent='33'; tar.prepend(no); const marks=$$('li',tar); let mw=[],mh=[];
  let h1b=0,pl=0,pt=0,gb=null,yb=[]; const h1=$('h1',title),h1p=$('p',title); const measure=()=>{ mw=marks.map(e=>e.offsetWidth); mh=marks.map(e=>e.offsetHeight); h1b=h1?h1.offsetTop+h1.offsetHeight:0; if(h1p){ pl=h1p.offsetLeft; pt=h1p.offsetTop } if(gp)gb=[gp.offsetLeft,gp.offsetTop,gp.offsetWidth,gp.offsetHeight]; if(p33){ const r=d.createRange(),o=p33.getBoundingClientRect(),X=p33.offsetLeft-o.left,Y=p33.offsetTop-o.top; r.selectNodeContents(p33); yb=[...r.getClientRects()].map(q=>[q.left+X,q.top+Y,q.right+X,q.bottom+Y]) } };
  /* names, punched out of white paper */
  let made=[],key='';
  function make(i,w,h){ const T=tall(),L=(T&&names[i].dataset.t||names[i].dataset.w).split('|'),o=d.createElement('canvas'),q=o.getContext('2d',{willReadFrequently:true}); let fs=100; q.font='700 100px Sky'; const wide=Math.max(...L.map(s=>q.measureText(s).width))/100*1.03; fs=Math.min(w*(T?.91:.84)/wide,h*(T?(L.length>2?.115:.15):L.length>2?.155:.215)); const lh=fs*1.0,W=Math.ceil(w),Ht=Math.ceil(lh*L.length+fs*.3); o.width=W; o.height=Ht; q.font=`700 ${fs}px Sky`; q.textAlign='center'; q.textBaseline='alphabetic'; if('letterSpacing' in q)q.letterSpacing=(fs*.022).toFixed(2)+'px';
    L.forEach((s,k)=>q.fillText(s,w/2,fs*.80+k*lh)); const im=q.getImageData(0,0,W,Ht).data,st=Math.max(3.1,fs*.0735),r=st*.515,R=rnd(77+i*13),pts=[]; const on=(x,y)=>x>0&&y>0&&x<W&&y<Ht&&im[((y|0)*W+(x|0))*4+3]>120; let row=0;
    for(let y=st*.5;y<Ht;y+=st*.866,row++)for(let x=(row%2?.5:0)*st;x<W;x+=st){ let n=0; for(let a=0;a<6;a++)if(on(x+Math.cos(a*1.047)*r*.62,y+Math.sin(a*1.047)*r*.62))n++; if(n>=5)pts.push({x,y,l:Math.min(L.length-1,Math.floor((y-fs*.04)/lh)),a:R(),b:R(),c:R()}) }
    const D=Math.min(devicePixelRatio||1,2),pad=r*.9,sz=(r+pad)*2,sp=d.createElement('canvas'); sp.width=sp.height=Math.ceil(sz*D); const z=sp.getContext('2d'); z.scale(D,D); z.fillStyle='rgba(6,30,66,.12)'; for(let k=0;k<4;k++){ z.beginPath(); z.arc(r+pad+r*.12,r+pad+r*.30,r*(.86+k*.11),0,TAU); z.fill() } const g=z.createLinearGradient(0,pad,0,pad+r*2); g.addColorStop(0,'#ffffff'); g.addColorStop(1,'#e9eef2'); z.fillStyle=g; z.beginPath(); z.arc(r+pad,r+pad,r,0,TAU); z.fill();
    return {pts,L,fs,lh,sp,sz,top:h*(T?.375:.40)-lh*L.length/2,wide:wide*fs,line:L.map(s=>q.measureText(s).width)} }
  let ready=false; (d.fonts?Promise.all([d.fonts.load('700 100px Sky'),d.fonts.load('800 100px Sky')]):Promise.resolve()).then(()=>{ ready=true; measure(); S.kick() }); addEventListener('resize',()=>{ measure() });
  let sig='';

  S.pin(fly,LEN,(x,t)=>{ const W=innerWidth,T=tall(),{c,w,h}=S.fit(air,1.75),H=h;
    open(span(.10,2.12,x)*(N-1));
    /* the sky, then the ground under it */
    const lift=ss(9.3,10.5,x),hy=lerp(1.3*h,.445*h,ss(4.75,5.5,x))+lift*lift*1.5*h,f=h,U=h/900,cam=.28*h*(1+lift*lift*4.5),W0=Math.min(.37*h,.262*w),run=span(5.0,9.55,x),dist=Math.pow(run,1.45)*12100*U;
    let [sx,sy,sk]=S.keys(T?SUNT:SUN,x); if(!T&&x<3.3){ /* the pale ring starts under the title and is wide enough to hold all of the small text */ const D=Math.hypot(w,h)*RR[4],a=sx*w-pl+12,b=h1b+24-pt,k=ss(2.2,3.2,x); if(b<-60)sk=Math.max(sk,lerp(Math.min(1.1,(a*a+b*b-64)/(-2*b-16)/D),sk,k)); sy=Math.max(sy,lerp((h1b+16+D*sk)/h,sy,k)) }
    if(T&&yb.length&&x>2.9&&x<5.1){ /* on tall screens the pale rings open until every line of the small text lies on them */ const X=sx*w,Y=sy*h,n=Math.max(...yb.map(([l,o,r,b])=>Math.hypot(Math.max(X-l,r-X),Math.max(Math.abs(Y-o),Math.abs(b-Y)))))+12; sk=lerp(sk,Math.max(sk,n/(RR[3]*Math.hypot(w,h))),ss(2.9,3.3,x)*(1-ss(4.75,5.1,x))) }
    if(!T&&gb&&x>4.6&&x<8.2){ /* looking down at the runway the sun goes up to the edge, and its pale ring opens around the small text */ const [l,o,b,e]=gb,k=ss(4.6,5.25,x)*(1-ss(7,8.2,x)),a=b/2+10,q=e+26,A=RR[1]**2-RR[0]**2,B=2*RR[0]*q+12*RR[1],D=(B+Math.sqrt(B*B+4*A*(a*a+q*q-36)))/(2*A); sx=lerp(sx,(l+b/2)/w,k); sy=lerp(sy,(o-16-RR[0]*D)/h,k); sk=lerp(sk,D/Math.hypot(w,h),k) }
    const s=[x.toFixed(3),w,h,h1b,grain.complete].join(); const up33=x>4.6&&x<5.4?.47*H-ss(4.6,5.3,x)*H*1.1:1e4,half=(T?.139:Math.min(.139*W,.288*H))*(T?W:1),dk=T?.38*Math.min(ss(4.9,5.6,x),1-ss(8.5,9.3,x)):.17*Math.min(ss(4.8,5.3,x),1-ss(7,7.9,x)); const cols=COL.map((k,i)=>{ const v=S.tint(k,x); return tone(dk&&i>(T?0:1)?deep(v,dk):v,span(2.3,3,x)) }); S.bar('paper'); menu(w,h,sx,sy,sk,cols); if(bar)bar.classList.toggle('gone',Math.abs(up33-27)<half+46||x>10.38&&x<11.08); if(s!==sig){ sig=s; const tilt=lift*(1-lift)*.35; c.save(); if(tilt){ c.translate(w/2,h/2); c.rotate(tilt); c.scale(1.35,1.35); c.translate(-w/2,-h/2) } rings(c,w,h,sx*w,sy*h,sk,cols); if(hy<h)land(c,w,h,hy,f,cam,W0,U,dist); c.restore(); paper(c,w,h) }
    /* title and book part company */
    const g=span(2.18,3.0,x),g2=g*g; title.style.transform=`translate3d(0,${(-g2*H*.7).toFixed(1)}px,0)`; title.style.opacity=(1-ss(2.15,2.48,x)).toFixed(3); title.style.visibility=x<2.5?'':'hidden';
    bk.style.transform=`translate(-50%,-50%) translate3d(0,${((1-ss(.1,1.0,x))*H*(T?.03:.10)+Math.sin(t*1.05)*H*.006+g2*H*1.25).toFixed(1)}px,0) rotate(${(-g2*8).toFixed(2)}deg) scale(${(T?1:lerp(.88,1,ss(.1,1.0,x))).toFixed(4)})`; bk.style.visibility=g<1?'':'hidden';
    /* 1933 */
    const on33=x>2.5&&x<5.4; n33.style.visibility=p33.style.visibility=on33?'':'hidden'; if(on33){ n33.style.transform=`translate(-50%,-50%) translate3d(0,${((1-ss(2.6,3.4,x))*H*1.05-ss(4.6,5.3,x)*H*1.1).toFixed(1)}px,0)`; p33.style.opacity=Math.min(ss(3.25,3.6,x),1-ss(4.55,4.85,x)).toFixed(3) }
    const PL=T?[[0,.17,.62],[.46,.25,.70],[.20,.52,.94],[.74,.60,1.02]]:[[0,.14,.66],[.30,.25,.74],[.13,.46,.98],[.48,.50,1.06]]; bi.forEach((e,k)=>{ const q=span(2.8,5.25,x),bw=e.offsetWidth; e.style.visibility=q>0&&q<1?'':'hidden'; if(q<=0||q>=1)return; const [ox,oy,sc]=PL[k]; e.style.transform=`translate3d(${(lerp(W*1.12,-W*(T?1.5:1.0)-bw,q*.5+ss(0,1,q)*.5)+ox*W).toFixed(1)}px,${(oy*H+Math.sin(t*1.1+k*1.9)*H*.010).toFixed(1)}px,0) rotate(${(Math.sin(t*.9+k*2.3)*1.7+(k%3===0?6:14)).toFixed(2)}deg) scale(${sc})` });
    /* the runway: lines painted on tar, read at speed */
    const go=Math.min(ss(5.2,5.6,x),1-ss(6.7,7.0,x)); gh.style.opacity=gp.style.opacity=go.toFixed(3); gh.style.transform=gp.style.transform=`translate3d(0,${(-ss(6.6,7.1,x)*H*.10).toFixed(1)}px,0)`;
    const dmin=hy<h?f*cam/(h-hy):1e9,LG=.50*h; marks.forEach((e,k)=>{ const near=(k?1950+(k-1)*1330:1120)*U-dist,len=k?LG:LG*.62,vis=ready&&hy<h*1.05&&near+len>dmin*.96&&near<6200*U&&x>4.9; e.style.visibility=vis?'visible':'hidden'; if(!vis)return; const sc=k?Math.min(1.62*W0/mw[k],.0112*W0):.62*W0/mw[k],el=len/(mh[k]*sc); e.style.opacity=(1-ss(3600*U,5800*U,near)).toFixed(3); e.style.transform=`translate3d(0,${hy.toFixed(2)}px,0) perspective(${f.toFixed(1)}px) translate3d(0,${cam.toFixed(2)}px,${(f-near).toFixed(1)}px) rotateX(90deg) scale(${sc.toFixed(5)},${(sc*el).toFixed(5)}) translate(-50%,-100%)` });
    /* up through the clouds */
    puffs.forEach((e,i)=>{ const q=span(9.8+i*.1,10.75+i*.1,x),v=q>0&&q<1; e.style.visibility=v?'':'hidden'; if(!v)return; const D=[[-.75,-.25],[.8,.1],[-.35,.6],[.55,-.6],[.95,.6],[-1,.45]][i],k=q*q; e.style.opacity=(Math.min(1,q*6)*(1-ss(.88,1,q))).toFixed(3); e.style.transform=`translate(-50%,-50%) translate3d(${(D[0]*W*(.06+k*1.15)).toFixed(1)}px,${(D[1]*H*(.05+k*1.1)).toFixed(1)}px,0) scale(${(.12+k*2.6).toFixed(4)})` });
    [[f1,.845,T?760:1180,7,1],[f2,.905,T?1000:1680,13,0]].forEach(([e,y,tw,v,k])=>{ const u=ss(10.35+k*.1,11.15+k*.1,x); e.style.visibility=u>0?'':'hidden'; if(u)e.style.transform=`translate3d(${(-((t*v+x*70*(2-k)+k*300)%tw)).toFixed(1)}px,${((lerp(1.02,y,u)-1)*H+tw*.2).toFixed(1)}px,0)` });
    /* names */
    write(x,t,W,H,T); const mq=ss(END+.05,END+.4,x); marble.style.opacity=mq.toFixed(3); marble.style.visibility=mq>0?'':'hidden' });

  function land(c,w,h,hy,f,cam,W0,U,dist){ const cx=w/2,far=60000*U,near=Math.max(1,f*cam/(h-hy+4)),Y=q=>hy+f*cam/q,X=(v,q)=>cx+f*v/q,quad=(a,b,p,q,col)=>{ if(q<=near)return; if(p<near)p=near; c.fillStyle=col; c.beginPath(); c.moveTo(X(a,p),Y(p)); c.lineTo(X(b,p),Y(p)); c.lineTo(X(b,q),Y(q)); c.lineTo(X(a,q),Y(q)); c.fill() };
    /* hills of cut paper on the horizon */
    const hill=(a,col,s)=>{ c.beginPath(); c.moveTo(-20,hy+2); for(let i=0;i<=26;i++){ const u=i/26; c.lineTo(u*(w+40)-20,hy-h*a*(.45+.55*Math.abs(Math.sin(u*7.3*s+s*2)*Math.cos(u*3.1+s)))) } c.lineTo(w+20,hy+2); c.closePath(); c.shadowColor='rgba(8,30,60,.28)'; c.shadowBlur=10; c.shadowOffsetY=2; c.fillStyle=col; c.fill(); c.shadowColor='transparent' };
    hill(.085,'#7fa9b8',1); hill(.05,'#6c9a86',1.7);
    c.fillStyle='#93a86c'; c.fillRect(-w*.3,hy,w*1.6,h-hy+60); const gs=420*U,wd=w*far/f; for(let k=Math.floor((dist+near)/gs);k*gs<dist+near+gs*26;k++)if(k%2)quad(-9000*U,9000*U,k*gs-dist,(k+1)*gs-dist,'#879d62');
    quad(-W0*1.16,W0*1.16,near,far,'#6f7475'); quad(-W0*1.05,W0*1.05,near,far,'#3b4148');
    for(const s of [-1,1])quad(s*W0*.985,s*W0*1.005,near,far,'#f3eddd');
    /* threshold, touchdown bars, centre line between the words */
    const st=560*U-dist; if(st+420*U>near)for(let i=0;i<6;i++)for(const s of [-1,1]){ const a=s*W0*(.12+i*.14); quad(a,a+s*W0*.085,st,st+380*U,'#f3eddd') }
    for(let k=0;k<9;k++){ const q=(1950+k*1330)*U-dist-430*U; if(q+300*U>near&&q<9000*U)for(let j=0;j<2;j++)quad(-W0*.016,W0*.016,q+j*170*U,q+j*170*U+110*U,'#f3eddd') }
    for(let q=(12700*U-dist);q<40000*U;q+=300*U)if(q+160*U>near&&q<16000*U)quad(-W0*.016,W0*.016,q,q+160*U,'#f3eddd');
    const ls=330*U; for(let k=Math.floor((dist+near)/ls)+1,n=0;n<24;k++,n++){ const q=k*ls-dist; if(q<near)continue; for(const s of [-1,1]){ const r=Math.max(1.1,f*6*U/q); c.fillStyle='rgba(30,40,40,.35)'; c.beginPath(); c.arc(X(s*W0*1.11,q),Y(q)+r*.5,r*1.1,0,TAU); c.fill(); c.fillStyle='#ffe9b0'; c.beginPath(); c.arc(X(s*W0*1.11,q),Y(q)-r*.6,r,0,TAU); c.fill() } }
    const hz=c.createLinearGradient(0,hy-h*.05,0,hy+h*.16); hz.addColorStop(0,'rgba(205,226,238,0)'); hz.addColorStop(.25,'rgba(205,226,238,.55)'); hz.addColorStop(1,'rgba(205,226,238,0)'); c.fillStyle=hz; c.fillRect(-w*.3,hy-h*.05,w*1.6,h*.21) }

  function write(x,t,W,H,T){ const v=(x-N0)/ST,cur=Math.floor(v); let shown=false; names.forEach((e,i)=>{ const u=v-i,o=Math.min(ss(.30,.42,u),1-ss(.80,.92,u)); e.style.opacity=o.toFixed(3); e.style.visibility=o>0?'':'hidden' });
    if(!ready||v<-.05||v>names.length+.1){ if(ink._d){ const {c,w,h}=S.fit(ink,2); c.clearRect(0,0,w,h); ink._d=false } jets.forEach(j=>j.style.visibility='hidden'); return }
    const {c,w,h,d:D}=S.fit(ink,2),k=w+'x'+h; if(k!==key){ key=k; made=[] } c.clearRect(0,0,w,h); ink._d=true;
    for(const i of [cur-1,cur]){ if(i<0||i>=names.length)continue; const u=v-i; if(u<0||u>1.12)continue; const m=made[i]||(made[i]=make(i,w,h)); names[i].style.setProperty('--nt',(m.top+m.lh*m.L.length+m.fs*(T?.36:.22)).toFixed(0)+'px');
      const fr=span(0,.46,u),bl=span(.76,1.08,u),front=l=>lerp(-w*.30,w*1.34,fr)-l*m.fs*.55; const hs=m.sz/2;
      for(const p of m.pts){ const a=(front(p.l)-p.x)/(w*.09); if(a<=0)continue; let X=p.x,Y=m.top+p.y+Math.sin(p.x*.0065+t*1.25)*m.fs*.022,s=1,al=1; if(a<1){ const b=1-a; s=clamp(a*1.6)*(1+Math.sin(a*3.14)*.28); X+=b*b*m.fs*.10; Y+=(p.a-.5)*b*m.fs*.34 }
        if(bl>0){ const z=clamp(bl*1.7-p.a*.55-(1-p.x/w)*.15); if(z>=1)continue; if(z>0){ const z2=z*z; X+=z2*w*(.30+p.b*.55); Y+=-z2*h*(.06+p.c*.34)+Math.sin(z*7+p.b*6)*m.fs*.12*z; al=1-z2; const q=Math.cos(z*(6+p.c*9)); c.globalAlpha=al; c.setTransform(D*q*Math.cos(p.a*6),D*q*Math.sin(p.a*6),-D*Math.sin(p.a*6),D*Math.cos(p.a*6),X*D,Y*D); c.drawImage(m.sp,-hs,-hs,m.sz,m.sz); continue } }
        c.setTransform(D,0,0,D,0,0); c.globalAlpha=1; const z=m.sz*s; c.drawImage(m.sp,X-z/2,Y-z/2,z,z) }
      c.setTransform(D,0,0,D,0,0); c.globalAlpha=1;
      if(i===cur){ shown=true; jets.forEach((j,l)=>{ const on=l<m.L.length&&fr<1; j.style.visibility=on?'':'hidden'; if(!on)return; const jw=m.fs*(T?1.05:.86); j.style.setProperty('--jw',jw.toFixed(1)+'px'); j.style.transform=`translate3d(${(front(l)-jw*.04).toFixed(1)}px,${(m.top+m.fs*.44+l*m.lh-jw*.391+Math.sin(t*2.2+l*2)*m.fs*.012).toFixed(1)}px,0) rotate(${(Math.sin(t*1.7+l)*1.1).toFixed(2)}deg)` }) } }
    if(!shown)jets.forEach(j=>j.style.visibility='hidden') }
}

/* ================= a hundred years on one board ================= */
const cen=$('.century');
if(cen&&!S.reduce){
  const air=$('.air',cen),bd=$('.board',cen),cv=$('canvas',bd),li=$$('.dates li',cen),dates=$('.dates',cen),head=$('h2',cen),tp=$('.tp',cen),crew=$('.crew',cen),COLS=11,ST=.47,X0=.5,END=X0+li.length*ST,LEN=END+2.0;
  const COL=tints([[0,['#ffffff','#5fa3d6','#458ec7','#327eb8','#2872ab','#20679f','#1a5d93','#155486']],[4,['#fff3cf','#6ea5cd','#5592c0','#4182b2','#3475a5','#296a98','#215f8c','#1a5480']],[7.2,['#fff0c0','#ffcf86','#d2a28c','#8a80a0','#5f74a2','#436a9c','#345f90','#2b588a']],[8.4,['#ffe5a6','#ffb765','#f58f4d','#dd6a4c','#b34e59','#7f3f62','#4f3360','#2c2552']],[9.4,['#ffcf88','#ee8c4d','#c65d4d','#90455a','#60355c','#402b58','#27214c','#141b40']]]);
  const SUN=[[0,.70,-.22,1.3],[2.9,.86,-.13,.85],[3.6,.88,.17,.7],[5.6,.88,.26,.66],[7.2,.88,.60,.62],[8.4,.5,.88,1.05],[9.4,.5,1.16,1.1]],SUNT=[[0,.70,-.22,1.3],[2.9,.86,-.11,.7],[3.6,.90,.13,.55],[4.6,.92,.27,.5],[5.4,1.16,.42,.46],[6.2,1.12,.66,.46],[7.2,.82,.86,.5],[8.4,.5,.80,.95],[9.4,.5,1.12,1.0]];
  const AB=' ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789É'; let cw=0,ch=0,gap=0,D=1,low=0,ht=0,atlas={},cells=[],idx=-1,size='',sig='',live=false;
  function lay(){ const w=innerWidth,h=cen.querySelector('.stage').clientHeight,T=tall(),m=parseFloat(getComputedStyle(head).left)||20,bw=T?w-m*2+12:Math.min(w-m*2,h*(h<460?1.4:1.55)),fr=T?7:16; gap=T?2:5; cw=(bw-fr*2-gap*(COLS-1))/COLS; ch=cw*(T?1.72:1.36); const bh=ch*2+gap*(T?4:2.4)+fr*2,by=T?Math.max(h*.20,118):Math.max(h*.225,head.offsetTop+head.offsetHeight+11); D=Math.min(devicePixelRatio||1,2);
    cen.style.setProperty('--bw',bw+'px'); cen.style.setProperty('--by',by+'px'); cen.style.setProperty('--bt',(by+bh+h*(T?.035:.05))+'px'); cen.style.setProperty('--bl',(T?m:(w-bw)/2+fr)+'px'); bd.style.height=bh+'px'; low=by+bh; ht=head.offsetTop; cv.width=Math.round(bw*D); cv.height=Math.round(bh*D); atlas={}; cv._f=fr; if(!cells.length)cells=Array.from({length:COLS*2},(_,i)=>({r:i/COLS|0,x:i%COLS,a:' ',b:' ',q:[],t:0,p:1})) }
  function glyph(ch0,row){ const k=ch0+row; if(atlas[k])return atlas[k]; const o=d.createElement('canvas'),W=Math.ceil(cw*D),H=Math.ceil(ch*D),q=o.getContext('2d'); o.width=W; o.height=H; const g=q.createLinearGradient(0,0,0,H); g.addColorStop(0,'#2b3037'); g.addColorStop(.49,'#23272e'); g.addColorStop(.51,'#292e35'); g.addColorStop(1,'#1f2329'); q.fillStyle=g; q.beginPath(); q.roundRect?q.roundRect(0,0,W,H,3*D):q.rect(0,0,W,H); q.fill(); if(ch0!==' '){ q.fillStyle=row?'#f8f0dc':'#ffb75c'; const fs=H*(tall()?.60:.76); q.font=`700 ${fs}px Sky`; q.textAlign='center'; const m=q.measureText(ch0),mw=m.width; q.translate(W/2,H/2); if(mw>W*.84)q.scale(W*.84/mw,1); q.fillText(ch0,0,fs*.355) } return atlas[k]=o }
  function draw(){ const c=cv.getContext('2d'),fr=cv._f; c.setTransform(1,0,0,1,0,0); c.clearRect(0,0,cv.width,cv.height); for(const e of cells){ const x=(fr+e.x*(cw+gap))*D,y=(fr+e.r*(ch+gap*(tall()?4:2.4)))*D,W=cw*D,H=ch*D,h2=H/2,A=glyph(e.a,e.r),B=glyph(e.b,e.r); c.fillStyle='#0b0d10'; c.fillRect(x-1.5*D,y-1.5*D,W+3*D,H+3*D);
      c.drawImage(B,0,0,A.width,A.height/2,x,y,W,h2); c.drawImage(A,0,A.height/2,A.width,A.height/2,x,y+h2,W,h2);
      if(e.p<1){ const k=Math.cos(e.p*Math.PI); if(k>0){ c.drawImage(A,0,0,A.width,A.height/2,x,y+h2-h2*k,W,h2*k); c.fillStyle=`rgba(0,0,0,${(.5*(1-k)).toFixed(3)})`; c.fillRect(x,y+h2-h2*k,W,h2*k) } else{ c.fillStyle='rgba(0,0,0,.35)'; c.fillRect(x,y+h2,W,h2); c.drawImage(B,0,B.height/2,B.width,B.height/2,x,y+h2,W,-h2*k); c.fillStyle=`rgba(255,255,255,${(.12*(1+k)).toFixed(3)})`; c.fillRect(x,y+h2,W,-h2*k) } } else c.drawImage(B,0,B.height/2,B.width,B.height/2,x,y+h2,W,h2);
      c.fillStyle='#0c0e11'; c.fillRect(x,y+h2-.9*D,W,1.8*D); c.fillStyle='rgba(255,255,255,.10)'; c.fillRect(x,y+h2+.9*D,W,.8*D); c.fillStyle='#0c0e11'; c.fillRect(x,y+h2-H*.05,W*.045,H*.10); c.fillRect(x+W*.955,y+h2-H*.05,W*.045,H*.10) } }
  function show(i){ if(i===idx)return; idx=i; li.forEach((e,k)=>e.classList.toggle('on',k===i)); const e=li[i],a=[e?e.dataset.a:'',e?e.dataset.b:''],R=rnd(31+i*97); cells.forEach(q=>{ const to=(a[q.r].toUpperCase()[q.x]||' '),last=q.q.length?q.q[q.q.length-1]:q.b; if(to===last&&(to===' '||R()<.6))return; const n=2+(R()*5|0); q.q=[]; for(let k=0;k<n;k++)q.q.push(AB[1+(R()*35|0)]); q.q.push(to); q.w=q.x*16+q.r*70+R()*60 }); live=true }
  let ok=false; lay(); addEventListener('resize',()=>{ lay(); live=true }); (d.fonts?d.fonts.load('700 100px Sky'):Promise.resolve()).then(()=>{ ok=true; atlas={}; live=true; S.kick() });
  S.pin(cen,LEN,(x,t,dt)=>{ const T=tall(),{c,w,h}=S.fit(air,1.5),[sx,sy,sk]=S.keys(T?SUNT:SUN,x),s=[x.toFixed(3),w,h,grain.complete].join(); const cols=COL.map(k=>tone(S.tint(k,x))); S.bar('paper'); menu(w,h,sx,sy,sk,cols); if(s!==sig){ sig=s; rings(c,w,h,sx*w,sy*h,sk,cols); paper(c,w,h) }
    show(clamp(Math.floor((x-X0)/ST),-1,li.length-1)); if(ok&&live){ live=false; for(const e of cells){ if(e.w>0){ e.w-=dt; live=true; continue } if(e.p<1){ e.p=Math.min(1,e.p+dt/(e.q.length?62:120)); live=true; if(e.p>=1)e.a=e.b } else if(e.q.length){ e.a=e.b; e.b=e.q.shift(); e.p=0; live=true } } draw() }
    const up=ss(END+.02,END+.62,x); bd.style.transform=`translate(-50%,0) translate3d(0,${(-up*h*1.1).toFixed(1)}px,0)`; head.style.transform=`translate3d(0,${(-up*h*.6).toFixed(1)}px,0)`; dates.style.opacity=(1-ss(END,END+.25,x)).toFixed(3); bd.style.visibility=up<1?'':'hidden'; if(bar)bar.classList.toggle('gone',up>0&&ht-up*h*.6<56&&low-up*h*1.1>-10);
    const q=span(END+.15,LEN+.1,x),q1=T&&!q?span(1.2,END-.9,x):0,go=q||(q1<1?q1:0); tp.style.visibility=go>0?'':'hidden'; if(go)tp.style.transform=`translate3d(${lerp(-tp.offsetWidth*1.05,w*1.02,go*.94+.03).toFixed(1)}px,${(h*(q?(T?.50:.55):.76)+Math.sin(t*.9)*h*.007-go*h*.05).toFixed(1)}px,0) rotate(${(-2.4+Math.sin(t*.7)*.5).toFixed(2)}deg)`;
    const o=Math.min(ss(END+.4,END+.75,x),1-ss(LEN-.12,LEN+.3,x)); crew.style.opacity=o.toFixed(3); crew.style.visibility=o>0?'':'hidden' })
}

/* ================= touch a star ================= */
$$('.con').forEach(con=>{ const cap=$('figcaption',con),st=new Map($$('.st',con).map(e=>[e.dataset.n,e])),li=new Map($$('li',con).map(e=>[e.dataset.n,e])); let now=null;
  const pick=n=>{ if(n===now)return; if(now){ st.get(now).classList.remove('on'); li.get(now).classList.remove('on') } now=n; cap.classList.toggle('on',!!n); if(!n)return; const g=st.get(n),l=li.get(n); g.classList.add('on'); l.classList.add('on'); const [x,y]=g.getAttribute('transform').match(/-?[\d.]+/g).map(Number),r=x>52; cap.textContent=n+'. '+l.textContent; cap.style.left=((x+3)/1.06)+'%'; cap.style.top=((y+3)/1.06)+'%'; cap.style.transform=y<9?`translate(${r?'-100%':'0'},.9rem)`:`translate(${r?'calc(-100% - .9rem)':'.9rem'},-50%)` };
  con.addEventListener('pointerover',e=>{ if(e.pointerType==='touch')return; const s=e.target.closest('.st,li'); pick(s?s.dataset.n:null) }); con.addEventListener('pointerleave',e=>{ if(e.pointerType!=='touch')pick(null) });
  con.addEventListener('click',e=>{ const s=e.target.closest('.st,li'); pick(s?s.dataset.n:null) }) });
const see=new IntersectionObserver(es=>{ for(const e of es)if(e.isIntersecting){ e.target.classList.add('in'); see.unobserve(e.target) } },{threshold:.25}); $$('.con figure').forEach(e=>see.observe(e));
})();
