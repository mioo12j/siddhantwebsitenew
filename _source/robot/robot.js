// RescueWeaver, from its own CAD. Every leg is moved by its real joints: yaw, hip, knee. Millimetres, x forward, y left, z up.
import {Matrix4,Vector3,Mesh,Group,BufferGeometry,BufferAttribute,MeshStandardMaterial,MeshPhysicalMaterial,EdgesGeometry,LineSegments,LineBasicMaterial,Color} from 'three';
import {toCreasedNormals} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {MeshoptDecoder} from 'meshoptimizer/meshopt_decoder.mjs';

export const LEGS=['FL','ML','RL','FR','MR','RR'], JO={FL:[38,30],ML:[0,42],RL:[-38,30],FR:[38,-30],MR:[0,-42],RR:[-38,-30]};
export const COXA=40,HZ=-15.25,FEM=42,TIB=54,STAND=91.55; const H0=34.815*Math.PI/180,K0=70.74*Math.PI/180;
/* where the six feet stand in each stance, taken from the CAD poses: [x, y, body height] */
export const STANCE={
  stand:{h:91.55,f:{F:[76.6,76],M:[0,102],R:[-76.6,76]}}, high:{h:103.6,f:{F:[76.6,76],M:[0,102],R:[-76.6,76]}}, dozer:{h:72.9,f:{F:[76.5,75.9],M:[0,102],R:[-76.5,75.9]}},
  narrow:{h:91.55,f:{F:[85.3,66.9],M:[-15.5,100],R:[-85.3,66.9]}}, narrowest:{h:97.6,f:{F:[78.1,66.1],M:[0,29.2,40.3],R:[-78.1,66.1]}}, crawl:{h:62,f:{F:[116,110.7],M:[0,154.2],R:[-116,110.7]}}, flight:{h:93.4,f:{F:[83.2,75.2],M:[0,106],R:[-83.2,75.2]}}};
export const footOf=(s,L)=>{ const p=STANCE[s].f[L[0]==='M'?'M':L[0]]; return [p[0],p[1]*(L[1]==='L'?1:-1),p[2]||0] };
export function ik(L,x,y,z){ const dx=x-JO[L][0],dy=y-JO[L][1],yaw=Math.atan2(dy,dx),r=Math.hypot(dx,dy)-COXA,w=z-HZ,d=Math.min(Math.max(Math.hypot(r,w),16),95.95),k=Math.acos(Math.max(-1,Math.min(1,(d*d-FEM*FEM-TIB*TIB)/(2*FEM*TIB)))); return [yaw,Math.atan2(-w,r)-Math.atan2(TIB*Math.sin(k),FEM+TIB*Math.cos(k)),k] }

const FLY=['motor_','prop_','guard_','esc_4in1','fuse_40a','w_motor','w_esc'], isFly=n=>FLY.some(f=>n.startsWith(f));
const COL={'#f26a1b':'#f05a12','#c3c9d2':'#e9e5da','#d5dae1':'#f1ede2','#b8bfc8':'#d2cdc1','#d35a14':'#d24d0b','#3d4450':'#39414c'};
const T=(x,y,z)=>new Matrix4().makeTranslation(x,y,z), RZ=a=>new Matrix4().makeRotationZ(a), RY=a=>new Matrix4().makeRotationY(a);

export async function load(url){
  await MeshoptDecoder.ready; const b=new Uint8Array(await (await fetch(url)).arrayBuffer()),dv=new DataView(b.buffer),n=dv.getUint32(4,true),J=JSON.parse(new TextDecoder().decode(b.subarray(8,8+n))),base=8+n; const G={};
  for(const [k,m] of Object.entries(J.mesh)){ const v=new Uint8Array(m.n*8); MeshoptDecoder.decodeVertexBuffer(v,m.n,8,b.subarray(base+m.v[0],base+m.v[0]+m.v[1])); const i=new Uint8Array(m.t*4); MeshoptDecoder.decodeIndexBuffer(i,m.t,4,b.subarray(base+m.i[0],base+m.i[0]+m.i[1]));
    const q=new Uint16Array(v.buffer),p=new Float32Array(m.n*3); for(let a=0;a<m.n;a++)for(let c=0;c<3;c++)p[a*3+c]=q[a*4+c]*m.s+m.o[c]; const g=new BufferGeometry(); g.setAttribute('position',new BufferAttribute(p,3)); g.setIndex(new BufferAttribute(new Uint32Array(i.buffer),1)); G[k]={src:g,g:toCreasedNormals(g,.55),printed:!!m.p} }
  return new Robot(J,G);
}

