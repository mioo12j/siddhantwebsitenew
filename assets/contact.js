/* The contact page: the date, the first lines, and the letter that folds itself and goes into the post box. */
(function(){
'use strict';
const S=window.SK,d=document,$=(q,r=d)=>r.querySelector(q),form=$('.note'),desk=$('.desk'),mouth=$('.mouth'),box=$('.box-in'),ta=$('#f-m'),btn=$('.send button'),oops=$('.oops');
const wait=ms=>new Promise(r=>setTimeout(r,ms));

new Image().src='../assets/contact/stamp.webp';
/* the date at the top of the letter, and the time where I am */
$('.dated').textContent=new Date().toLocaleDateString('en-GB',{day:'numeric',month:'long',year:'numeric'});
const clock=$('.clock'); function tell(){ try{ const n=new Date(),z={timeZone:'Asia/Kolkata'},h=+new Intl.DateTimeFormat('en-GB',{...z,hour:'2-digit',hourCycle:'h23'}).format(n); clock.textContent='It’s '+new Intl.DateTimeFormat('en-US',{...z,hour:'numeric',minute:'2-digit'}).format(n).toLowerCase().replace(/\s/g,' ')+' in New Delhi'+(h<6?', so give me till morning.':h>=22?', so I may answer tomorrow.':'.'); clock.hidden=false }catch(e){} } tell(); setInterval(tell,20000);

/* a link from a book page can say what the letter is about */
const about=new URLSearchParams(location.search).get('about'); if(about)$('#f-s').value=about.slice(0,80);

/* the first lines write themselves; you finish them */
$('.starters').hidden=false; let typed='',run=0;
$('.starters').addEventListener('click',async e=>{ const b=e.target.closest('button'); if(!b)return; const line=b.dataset.l,about=$('#f-s'),me=++run; if(!about.value||about.dataset.auto){ about.value=b.dataset.s; about.dataset.auto='1' }
  const own=ta.value&&ta.value!==typed; if(own){ ta.focus(); return } ta.focus({preventScroll:true}); if(S.reduce){ ta.value=typed=line } else for(let i=1;i<=line.length;i++){ if(me!==run||(ta.value&&ta.value!==typed))return; ta.value=typed=line.slice(0,i); await wait(line[i-1]===' '?46:26) } ta.setSelectionRange(ta.value.length,ta.value.length) });
$('#f-s').addEventListener('input',e=>{ delete e.target.dataset.auto });

/* fold the sheet in three, turn it over, and it is its own envelope */
function sheet(){ const r=form.getBoundingClientRect(),m=mouth.getBoundingClientRect(),h=form.offsetHeight,w=form.offsetWidth,t=h/3,fly=d.createElement('div'); fly.className='fly'; fly.setAttribute('aria-hidden','true');
  const cx=r.left+r.width/2-m.left,cy=r.top+r.height/2-m.top; Object.assign(fly.style,{width:w+'px',height:t+'px',left:cx-w/2+'px',top:cy-t/2+'px'});
  const face=k=>{ const f=d.createElement('div'),c=form.cloneNode(true); c.removeAttribute('id'); c.querySelectorAll('[id]').forEach(e=>e.removeAttribute('id')); c.querySelectorAll('[name]').forEach(e=>e.removeAttribute('name')); const a=form.querySelectorAll('input,textarea'),b=c.querySelectorAll('input,textarea'); a.forEach((e,i)=>{ b[i].value=e.value }); c.style.top=-k*t+'px'; c.style.height=h+'px'; c.inert=true; f.append(c); return f };
  const pan=(k,cls,o)=>{ const p=d.createElement('div'),v=d.createElement('div'); p.className='pan '+cls; Object.assign(p.style,{top:(k-1)*t+'px',height:t+'px',transformOrigin:o}); v.className='rev'; p.append(face(k),v); fly.append(p); return p };
  const mid=pan(1,'mid','50% 50%'),bot=pan(2,'bot','50% 0'),top=pan(0,'top','50% 100%');
  const from=form.elements.name.value.trim(); mid.lastChild.innerHTML='<div class="addr">Siddhant Kumar<br>New Delhi<small></small></div><img class="stamp" src="../assets/contact/stamp.webp" width="360" height="300" alt="">'; mid.lastChild.querySelector('small').textContent='From '+from;
  mouth.append(fly); return {fly,top,bot,mid,w,t,cx,cy,m} }
const P='perspective(1700px) ',go=(e,k,o)=>{ const a=e.animate(k,{fill:'forwards',easing:'cubic-bezier(.45,.05,.3,1)',...o}); return a.finished };
async function fold(s){ form.style.visibility='hidden';
  go(s.fly,[{transform:P+'rotateX(0deg)'},{transform:P+'rotateX(14deg)',offset:.5},{transform:P+'rotateX(0deg)'}],{duration:1250});
  await wait(60); const a=go(s.bot,[{transform:'translateZ(0) rotateX(0deg)'},{transform:'translateZ(1px) rotateX(179.4deg)'}],{duration:620});
  await wait(420); await Promise.all([a,go(s.top,[{transform:'translateZ(0) rotateX(0deg)'},{transform:'translateZ(2px) rotateX(-179deg)'}],{duration:640})]);
  await go(s.fly,[{transform:P+'rotateY(0deg)'},{transform:P+'translateY(-3vh) rotateY(180deg)'}],{duration:760,easing:'cubic-bezier(.5,0,.2,1)'}) }
async function unfold(s){ await go(s.fly,[{transform:P+'translateY(-3vh) rotateY(180deg)'},{transform:P+'rotateY(0deg)'}],{duration:520}); await Promise.all([go(s.top,[{transform:'translateZ(2px) rotateX(-179deg)'},{transform:'translateZ(0) rotateX(0deg)'}],{duration:420}),go(s.bot,[{transform:'translateZ(1px) rotateX(179.4deg)'},{transform:'translateZ(0) rotateX(0deg)'}],{duration:460})]); s.fly.remove(); form.style.visibility='' }
/* across to the box, tip it flat, and in it goes */
async function post(s){ if(box.getBoundingClientRect().top<0)scrollTo({top:0,behavior:'smooth'});
  const k=s.m.width*.9/s.w,x=s.m.width/2-s.cx,flat=74,sliver=s.t*k*Math.cos(flat*Math.PI/180),u=s.m.width/120,y0=-s.cy+sliver/2+15*u,y=-s.cy-sliver/2-3*u; mouth.style.setProperty('--d',(s.m.width*.066).toFixed(1)+'px');
  const at=(px,py,sc,rz,rx)=>`translate(${px.toFixed(1)}px,${py.toFixed(1)}px) ${P}rotate(${rz}deg) rotateX(${rx}deg) rotateY(180deg) scale(${sc.toFixed(4)})`;
  await go(s.fly,[{transform:at(0,-innerHeight*.03,1,0,0)},{transform:at(x*.45,y0*.45-innerHeight*.12,S.lerp(1,k,.45),-9,10),offset:.46,easing:'ease-out'},{transform:at(x,y0,k,-3.6,flat)}],{duration:1150,easing:'ease-in-out'});
  mouth.classList.add('in'); await go(s.fly,[{transform:at(x,y0,k,-3.6,flat)},{transform:at(x,y,k,-3.6,flat)}],{duration:460,easing:'cubic-bezier(.5,0,.7,.6)'}); s.fly.remove(); mouth.classList.remove('in');
  go(box,[{transform:'none'},{transform:'rotate(-1.7deg) translateY(-1.1%)',offset:.22},{transform:'rotate(.9deg)',offset:.5},{transform:'rotate(-.35deg)',offset:.75},{transform:'none'}],{duration:620,easing:'ease-out'}) }

form.addEventListener('submit',async e=>{ e.preventDefault(); if(btn.disabled)return; btn.disabled=true; btn.textContent='Posting'; oops.hidden=true; const name=form.elements.name.value.trim(),mail=form.elements.email.value.trim(),about=form.elements._subject.value,text=ta.value,still=S.reduce||!form.animate;
  const sent=S.post(form); let s=null,ok=false; try{ if(!still){ s=sheet(); await Promise.all([fold(s),wait(1500)]) } ok=await sent; if(s)ok?await post(s):await unfold(s) }catch(err){ ok=await sent; if(s)s.fly.remove(); form.style.visibility='' }
  btn.disabled=false; btn.textContent='Post the letter';
  if(ok){ form.reset(); typed=''; desk.classList.add('gone'); form.style.visibility=''; $('.thanks').textContent=`Thank you, ${name}. I’ll write back to ${mail}.`; const p=$('.posted'); p.focus({preventScroll:true}); p.scrollIntoView({block:'nearest',behavior:still?'auto':'smooth'}) }
  else{ oops.innerHTML='That didn’t go through. Your letter is still here, so try again, or <a>send it by email</a>.'; oops.querySelector('a').href='mailto:sid@siddhantkumar.in?subject='+encodeURIComponent(about)+'&body='+encodeURIComponent(text); oops.hidden=false; oops.scrollIntoView({block:'nearest'}) } });
$('.posted a').addEventListener('click',e=>{ e.preventDefault(); desk.classList.remove('gone'); history.replaceState(null,'',location.pathname); form.scrollIntoView({block:'nearest'}); form.elements.name.focus() });
})();
