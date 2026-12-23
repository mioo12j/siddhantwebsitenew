// node scroll.js <url> <outPrefix> <w> <h> <y1,y2,...|sel:#id+off,...> [touch] ; y in viewport heights
const { chromium } = require('playwright');
(async () => { const [,, url, out, w, h, ys, touch] = process.argv; const W=+w,H=+h;
  const b = await chromium.launch(); const c = await b.newContext({ viewport:{width:W,height:H}, hasTouch:!!touch, isMobile:!!touch, deviceScaleFactor:1 }); const p = await c.newPage();
  const errs=[]; p.on('console', m => { if (m.type()==='error') errs.push('ERR '+m.text()) }); p.on('pageerror', e => errs.push('PAGEERR '+e.message)); p.on('response',r=>{ if(r.status()>=400)errs.push(r.status()+' '+r.url().replace(/^https?:\/\/[^/]+/,'')) });
  await p.goto(url,{waitUntil:'load'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(900);
  let i=0; for(const y of ys.split(',')){ await p.evaluate(([y,H])=>{ let t; if(y.startsWith('sel:')){ const [s,o='0']=y.slice(4).split('+'); t=document.querySelector(s).getBoundingClientRect().top+scrollY+parseFloat(o)*H } else t=parseFloat(y)*H; scrollTo({top:t,behavior:'instant'}) },[y,H]); await p.waitForTimeout(1500); await p.screenshot({path:`${out}-${String(i++).padStart(2,'0')}.jpg`,type:'jpeg',quality:82}) }
  const o=await p.evaluate(()=>({sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth,h:document.documentElement.scrollHeight})); console.log(JSON.stringify(o)); console.log([...new Set(errs)].slice(0,14).join('\n')); await b.close(); })();
