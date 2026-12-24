// Prints for the pop-up book: cover foil, page art, flag. node textures.js [name...]
const {chromium}=require('playwright'); const path=require('path'),fs=require('fs');
const NM=path.join(__dirname,'../npm/node_modules/'); const T=path.join(__dirname,'tex/');
module.paths.push(NM);
const F=f=>`<link rel=stylesheet href="file://${NM}${f}">`;
const fonts=[ '@fontsource-variable/noto-serif-display/wdth.css','@fontsource-variable/noto-serif-display/wdth-italic.css','@fontsource-variable/noto-serif-devanagari/standard.css','@fontsource/rozha-one/index.css','@fontsource/rozha-one/devanagari.css','@fontsource-variable/ysabeau/index.css','@fontsource/tiro-devanagari-hindi/index.css','@fontsource/tiro-devanagari-hindi/400-italic.css','@fontsource/tiro-devanagari-hindi/devanagari.css'].map(F).join('');
const base=`<style>*{box-sizing:border-box}body{margin:0;-webkit-font-smoothing:antialiased}.nd{font-family:'Noto Serif Display Variable'}.ys{font-family:'Ysabeau Variable'}.ti{font-family:'Tiro Devanagari Hindi'}</style>`;
let contourSVG;
async function contours(w,h,seed,levels,scale,stroke,sw,op=1){
  const {contours}=await import('file://'+NM+'d3-contour/dist/d3-contour.mjs'); const {createNoise2D}=await import('file://'+NM+'simplex-noise/dist/esm/simplex-noise.js');
  let s=seed; const rnd=()=>(s=(s*16807)%2147483647)/2147483647; const n=createNoise2D(rnd); const cw=220,ch=Math.round(220*h/w),v=new Float32Array(cw*ch);
  for(let j=0;j<ch;j++)for(let i=0;i<cw;i++){const x=i/cw*scale,y=j/ch*scale*h/w;v[j*cw+i]=.62*n(x,y)+.28*n(x*2.1+7,y*2.1)+.1*n(x*4.3,y*4.3+3)}
  const th=[...Array(levels)].map((_,i)=>-0.8+1.6*i/(levels-1)); const k=w/cw;
  return contours().size([cw,ch]).thresholds(th)(v).map((c,i)=>`<path d="${c.coordinates.map(p=>p.map(r=>'M'+r.map(q=>(q[0]*k).toFixed(1)+' '+(q[1]*k).toFixed(1)).join('L')+'Z').join('')).join('')}" fill="none" stroke="${stroke}" stroke-width="${i%5==0?sw*1.9:sw}" opacity="${op}"/>`).join('');
}
const P=[1760,2320]; // page art, 800 px per unit
const chakra=(cx,cy,r)=>{let s=`<circle cx=${cx} cy=${cy} r=${r*.925} fill=none stroke="#06038D" stroke-width=${r*.15} /><circle cx=${cx} cy=${cy} r=${r*.18} fill="#06038D"/>`;for(let i=0;i<24;i++){const a=i*Math.PI/12;const c=Math.cos,S=Math.sin;const p=(q,d)=>`${(cx+q*c(a+d)).toFixed(2)},${(cy+q*S(a+d)).toFixed(2)}`;s+=`<polygon fill="#06038D" points="${p(r*.12,0)} ${p(r*.45,.055)} ${p(r*.88,0)} ${p(r*.45,-.055)}"/>`;const b=a+Math.PI/24;s+=`<circle cx=${(cx+r*.86*c(b)).toFixed(2)} cy=${(cy+r*.86*S(b)).toFixed(2)} r=${r*.042} fill="#06038D"/>`}return s};
const art={
 flag:[900,600,async()=>`<svg width=900 height=600><rect width=900 height=200 fill="#FF671F"/><rect y=200 width=900 height=200 fill="#fff"/><rect y=400 width=900 height=200 fill="#046A38"/>${chakra(450,300,92)}</svg>`],
 cover:[1720,2250,async()=>{const w=1720,h=2250;let L='';
   // sun, ridge lines and sea lines, all hairline foil
   const {createNoise2D}=await import('file://'+NM+'simplex-noise/dist/esm/simplex-noise.js');let s=11;const n=createNoise2D(()=>(s=(s*16807)%2147483647)/2147483647);
   const cx=w*.5,cy=1330,R=470; L+=`<circle cx=${cx} cy=${cy} r=${R} fill="#fff"/>`;
   for(let k=0;k<11;k++){let d='';const yb=1330+k*26;for(let x=-20;x<=w+20;x+=8){const e=Math.exp(-Math.pow((x-w*(.62-.03*k))/(w*(.20+.012*k)),2)),f=Math.exp(-Math.pow((x-w*(.20+.012*k))/(w*(.15+.01*k)),2));const y=yb-(e*430+f*300)*(1-k*.055)-Math.abs(n(x*.0052,k*.21))*95*(.35+e+f)-n(x*.021,k*.5)*16*(e+f);d+=(x<=-20?'M':'L')+x+' '+y.toFixed(1)}
     L+=`<path d="${d}L${w+20} ${h}L-20 ${h}Z" fill="#000"/><path d="${d}" fill=none stroke="#fff" stroke-width=${k==0?6:3.2} />`}
   for(let k=0;k<17;k++){let d='';const yb=1625+k*k*1.05+k*17;for(let x=-20;x<=w+20;x+=6){const t=x*.0125*(1-k*.018)+k*1.35;const y=yb-Math.pow(1-(Math.cos(t)*-.5+.5),1.7)*(12+k*2.0);d+=(x<=-20?'M':'L')+x+' '+y.toFixed(1)}
     L+=`<path d="${d}L${w+20} ${h}L-20 ${h}Z" fill="#000"/><path d="${d}" fill=none stroke="#fff" stroke-width=${(2.6+k*.12).toFixed(2)} />`}
   return `<div style="background:#000;color:#fff;width:${w}px;height:${h}px;position:relative"><svg width=${w} height=${h} style="position:absolute;inset:0">${L}</svg><div class=nd style="position:absolute;left:0;right:0;top:120px;text-align:center;font-stretch:62.5%;font-weight:520;font-size:128px;line-height:1;letter-spacing:.005em">Siddhant Kumar</div><div class=nd style="position:absolute;left:0;right:0;top:286px;text-align:center;font-stretch:62.5%;font-weight:520;font-size:330px;line-height:.84;letter-spacing:-.02em">Volume<br>One</div></div>`}],
 spine:[300,2250,async()=>`<div style="background:#000;color:#fff;width:300px;height:2250px;position:relative"><div class=nd style="position:absolute;transform-origin:0 0;transform:rotate(90deg) translate(130px,-250px);white-space:nowrap;font-stretch:62.5%;font-weight:560;font-size:200px;letter-spacing:0">Siddhant Kumar</div><div class=nd style="position:absolute;transform-origin:0 0;transform:rotate(90deg) translate(1660px,-226px);white-space:nowrap;font-stretch:62.5%;font-weight:420;font-size:150px">Volume One</div></div>`],
 aL:[...P,async()=>`<div style="width:1760px;height:2320px;background:#123c5c;position:relative;color:#eef3f1"><svg width=1760 height=2320 style="position:absolute;inset:0">${await contours(1760,2320,7,26,2.3,'#7fb4cc',2.2,.55)}</svg><div class=ti style="position:absolute;left:150px;bottom:120px;font-size:62px;line-height:1.34">Peace is a beautiful thing to hold,<br>yet its creation is harsh and cold.<br>It demands a sacrifice few can give<br>to ensure others are free to live.</div></div>`],
 aR:[...P,async()=>`<div style="width:1760px;height:2320px;background:#123c5c;position:relative;color:#eef3f1"><svg width=1760 height=2320 style="position:absolute;inset:0">${await contours(1760,2320,91,26,2.3,'#7fb4cc',2.2,.55)}</svg><div class=nd style="position:absolute;right:150px;bottom:116px;font-size:66px;line-height:1.28;text-align:right;font-stretch:75%;font-weight:480">Guardians in the Gale<br>Sham No Varunah<br>The Sky Remembers<br>Their Names</div></div>`],
 end:[...P,async()=>`<div style="width:1760px;height:2320px;background:#0e2b2c"><svg width=1760 height=2320>${await contours(1760,2320,33,34,3.2,'#c8401f',3,.9)}</svg></div>`],
};
module.exports={art,base,fonts,contours,P};
if(require.main===module)(async()=>{const b=await chromium.launch();const want=process.argv.slice(2);const extra={...require('./textures2.js'),...require('./textures3.js'),...require('./textures5.js')};const all={...art,...extra};
 await Promise.all(Object.entries(all).filter(([k])=>!want.length||want.includes(k)).map(async([k,[w,h,f]])=>{const p=await b.newPage({viewport:{width:w,height:h}});const tmp=path.join(T,'_'+k+'.html');fs.writeFileSync(tmp,`<!doctype html><meta charset=utf-8>${fonts}${base}<body style="background:transparent">${await f()}`);await p.goto('file://'+tmp);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:T+k+'.png',omitBackground:true});fs.unlinkSync(tmp);await p.close();console.log(k,w,h)}));await b.close()})();
