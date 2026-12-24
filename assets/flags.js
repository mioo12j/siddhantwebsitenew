/* A thousand schools, one flag each. Starts on a single flag and pulls back until all of them are in view. Drawn live. */
(function(){
'use strict';
const COUNT=1000,FOV=46*Math.PI/180,TF=Math.tan(FOV/2),POLE=3.35,FH=1.0,FW=1.5,HY=POLE-.08-FH/2;
const SKY=`
uniform vec2 R;uniform float pit,TFv,warm;
vec3 sky(vec2 fc,float lift){
  vec2 q=(fc-.5*R)/(.5*R.y)*TFv; float el=(q.y*cos(pit)-sin(pit))/(cos(pit)+q.y*sin(pit))+lift;
  vec2 sp=vec2(q.x+.20*R.x/R.y*TFv,el); float up=max(el,0.),r=length(sp*vec2(1.,1.9));
  vec3 gr=vec3(.0028,.0100,.0310),c=mix(vec3(.0036,.0145,.0540),vec3(.0150,.0640,.1750),exp(-up*3.4));
  float gl=R.y>R.x*.9?1.75:1.42; c+=vec3(.62,.185,.085)*exp(-up*17.*gl)*(.22+.78*exp(-sp.x*sp.x*7.))*warm; c+=vec3(1.05,.52,.17)*exp(-r*9.5*gl)*.95*warm;
  vec3 hor=vec3(.300,.150,.110)*(.35+.65*exp(-sp.x*sp.x*7.));
  vec3 g=mix(gr,hor*vec3(.52,.60,.80),exp(-max(-el,0.)*24.)); return mix(g,c,smoothstep(-.012,.012,el));
}
vec3 gam(vec3 c){c=c/(1.+c*.22);return pow(clamp(c,0.,1.),vec3(.4545));}
float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
`;
const V0=`#version 300 es
in vec2 a;void main(){gl_Position=vec4(a,.9999,1.);}`;
const F0=`#version 300 es
precision highp float;out vec4 o;${SKY}
void main(){vec3 c=gam(sky(gl_FragCoord.xy,0.));o=vec4(c+(hash(gl_FragCoord.xy)-.5)*.016,1.);}`;
const RISE='float rise(float r,float U){float k=clamp((U-r)/.075,0.,1.);k=k-1.;return r<0.?0.:-3.9*(1.-(1.+2.5*k*k*k+1.5*k*k));}';
const WIND=`${RISE}
uniform float t,gust;
float wind(vec2 p){return .74+.20*sin(p.x*.11-t*1.15+p.y*.06)+.16*sin(p.x*.05+p.y*.13-t*.71)+gust;}
`;
const V1=`#version 300 es
precision highp float;
in vec2 a;in vec4 iA,iB,iC,iD;in float iR;uniform mat4 VP;uniform vec3 C;uniform float U;
out vec2 uv;out vec3 N,wp;flat out vec4 b,c2,d;flat out float tp;out float sh;${WIND}
void main(){
  float u=a.x,w=wind(iA.xy),ph=iA.z,tap=iA.w; float v=.5+(a.y-.5)*(1.-tap*u*.86);
  float k=5.6,A=.185*pow(u,.70)*w,s1=u*k-t*(4.6+w)+ph+a.y*.9,s2=u*k*1.9-t*7.1+ph*1.7-a.y*1.3;
  float z=A*sin(s1)+A*.30*sin(s2);
  float dz=A*k*cos(s1)+A*.30*k*1.9*cos(s2)+.11*w*pow(u+.02,-.25)*sin(s1),dv=A*.9*cos(s1)-A*.30*1.3*cos(s2);
  float x=u*${FW.toFixed(2)}*(1.-.05*w),y=(v-.5)*${FH.toFixed(2)}-.15*u*u*(1.45-w)+.02*sin(s1*.6)*u;
  float yaw=.30*sin(iA.x*.07+iA.y*.09-t*.37)+.26*(ph-3.14)/3.14; float cy=cos(yaw),sy=sin(yaw);
  vec3 q=vec3(x*cy-z*sy,y+${HY.toFixed(3)},x*sy+z*cy); vec3 n=normalize(vec3(-dz/${FW.toFixed(2)},-dv,1.)); N=vec3(n.x*cy-n.z*sy,n.y,n.x*sy+n.z*cy);
  wp=q+vec3(iA.x,rise(iR,U),iA.y); uv=vec2(u,a.y); b=iB;c2=iC;d=iD;tp=tap;sh=sin(s1); gl_Position=iR<U?VP*vec4(wp,1.):vec4(2.,2.,2.,1.);
}`;
const F1=`#version 300 es
precision highp float;
in vec2 uv;in vec3 N,wp;flat in vec4 b,c2,d;flat in float tp;in float sh;out vec4 o;uniform sampler2D K;uniform vec3 C;uniform float FD;${SKY}
void main(){
  float u=uv.x,v=uv.y,p=b.a,m=0.,aa=fwidth(u)+.002,av=fwidth(v)+.002;
  if(p<.5)m=0.; else if(p<1.5)m=1.-smoothstep(.20-aa,.20+aa,u); else if(p<2.5)m=1.-smoothstep(.16-av,.16+av,abs(v-.5)); else if(p<3.5)m=1.-smoothstep(-av,av,min(min(u*1.5,1.5-u*1.5),min(v,1.-v))-.075); else if(p<4.5)m=smoothstep(-aa,aa,u+v-1.); else if(p<5.5){float q=smoothstep(.5-aa,.5+aa,u),r=smoothstep(.5-av,.5+av,v);m=q*(1.-r)+r*(1.-q);} else m=1.-smoothstep(-aa,aa,u-.42*(1.-abs(v-.5)*2.));
  vec3 col=mix(b.rgb,c2.rgb,m);
  vec2 ce=tp>.5?vec2(.25,.5):p>.5&&p<1.5?vec2(.60,.5):vec2(.5,.5); float sz=tp>.5?.50:.68; vec2 q=vec2((u-ce.x)*1.5/sz,(v-ce.y)/sz)+.5; float in_=step(0.,q.x)*step(q.x,1.)*step(0.,q.y)*step(q.y,1.);
  vec2 cell=vec2(mod(c2.a,4.),floor(c2.a/4.)); vec3 k=texture(K,(cell+clamp(vec2(q.x,1.-q.y),.004,.996))/4.).rgb*in_;
  vec3 shield=d.a>.5?d.rgb:mix(b.rgb*.42,c2.rgb,step(.5,1.-m)*.0),charge=d.a>.5?mix(b.rgb*.55,b.rgb,.35):d.rgb;
  col=mix(col,shield,k.r); col=mix(col,charge,k.g); col=mix(col,d.a>.5?b.rgb*.5:d.rgb,k.b);
  col*=1.-.30*(1.-smoothstep(.0,.035,u))-.16*(smoothstep(.965,.985,1.-min(min(1.-u,1.),min(v,1.-v))));
  float cl=exp(-length(C-wp)*.16); vec3 n=N; float cr=sin((v-1.)*13.+u*6.5+sh*1.4)*.13*(1.-u*.6)+sin(u*17.+v*3.5-sh)*.07; n.x+=cl*cr*.55; n.y+=cl*cr; col*=1.+cl*.05*sin(u*620.)*sin(v*410.);
  n=normalize(n); vec3 L=normalize(vec3(-.52,.46,-.60)),L2=normalize(vec3(-.35,.55,.90)),E=normalize(C-wp);
  float fr=max(0.,dot(n,L2)),bk=max(0.,-dot(n,L)); vec3 H=normalize(L2+E);
  vec3 lit=col*(vec3(.15,.18,.26)+vec3(1.10,.98,.84)*fr*fr*(.80+.20*sh))+col*col*vec3(1.55,1.02,.60)*bk*.78+vec3(1.,.80,.56)*pow(max(0.,dot(n,H)),26.)*.13;
  lit+=vec3(1.1,.52,.18)*pow(1.-abs(dot(n,E)),3.)*.20;
  float ds=length(C-wp),f=1.-exp(-pow(ds/FD,1.7)); f=max(f*.93,1.-smoothstep(-.3,1.5,wp.y)); lit=mix(lit,sky(gl_FragCoord.xy,.02)*.92,f);
  o=vec4(gam(lit)+(hash(gl_FragCoord.xy)-.5)*.012,1.);
}`;
const V2=`#version 300 es
precision highp float;
${RISE}
in vec3 a;in vec4 iA;in float iR;uniform mat4 VP;uniform vec3 C;uniform float PX,U;out vec3 q;out float ds;out float bead;out float thin;
void main(){ vec3 w=vec3(iA.x,rise(iR,U),iA.y); ds=length(C-w-vec3(0.,2.,0.)); vec3 r=normalize(vec3(C.z-w.z,0.,-(C.x-w.x)));
  float ro=.021,mn=ds*PX*.75; thin=min(1.,ro/mn); float rr=max(ro,mn);
  if(a.z>.5){ bead=1.; vec3 up=vec3(0.,1.,0.); float br=max(.052,mn*1.15); w+=vec3(0.,${POLE.toFixed(2)}+.03,0.)+r*a.x*br+up*a.y*br; }
  else { bead=0.; w+=vec3(0.,a.y*${POLE.toFixed(2)},0.)+r*a.x*rr; }
  q=vec3(a.xy,w.y); gl_Position=iR<U?VP*vec4(w,1.):vec4(2.,2.,2.,1.); }`;
const F2=`#version 300 es
precision highp float;in vec3 q;in float ds,bead,thin;out vec4 o;uniform float FD;${SKY}
void main(){ vec3 c; if(bead>.5){ float r=dot(q.xy,q.xy); if(r>1.)discard; c=mix(vec3(.30,.13,.02),vec3(1.,.66,.20),clamp(.55+.5*dot(normalize(vec3(q.xy,sqrt(1.-r))),normalize(vec3(-.5,.6,.6))),0.,1.)); }
  else c=mix(vec3(.10,.055,.022),vec3(.62,.44,.24),pow(1.-abs(q.x+.35)*.7,2.));
  float f=1.-exp(-pow(ds/FD,1.7)),lo=1.-smoothstep(.15,2.5,q.z); vec3 s=sky(gl_FragCoord.xy,.02)*.92; c=mix(c,s,max(max(f*.93,lo*.96),(1.-thin)*(bead>.5?.88:.45))); o=vec4(gam(c),1.); }`;

/* sixteen crests. red: the shield. green: what is on it. blue: the line around it */
function crests(){
  const c=document.createElement('canvas'),x=c.getContext('2d'); c.width=c.height=1024; x.fillStyle='#000'; x.fillRect(0,0,1024,1024); x.globalCompositeOperation='lighter'; x.lineJoin=x.lineCap='round';
  const SH=['M-78-92H78V8C78 58 40 88 0 106C-40 88-78 58-78 8Z','M0-104C28-88 56-84 82-86C90 20 58 78 0 108C-58 78-90 20-82-86C-56-84-28-88 0-104Z','M0-102A102 102 0 1 1 0 102A102 102 0 1 1 0-102Z','M-80-70C-54-70-36-80 0-104C36-80 54-70 80-70V20C80 62 44 86 0 108C-44 86-80 62-80 20Z'];
  const ray=(n,a,b,w)=>{ let s=''; for(let i=0;i<n;i++){ const t=i/n*2*Math.PI,p=(r,d)=>(r*Math.sin(t+d)).toFixed(1)+' '+(-r*Math.cos(t+d)).toFixed(1); s+=`M${p(a,-w)}L${p(b,0)}L${p(a,w)}Z` } return s };
  const star=(R,r,n=5)=>{ let s=''; for(let i=0;i<n*2;i++){ const q=i%2?r:R,t=i*Math.PI/n; s+=(i?'L':'M')+(q*Math.sin(t)).toFixed(1)+' '+(-q*Math.cos(t)).toFixed(1) } return s+'Z' };
  const circ=(X,Y,r)=>`M${X-r} ${Y}a${r} ${r} 0 1 0 ${2*r} 0a${r} ${r} 0 1 0 ${-2*r} 0Z`;
  const petal=(X,Y,a,l,w)=>{ const c=Math.cos(a),s=Math.sin(a),p=(u,v)=>(X+u*s+v*c).toFixed(1)+' '+(Y-u*c+v*s).toFixed(1); return `M${p(0,0)}C${p(l*.35,w)} ${p(l*.75,w*.8)} ${p(l,0)}C${p(l*.75,-w*.8)} ${p(l*.35,-w)} ${p(0,0)}Z` };
  const book=y=>`M-4 ${y+34}C-20 ${y+22}-42 ${y+20}-62 ${y+26}V${y-24}C-42 ${y-30}-20 ${y-28}-4 ${y-16}ZM4 ${y+34}C20 ${y+22} 42 ${y+20} 62 ${y+26}V${y-24}C42 ${y-30} 20 ${y-28} 4 ${y-16}Z`;
  const flame=(X,Y,k)=>`M${X} ${Y-34*k}C${X+16*k} ${Y-14*k} ${X+20*k} ${Y-2*k} ${X} ${Y+14*k}C${X-20*k} ${Y-2*k} ${X-16*k} ${Y-14*k} ${X} ${Y-34*k}Z`;
  const CH=[
    book(30)+ray(9,30,56,.10).replace(/^/,'')+circ(0,-22,0.1)+`M-26-14A26 26 0 0 1 26-14Z`,
    `M-60 8C-40 20-22 22-8 20C6 18 30 12 62-6C54 34 30 52-2 52C-34 52-56 36-60 8Z`+flame(56,-26,1),
    circ(0,0,30)+ray(16,36,68,.13), star(72,29), 
    `M-8 74C-6 50-8 38-8 26H8C8 38 6 50 8 74Z`+circ(0,-30,34)+circ(-34,-8,25)+circ(34,-8,25)+circ(-20,-42,24)+circ(22,-42,24),
    `M-13-2H13L6 76H-6Z`+`M-24-20H24L18-4H-18Z`+flame(0,-46,1.05),
    `M-74 52L-26-30L-4 6L20-52L74 52Z`+circ(-44,-48,13),
    petal(0,74,0,142,46),
    petal(0,46,0,92,20)+petal(-3,46,-.62,84,18)+petal(3,46,.62,84,18)+petal(-6,46,-1.18,70,15)+petal(6,46,1.18,70,15)+`M-50 58H50V66H-50Z`,
    `M56-74C10-62-28-26-40 30L-52 74L-44 76L-30 40C22 36 52-10 56-74Z`,
    circ(0,0,13),
    `M0-72C6-72 9-68 9-60C36-50 40-26 42 4C44 26 52 34 60 44H-60C-52 34-44 26-42 4C-40-26-36-50-9-60C-9-68-6-72 0-72Z`+circ(0,60,13),
    `M-76-18C-44-34-18-22-2 0C10-30 38-52 74-52C62-36 54-28 46-6C36 26 10 40-14 34C-28 48-44 56-62 58C-50 46-40 34-36 20C-52 12-62-2-76-18Z`,
    circ(0,-40,30)+`M-8-12H8V70H-8ZM8 34H34V46H8ZM8 56H28V68H8Z`,
    `M-7-46H7V46H-7ZM-34-30H34V-18H-34Z`+circ(0,-60,17)+`M-66 14L-44 16L-52 24C-42 44-24 56 0 56C24 56 42 44 52 24L44 16L66 14L64 38C48 66 26 76 0 76C-26 76-48 66-64 38Z`,
    `M-52 70V-4H-36V70ZM-24 70V-4H-8V70ZM8 70V-4H24V70ZM36 70V-4H52V70ZM-66 74H66V84H-66ZM-64-10L0-56L64-10Z`];
  const EV={10:x=>{ x.lineWidth=7; for(const a of [0,60,120]){ x.save(); x.rotate(a*Math.PI/180); x.beginPath(); x.ellipse(0,0,70,26,0,0,7); x.stroke(); x.restore() } },0:x=>{ x.lineWidth=3 }};
  CH.forEach((p,i)=>{ x.save(); x.translate(128+256*(i%4),128+256*(i>>2)); const s=new Path2D(SH[(i*5+(i>>2))%4]); x.fillStyle='#f00'; x.fill(s); x.strokeStyle='#00f'; x.lineWidth=9; x.stroke(s); x.scale(.80,.80); x.translate(0,-2); x.fillStyle='#0f0'; x.strokeStyle='#0f0'; x.fill(new Path2D(p)); EV[i]&&EV[i](x); x.restore() }); return c;
}
const lin=h=>[1,3,5].map(i=>Math.pow(parseInt(h.slice(i,i+2),16)/255,2.2));
const rng=s=>()=>(s=Math.imul(s^s>>>15,2246822519)+1|0,s^=s>>>13,s=Math.imul(s,3266489917),((s^=s>>>16)>>>0)/4294967296);

window.flags=function(cv){
  const gl=cv.getContext('webgl2',{alpha:false,antialias:true,powerPreference:'low-power',failIfMajorPerformanceCaveat:!window.__shot,preserveDrawingBuffer:!!window.__shot}); if(!gl)return null;
  const mk=(k,s)=>{ const o=gl.createShader(k); gl.shaderSource(o,s); gl.compileShader(o); if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o)); return o };
  const prog=(v,f,at)=>{ const p=gl.createProgram(); gl.attachShader(p,mk(gl.VERTEX_SHADER,v)); gl.attachShader(p,mk(gl.FRAGMENT_SHADER,f)); at.forEach((n,i)=>gl.bindAttribLocation(p,i,n)); gl.linkProgram(p); if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(p)); const u={}; for(let i=0,n=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i<n;i++){ const q=gl.getActiveUniform(p,i).name; u[q]=gl.getUniformLocation(p,q) } return {p,u} };
  let P0,P1,P2; try{ P0=prog(V0,F0,['a']); P1=prog(V1,F1,['a','iA','iB','iC','iD','iR']); P2=prog(V2,F2,['a','iA','iB','iC','iD','iR']) }catch(e){ console.warn(e.message); return null }
  const buf=(d,t=gl.ARRAY_BUFFER)=>{ const b=gl.createBuffer(); gl.bindBuffer(t,b); gl.bufferData(t,d,gl.STATIC_DRAW); return b };
  const grid=(n,m)=>{ const v=[],f=[]; for(let j=0;j<=m;j++)for(let i=0;i<=n;i++)v.push(i/n,j/m); for(let j=0;j<m;j++)for(let i=0;i<n;i++){ const a=j*(n+1)+i; f.push(a,a+1,a+n+1,a+1,a+n+2,a+n+1) } return {v:buf(new Float32Array(v)),f:new Uint16Array(f),n:f.length} };
  const big=grid(30,12),small=grid(9,3); const tri=buf(new Float32Array([-1,-1,3,-1,-1,3])); const pole=buf(new Float32Array([-1,0,0,1,0,0,-1,1,0,-1,1,0,1,0,0,1,1,0,-1,-1,1,1,-1,1,-1,1,1,-1,1,1,1,-1,1,1,1,1]));
  gl.bindTexture(gl.TEXTURE_2D,gl.createTexture()); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,crests()); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); const an=gl.getExtension('EXT_texture_filter_anisotropic'); if(an)gl.texParameterf(gl.TEXTURE_2D,an.TEXTURE_MAX_ANISOTROPY_EXT,4);

  /* a thousand liveries, no two alike */
  const DK=['#7a1622','#14305f','#0f4b37','#43245a','#23262d','#0f5257','#8a3012','#5b1530'],BR=['#dba22a','#b92a23','#4a90bb','#cf6526','#2a8a6f','#ecdfc2','#d9bd7a','#a9cbe0'],GO='#f2c55f',CR='#f6eedb';
  const L=[],seen=new Set(),r=rng(77); L.push(['#7a1622','#7a1622',GO,3,0,0]);
  while(L.length<COUNT){ const dk=r()<.62,b=(dk?DK:BR)[Math.floor(r()*8)],alt=(dk?BR:DK)[Math.floor(r()*8)],pt=[0,0,1,2,3,3,4,5,6][Math.floor(r()*9)],cell=Math.floor(r()*16),cr=dk?(r()<.6?GO:CR):(b==='#ecdfc2'||b==='#d9bd7a'||b==='#dba22a'||b==='#a9cbe0'?DK[Math.floor(r()*8)]:CR),st=r()<.34?1:0,k=[b,alt,cr,pt,cell,st].join(); if(seen.has(k))continue; seen.add(k); L.push([b,alt,cr,pt,cell,st]) }
  let vaoB,vaoS,vaoP,nB=0,FAR=100,CF=null,key='',asp=1;
  const cam=u=>{ const e=u*u*(3-2*u),D=Math.exp(Math.log(CF.d0)+(Math.log(CF.zt)-Math.log(CF.d0))*u),h=HY+CF.y0*(1-e)+(CF.hf-HY)*Math.pow(e,1.25)*(.35+.65*u),pit=CF.p0+(CF.pf-CF.p0)*e,x=CF.x0*(1-e); return {x,y:h,z:D,pit} };
  function lay(){
    const pt=asp<1.05; CF=pt?{d0:3.75/Math.min(1,asp/.587),y0:.42,zt:27,hf:6.6,pf:-.035,p0:-.06,x0:FW/2-.02}:{d0:3.0,y0:.18,zt:24,hf:6.9,pf:.022,p0:-.04,x0:FW/2}; const s=pt?2.25:2.45,rr=rng(5),Q=[]; let d=pt?8.2:7.4,row=0;
    while(Q.length<COUNT){ const W=TF*asp*d+1.1,n=Math.max(1,Math.round(2*W/s)); for(let i=0;i<n&&Q.length<COUNT;i++){ const k=i%2?(i+1)/2:-i/2; Q.push([(k+(row%2?.5:0)+(n%2?0:-.25))*s+(rr()-.5)*s*.42-FW*.35,CF.zt-d+(rr()-.5)*s*.4,d]) } d+=s*.86; row++ }
    FAR=d; let bi=0,bd=1e9; Q.forEach((q,i)=>{ const m=q[0]*q[0]+q[1]*q[1]; if(m<bd){ bd=m; bi=i } }); Q[bi][0]=0; Q[bi][1]=0;
    Q.forEach((q,i)=>{ if(i===bi)return; const m=Math.hypot(q[0],q[1]*.8); if(m<2.4){ q[0]+=(q[0]<0?-1:1)*(2.5-m)*1.2 } if(q[1]>.4&&q[1]<13){ const lane=pt?1.25:1.5,c=FW/2; if(Math.abs(q[0]+.7-c)<lane)q[0]=q[0]+.7<c?c-lane-.9-rr()*.5:c+lane-.4+rr()*.5 } });
    const near=[],far=[]; Q.forEach((q,i)=>(i===bi||q[2]<(pt?26:22)||Math.hypot(q[0],q[1])<9?near:far).push(i)); near.sort((a,b)=>a===bi?-1:b===bi?1:0); nB=near.length; const ord=[...near,...far],A=new Float32Array(COUNT*17); let o=0; const rk=Q.map((q,i)=>[i===bi?-1:Math.hypot(q[0],q[1]*(q[1]>0?.55:.42)),i]).sort((a,b)=>a[0]-b[0]),RK=[]; rk.forEach(([m,i],k)=>RK[i]=k?.03+.80*Math.log(k+1)/Math.log(COUNT):-1);
    ord.forEach((qi,j)=>{ const q=Q[qi],l=L[j],w=j&&rr()<.20?1:0; const pat=w&&(l[3]===5||l[3]===4)?0:l[3]; A.set([q[0],q[1],j?rr()*6.283:2.2,w,...lin(l[0]),pat,...lin(l[1]),l[4],...lin(l[2]),l[5],RK[qi]],o); o+=17 });
    const ib=buf(A); const vao=(g,at,off)=>{ const v=gl.createVertexArray(); gl.bindVertexArray(v); if(g.f){ const e=gl.createBuffer(); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,e); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,g.f,gl.STATIC_DRAW) } gl.bindBuffer(gl.ARRAY_BUFFER,g.v); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0,g.k||2,gl.FLOAT,false,0,0); gl.bindBuffer(gl.ARRAY_BUFFER,ib); for(let i=0;i<at;i++){ gl.enableVertexAttribArray(1+i); gl.vertexAttribPointer(1+i,i===4?1:4,gl.FLOAT,false,68,off*68+i*16); gl.vertexAttribDivisor(1+i,1) } gl.bindVertexArray(null); return v };
    vaoB=vao(big,5,0); vaoS=vao(small,5,nB); vaoP=vao({v:pole,k:3},5,0);
  }
  const api={q:1,draw(o){
    const k=Math.min(cv.clientWidth<cv.clientHeight?2:1.5,devicePixelRatio||1)*api.q,w=Math.round(cv.clientWidth*k),h=Math.round(cv.clientHeight*k); if(!w||!h)return; if(cv.width!==w||cv.height!==h){ cv.width=w; cv.height=h } const K=(w/h).toFixed(3); if(K!==key){ key=K; asp=w/h; lay() }
    const c=cam(o.u),cp=Math.cos(c.pit),sp=Math.sin(c.pit),n=.25,f=400,A=1/(TF*asp),B=1/TF,z0=(f+n)/(n-f),z1=2*f*n/(n-f);
    /* view: look along -z, tipped down */
    const V=[1,0,0,0, 0,cp,-sp*-1,0, 0,-sp,cp,0]; const tx=-c.x,ty=-(cp*c.y-sp*c.z),tz=-(sp*c.y+cp*c.z);
    const M=[A*V[0],0,0,0, 0,B*cp,z0*sp,-sp, 0,-B*sp,z0*cp,-cp, A*tx,B*ty,z0*tz+z1,-tz];
    gl.viewport(0,0,w,h); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.LEQUAL); gl.clear(gl.DEPTH_BUFFER_BIT);
    const com=P=>{ gl.useProgram(P.p); const U=P.u; U.R&&gl.uniform2f(U.R,w,h); U.pit&&gl.uniform1f(U.pit,c.pit); U.TFv&&gl.uniform1f(U.TFv,TF); U.warm&&gl.uniform1f(U.warm,1); U.t&&gl.uniform1f(U.t,o.t); U.gust&&gl.uniform1f(U.gust,o.gust||0); U.U&&gl.uniform1f(U.U,o.u); U.VP&&gl.uniformMatrix4fv(U.VP,false,M); U.C&&gl.uniform3f(U.C,c.x,c.y,c.z); U.FD&&gl.uniform1f(U.FD,FAR*.86); U.PX&&gl.uniform1f(U.PX,TF*2/h) };
    com(P1); gl.bindVertexArray(vaoB); gl.drawElementsInstanced(gl.TRIANGLES,big.n,gl.UNSIGNED_SHORT,0,nB); gl.bindVertexArray(vaoS); gl.drawElementsInstanced(gl.TRIANGLES,small.n,gl.UNSIGNED_SHORT,0,COUNT-nB);
    com(P2); gl.bindVertexArray(vaoP); gl.drawArraysInstanced(gl.TRIANGLES,0,12,COUNT); gl.bindVertexArray(null);
    com(P0); gl.bindBuffer(gl.ARRAY_BUFFER,tri); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0); gl.drawArrays(gl.TRIANGLES,0,3);
  }};
  return api;
};
})();
