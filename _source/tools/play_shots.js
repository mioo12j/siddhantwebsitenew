/* node tools/play_shots.js <out prefix> <d|p|s|w|n|t> act:v ...   the shadow theatre at given moments (act 8 = the archer) */
const {chromium}=require('playwright');
const SZ={d:[1440,900],p:[390,664,1],s:[360,640,1],w:[1920,1080],n:[1280,720],t:[820,1180,1],l:[412,780,1]};
(async()=>{ const [out,sz,...L]=process.argv.slice(2),[w,h,touch]=SZ[sz],b=await chromium.launch(),dpr=+(process.env.DPR||1),c=await b.newContext({viewport:{width:w,height:h},deviceScaleFactor:dpr,hasTouch:!!touch,isMobile:!!touch}),p=await c.newPage(),errs=[]; p.on('pageerror',e=>errs.push(e.message)); p.on('console',m=>m.type()==='error'&&errs.push(m.text()));
  await p.addInitScript(()=>{ window.__shot=1 }); await p.goto('http://localhost:4321/between-the-two-armies/',{waitUntil:'load'});
  for(const a of L){ const [i,v]=a.split(':').map(Number);
    if(i===8){ await p.evaluate(v=>{ window.__wish=v; const e=document.querySelector('.wish-pin'),r=e.getBoundingClientRect(); scrollTo({top:scrollY+r.top+v*innerHeight,behavior:'instant'}) },v) }
    else await p.evaluate(([i,v])=>{ window.__act=null; const tall=innerWidth<900,pl=document.querySelector('.play'),q=[...document.querySelectorAll('.seven')]; if(!tall){ window.__act=i-1+v; scrollTo({top:scrollY+pl.getBoundingClientRect().top+Math.max(-.6,(i-1+v)*1.5)*innerHeight,behavior:'instant'}) } else { const sb=document.querySelector('.screen').offsetHeight,L=sb+(innerHeight-sb)*.86,r=q[i-1].getBoundingClientRect(),n=q[i]&&q[i].getBoundingClientRect().top||r.bottom; scrollTo({top:scrollY+r.top+(n-r.top)*v-L,behavior:'instant'}); window.__act=i-1+v } },[i,v]);
    await p.waitForTimeout(+(process.env.WAIT||900)); await p.screenshot({path:`${out}-${sz}-${i}-${String(Math.round(v*100)).padStart(3,'0')}.png`}) }
  console.log(sz,errs.length?errs.slice(0,6):'no errors',await p.evaluate(()=>document.documentElement.scrollWidth-innerWidth)); await b.close() })();
