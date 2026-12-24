/* A length of crimson silk with the Army's insignia worked on it in gold thread. Drawn live, so it hangs, moves and catches the light at any size. */
(function(){
'use strict';
const VS='attribute vec2 a;void main(){gl_Position=vec4(a,0.,1.);}';
const FS=`precision highp float;
uniform vec2 R;uniform float t,sun,dim;uniform vec4 E;uniform sampler2D M;uniform vec2 px;
float rid(float x){float s=sin(x);return s*.78+.22*sin(2.*x+.6*s);}
float H(vec2 p){
  float w=.42*sin(p.y*.9+t*.16+.6)+.10*sin(p.y*2.3-t*.23);
  float x=p.x+w*.62+p.y*.16;
  float n=sin(p.y*.7-t*.11+x*.8);
  return rid(x*2.6+t*.18)*.150+rid(x*4.7-t*.13+n*1.2)*.066*(1.05+.7*n)+rid(x*9.4+p.y*1.4+n*2.4+t*.26)*.0125*(1.1+n);
}
float G(vec2 u){return texture2D(M,u).r;}
float hash(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233)))*43758.5453);}
void main(){
  vec2 p=(gl_FragCoord.xy-.5*R)/R.y*2.;
  float e=.006,h=H(p),hx=(H(p+vec2(e,0.))-h)/e,hy=(H(p+vec2(0.,e))-h)/e;
  vec3 N=normalize(vec3(-hx*1.75,-hy*1.75,1.));
  float a=mix(-1.25,1.25,sun);
  vec3 L=normalize(vec3(a,.62,.80)),V=vec3(0.,0.,1.),W=normalize(L+V);
  // silk: soft body, and a long sheen that runs with the folds
  float df=max(0.,dot(N,L)*.66+.34);
  vec3 T=normalize(vec3(1.,.10,0.)-N*dot(N,vec3(1.,.10,0.)));
  float th=dot(T,W),an=sqrt(max(0.,1.-th*th));
  float sh=pow(an,60.)*.55+pow(an,14.)*.35;
  float cav=smoothstep(-.21,.15,h);
  vec3 c=mix(vec3(.013,.0008,.0022),vec3(.200,.0052,.0125),df*df)*mix(.34,1.,cav);
  c+=vec3(.275,.0145,.0235)*sh*(.2+.8*df)*mix(.25,1.,cav);
  c+=vec3(.60,.135,.110)*pow(max(0.,dot(N,W)),70.)*.13*cav;
  // gold thread, lying on the cloth and following it
  vec2 q=p-N.xy*.026; vec2 u=(q-E.xy)/E.z; u.y*=1.1466; u=u*.5+.5;
  if(E.w>.001&&u.x>0.&&u.x<1.&&u.y>0.&&u.y<1.){
    vec2 f=vec2(u.x,1.-u.y);
    float g=G(f),k=smoothstep(.16,.42,g)*E.w;
    float s=G(f+vec2(-L.x,L.y)*px*3.2); c*=1.-.62*smoothstep(.12,.6,s)*(1.-k)*E.w;
    vec2 d=vec2(G(f+vec2(px.x,0.))-G(f-vec2(px.x,0.)),G(f-vec2(0.,px.y))-G(f+vec2(0.,px.y)));
    vec3 n=normalize(N*vec3(.6,.6,1.)+vec3(-d*1.05,0.));
    float gd=max(0.,dot(n,L)*.70+.30),gs=max(0.,dot(n,W));
    vec3 o=mix(vec3(.120,.050,.008),vec3(.800,.490,.130),gd*gd)*(.40+.60*g);
    o+=vec3(1.,.74,.34)*(pow(gs,14.)*.50+pow(gs,80.)*1.6);
    c=mix(c,o,k);
  }
  float vg=1.-.38*dot(p*vec2(.62*R.y/max(R.x,R.y),.62),p*vec2(.62*R.y/max(R.x,R.y),.62));
  c*=vg; c=mix(c,c*vec3(.30,.26,.28),dim);
  c=pow(clamp(c,0.,1.),vec3(.4545))*1.; c+=(hash(gl_FragCoord.xy)-.5)*.018;
  gl_FragColor=vec4(c,1.);
}`;
window.silk=function(cv,src,ready){
  const gl=cv.getContext('webgl',{alpha:false,antialias:false,depth:false,stencil:false,powerPreference:'low-power',failIfMajorPerformanceCaveat:!window.__shot,preserveDrawingBuffer:!!window.__shot}); if(!gl)return null;
  const mk=(k,s)=>{ const o=gl.createShader(k); gl.shaderSource(o,s); gl.compileShader(o); if(!gl.getShaderParameter(o,gl.COMPILE_STATUS))throw new Error(gl.getShaderInfoLog(o)); return o };
  let P; try{ P=gl.createProgram(); gl.attachShader(P,mk(gl.VERTEX_SHADER,VS)); gl.attachShader(P,mk(gl.FRAGMENT_SHADER,FS)); gl.linkProgram(P); if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw new Error('link') }catch(e){ console.warn(e.message); return null }
  gl.useProgram(P); gl.bindBuffer(gl.ARRAY_BUFFER,gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),gl.STATIC_DRAW); gl.enableVertexAttribArray(0); gl.bindAttribLocation(P,0,'a'); gl.vertexAttribPointer(gl.getAttribLocation(P,'a'),2,gl.FLOAT,false,0,0);
  const U={}; for(const k of ['R','t','sun','dim','E','M','px'])U[k]=gl.getUniformLocation(P,k);
  let ok=false; const im=new Image(); im.onload=()=>{ const w=1024,h=1024,c=document.createElement('canvas'); c.width=w; c.height=h; c.getContext('2d').drawImage(im,0,0,w,h); gl.bindTexture(gl.TEXTURE_2D,gl.createTexture()); gl.texImage2D(gl.TEXTURE_2D,0,gl.RGB,gl.RGB,gl.UNSIGNED_BYTE,c); gl.generateMipmap(gl.TEXTURE_2D); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE); gl.uniform2f(U.px,1/w,1/h); ok=true; ready&&ready() }; im.src=src;
  return {q:1,draw(o){ if(!ok)return; const k=Math.min(1.5,devicePixelRatio||1)*this.q,w=Math.round(cv.clientWidth*k),h=Math.round(cv.clientHeight*k); if(cv.width!==w||cv.height!==h){ cv.width=w; cv.height=h } gl.viewport(0,0,w,h); gl.uniform2f(U.R,w,h); gl.uniform1f(U.t,o.t); gl.uniform1f(U.sun,o.sun); gl.uniform1f(U.dim,o.dim); gl.uniform4f(U.E,o.x,o.y,o.s,o.a); gl.drawArrays(gl.TRIANGLES,0,3) }};
};
})();