/* the look of printed plastic: fine layer lines that follow each part's own height, and a dim switch for pointing at one group at a time */
const shared={uClip:{value:1e6},uGhost:{value:new Color('#1c3f8c')}};
function skin(m,printed){ const u={uDim:{value:0},uLay:{value:printed?1:0}}; m.userData.u=u;
  m.onBeforeCompile=s=>{ Object.assign(s.uniforms,u,shared); s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vObj; varying vec3 vW;').replace('#include <begin_vertex>','#include <begin_vertex>\nvObj=position; vW=(modelMatrix*vec4(position,1.)).xyz;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vObj; varying vec3 vW; uniform float uDim,uLay,uClip; uniform vec3 uGhost;').replace('void main() {','void main() { if(vW.z>uClip) discard;')
      .replace('#include <normal_fragment_maps>','#include <normal_fragment_maps>\nif(uLay>0.){ float f=vObj.z*5.2; float w=fwidth(f); float k=(1.-smoothstep(.18,.62,w))*.34; vec3 g=normalize(cross(dFdx(vViewPosition),dFdy(vViewPosition))); vec3 up=normalize((viewMatrix*vec4(0.,0.,1.,0.)).xyz); normal=normalize(normal+up*sin(f*6.2832)*k*(1.-abs(dot(normal,up)))); }')
      .replace('#include <opaque_fragment>','outgoingLight=mix(outgoingLight,uGhost,uDim);\n#include <opaque_fragment>') };
  m.customProgramCacheKey=()=>'rw'; return m }
function material(c,printed,n){ const o={color:new Color(COL[c]||c),roughness:.52,metalness:0};
  if(n.startsWith('prop_')&&!n.startsWith('prop_g')){ return new MeshStandardMaterial({color:'#a9d2ff',roughness:.2,transparent:true,opacity:.42}) }
  if(printed)o.roughness=.58; else if(n==='battery')o.color.set('#f2c12b'); else if(n.startsWith('boot')){ o.color.set('#17191c'); o.roughness=.82 } else if(n.startsWith('motor')){ o.color.set('#98a0ab'); o.metalness=.9; o.roughness=.34 } else if(n.includes('servo')){ o.color.set('#15171a'); o.roughness=.36 } else if(n==='headlight'){ o.color.set('#fff6dd'); o.emissive=new Color('#fff1cc'); o.emissiveIntensity=0 }
  return skin(new MeshStandardMaterial(o),printed) }

