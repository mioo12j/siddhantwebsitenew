/* the theatre's still pictures: each act at its best moment, on nothing */
const {chromium}=require('playwright'),sharp=require('work/npm/node_modules/sharp'),fs=require('fs');
const AT=[.86,.90,.50,.62,.86,.86,.93],OUT='site/assets/still/';
(async()=>{ const b=await chromium.launch(),p=await b.newPage({viewport:{width:800,height:1376},deviceScaleFactor:1.25}); await p.addInitScript(()=>{ window.__shot=1; window.__bare=1 }); await p.goto('http://localhost:4321/between-the-two-armies/',{waitUntil:'load'}); const only=process.argv.slice(2).map(Number);
  for(let i=1;i<=8;i++){ if(only.length&&!only.includes(i))continue;
    if(i===8){ await p.setViewportSize({width:800,height:800}); await p.evaluate(()=>{ window.__wish=.96; const r=document.querySelector('.wish-pin').getBoundingClientRect(); scrollTo({top:scrollY+r.top+10,behavior:'instant'}) }) }
    else await p.evaluate(([i,v])=>{ window.__act=i-1+v; const r=document.querySelectorAll('.seven')[i-1].getBoundingClientRect(); scrollTo({top:scrollY+r.top-innerHeight*.6,behavior:'instant'}) },[i,AT[i-1]]);
    await p.waitForTimeout(1300); const u=await p.evaluate(s=>document.querySelector(s).toDataURL('image/png'),i===8?'.bowman':'.screen canvas'),buf=Buffer.from(u.split(',')[1],'base64'),o=OUT+'play-'+i+'.webp'; const r=await sharp(buf).webp({quality:86,alphaQuality:92,effort:6}).toFile(o); console.log(i,r.width+'x'+r.height,Math.round(r.size/1024)+' KB') }
  await b.close() })();
