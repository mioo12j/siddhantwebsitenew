/* The small paper theatre behind Guardians in the Gale. Plain WebGL2, no library.
   Everything is placed in screens: x from the middle, y from the bottom, 1 = the height of the window. */
(function(){
'use strict';
const S=window.SK;
const HEAD='#version 300 es\nprecision highp float;precision highp int;precision highp sampler2D;\n';
const AT='out vec2 at;';

const QUAD=`in vec2 p;uniform vec4 P,R,U,W;uniform vec2 res;out vec2 uv;out vec2 at;out vec2 k;
void main(){vec2 o=(p-R.zw)*P.zw;float u=p.y*p.y;o.x+=W.x*u*sin(W.y+p.x*W.z)+W.w*u*P.w;o=vec2(o.x*R.x-o.y*R.y,o.x*R.y+o.y*R.x);at=P.xy+o;k=p*2.-1.;uv=vec2(mix(U.x,U.z,p.x),mix(U.w,U.y,p.y));gl_Position=vec4(at/res,0.,1.);}`;

/* a piece of paper: colour, haze, one light, water up to a line, and its own soft shadow */
const LAYER=`uniform sampler2D t;uniform vec4 K,G,Z,sea;uniform vec3 lc,lp,seac;uniform float gf;in vec2 uv;in vec2 at;in vec2 k;out vec4 o;
void main(){
 if(Z.y>0.){vec2 T=vec2(textureSize(t,0)),s=exp2(Z.x)*.55/T,d=max(max(-uv,uv-1.),0.)*T/exp2(Z.x),v=vec2(Z.z>0.?clamp(uv.x,0.,1.):uv.x,clamp(uv.y,0.,1.));d.x*=Z.z;float a=textureLod(t,v,Z.x).a*.36+(textureLod(t,v+vec2(s.x,0.),Z.x).a+textureLod(t,v-vec2(s.x,0.),Z.x).a+textureLod(t,v+vec2(0.,s.y),Z.x).a+textureLod(t,v-vec2(0.,s.y),Z.x).a)*.16;a*=exp(-dot(d,d)*1.4);o=vec4(G.rgb*a*Z.y,a*Z.y);return;}
 vec4 c=texture(t,uv,-.55);vec2 e=at-lp.xy;vec3 m=K.rgb+lc*exp(-dot(e,e)/(lp.z*lp.z+1.));c.rgb*=m;c.rgb=mix(c.rgb,G.rgb*c.a,clamp(G.a+gf*smoothstep(.25,1.,.5-.5*k.y),0.,1.));
 if(sea.y>0.){float b=smoothstep(sea.x+2.,sea.x-2.,at.y),q=clamp((sea.x-at.y)/sea.z,0.,1.);c.rgb=mix(c.rgb,mix(c.rgb*seac*2.2,seac*c.a,.30+.55*q),b*sea.y);}
 c.rgb=min(c.rgb,vec3(c.a));o=c*K.a;}`;

/* the sky: sheets of paper cut into waves, one in front of the other, and perhaps a paper sun */
const SKY=`uniform vec2 res;uniform float H;uniform vec3 c[5];uniform vec4 e;uniform vec3 w;uniform vec4 sun;uniform vec3 sunc;uniform int si;uniform vec4 gl;uniform vec3 glc;in vec2 at;out vec4 o;
float edge(float x,int i){float n=float(i);return e[i]+w.x*(.55*sin(x*(2.3+n*.35)+n*1.9+w.y)+.30*sin(x*(5.1-n*.4)+n*4.1-w.y*1.7)+.15*sin(x*(11.+n)+n*7.+w.y*.6));}
void main(){vec2 P=vec2(at.x/H,at.y/H+.5);float a=1.1/H;vec3 col=c[0]*(1.03-.12*smoothstep(.55,1.05,P.y));
 for(int i=0;i<4;i++){
  if(i==si&&sun.w>0.){float r=length(P-sun.xy)-sun.z;col*=1.-.34*sun.w*exp(-max(r-.0,0.)*H/(18.+.012*H))*step(0.,r);float m=smoothstep(a,-a,r);vec3 q=sunc*(1.02-.10*(P.y<sun.y?(sun.y-P.y)/sun.z:0.));q+=.10*smoothstep(3.*a,0.,abs(r+2.*a));col=mix(col,q,m*sun.w);}
  float s=P.y-edge(P.x+w.z*(.25+.25*float(i)),i),m=smoothstep(a,-a,s);col*=1.-.30*exp(-max(s,0.)*H/(10.+.014*H))*(1.-m);vec3 q=c[i+1]*(1.+.085*exp(min(s,0.)*9.));q+=.055*smoothstep(2.4*a,0.,abs(s+1.4*a));col=mix(col,q,m);}
 vec2 g=P-gl.xy;col+=glc*exp(-dot(g,g)/(gl.z*gl.z))*gl.w;o=vec4(col,1.);}`;

/* light, discs, flames, ropes, plain sheets */
const SHAPE=`uniform vec4 K;uniform vec4 V;uniform int m;in vec2 k;in vec2 at;out vec4 o;
float tongue(vec2 q,float s,float f){q.x-=(.20*q.y*q.y*sin(V.x*2.3-q.y*3.2+f)+.07*q.y*sin(V.x*5.1+q.y*7.+f*2.));q/=s;q.y=max(q.y,0.);float w=.60*pow(q.y+.0001,.42)*pow(max(1.-q.y,0.),.80);return (abs(q.x)-w)*s;}
void main(){
 if(m==0){float r=dot(k,k);if(r>1.)discard;float a=pow(1.-r,V.x);o=vec4(K.rgb*a,V.y*a)*K.a;return;}
 if(m==1){float r=length(k),w=fwidth(r);float a=smoothstep(1.,1.-w*1.5,r);o=vec4(K.rgb*(1.-.10*(.5-.5*k.y)),1.)*a*K.a;return;}
 if(m==2){vec2 q=vec2(k.x,(k.y+1.)*.5);vec4 c=vec4(0.);vec3 L[4];L[0]=vec3(.72,.20,.10);L[1]=vec3(.93,.45,.13);L[2]=vec3(1.,.74,.28);L[3]=vec3(1.,.95,.76);float S=1.;for(int i=0;i<4;i++){float d=tongue(q-vec2(0.,.012*float(i)),S,float(i)*.8),w=fwidth(d);c.rgb*=1.-.28*c.a*exp(-max(d,0.)*46.)*step(0.,d);float a=smoothstep(w,-w,d);vec3 z=L[i]*(1.+.12*smoothstep(.0,-.05,d)*0.+.10*smoothstep(3.*w,0.,abs(d+2.*w)));c=vec4(mix(c.rgb,z,a),max(c.a,a));S*=.74;}o=c*K.a;return;}
 if(m==3){float a=smoothstep(1.,1.-V.y,abs(k.x))*smoothstep(1.,1.-V.x,abs(k.y))*smoothstep(-1.,-1.+V.x*2.,k.y);o=vec4(K.rgb*(1.+V.z*k.x),V.w)*a*K.a;return;}
 if(m==5){vec2 q=k*V.xy;o=vec4(K.rgb,1.)*K.a*smoothstep(V.z,V.w,q.x+q.y);return;}
 o=vec4(mix(K.rgb,V.rgb,.5-.5*k.y),1.)*K.a;}`;

/* snow, rain, stars, bubbles; and rain that stops and becomes stars */
const BITS=`in vec4 s;in vec4 g;uniform vec2 res;uniform float H;uniform vec4 M,B;uniform float t,mo;uniform int m;uniform vec2 D;out vec2 k;out float z,tw;
void main(){k=vec2(float(gl_VertexID&1),float(gl_VertexID>>1))*2.-1.;z=mix(.22,1.,s.z*s.z);vec2 P=fract(s.xy+M.xy*z+vec2(M.z*.02*sin(t*.9+s.w*40.),0.))*1.2-.1;vec2 c=(P-.5)*2.*res,q;tw=1.;
 if(m==0){float r=B.x*mix(.32,1.,z)*(.6+.7*s.w),a=s.w*40.+t*(s.w-.5)*2.6;q=vec2(k.x*cos(a)-k.y*sin(a),k.x*sin(a)+k.y*cos(a))*r;}
 else if(m==1){float L=B.y*z*(.6+.7*s.w);vec2 d=D,n=vec2(-d.y,d.x);q=n*k.x*max(B.x*z,.8)+d*k.y*L;}
 else if(m==2){c=vec2((s.x-.5)*2.2*res.x-M.x*H*.5,(mix(M.z,M.w,s.y)-.5)*H);tw=.55+.45*sin(t*(.5+s.w*1.6)+s.z*60.);q=k*B.x*(.5+1.5*s.w*s.w*s.w);}
 else if(m==3){float r=B.x*mix(.25,1.,z)*(.4+.9*s.w);c.x+=sin(t*1.4+s.w*30.)*r*1.6;q=k*r;}
 else{vec2 d=D,n=vec2(-d.y,d.x);float e=smoothstep(s.w*.45,s.w*.45+.55,mo),L=mix(B.y*z*(.6+.7*s.w),g.z*B.z*2.6,e),W=mix(max(B.x*z,.9),g.z*B.z*2.6,e);vec2 f=vec2(g.x*H,(g.y-.5)*H);c=mix(c,f,e*e*(3.-2.*e))+vec2(0.,sin(e*3.14159)*H*.10*(s.z-.3));tw=mix(1.,(.70+.30*sin(t*(.4+s.w)+s.z*60.))*g.w,e);z=mix(z,2.+e,step(.001,e));q=mix(n*k.x*W+d*k.y*L,k*W,e);}
 gl_Position=vec4((c+q)/res,0.,1.);}`;
const BITF=`uniform vec4 K;uniform int m;uniform float mo;in vec2 k;in float z,tw;out vec4 o;
void main(){float a;
 if(m==0){vec2 q=abs(k);float d=max(q.x*.87+q.y*.5,q.y);a=smoothstep(1.,.80,d);vec3 c=K.rgb*(k.x+k.y>0.?1.:.86);o=vec4(c,1.)*a*K.a*mix(.45,1.,z);return;}
 if(m==1){a=(1.-k.x*k.x)*smoothstep(1.,.2,abs(k.y));o=vec4(K.rgb,1.)*a*K.a*mix(.25,1.,z);return;}
 if(m==3){float r=length(k);a=smoothstep(1.,.86,r)*(.16+.84*smoothstep(.62,.95,r));a+=.8*smoothstep(.28,.0,length(k-vec2(-.35,.35)));o=vec4(K.rgb,1.)*a*K.a*mix(.4,1.,z);return;}
 float r=dot(k,k);if(m==4&&z<1.5){a=(1.-k.x*k.x)*smoothstep(1.,.5,abs(k.y));o=vec4(K.rgb,1.)*a*K.a*mix(.3,1.,z);return;}
 a=smoothstep(.10,.03,r)+.42*exp(-r*7.)*(1.-smoothstep(.7,1.,r));a*=tw;o=vec4(mix(K.rgb,vec3(1.,.93,.78),m==4?clamp(z-2.,0.,1.):0.)*a,a*.6)*K.a;}`;

/* the page that the wind takes */
const PAGEV=`in vec2 p;uniform vec2 res;uniform vec4 C,F;out vec2 uv;out float an;out vec2 at;out float al;
void main(){uv=p;vec2 P=(p*2.-1.)*res;float s=dot(P,C.xy),t=s-C.z,r=C.w,z=0.;an=0.;al=s;
 if(t>0.){float a=t/r;if(a<3.14159){an=a;P+=C.xy*(r*sin(a)-t);z=r*(1.-cos(a));}else{an=3.14159;P+=C.xy*(-(t-3.14159*r)-t);z=2.*r;}}
 else an=0.;
 float lift=F.x;vec2 n=vec2(-C.y,C.x);float q=dot((p*2.-1.)*res,n)/res.y;z+=lift*res.y*(.10*sin(s*.0042+F.y)+.07*sin(q*2.6+F.y*1.3))*smoothstep(-1.2,.6,s/res.x);
 P+=F.zw*res;float f=1./max(1.-z/(res.y*5.2),.2);at=P*f;gl_Position=vec4(at/res,-clamp(z/(res.y*4.),-.9,.9),1.);}`;
const PAGEF=`uniform sampler2D t;uniform vec3 pap;in vec2 uv;in float an;in vec2 at;in float al;out vec4 o;
void main(){vec4 c=texture(t,uv);float s=sin(an);if(gl_FrontFacing){c.rgb*=1.-.55*s*s*step(an,1.7)-.08*step(.001,an);c.rgb+=.10*pow(max(sin(an*1.0+.5),0.),12.)*step(.001,an);o=vec4(c.rgb,1.);}
 else{float l=dot(c.rgb,vec3(.3,.6,.1));vec3 q=pap*(.93+.07*l);q*=.70+.34*(1.-pow(abs(cos(an*.5+.35)),1.6))+.0;q*=mix(1.,.90,smoothstep(3.0,2.2,an));vec2 e=min(uv,1.-uv);q*=.97+.03*smoothstep(0.,.012,min(e.x,e.y));o=vec4(q,1.);}}`;

/* a loose page, tumbling */
const LEAFV=`in vec2 p;uniform vec4 P;uniform vec2 res;uniform mat3 M;uniform vec3 b;out vec2 uv;out vec3 v;
void main(){vec2 o=(p-.5)*P.zw;float a=(p.x-.5)*b.x+(p.y-.5)*b.x*.5*sin(b.y);vec3 q=vec3(o.x,o.y,P.z*(.30*b.x*cos(a*2.+b.y*.5)+.05*sin(p.y*6.+b.y)));q=M*q;v=q;uv=vec2(p.x,1.-p.y);float f=1./max(1.-q.z*b.z,.25);gl_Position=vec4((P.xy+q.xy*f)/res,0.,1.);}`;
const LEAFF=`uniform sampler2D t;uniform vec4 K;in vec2 uv;in vec3 v;out vec4 o;
void main(){vec3 n=normalize(cross(dFdx(v),dFdy(v)));float l=.60+.42*abs(dot(n,normalize(vec3(-.35,.55,.75))));vec4 c=texture(t,uv);if(!gl_FrontFacing)c=vec4(mix(c.rgb,vec3(.92,.87,.77),.86),1.);o=vec4(c.rgb*l*K.rgb,1.)*K.a;}`;

/* the flag: stiff paper in the wind, or its shadow on the snow */
const FLAGV=`in vec2 p;uniform vec4 P,Q;uniform vec2 res;uniform float tm;out vec2 uv;out vec3 v;
void main(){float x=p.x,a=pow(x,.75);float z=a*(.115*sin(x*6.4-tm*4.6+p.y*1.1)+.035*sin(x*12.5-tm*7.9));vec2 o=vec2(x*P.z*(1.-.03*a)+z*P.z*.10,(p.y-1.)*P.w+z*P.z*.30-x*x*P.w*.10);v=vec3(o,z*P.z);uv=vec2(p.x,1.-p.y);vec2 w=P.xy+o;if(Q.w>0.){w=Q.xy+vec2(o.x*1.02+(P.y+o.y-Q.y)*Q.z,-(P.y+o.y-Q.y)*Q.w);}gl_Position=vec4(w/res,0.,1.);}`;
const FLAGF=`uniform sampler2D t;uniform vec4 K,Q;in vec2 uv;in vec3 v;out vec4 o;
void main(){if(Q.w>0.){o=vec4(K.rgb*K.a,K.a);return;}vec3 n=normalize(cross(dFdx(v),dFdy(v)));if(n.z<0.)n=-n;float l=.66+.46*dot(n,normalize(vec3(-.50,.35,.79)));vec4 c=texture(t,uv);o=vec4(c.rgb*l*K.rgb,1.)*K.a;}`;

const COPY=`uniform sampler2D t;uniform vec4 K;in vec2 uv;in vec2 at;out vec4 o;void main(){vec3 g=texture(t,at/K.w).rgb;o=vec4((1.+(g/.977-1.)*K.x)*K.y,1.);}`;
const SHADE=`uniform vec4 C;uniform float a;in vec2 at;out vec4 o;void main(){float s=dot(at,C.xy)-C.z;float d=a*.62*exp(-max(s,0.)/(C.w*1.9))*smoothstep(-C.w*2.2,0.,s+C.w*1.2);o=vec4(0.,0.,0.,d);}`;

S.theatre=function(cv,opt){
  const gl=cv.getContext('webgl2',{alpha:false,antialias:true,depth:true,stencil:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:!window.__shot}); if(!gl)return null;
  const mk=(v,f)=>{ const p=gl.createProgram(); for(const [t,s] of [[gl.VERTEX_SHADER,v],[gl.FRAGMENT_SHADER,f]]){ const o=gl.createShader(t); gl.shaderSource(o,HEAD+s); gl.compileShader(o); if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o)+s.slice(0,60)); gl.attachShader(p,o) } gl.bindAttribLocation(p,0,v===BITS?'s':'p'); if(v===BITS)gl.bindAttribLocation(p,1,'g'); gl.linkProgram(p); if(!gl.getProgramParameter(p,gl.LINK_STATUS))throw new Error(gl.getProgramInfoLog(p)); const u={}; for(let i=gl.getProgramParameter(p,gl.ACTIVE_UNIFORMS);i--;){ const a=gl.getActiveUniform(p,i); u[a.name.replace('[0]','')]=gl.getUniformLocation(p,a.name) } return {p,u} };
  const G={gl,a:1,W:1,H:1,cam:{x:0,y:0,z:0},hy:.42,t:0,lost:false}; let P,grids,bits,fbo,grain,cur=null,dead=false;
  const use=q=>{ if(cur!==q){ gl.useProgram(q.p); cur=q; if(q.u.res)gl.uniform2f(q.u.res,G.W/2,G.H/2); if(q.u.H)gl.uniform1f(q.u.H,G.H) } return q.u };
  const grid=(nx,ny)=>{ const v=[],e=[]; for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++)v.push(i/nx,j/ny); for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){ const a=j*(nx+1)+i,b=a+1,c=a+nx+1,f=c+1; e.push(a,b,f,a,f,c) } const o=gl.createVertexArray(); gl.bindVertexArray(o); gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0,2,gl.FLOAT,false,0,0); gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER,gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER,new Uint16Array(e),gl.STATIC_DRAW); return {o,n:e.length} };
  const draw=g=>{ gl.bindVertexArray(g.o); gl.drawElements(gl.TRIANGLES,g.n,gl.UNSIGNED_SHORT,0) };
  const N=900; let seeds=null,goals=null;
  function setup(){ dead=false; cur=null; P={layer:mk(QUAD,LAYER),sky:mk(QUAD,SKY),shape:mk(QUAD,SHAPE),bits:mk(BITS,BITF),page:mk(PAGEV,PAGEF),leaf:mk(LEAFV,LEAFF),flag:mk(FLAGV,FLAGF),grain:mk(QUAD,COPY),dark:mk(QUAD,SHADE)}; grids={one:grid(1,1),row:grid(28,3),big:grid(96,64),flag:grid(15,8),leaf:grid(10,8)};
    if(!seeds){ let r=7; const R=()=>(r=(r*16807)%2147483647)/2147483647; seeds=new Float32Array(N*4).map(R); goals=new Float32Array(N*4); for(let i=0;i<N;i++)goals.set([(R()-.5)*2.2,.30+.75*R(),.5+1.1*R()*R(),.35+.45*R()],i*4) }
    const o=gl.createVertexArray(); gl.bindVertexArray(o); const at=(a,i)=>{ const b=gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER,b); gl.bufferData(gl.ARRAY_BUFFER,a,gl.STATIC_DRAW); gl.enableVertexAttribArray(i); gl.vertexAttribPointer(i,4,gl.FLOAT,false,0,0); gl.vertexAttribDivisor(i,1); return b }; bits={o,s:at(seeds,0),g:at(goals,1)};
    fbo={f:gl.createFramebuffer(),t:gl.createTexture(),w:0,h:0}; gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA); gl.enable(gl.BLEND); gl.disable(gl.DEPTH_TEST); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,false); G.ver++ }
  G.ver=0;
  /* ---- pictures come when their place is near and leave when it is far ---- */
  const T=new Map(),Q=[]; let blank;
  const put=(t,m,w,h,mip=true)=>{ if(!t.t)t.t=gl.createTexture(); gl.bindTexture(gl.TEXTURE_2D,t.t); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL,!!t.pm); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,m); if(mip)gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,mip?gl.LINEAR_MIPMAP_LINEAR:gl.LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,t.rep?gl.REPEAT:gl.MIRRORED_REPEAT); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,t.rep?gl.REPEAT:gl.CLAMP_TO_EDGE); t.w=w; t.h=h; t.ok=true; G.ver++ };
  const bring=async t=>{ try{ const r=await fetch(t.src||opt.dir+t.n+'.webp'); if(!r.ok)throw 0; const b=await r.blob(); let m; if(self.createImageBitmap)try{ m=await createImageBitmap(b,{premultiplyAlpha:'premultiply',colorSpaceConversion:'none'}) }catch(e){} if(!m){ m=new Image(); m.src=URL.createObjectURL(b); await m.decode(); t.pm=true } t.gone?m.close&&m.close():Q.push([t,m]) }catch(e){ t.bad=(t.bad||0)+1; if(t.bad<3)setTimeout(()=>bring(t),1500*t.bad) } };
  G.tex=(n,o)=>{ let t=T.get(n); if(!t){ t={n,ok:false,w:1,h:1,...o}; T.set(n,t); if(!t.own)bring(t) } return t };
  G.paint=(n,m)=>{ const t=T.get(n)||{n,own:true}; T.set(n,t); t.pm=true; put(t,m,m.width,m.height,!t.live); return t };
  G.live=n=>{ const t=T.get(n)||{n,ok:false,w:1,h:1}; t.own=t.live=true; T.set(n,t); return t };
  G.keep=set=>{ for(const [n,t] of T) if(!t.own&&!set.has(n)){ t.gone=true; if(t.t)gl.deleteTexture(t.t); T.delete(n) } };
  G.busy=()=>Q.length>0; G.ready=l=>l.every(n=>{ const t=T.get(n); return t&&t.ok });
  G.feed=n=>{ while(n--&&Q.length){ const [t,m]=Q.shift(); if(!t.gone)put(t,m,m.width||m.naturalWidth,m.height||m.naturalHeight); m.close&&m.close() } };
  /* ---- placing things ---- */
  const px=(x,p=1)=>(x-G.cam.x*p)*(1+G.cam.z*p)*G.H, py=(y,p=1)=>((y-G.cam.y*p-G.hy)*(1+G.cam.z*p)+G.hy-.5)*G.H; G.px=px; G.py=py;
  const quad=(u,x,y,w,h,ax=.5,ay=0,r=0)=>{ gl.uniform4f(u.P,x,y,w,h); gl.uniform4f(u.R,Math.cos(r),Math.sin(r),ax,ay) };
  const NO=[0,0,0];
  G.light={c:NO,x:0,y:0,r:1}; G.sea=null; G.air=[0,0,0];
  function sheet(t,x,y,w,h,uv,o){ const p=o.p??1,k=1+G.cam.z*p,u=use(P.layer),H=G.H; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,t.t); gl.uniform1i(u.t,0); gl.uniform4f(u.U,uv[0],uv[1],uv[2],uv[3]); const s=o.sway; if(s)gl.uniform4f(u.W,s[0]*H,s[1],s[2],s[3]||0); else gl.uniform4f(u.W,0,0,0,o.lean||0); const X=px(x,p),Y=py(y,p),W=w*k*H,Z=h*k*H,ax=o.ax??.5,ay=o.ay??0,g=s?grids.row:grids.one;
    if(o.shadow){ const q=o.shadow,L=q[2]??4.5,e=2**L*1.7,ex=o.run?0:e/t.w,ey=e/t.h,du=uv[2]-uv[0],dv=uv[3]-uv[1],mx=ex/Math.abs(du)*W,my=ey/Math.abs(dv)*Z,W2=W+2*mx,Z2=Z+2*my; gl.uniform4f(u.U,uv[0]-ex*Math.sign(du),uv[1]-ey*Math.sign(dv),uv[2]+ex*Math.sign(du),uv[3]+ey*Math.sign(dv)); quad(u,X+(q[0]*H),Y+(q[1]*H),W2,Z2,(ax*W+mx)/W2,(ay*Z+my)/Z2,o.r||0); gl.uniform4f(u.Z,L,(q[3]??.4)*(o.a??1),o.run?0:1,0); gl.uniform4f(u.G,...(o.dusk||G.air),0); draw(g); gl.uniform4f(u.U,uv[0],uv[1],uv[2],uv[3]) }
    const c=o.tint||[1,1,1],f=o.fog||NO,L=G.light; quad(u,X,Y,W,Z,ax,ay,o.r||0); gl.uniform4f(u.Z,0,0,0,0); gl.uniform4f(u.K,c[0],c[1],c[2],o.a??1); gl.uniform4f(u.G,f[0],f[1],f[2],o.haze||0); gl.uniform1f(u.gf,o.foot||0); const l=o.lit??1; gl.uniform3f(u.lc,L.c[0]*l,L.c[1]*l,L.c[2]*l); gl.uniform3f(u.lp,px(L.x,L.p??1),py(L.y,L.p??1),L.r*H);
    if(G.sea&&o.wet!==0){ gl.uniform4f(u.sea,py(G.sea.y,1),G.sea.a??1,G.sea.d*H,0); gl.uniform3f(u.seac,...G.sea.c) } else gl.uniform4f(u.sea,0,0,1,0); draw(g) }
  /* one figure, standing on (x,y), h screens tall */
  G.put=(n,x,y,h,o={})=>{ const t=G.tex(n); if(!t.ok)return; const cr=o.crop||[0,0,1,1],w=h*t.w/t.h*(cr[2]-cr[0])/(cr[3]-cr[1]); sheet(t,x,y,w,h,o.flip?[cr[2],cr[1],cr[0],cr[3]]:cr,o) };
  /* a strip of land or water that runs from edge to edge */
  G.strip=(n,x,y,h,o={})=>{ const t=G.tex(n); if(!t.ok)return; const p=o.p??1,k=1+G.cam.z*p,w=o.w||h*t.w/t.h,half=G.a/2/k+.02+Math.abs(o.r||0)*.3,mid=G.cam.x*p,a=(mid-half-x)/w+.5,b=(mid+half-x)/w+.5; o={...o,run:1}; sheet(t,mid,y,half*2,h,o.hang?[a,1,b,0]:[a,0,b,1],o);
    if(o.base){ const v=o.base,yb=y+h*(1-v)*1.02; sheet(t,mid,yb-(o.deep||.5),half*2,o.deep||.5,[a,v,b,v],{...o,shadow:null,sway:null,foot:0,haze:Math.min(1,(o.haze||0)+(o.foot||0))}) } };
  G.sky=o=>{ const u=use(P.sky); quad(u,0,0,G.W,G.H,.5,.5); gl.uniform4f(u.U,0,0,1,1); gl.uniform4f(u.W,0,0,0,0); gl.uniform3fv(u.c,o.c); gl.uniform4f(u.e,...o.e); gl.uniform3f(u.w,o.w??.03,o.drift||0,G.cam.x); const s=o.sun; if(s){ gl.uniform4f(u.sun,s.x,s.y,s.r,s.a??1); gl.uniform3f(u.sunc,...s.c); gl.uniform1i(u.si,s.i||0) } else gl.uniform4f(u.sun,0,0,1,0); const g=o.glow; if(g){ gl.uniform4f(u.gl,g.x,g.y,g.r,g.a); gl.uniform3f(u.glc,...g.c) } else gl.uniform4f(u.gl,0,0,1,0); draw(grids.one) };
  const shape=(m,x,y,w,h,c,a,v,ax=.5,ay=.5,r=0)=>{ const u=use(P.shape); quad(u,x,y,w,h,ax,ay,r); gl.uniform4f(u.U,0,0,1,1); gl.uniform4f(u.W,0,0,0,0); gl.uniform4f(u.K,c[0],c[1],c[2],a); gl.uniform4f(u.V,...v); gl.uniform1i(u.m,m); draw(grids.one) };
  G.glow=(x,y,r,c,a=1,p=1,f=2.2)=>shape(0,px(x,p),py(y,p),r*2*G.H,r*2*G.H,c,a,[f,0,0,0]);
  G.dim=(x,y,rx,ry,a=.4,p=1,c=[0,0,0])=>shape(0,px(x,p),py(y,p),rx*2*G.H,ry*2*G.H,c,a,[1.6,1,0,0]);
  G.cover=(n,fx=.5,o={})=>{ const t=G.tex(n); if(!t.ok)return; const q=t.w/t.h,h=Math.max(1,G.a/q)*(o.z||1),w=h*q,x=Math.min(Math.max((.5-fx)*w,-(w-G.a)/2),(w-G.a)/2),c=[G.cam.x,G.cam.y,G.cam.z]; G.cam.x=G.cam.y=G.cam.z=0; sheet(t,x,.5+(o.y||0),w,h,[0,0,1,1],{...o,ay:.5}); [G.cam.x,G.cam.y,G.cam.z]=c };
  G.disc=(x,y,r,c,a=1,p=1)=>shape(1,px(x,p),py(y,p),r*2*G.H,r*2*G.H,c,a,[0,0,0,0]);
  G.flame=(x,y,w,h,t,a=1,p=1)=>shape(2,px(x,p),py(y,p),w*G.H,h*G.H,[1,1,1],a,[t,0,0,0],.5,0);
  /* a line from one point to another: a rope, a pole, a tracer (solid 0 makes it light) */
  G.line=(x1,y1,x2,y2,w,c,a=1,o={})=>{ const p=o.p??1,X=px(x1,p),Y=py(y1,p),dx=px(x2,p)-X,dy=py(y2,p)-Y; shape(3,X+dx/2,Y+dy/2,Math.max(w*G.H,o.min??1.4),Math.hypot(dx,dy),c,a,[o.soft??.004,.5,o.round??.35,o.solid??1],.5,.5,Math.atan2(dy,dx)-Math.PI/2) };
  G.fill=(y0,y1,c1,c0,a=1,p=1)=>shape(4,0,py(y0,p),G.W+4,py(y1,p)-py(y0,p),c1,a,[...c0,0],.5,0);
  /* dark air that thickens towards one side, so words can stand on it: from 0 at one edge to `a` at the other */
  G.veil=(y0,y1,c,a,up=1)=>{ const lo=up>0?y0:-.02,hi=up>0?1.02:y1,q=y=>(2*(y-lo)/(hi-lo)-1)*up; shape(5,0,(lo-.5)*G.H,G.W+4,(hi-lo)*G.H,c,a,[0,up,up>0?q(y0):q(y1),up>0?q(y1):q(y0)],.5,0) };
  G.side=(x,c,a,way=-1)=>shape(5,way*(G.W/2-x*G.W/2),0,x*G.W+4,G.H+4,c,a,[way,0,-1,1]);
  G.bits=(m,n,o)=>{ const u=use(P.bits); gl.bindVertexArray(bits.o); gl.uniform4f(u.M,...(o.move||[0,0]),...(o.more||[1,0])); const s=G.H/900; gl.uniform4f(u.B,(o.size||3)*s,(o.len||0)*s,(o.star||1)*s,0); gl.uniform1f(u.t,o.t??G.t); if(u.mo)gl.uniform1f(u.mo,o.morph||0); gl.uniform1i(u.m,m); const g=o.dir||[0,-1],l=Math.hypot(...g); if(u.D)gl.uniform2f(u.D,g[0]/l,g[1]/l); gl.uniform4f(u.K,...(o.c||[1,1,1]),o.a??1); gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,Math.min(n,N)) };
  G.goals=list=>{ list.forEach((g,i)=>goals.set(g,i*4)); gl.bindBuffer(gl.ARRAY_BUFFER,bits.g); gl.bufferData(gl.ARRAY_BUFFER,goals,gl.STATIC_DRAW) };
  G.leaf=(n,x,y,h,rx,ry,rz,bend,ph,o={})=>{ const t=T.get(n); if(!t||!t.ok)return; const u=use(P.leaf),cx=Math.cos(rx),sx=Math.sin(rx),cy=Math.cos(ry),sy=Math.sin(ry),cz=Math.cos(rz),sz=Math.sin(rz),p=o.p??1; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,t.t); gl.uniform1i(u.t,0); gl.uniform4f(u.P,px(x,p),py(y,p),h*t.w/t.h*G.H,h*G.H);
    gl.uniformMatrix3fv(u.M,false,[cy*cz,cy*sz,-sy, sx*sy*cz-cx*sz,sx*sy*sz+cx*cz,sx*cy, cx*sy*cz+sx*sz,cx*sy*sz-sx*cz,cx*cy]); gl.uniform3f(u.b,bend,ph,1/(G.H*1.6)); const c=o.tint||[1,1,1]; gl.uniform4f(u.K,c[0],c[1],c[2],o.a??1); gl.enable(gl.DEPTH_TEST); gl.depthFunc(gl.ALWAYS); draw(grids.leaf); gl.depthFunc(gl.LESS); gl.disable(gl.DEPTH_TEST) };
  /* the flag hangs from (x,y), its top corner on the pole; give `ground` to draw its shadow lying on y=ground */
  G.flag=(n,x,y,w,o={})=>{ const t=G.tex(n); if(!t.ok)return; const u=use(P.flag),p=o.p??1,k=(1+G.cam.z*p)*G.H; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,t.t); gl.uniform1i(u.t,0); gl.uniform4f(u.P,px(x,p),py(y,p),w*k,w*k*2/3); gl.uniform1f(u.tm,o.t??G.t); const g=o.ground; gl.uniform4f(u.Q,g?px(g[0],p):0,g?py(g[1],p):0,g?g[2]:0,g?g[3]:0); const c=o.tint||[1,1,1]; gl.uniform4f(u.K,c[0],c[1],c[2],o.a??1); draw(grids.flag) };
  /* ---- the frame, and turning the page ---- */
  G.size=(w,h,q)=>{ const W=Math.max(2,Math.round(w*q)),H=Math.max(2,Math.round(h*q)); if(cv.width!==W||cv.height!==H){ cv.width=W; cv.height=H; G.ver++ } G.W=W; G.H=H; G.a=W/H; cur=null };
  G.begin=()=>{ gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,G.W,G.H); cur=null };
  G.keepPage=f=>{ const o=fbo; if(o.w!==G.W||o.h!==G.H){ gl.bindTexture(gl.TEXTURE_2D,o.t); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,G.W,G.H,0,gl.RGBA,gl.UNSIGNED_BYTE,null); for(const [k,v] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D,k,v); gl.bindFramebuffer(gl.FRAMEBUFFER,o.f); gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,o.t,0); o.w=G.W; o.h=G.H } gl.bindFramebuffer(gl.FRAMEBUFFER,o.f); gl.viewport(0,0,G.W,G.H); cur=null; f(); gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,G.W,G.H); cur=null };
  G.turn=(e,way,t)=>{ const W=G.W/2,H=G.H/2,l=Math.hypot(way[0],way[1]),dx=way[0]/l,dy=way[1]/l,m=Math.abs(dx)*W+Math.abs(dy)*H,r=Math.min(W,H)*S.lerp(.16,.42,e),c=S.lerp(m+4,-m-Math.PI*r*.55,Math.pow(e,1.08)),off=Math.pow(S.clamp((e-.50)/.50),2);
    let u=use(P.dark); quad(u,0,0,G.W,G.H,.5,.5); gl.uniform4f(u.U,0,0,1,1); gl.uniform4f(u.W,0,0,0,0); gl.uniform4f(u.C,dx,dy,c,r); gl.uniform1f(u.a,S.ss(0,.12,e)*(1-off)); draw(grids.one);
    u=use(P.page); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,fbo.t); gl.uniform1i(u.t,0); gl.uniform4f(u.C,dx,dy,c,r); gl.uniform4f(u.F,S.ss(0,.35,e)*(.35+.65*e),t*3.1,-dx*off*1.7,(.25-dy*.6)*off*1.5); gl.uniform3f(u.pap,.925,.880,.780); gl.clear(gl.DEPTH_BUFFER_BIT); gl.enable(gl.DEPTH_TEST); gl.disable(gl.BLEND); draw(grids.big); gl.enable(gl.BLEND); gl.disable(gl.DEPTH_TEST) };
  G.grain=()=>{ const t=G.tex('grain',{src:opt.grain,rep:true}); if(!t.ok)return; const u=use(P.grain); quad(u,0,0,G.W,G.H,.5,.5); gl.uniform4f(u.U,0,0,1,1); gl.uniform4f(u.W,0,0,0,0); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D,t.t); gl.uniform1i(u.t,0); gl.uniform4f(u.K,2.6,.972,0,360*G.H/900); gl.blendFunc(gl.DST_COLOR,gl.ZERO); draw(grids.one); gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA) };
  cv.addEventListener('webglcontextlost',e=>{ e.preventDefault(); dead=true }); cv.addEventListener('webglcontextrestored',()=>{ T.forEach(t=>{ t.t=null; t.ok=false }); const own=[...T.values()].filter(t=>t.own); T.clear(); setup(); opt.again&&opt.again(own) });
  Object.defineProperty(G,'dead',{get:()=>dead}); try{ setup() }catch(e){ console.warn(e); return null } return G };
})();