class Robot{
  constructor(J,G){ this.J=J; this.group=new Group(); this.parts={}; this.lines=null; this.G=G; this.body=new Matrix4(); this.door=0;
    const S=x=>new Matrix4().set(...x.s,0,0,0,1);
    for(const x of J.inst){ if(x.n==='w_six_volt_pca')continue; const g=G[x.m],m=new Mesh(g.g,material(x.c,g.printed,x.n)); m.matrixAutoUpdate=false; m.castShadow=!x.n.startsWith('w_'); m.receiveShadow=true; m.name=x.n; m.visible=!isFly(x.n); const L=x.n.split('_').pop(),s=S(x); const P={m,s,off:new Vector3(...x.e),fly:isFly(x.n),ref:s,link:null,L:null,mesh:x.m};
      if(LEGS.includes(L)&&!x.n.startsWith('w_')&&!x.n.startsWith('yaw_servo')){ P.L=L; P.link=/^(tibia|boot)/.test(x.n)?'t':/^(femur|knee_servo)/.test(x.n)?'f':'a'; const A=S(J.inst.find(q=>q.n==='arm_'+L)).elements,a0=T(JO[L][0],JO[L][1],0).multiply(RZ(Math.atan2(A[1],A[0]))),f0=a0.clone().multiply(T(COXA,0,HZ)).multiply(RY(H0)),t0=f0.clone().multiply(T(FEM,0,0)).multiply(RY(K0)); P.ref=({a:a0,f:f0,t:t0})[P.link].clone().invert().multiply(s) }
      else if(['head','camera_xiao','vl53l5cx','headlight','ldr'].includes(x.n))P.link='h'; else if(x.n==='door')P.link='d';
      this.parts[x.n]=P; this.group.add(m) }
    this.head0=new Vector3().setFromMatrixPosition(this.parts.head.s); this.doorOpen=new Matrix4().set(...J.door,0,0,0,1); this.count=Object.values(this.parts).length }
  /* white drawing lines of the same parts, made only when a blueprint asks for them */
  drawing(color='#ffffff'){ if(this.lines)return this.lines; const E={}; this.lineMat=new LineBasicMaterial({color,transparent:true,opacity:.92}); this.lines=new Group(); this.lineMat.onBeforeCompile=s=>{ s.uniforms.uClipB=shared.uClip; s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vW;').replace('#include <begin_vertex>','#include <begin_vertex>\nvW=(modelMatrix*vec4(position,1.)).xyz;'); s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vW; uniform float uClipB;').replace('void main() {','void main() { if(vW.z<uClipB) discard;') };
    for(const P of Object.values(this.parts)){ if(P.fly||P.mesh.startsWith('w_'))continue; E[P.mesh]||(E[P.mesh]=new EdgesGeometry(this.G[P.mesh].src,24)); const l=new LineSegments(E[P.mesh],this.lineMat); l.matrixAutoUpdate=false; l.matrix=P.m.matrix; l.frustumCulled=false; P.l=l; this.lines.add(l) } return this.lines }
  set clip(z){ shared.uClip.value=z } set ghost(c){ shared.uGhost.value.set(c) }
  flight(on){ for(const P of Object.values(this.parts)) if(P.fly)P.m.visible=on }
  dim(fn){ for(const [n,P] of Object.entries(this.parts)){ const u=P.m.material.userData.u; if(u)u.uDim.value=fn(n) } }
  light(v){ this.parts.headlight.m.material.emissiveIntensity=v }
  /* root: Matrix4 of the floor frame. h,pitch,roll,yaw,sx,sy: the body over the floor. feet: leg -> [x,y,z] on the floor. */
  pose(root,{h=STAND,pitch=0,roll=0,yaw=0,sx=0,sy=0,feet=null,joints=null,head=0,tiltHead=0,door=0,explode=0,part=null,spin=0}={}){
    const B=T(sx,sy,h).multiply(RZ(yaw)).multiply(RY(pitch)).multiply(new Matrix4().makeRotationX(roll)),Bi=B.clone().invert(),W=root.clone().multiply(B),fr={},v=new Vector3(); this.body.copy(W); this.J_={};
    for(const L of LEGS){ let j=joints&&joints[L]; if(!j){ const f=feet&&feet[L]||footOf('stand',L); v.set(f[0],f[1],f[2]||0).applyMatrix4(Bi); j=ik(L,v.x,v.y,v.z) } this.J_[L]=j; const a=T(JO[L][0],JO[L][1],0).multiply(RZ(j[0])),f=a.clone().multiply(T(COXA,0,HZ)).multiply(RY(j[1])),t=f.clone().multiply(T(FEM,0,0)).multiply(RY(j[2])); fr[L]={a,f,t} }
    const c=this.head0,Hd=T(c.x,c.y,c.z).multiply(RZ(head)).multiply(RY(tiltHead)).multiply(T(-c.x,-c.y,-c.z)); this.headM=W.clone().multiply(Hd);
    for(const [n,P] of Object.entries(this.parts)){ let w=P.L?fr[P.L][P.link].clone().multiply(P.ref):P.link==='h'?Hd.clone().multiply(P.ref):P.link==='d'&&door?mixM(P.s,this.doorOpen,door):P.ref.clone(); const q=part&&part(n,P); let ex=explode; if(q&&q.e!=null)ex=q.e; if(ex||q&&q.o){ const o=T(P.off.x*ex+(q&&q.o?q.o[0]:0),P.off.y*ex+(q&&q.o?q.o[1]:0),P.off.z*ex+(q&&q.o?q.o[2]:0)); w=o.multiply(w) } if(spin&&n.startsWith('prop_')&&!n.startsWith('prop_g'))w.multiply(RZ(spin*(/F.$/.test(n)===/.R$/.test(n)?1:-1))); P.m.matrix.multiplyMatrices(W,w); P.m.matrixWorldNeedsUpdate=true } }
  /* where a named part is now, in world space */
  at(n,out=new Vector3()){ const P=this.parts[n]; const g=P.m.geometry; if(!g.boundingBox)g.computeBoundingBox(); g.boundingBox.getCenter(out); return out.applyMatrix4(P.m.matrix) }
}
function mixM(a,b,t){ const o=new Matrix4(); for(let i=0;i<16;i++)o.elements[i]=a.elements[i]+(b.elements[i]-a.elements[i])*t; return o }

/* walking: three feet always down. dist is how far the robot has come (mm); each foot stays exactly where it was put. h(x,y) is the ground. */
export function walk(dist,{stride=36,lift=20,stance='stand',ground=null,heading=null}={}){ const cyc=stride*2,f={}; let sum=0; const zs=[];
  for(const L of LEGS){ const q=footOf(stance,L),o=(L==='FL'||L==='MR'||L==='RL')?0:.5,ph=dist/cyc+o,k=Math.floor(ph),p=ph-k; const plant=n=>(n-o)*cyc+stride*.5+q[0]; let x,z=0,g=0; const a=plant(k),b=plant(k+1); if(p<.5){ x=a; g=ground?ground(x,q[1]):0 } else { const u=(p-.5)*2,s=u*u*(3-2*u); x=a+(b-a)*s; const ga=ground?ground(a,q[1]):0,gb=ground?ground(b,q[1]):0; g=ga+(gb-ga)*s; z=Math.sin(Math.PI*u)*(lift+Math.abs(gb-ga)*.6)+Math.max(0,ground?ground(x,q[1])-g:0) } f[L]=[x-dist,q[1],g+z]; zs.push([q[0],q[1],g]); sum+=g }
  const m=sum/6; let px=0,py=0,xx=0,yy=0; for(const [x,y,g] of zs){ px+=x*(g-m); py+=y*(g-m); xx+=x*x; yy+=y*y } return {feet:f,z:m,pitch:-Math.atan(px/xx),roll:Math.atan(py/yy)} }
