/* Guardians in the Gale. A book standing in a storm: each place in the poems is a page of folded paper, and the wind takes the pages one by one.
   gale-gl.js draws; this file says what is where, and when. The words are ordinary text on top. */
(function(){
'use strict';
const S=window.SK,d=document,ME=d.currentScript.src.replace(/gale\.js.*$/,''),{clamp,lerp,ss,span,hump}=S,PI=Math.PI;
const $=(s,e=d)=>e.querySelector(s),$$=(s,e=d)=>[...e.querySelectorAll(s)];
const SMALL=Math.min(innerWidth,innerHeight)<700&&innerWidth<1000,DIR=ME+'journey/'+(SMALL?'s/':'');
const hex=h=>S.hex(h).map(v=>v/255),pal=(...a)=>new Float32Array(a.flatMap(hex)),mix=(a,b,t)=>a.map((v,i)=>v+(b[i]-v)*t);
const frac=v=>v-Math.floor(v),rnd=i=>frac(Math.sin(i*127.1+3.7)*43758.5453);

const SKY={
  storm:pal('#15303a','#214652','#2d5863','#3c6b75','#4f7f88'), calm:pal('#08131c','#0c1c28','#122837','#193546','#214455'),
  pass:pal('#081423','#0c1d31','#122a42','#1a3a55','#254b67'), east:pal('#a3b5a4','#b2c1ad','#c0ccb7','#ced6c2','#dbdfcd'),
  climb:pal('#050b16','#081323','#0d1d31','#142a43','#1d3a56'), first:pal('#8aa5c2','#b7c0cf','#e6bda8','#f4cb99','#fae0b0'),
  sea:pal('#06212b','#0a2c38','#0e3a48','#144a59','#1c5c6a'), dawn:pal('#243560','#32477a','#4c5c90','#cf948b','#f6cc9b'),
  dusk:pal('#26142c','#46203a','#7d2f3f','#bb5a45','#eca365'), lamp:pal('#090c14','#0c111b','#101825','#15202f','#1b293a'),
  still:pal('#2f4349','#384e54','#415960','#4b656b','#567176'), stone:pal('#10141f','#171d2a','#1f2636','#283142','#323c4f')};

/* ---- the places ---- */
const C={wind:0,rain:0,snow:0,gust:0,ts:1,T:false}; /* what the weather has done so far */
const last={},seq=(name,n,w,h,dir=DIR)=>{ const cv=d.createElement('canvas'),fr=new S.Frames(cv,{dir:dir+name+'/',n,w,h,keep:10}); let was=-1,ver=-1; return {n,ok:()=>fr.at>=0&&Math.abs(fr.at-fr.want)<2,start(){ fr.start() },go(G,i){ fr.go(i); if(fr.at>=0&&(fr.at!==was||ver!==G.gen||last[name]!==cv)){ was=fr.at; ver=G.gen; last[name]=cv; G.live(name); G.paint(name,cv) } }} };
/* the door has a narrow picture for an upright phone and a wide one for everything else, a phone on its side included */
const DOOR=[],SEQ={get door(){ const k=SMALL&&innerWidth<innerHeight?0:1; return DOOR[k]||(DOOR[k]=seq('door',20,k?1440:600,900,k?ME+'journey/':DIR)) },fold:seq('fold',34,SMALL?760:1200,SMALL?566:893)};

function grass(G,l,up,front,o={}){ const w=C.wind,T=C.T,k=T?.8:1,y=lerp(-.42,0,up); const B=(i,y0,h,p)=>G.strip('bank'+i,w*p+i*.37,y+y0*k,h*k,{base:.965,w:T?h*k*8:Math.max(2.1,h*8),tint:o.tint,haze:o.haze,fog:o.fog,p:.2+p*.2,shadow:[0,.012,4.6,.42]});
  if(!front){ B(0,.17,.28,.16); B(1,.10,.25,.26); B(2,.03,.24,.40) } else { B(3,-.05,.25,.75); B(4,-.10,.22,1.15); B(5,-.13,.19,1.7) } }
function pages(G,n,o={}){ for(let i=0;i<n;i++){ const near=rnd(i+9),a=G.a+.9,x=frac(rnd(i)+C.wind*(.16+.34*near))*a-a/2,y=(C.T?.05+.53*rnd(i+31):.12+.86*rnd(i+31))+.07*Math.sin(G.t*.9+i*2)+(o.y||0),h=lerp(.09,C.T?.20:.30,near*near)*(o.k||1),dim=C.T?ss(.38,.48,y):ss(.02,-.12,x)*(1-ss(.26,.36,Math.abs(y-.5))),s=C.wind*(1.2+rnd(i+5)*1.4)+i*1.7; if((near>.55)!==!!o.front)continue; G.leaf('#'+(i%4),x,y,h,Math.sin(s*1.1)*1.0,s*.9,Math.sin(s*.7+i)*.9,1.1+.5*Math.sin(s),s*1.3,{p:0,a:o.a??1,tint:dim>0?mix(o.tint||[1,1,1],[.34,.44,.47],dim):o.tint}) } } /* a sheet that passes behind the words goes into the shade, so the words stay readable */
function rain(G,n,o={}){ const g=C.gust; G.bits(1,n,{move:[C.wind*.55,C.rain],dir:[-.30-g*.55,1],size:o.size||1.7,len:26+34*g,c:o.c||[.74,.88,.92],a:o.a??.5}) }

const PLACES=[
{id:'stand',len:1.75,way:[.86,-.5],tex:['soldier','bank0','bank1','bank2','bank3','bank4','bank5'],
 draw(G,l){ const T=C.T,up=ss(-.75,.15,l); G.hy=.4; G.sky({c:SKY.storm,e:[.90,.68,.50,.34],w:.045,drift:C.wind*.5}); G.air=hex('#061419');
  rain(G,150,{a:.24,size:1.1}); pages(G,9); grass(G,l,up,false,{haze:.12,fog:hex('#3c6b75')});
  G.put('soldier',T?0:.36,lerp(-.95,T?-.06:-.13,up),T?.60:.88,{shadow:[.014,-.004,5,.45]}); grass(G,l,up,true); pages(G,9,{front:1}); rain(G,190) }},

{id:'nathu',len:1.6,way:[.93,-.36],tex:['ridge0','ridge1','ridge2','drift0','drift1','fence','sentry'],
 draw(G,l){ const T=C.T,q=span(-.7,1.7,l),fog=hex('#1d3f5c'); G.hy=.34; G.cam.x=lerp(-.13,.15,q); G.cam.z=lerp(0,.12,q); G.air=hex('#040b14');
  G.sky({c:SKY.pass,e:[.80,.64,.50,.40],w:.022,drift:1.2}); G.bits(2,170,{size:3.4,more:[.42,1.04],c:[.86,.93,1],a:.95});
  G.strip('ridge0',T?.15:.25,.25,.38,{w:T?1.85:2.3,p:.12,tint:[.30,.44,.62],fog,haze:.30,foot:.55}); G.strip('ridge1',T?-.4:-.1,.16,.36,{w:T?1.65:2.3,p:.28,tint:[.40,.55,.74],fog,haze:.14,foot:.5,shadow:[0,.01,5,.35]});
  G.strip('ridge2',.1,.08,.28,{w:T?1.42:2.3,base:.95,p:.5,tint:[.52,.67,.86],fog,haze:.05,foot:.35,shadow:[0,.01,5,.35]}); G.strip('drift0',-.2,.03,.19,{w:T?1.6:2.3,base:.93,p:.72,tint:[.60,.74,.92],shadow:[0,.012,5,.35]});
  G.bits(0,120,{move:[C.snow*.7,-C.snow],size:3,c:[.86,.92,1],a:.7});
  G.put('fence',T?.10:-.02,T?.125:.10,T?.24:.36,{p:.86,tint:[.62,.70,.82]}); G.strip('drift1',T?.5:.2,-.09,.22,{w:T?2.04:2.4,base:.93,p:1,tint:[.72,.84,1],shadow:[0,.012,5,.35]});
  G.dim(T?.05:.46,T?.035:.04,T?.17:.24,.028,.45); G.put('sentry',T?.03:.44,T?.02:.02,T?.50:.70,{tint:[.86,.93,1],shadow:[.012,-.006,5,.35]});
  G.strip('drift0',T?.9:.3,-.17,.21,{w:T?1.77:2.5,p:1.5,tint:[.80,.90,1],shadow:[0,.012,5,.35]}); G.bits(0,150,{move:[C.snow*1.1+.3,-C.snow*1.25],size:5.4,c:[.93,.97,1],a:.95}) }},

{id:'east',len:1.6,way:[.8,-.6],tex:['grove','water0','water1','water2','reeds0','reeds1','wade0','wade1','wade2','boat'],
 draw(G,l){ const T=C.T,q=span(-.7,1.7,l),t=G.t,fog=hex('#c3cfba'); G.hy=.42; G.cam.x=lerp(-.10,.12,q); G.air=hex('#10261f');
  G.sky({c:SKY.east,e:[.90,.76,.62,.52],w:.02,drift:.4+C.wind*.06}); rain(G,130,{c:[.32,.44,.40],a:.30,size:1.1});
  G.strip('grove',T?-.25:-.30,T?.36:.355,T?.19:.24,{w:T?.95:1.9,p:.16,fog,haze:.62,foot:.3}); G.put('grove',T?.42:.62,T?.33:.325,T?.25:.36,{p:.32,fog,haze:.16,tint:[.90,.96,.90],shadow:[0,.008,5,.2]});
  const W=(n,x,y,h,p,s)=>G.strip(n,x+Math.sin(t*.35+x*9)*.02+t*.008*s,y+Math.sin(t*.8+x*7)*.004,h,{w:T?h*15:Math.max(2.3,h*15),base:.76,p,shadow:[0,.008,4.6,.25]});
  W('water0',.0,.265,.12,.35,1); G.put('boat',(T?.34:.92)-q*.34,.275+Math.sin(t*.7)*.004,T?.20:.27,{p:.45,r:Math.sin(t*.6)*.02,tint:[.86,.92,.88],haze:.12,fog});
  W('water0',.6,.215,.14,.5,-1);
  const M=(n,x,y,h,p,i)=>G.put(n,x+q*.16+.006*Math.sin(t*1.1+i),y+.007*Math.sin(t*1.5+i*2),h,{p,r:.018*Math.sin(t*1.1+i*1.7),shadow:[.008,-.004,5,.3],tint:p<.8?[.88,.95,.9]:null,haze:p<.8?.10:0,fog});
  M('wade2',T?.20:.62,.10,T?.26:.36,.62,0); W('water1',.2,.155,.14,.66,1); M('wade1',T?-.17:-.02,.015,T?.33:.47,.8,1); W('water1',-.5,.085,.15,.84,-1);
  M('wade0',T?.03:.33,-.13,T?.44:.66,1,2); W('water2',.1,-.005,.17,1.05,1); W('water2',.7,-.08,.17,1.25,-1);
  G.strip('reeds0',.3,-.05,T?.24:.27,{p:1.5,sway:[.018+.02*C.gust,t*1.5,9],tint:[.62,.76,.66],w:T?1.9:2.3}); G.strip('reeds1',-.4,-.11,T?.32:.38,{p:1.9,sway:[.028+.03*C.gust,t*1.3,7],tint:[.34,.47,.41],w:T?2.1:2.4}); rain(G,170,{c:[.24,.36,.33],a:.42}) }},

{id:'climb',len:3.4,way:[.2,-1],tex:['cliff','ridge0','ridge1','cornice','drift1','climb0','climb1','climb2','top0','top1','top2','flag'],
 draw(G,l){ const T=C.T,t=G.t,top=T?1.845:1.775,cy=lerp(T?.10:0,.52,span(-.6,1.25,l))+(top-.52)*ss(.95,2.3,l),d1=ss(1.6,2.5,l),X=T?0:G.a*.25,sky=mix(SKY.climb,SKY.first,d1); G.hy=.5; G.cam.y=cy; G.air=hex('#03070e');
  const F=(per,sd,x,y)=>{ const f=frac(t/per+sd); return {x,y,v:(f<.03?f/.03:Math.exp(-(f-.03)*9))*(1-d1)} },A=F(3.1,.1,T?-.2:-.35,1.02),B=F(4.7,.55,T?.24:.55,.95),f=A.v>B.v?A:B;
  G.sky({c:sky,e:[.98-cy*.05,.74-cy*.05,.54-cy*.04,.40-cy*.03],w:.03,drift:2,glow:d1>0?{x:T?.18:.52,y:.42,r:.5,c:[.55,.30,.12],a:d1}:{x:f.x,y:f.y,r:.55,c:[.42,.17,.05],a:f.v},sun:{x:T?.20:.56,y:lerp(.20,.47,ss(1.9,3.3,l)),r:T?.075:.10,c:hex('#fff0cf'),i:2,a:d1}});
  G.bits(2,220,{size:3.4,more:[.18,1.06],c:[.86,.93,1],a:.95*(1-d1)});
  const n1=mix([.24,.34,.50],[.80,.78,.86],d1),h1=[sky[9],sky[10],sky[11]]; G.strip('ridge0',T?.3:.1,.36,.42,{w:T?2.04:2.6,p:.10,base:.95,tint:n1,fog:h1,haze:.42,foot:.4}); G.strip('ridge1',-.2,.34,.44,{w:2.6,p:.18,base:.95,tint:mix([.30,.42,.60],[.86,.80,.86],d1),fog:h1,haze:.28,foot:.5});
  G.light={c:[1.5*f.v,.72*f.v,.26*f.v],x:f.x,y:f.y,r:.9,p:0};
  for(let i=0;i<7;i++){ const e=frac(t*(.42+.1*rnd(i))+rnd(i+40)),on=frac(t*.09+rnd(i+70))<.5; if(!on||d1>.4)continue; const x0=(T?.36:.80)-rnd(i+3)*.35,y0=1.08,x1=(T?-.40:-.85)+rnd(i+13)*.5,y1=.25+rnd(i+23)*.45,x=lerp(x0,x1,e),y=lerp(y0,y1,e),dx=(x1-x0)*.07,dy=(y1-y0)*.07; G.line(x,y,x-dx,y-dy,.0035,[1,.62,.25],hump(0,1,e,.12),{p:0,solid:0,soft:.7}); G.glow(x,y,.03,[1,.5,.15],.5*hump(0,1,e,.12),0) }
  const nt=mix([.38,.50,.66],[.92,.90,.95],d1),far=[sky[6],sky[7],sky[8]]; if(!T)G.put('cliff',X-G.a*.74,-.60,2.50,{flip:true,crop:[0,.24,1,1],tint:mix([.26,.35,.48],[.80,.79,.88],d1),fog:far,haze:.12}); G.put('cliff',X,-.78,2.72,{crop:[0,.24,1,1],tint:nt,fog:far,haze:.06});
  const men=[['climb0',X-(T?.10:.18),T?.14:.16,.42],['climb1',X+(T?.09:.15),T?.50:.68,.44],['climb2',X-(T?.05:.10),T?1.30:1.20,.42]],mt=mix([.70,.82,1],[1,1,1],d1);
  men.forEach(([n,x,y,h],i)=>{ const go=(l*.5+i*.31)*2.2,hop=(Math.floor(go)+ss(.15,.7,frac(go)))*.030,Y=y+hop-.03,sw=.004*Math.sin(t*1.2+i); G.line(x+.02+sw,Y+h*.82,x+.05*(i-1),1.90,.0042,mix([.66,.52,.34],[.95,.75,.5],d1)); G.line(x+.02+sw,Y+h*.45,x+.03+sw*3,Y-.55,.0042,mix([.5,.4,.28],[.9,.7,.45],d1),.9); G.put(n,x,Y,h*(T?.86:1),{tint:mt,shadow:[.016,-.012,5,.5],r:.02*Math.sin(go*PI)}) });
  G.light={c:[0,0,0],x:0,y:0,r:1}; /* the top, and what lies on the snow there */
  const dn=ss(1.3,2.2,l),st=mix([.48,.60,.78],[1,.97,.95],d1),gy=2.075,bl=[.13,.17,.33]; G.strip('drift1',.2,1.84,.30,{tint:mix([.40,.52,.70],[.93,.88,.90],d1),w:2.6,shadow:[0,.014,5,.4]});
  const fx=T?.055:G.a*.165,fh=T?.245:.42; if(dn>0){ const px0=fx+(T?.018:.028),py0=gy-.02,ph=T?.355:.63,fw=T?.205:.39,tw=T?.50:.40,le=T?-.62:-.92,a=.42*d1;
   G.put('top1',fx-(T?.17:.33),gy-.02,T?.21:.35,{tint:st}); G.line(px0,py0-.10,px0,py0+ph+.03,T?.0075:.0095,mix([.36,.32,.28],[.62,.48,.32],d1),1,{round:.35}); G.flag('flag',px0,py0+ph,fw,{tint:mix([.55,.62,.78],[1,1,1],d1)});
   G.put('top0',fx-(T?.030:.053),gy-.03,fh,{tint:st,shadow:[.01,-.004,5,.3]}); G.put('top2',fx+(T?.145:.36),gy-.045,T?.185:.31,{tint:st,flip:true,shadow:[.01,-.004,5,.3]});
   G.strip('cornice',-.3,1.66,.46,{tint:mix([.55,.68,.86],[1,.965,.94],d1),w:2.5,shadow:[0,-.018,5,.42]});
   if(a>.01){ G.line(px0,py0-.02,px0+ph*le,py0-ph*tw,.010,bl,a,{soft:.05,round:0}); G.flag('flag',px0,py0+ph,fw,{ground:[px0,py0,le,tw],tint:bl,a}) } } else G.strip('cornice',-.3,1.66,.46,{tint:mix([.55,.68,.86],[1,.965,.94],d1),w:2.5,shadow:[0,-.018,5,.42]});
  G.bits(0,150,{move:[C.snow*1.3,-C.snow*.8+cy*.5],size:4.6,c:mix([.80,.88,1],[1,.97,.93],d1),a:.85}); if(T)G.veil(.46,.84,hex('#060d19'),.86*(1-ss(1.2,1.7,l))) }},

{id:'sea',len:1.9,way:[.95,.3],tex:['water0','water1','water2','dive0','dive1','destroyer'],
 draw(G,l){ const T=C.T,t=G.t,q=ss(-.2,1.45,l),wl=lerp(1.22,T?.33:.36,q),up=ss(.35,1.75,l); G.hy=.4; G.air=hex('#02131a'); G.cam.x=lerp(-.04,.05,q);
  G.sky({c:SKY.sea,e:[.92,.76,.62,.52],w:.018,drift:.7,sun:{x:T?.13:.02,y:T?.52:.74,r:T?.085:.12,c:hex('#e9e6cf'),i:1},glow:{x:T?.13:.02,y:T?.52:.74,r:.45,c:[.16,.22,.20],a:1}}); G.bits(2,110,{size:3,more:[.55,1.05],c:[.85,.95,1],a:.8});
  const far=(y,p,c,n,x,h,tint)=>{ G.fill(-.6,y+h*.45,c,c,1,p); G.strip(n,x+Math.sin(t*.4+x*5)*.025,y+Math.sin(t*.7+x*8)*.005,h,{p,tint,shadow:[0,.008,4.6,.3]}) };
  G.put('destroyer',(T?-.12:.42)+t*.0016%1,wl+.055,T?.10:.16,{p:.3,tint:[.20,.34,.40],haze:.25,fog:hex('#144a59'),wet:0}); far(wl+.02,.3,hex('#134c5a'),'water0',.2,.075,[.20,.40,.46]); far(wl-.03,.5,hex('#0f414e'),'water1',-.4,.09,[.19,.42,.47]);
  G.fill(-.3,wl+.012,hex('#0e4350'),hex('#03161f'),1,1); const deep=clamp((1.15-wl)/.8),ray=1-ss(.55,1.0,q);
  if(ray>0)for(let i=0;i<6;i++){ const x=(i-2.5)*(T?.16:.32)+.05*Math.sin(t*.3+i*2); G.line(x,wl+.02,x*1.5-.10,wl-1.05,.09+.05*Math.sin(t*.5+i*1.3),[.10,.26,.28],.42*ray*(.6+.4*Math.sin(t*.7+i*2.1)),{solid:0,soft:.96,round:0}) }
  G.sea={y:wl,a:1,d:.75,c:hex('#0d5160')}; const D=(n,x,y,h,r,i)=>G.put(n,x+.010*Math.sin(t*.8+i*2),y+.010*Math.sin(t*1.1+i),h,{r:r+.03*Math.sin(t*.9+i*1.6),shadow:[.010,-.010,5,.35]});
  D('dive1',T?.17:.60,lerp(T?.10:.06,T?.15:.10,ss(.3,1.6,l))-.55*(1-ss(-.6,.5,l)),T?.33:.50,.05,1); D('dive1',T?-.18:.06,lerp(-.10,T?.19:.17,ss(.5,1.75,l))-.5*(1-ss(-.4,.7,l)),T?.24:.34,-.10,3); D('dive0',T?-.01:.32,lerp(-.12,T?.13:.07,ss(.25,1.45,l))-.45*(1-ss(-.8,.35,l)),T?.36:.56,lerp(.55,.18,up),0); G.sea=null;
  G.bits(3,70,{move:[0,-(t*.05+l*.6)],size:9,c:[.62,.88,.90],a:.5*(1-ss(.45,.85,q))});
  const near=(y,n,x,h,tint,a,s)=>{ G.strip(n,x+t*.01*s,y+Math.sin(t*.9+x*6)*.007,h,{p:1.2,tint,a,shadow:[0,.010,4.6,.35]}) }; const e=ss(.75,1.25,q)||ss(1.0,1.6,l);
  near(wl-.055,'water1',.1,.10,[.22,.52,.56],1,1); if(q>.5){ const o=ss(.6,.95,q); G.fill(-.3,lerp(-.35,wl-.135,o),hex('#0b3a46'),hex('#052430'),.92,1); near(lerp(-.40,wl-.17,o),'water2',.5,.14,[.22,.50,.52],1,-1); G.fill(-.3,lerp(-.42,wl-.24,o),hex('#08303b'),hex('#031a23'),1,1); near(lerp(-.45,wl-.285,o),'water2',-.3,.17,[.17,.42,.44],1,1) } }},

{id:'sky',len:1.8,way:[.7,-.72],tex:['mi0','mi1','mi2','mi3','rope0','rope1','rope2','ridge1','ridge2','cloud0','cloud1','cloud2','cloud3'],
 draw(G,l){ const T=C.T,t=G.t,q=span(-.7,1.9,l),fog=hex('#d3a59b'); G.hy=.42; G.cam.x=lerp(-.08,.10,q); G.cam.y=lerp(.05,-.03,q); G.air=hex('#151a33');
  G.sky({c:SKY.dawn,e:T?[.90,.74,.60,.46]:[.90,.70,.455,.34],w:.03,drift:1.7+C.wind*.10,sun:{x:T?-.14:-.42,y:lerp(.20,.36,q),r:T?.08:.10,c:hex('#fff1d6'),i:3},glow:{x:T?-.14:-.42,y:.30,r:.45,c:[.30,.17,.08],a:1}});
  const cl=(n,x,y,h,p,a)=>G.put(n,frac(x+C.wind*p*.10)*(G.a+1.4)-(G.a+1.4)/2,y,h,{p:0,tint:p<1?[.50,.52,.74]:[1.16,1.04,1.02],haze:p<1?.30:.24,fog:p<1?hex('#4c5c90'):fog,a:a??1,shadow:[.006,-.010,5,.22]}); cl('cloud0',.1,.62,.13,.5); cl('cloud1',.62,.74,.10,.35); cl('cloud3',.35,.50,.15,.7);
  G.strip('ridge1',.1,.16,.36,{w:2.4,p:.22,tint:[.62,.58,.76],fog,haze:.34,foot:.5}); G.strip('ridge2',-.1,.02,.32,{w:2.4,base:.95,p:.45,tint:[.46,.46,.66],fog:hex('#6e6a92'),haze:.12,foot:.4,shadow:[0,.01,5,.3]});
  const hx=(T?.03:.34)+.012*Math.sin(t*.5),hy=(T?.635:.55)+.010*Math.sin(t*.8)+lerp(.10,0,ss(-.7,.4,l)),hh=T?.235:.46,hw=hh*1700/760,r=.02*Math.sin(t*.6)-.03; const at=(u,v)=>{ const a=(u-.5)*hw,b=(1-v)*hh; return [hx+a*Math.cos(r)-b*Math.sin(r),hy+a*Math.sin(r)+b*Math.cos(r)] },dr=at(.293,.62);
  const sw=u=>.018*Math.sin(t*.9-u*1.3)*u,rope=[0,.045*(T?.75:1)]; const len=hy+.35; for(const k of rope){ let a=[dr[0]+k,dr[1]]; for(let i=1;i<=8;i++){ const u=i/8,b=[dr[0]+k+sw(u*len*1.4+k*9),dr[1]-u*len]; G.line(a[0],a[1],b[0],b[1],.0052,hex('#1c2433'),1,{soft:.02}); a=b } }
  G.put('mi0',hx,hy,hh,{r,tint:[1.05,1.0,1.02],shadow:[.012,-.012,5.5,.28]}); const f=Math.floor(t*26)%3; [1,2,3].forEach(i=>G.put('mi'+i,hx,hy,hh,{r,a:i-1===f?.62:.24}));
  const M=(n,k,o,h,i)=>{ const u=clamp(ss(0,1,span(o,o+1.35,l))*(T?.80:.92)+.02),y=dr[1]-u*len*.92-h*.93; G.put(n,dr[0]+k+sw(u*len*1.4+k*9)+(n==='rope1'?-.02:.0)*(h/.34),y,h,{r:.05*Math.sin(t*.9-u*1.8+i),shadow:[.010,-.008,5,.32],tint:[1.06,1.02,1.04]}) },z=T?.20:.36; M('rope2',rope[1],.75,z*.94,2); M('rope1',0,.28,z,1); M('rope0',rope[1],-.25,z*1.05,0);
  cl('cloud2',.85,-.10,.30,1.8,.96); cl('cloud0',.25,-.16,.34,2.3,.96); if(T)G.veil(-.02,.60,hex('#171f42'),.94,-1) }},

{id:'drop',len:1.5,way:[-.8,-.6],tex:['chute0','chute1','transport','ridge0','ridge2','cloud1','cloud3'],
 draw(G,l){ const T=C.T,t=G.t,q=span(-.7,1.7,l),fog=hex('#a34f45'); G.hy=.42; G.cam.x=lerp(.06,-.08,q); G.air=hex('#1c0a18');
  G.sky({c:SKY.dusk,e:[.90,.70,T?.50:.452,T?.34:.32],w:.03,drift:3.1+C.wind*.06,sun:{x:T?.12:.28,y:.30-.06*q,r:T?.11:.15,c:hex('#ffd9a0'),i:3},glow:{x:T?.12:.28,y:.30,r:.5,c:[.34,.14,.05],a:1}}); G.bits(2,60,{size:2.8,more:[.74,1.05],c:[1,.9,.85],a:.6});
  G.put('transport',lerp(-.30,.55,q)*(T?.7:1.2),T?.60:.84,T?.055:.085,{p:.1,tint:[.42,.22,.32],haze:.25,fog:hex('#46203a')});
  const D=(n,x,y,h,s,i)=>{ /* the quiet picture keeps the left side free for the words */ if(window.__aside)x=window.__aside[i-1]; const Y=y-(T?.30:0)-(l+.7)*s-.012*Math.sin(t*.7+i),k=h/(T?1.55:1); G.put(n,x*(T?.56:1)+.020*h*Math.sin(t*.6+i*1.9),Y,k,{ay:.9,p:h,r:.05*Math.sin(t*.55+i*1.4),tint:mix([.62,.42,.50],[1.05,.96,.94],clamp(h*1.4)),haze:clamp(.44-h*.8,0,1),fog,shadow:h>.3?[.012,-.012,5.5,.32]:null}) };
  D('chute1',-.55,1.04,.16,.09,1); D('chute0',-.18,.86,.13,.07,2); D('chute1',.10,1.10,.20,.12,3); D('chute0',.58,.98,.24,.14,4); G.strip('ridge0',.1,.05,.34,{w:2.4,p:.2,tint:[.52,.30,.40],fog,haze:.22,foot:.5,shadow:[0,.01,5,.3]}); D('chute0',-.62,1.26,.40,.30,5); G.strip('ridge2',.1,-.10,.32,{w:2.4,p:.5,tint:[.34,.17,.28],shadow:[0,.012,5,.35]});
  D('chute1',.46,1.50,.62,.50,6); if(!T)D('chute0',-.10,1.95,.80,.78,7); else D('chute0',-.30,2.0,.74,.66,7); if(T)G.veil(.50,.70,hex('#43182f'),.66*(1-ss(1.15,1.5,l))) }},

{id:'letter',len:1.8,way:[.6,-.8],tex:['writer','ridge2','drift1'],
 draw(G,l){ const T=C.T,t=G.t,fl=.86+.09*Math.sin(t*9.1)+.05*Math.sin(t*17.3+1)+.05*Math.sin(t*4.3),h=T?.44:.64,x=T?.02:.42,y=T?.035:.05,w=h*1200/1178,lx=x+(.19-.5)*w,ly=y+h*.585; G.hy=.3; G.cam.z=.05*span(-.7,1.8,l); G.air=[0,0,0];
  G.sky({c:SKY.lamp,e:[.94,.72,.50,.30],w:.03,drift:.9,glow:{x:lx,y:ly,r:.55,c:[.30,.16,.05],a:fl}}); G.bits(2,190,{size:3.2,more:[.40,1.05],c:[.86,.93,1],a:.9}); G.strip('ridge2',.1,.16,.32,{w:2.4,base:.95,p:.3,tint:[.13,.18,.27],fog:hex('#0c111b'),haze:.2});
  G.light={c:[1.35*fl,.72*fl,.26*fl],x:lx,y:ly,r:.42}; G.strip('drift1',-.3,-.12,.30,{tint:[.17,.20,.27],shadow:[0,.012,5,.4]}); G.dim(x-.02,y+.02,w*.62,.05,.6); G.light={c:[0,0,0],x:0,y:0,r:1};
  G.put('writer',x,y,h,{tint:[fl*1.02,fl*1.0,fl*.98]}); G.glow(lx,ly,.36,[.62,.32,.10],.55*fl); G.glow(lx,ly,.10,[1,.72,.36],.55*fl);
  const e=ss(1.05,1.95,l); if(e>0){ const a=x+w*.17,b=y+h*.36; G.leaf('#letter',lerp(a,T?0:.02,e),lerp(b,.52,ss(0,.8,e))+.10*Math.sin(e*PI),lerp(.06,T?.62:.86,Math.pow(e,1.7)),lerp(-1.1,-.10,e)+.10*Math.sin(t*1.3)*(1-e),lerp(.6,.10,e)+e*(1-e)*5.2,lerp(-.5,-.05,e),lerp(.9,.35,e),t*1.2,{tint:mix([1.0,.86,.66],[1,.97,.92],e),a:ss(0,.06,e)}) } }},

{id:'door',len:1.8,way:[.98,-.2],tex:[],seq:'door',
 draw(G,l){ const T=C.T,s=SEQ.door; s.go(G,ss(.45,1.55,l)*(s.n-1)); const k=l>.02&&l<.42?Math.exp(-((l*7.5)%1)*7)*(l<.40?1:0):0; G.air=[0,0,0]; G.sky({c:SKY.lamp,e:[.9,.7,.5,.3],w:.01}); G.cover('door',T?.5:.60,{z:(T?1.04:Math.min(1.30,Math.max(1,2.592/G.a)))+.05*span(-.7,1.8,l),y:k*.0022-(T?0:.075+clamp((G.a-1.6)*.2,0,.04))}); G.glow(0,1.12,T?.55:.8,[.075,.115,.20],1,0,1.4); if(T)G.veil(.55,.70,hex('#0f1113'),.72) }},

{id:'fold',len:2.2,way:[.9,-.44],tex:[],seq:'fold',
 draw(G,l){ const T=C.T,s=SEQ.fold,q=ss(.12,1.85,l); s.go(G,q*(s.n-1)); G.air=hex('#0c1518'); G.hy=.4; G.cam.z=.05*q; G.sky({c:SKY.still,e:[.90,.68,.46,.26],w:.022,drift:4.2+l*.2}); G.put('fold',T?0:Math.min(G.a*.235,.40),T?-.035:-.03,T?.56:Math.min(.95,G.a*.52),{shadow:[.014,-.008,5.5,.38]}) }},

{id:'flame',len:1.7,way:[-.7,-.7],tex:['altar','boy'],
 draw(G,l){ const T=C.T,t=G.t,q=span(-.7,1.7,l),ah=T?.185:.33,ax=T?.10:.47,ay=T?.085:.02,aw=ah*1300/445,fy=ay+ah*.955,fl=.9+.06*Math.sin(t*7.3)+.04*Math.sin(t*13.1); G.hy=.35; G.cam.z=lerp(0,.08,q); G.air=[0,0,0];
  G.sky({c:SKY.stone,e:[.96,.80,.64,.46],w:.004,drift:1,glow:{x:ax,y:fy+.1,r:.55,c:[.42,.20,.07],a:fl}}); G.light={c:[1.5*fl,.80*fl,.32*fl],x:ax,y:fy+.12,r:T?.36:.55};
  const W=(y,h,p,c)=>{ const n=G.tex('#names'); if(n.ok)G.strip('#names',.1*p,y,h,{p,tint:c,w:h*2,shadow:[0,.012,5,.4]}) }; W(.42,.34,.2,[.34,.36,.42]); W(.24,.32,.35,[.44,.45,.50]); W(.06,.32,.55,[.52,.52,.56]); G.fill(-.2,.10,hex('#2a2a30'),hex('#17181e'),1,.8); G.glow(ax,.06,.5,[.50,.25,.09],.34*fl,1);
  G.dim(ax,ay+.02,aw*.56,.05,.55); G.put('altar',ax,ay,ah,{tint:[.52,.52,.58]}); G.flame(ax,fy-.012,(T?.15:.24),(T?.26:.40)*fl,t); G.glow(ax,fy+.11,T?.30:.46,[.85,.42,.13],.42*fl); 
  const bx=T?-.155:.02,bh=T?.37:.58; G.dim(bx,.0,bh*.24,.022,.55); G.put('boy',bx,-.015,bh,{tint:[.55,.58,.70],shadow:[-.012,-.004,5,.4]}); G.light={c:[0,0,0],x:0,y:0,r:1}; if(T)G.veil(.50,.66,hex('#2a1f20'),.80) }},

{id:'watch',len:3.0,way:[1,0],tex:['soldier','bank0','bank1','bank2','bank3','bank4','bank5'],
 draw(G,l){ const T=C.T,t=G.t,n=ss(.9,2.3,l),m=clamp((l-1.0)/1.25),sky=mix(SKY.storm,SKY.calm,n),tn=mix([1,1,1],[.40,.52,.66],n); G.hy=.4; G.cam.x=lerp(-.16,.16,span(-.7,2.4,l))*(1-n*.6); G.air=hex('#040c12');
  G.sky({c:sky,e:[.90,.68,.50,.34],w:.045,drift:C.hold*.5}); const o={tint:tn,haze:.12,fog:[sky[9],sky[10],sky[11]]},w=C.wind; C.wind=C.hold; grass(G,l,1,false,o);
  const nS=SMALL?520:820; G.bits(4,nS,{move:[C.hold*.55+l*.05,C.holdR],dir:[-.30,1],size:2.1,len:13,star:T?3.6:4.4,c:[.80,.92,.96],a:.92,morph:m}); 
  const e=ss(2.0,2.55,l); if(e>0)for(const [a,b] of LINES){ const p=STARS[a],r=STARS[b],o=starAt(p),u=starAt(r); G.line(o[0],o[1],u[0],u[1],.0011,[.75,.86,1],.40*e,{p:0,solid:0,soft:.4,min:1.1}) }
  G.put('soldier',T?0:.36,T?-.06:-.13,T?.60:.88,{tint:mix([1,1,1],[.50,.62,.76],n),shadow:[.014,-.004,5,.45]}); grass(G,l,1,true,{tint:tn}); C.wind=w; const v=ss(1.7,2.4,l); if(v>0)G.veil(-.02,T?.56:.46,hex('#071019'),(T?.93:.80)*v,-1) }}
];

/* the soldier in the stars: helmet, shoulders, a rifle at his side */
const STARS=[[-.125,.905],[-.09,.955],[-.035,.995],[.035,.995],[.09,.955],[.125,.905],[-.05,.845],[.05,.845],[-.185,.79],[.185,.79],[-.235,.625],[.24,.63],[-.225,.47],[.215,.48],[-.115,.55],[.115,.55],[-.135,.455],[.135,.455],[-.115,.25],[.115,.25],[-.13,.02],[.13,.02],[-.30,.83],[-.185,.09],[-.01,.43]];
const LINES=[[0,1],[1,2],[2,3],[3,4],[4,5],[0,5],[0,6],[5,7],[6,8],[7,9],[8,10],[10,12],[9,11],[11,13],[8,14],[9,15],[14,16],[15,17],[16,18],[17,19],[18,20],[19,21],[22,23],[14,15],[16,24],[24,17]];
const starAt=p=>C.T?[p[0]*.42,.60+p[1]*.32]:[-G.a*.235+p[0]*.60,.40+p[1]*.53];

/* ================= the storm ================= */
const march=$('.march'); let G=null;
if(march&&!S.reduce&&S.gpu())try{ G=S.theatre($('.gl',march),{dir:DIR,grain:ME+'grain.webp',again:()=>{ G.gen++; sheets() }}) }catch(e){ console.warn(e) }
/* the loose pages are printed here, from the words that are already on this page */
function sheets(){ if(!G)return; Object.keys(SEQ).forEach(G.live); const says=$$('.say',march).map(e=>({t:($('.poem',e)||{}).textContent||'',q:$$('blockquote span',e).map(x=>x.textContent)})).filter(x=>x.t&&x.q.length),print=(n,o,big)=>{ const c=d.createElement('canvas'),w=c.width=big?720:512,h=c.height=big?1000:720,x=c.getContext('2d'); x.fillStyle=big?'#f3ead6':'#ece3cd'; x.fillRect(0,0,w,h); const g=x.createLinearGradient(0,0,w,0); g.addColorStop(0,'rgba(70,50,20,.10)'); g.addColorStop(.08,'rgba(70,50,20,0)'); x.fillStyle=g; x.fillRect(0,0,w,h); x.fillStyle='#1b2b31';
    if(big){ x.font='italic 400 41px Varunah,Georgia,serif'; let y=170; o.q.forEach((q,i)=>{ x.fillText(q,78,y,w-140); y+=74 }); x.globalAlpha=.8; x.fillText('Yours eternally,',78,y+70); x.fillText('A soldier of the soil',78,y+130) }
    else{ x.font='800 54px Gale,Impact,sans-serif'; const W=o.t.split(' '); let L='',y=116; for(const a of W){ if(x.measureText(L+' '+a).width>w-116){ x.fillText(L,58,y); y+=56; L=a } else L=L?L+' '+a:a } x.fillText(L,58,y); y+=62; x.font='400 24px Reading,Georgia,serif'; o.q.forEach(q=>{ x.fillText(q,58,y,w-110); y+=37 }); x.globalAlpha=.30; for(let k=0;y<h-90;k++){ y+=k%5===4?34:0; x.fillRect(58,y,(w-150)*(.62+.36*rnd(k+o.t.length)),4); y+=30 } }
    G.paint(n,c) }; [1,2,5,10].forEach((i,k)=>print('#'+k,says[i%says.length])); const L=says.find(x=>/Farewell/.test(x.t)); if(L)print('#letter',L,true);
  /* the wall of names at the memorial: only marks, no invented names */
  const c=d.createElement('canvas'),w=c.width=1024,h=c.height=512,x=c.getContext('2d'); x.fillStyle='#6d6660'; x.fillRect(0,0,w,h); for(let r=0;r<4;r++)for(let k=-1;k<5;k++){ const X=k*256+(r%2)*128,Y=r*128; x.fillStyle=`hsl(${22+rnd(r*9+k)*8} ${7+rnd(k+r*3)*5}% ${36+rnd(r*5+k*3)*9}%)`; x.fillRect(X+3,Y+3,250,122); x.fillStyle='rgba(255,240,220,.16)'; x.fillRect(X+3,Y+3,250,3); x.fillStyle='rgba(0,0,0,.25)'; x.fillRect(X+3,Y+121,250,4); let p=X+30; for(let j=0;j<9&&p<X+222;j++){ const q=9+rnd(r*31+k*7+j)*20; x.fillStyle='#e2b657'; x.globalAlpha=.9; x.fillRect(p,Y+58,Math.min(q,X+226-p),7); p+=q+7 } x.globalAlpha=1 } G.paint('#names',c) }

const OPEN=2.3,TURN=.85; let end=OPEN; for(const p of PLACES){ p.a=end; p.b=end+p.len; end=p.b+TURN; p.say=$$('.say[data-at="'+p.id+'"]') } end-=TURN; const LAST=PLACES[PLACES.length-1];
if(!G)d.documentElement.classList.add('still','flat');

/* ---- words arrive on the wind and leave on it ---- */
const letters=e=>{ const s=e.textContent; if(e.tagName!=='SPAN')e.setAttribute('aria-label',s.replace(/\s+/g,' ').trim()); const L=[]; const walk=n=>{ [...n.childNodes].forEach(c=>{ if(c.nodeType===3){ const f=d.createDocumentFragment(); c.textContent.split(/(\s+)/).forEach(w=>{ if(!w)return; if(/^\s+$/.test(w)){ f.append(' '); return } const g=d.createElement('span'); g.className='w'; g.setAttribute('aria-hidden','true'); [...w].forEach(ch=>{ const i=d.createElement('i'); i.textContent=ch; g.append(i); L.push({e:i,a:rnd(L.length+s.length),b:rnd(L.length*3+7)}) }); f.append(g) }); c.replaceWith(f) } else if(c.nodeType===1&&c.tagName!=='BR')walk(c) }) }; walk(e); return L };
const room=(L,st)=>L.forEach(q=>{ let y=0,e=q.e; while(e&&e!==st){ y+=e.offsetTop; e=e.offsetParent } q.up=Math.max(0,y-54) });
const blow=(L,i,o,W)=>{ const n=L.length; L.forEach((q,k)=>{ const f=k/n,a=clamp(i*1.7-f*.45-q.a*.25),z=clamp(o*1.7-(1-f)*.45-q.a*.25),u=1-ss(0,1,a),v=z*z; q.e.style.opacity=(ss(0,.5,a)*(1-ss(.35,1,z))).toFixed(3); q.e.style.transform=u||v?`translate3d(${(-u*W*.22*(.6+q.a)+v*W*.75*(.6+q.a)).toFixed(1)}px,${((q.b-.5)*u*Math.min(90,q.up*2)-v*Math.min(60+260*q.b,q.up)).toFixed(1)}px,0) rotate(${(-u*50*(q.b-.2)+v*260*(q.b-.35)).toFixed(1)}deg)`:'' }) };

if(G){ G.gen=1; if(d.fonts&&d.fonts.load)Promise.all(['800 54px Gale','400 24px Reading','italic 400 41px Varunah'].map(f=>d.fonts.load(f,'A'))).then(sheets,sheets); else sheets();
  const cv=$('.gl',march),stage=$('.stage',march),bk=$('.bk',march),book=S.book(bk,'gale',79),ttl=$('.title',march),tl=$$('h1>span',ttl).map(e=>letters(e)),sub=$$('p',ttl); $('h1',ttl).setAttribute('aria-label','Guardians in the Gale');
  const says=PLACES.flatMap(p=>p.say.map(e=>({p,e,h:$$('h2',e).map(letters).flat(),r:$$('.who,blockquote span,.poem,.note',e),a:+(e.dataset.from||0),b:+(e.dataset.to||p.len+.05),v:-1})));
  const top=$('.bar',d); let sized='',day=null; let X0=null,vs=0,Qd=1,slow=0,key='',goal=-1; const cap=SMALL?1.75:1.5;
  C.hold=0; C.holdR=0; const LEN=end+.25;
  const near=x=>{ const s=new Set(['grain']); PLACES.forEach((p,i)=>{ if(x>p.a-1.9-(i?0:3)&&x<p.b+TURN+1.4){ p.tex.forEach(n=>{ s.add(n); G.tex(n) }); if(p.seq&&p.on!==SEQ[p.seq]){ p.on=SEQ[p.seq]; p.on.start() } } }); return s };
  const paint=(p,l)=>{ G.cam.x=G.cam.y=G.cam.z=0; G.sea=null; G.light={c:[0,0,0],x:0,y:0,r:1}; p.draw(G,l); G.grain() };
  const T9=()=>{ C.T=G.a<1.02; if(goal!==+C.T){ goal=+C.T; G.goals(STARS.map(p=>[...starAt(p),2.1,1])) } };
  S.pin(march,LEN,(x,t,dt)=>{ if(G.dead)return; const w=cv.clientWidth,h=cv.clientHeight,Q=Math.min(devicePixelRatio||1,cap)*Qd; G.size(w,h,Q); T9(); if(sized!==w+'x'+h+(d.fonts?d.fonts.status:'')){ sized=w+'x'+h+(d.fonts?d.fonts.status:''); tl.forEach(L=>room(L,stage)); says.forEach(y=>{ room(y.h,stage); y.v=-1 }) } const s=Math.min(dt,50)/1000;
    vs=S.lerp(vs,X0===null?0:Math.abs(x-X0)/Math.max(s,.004),Math.min(1,s*6)); X0=x; const W=x>LAST.a-TURN?1-ss(LAST.a-.25,LAST.a+.55,x):1,g=clamp(vs*.55); C.gust=S.lerp(C.gust,g,Math.min(1,s*5)); C.ts=W; const run=s*(1+C.gust*7); C.wind+=run*.26; C.rain+=run*1.25; C.snow+=run*.085; if(W>0||!C.hold){ C.hold=C.wind; C.holdR=C.rain } if(x>LAST.a-TURN){ C.wHold=(C.wHold??C.wind)+run*.26*W; C.rHold=(C.rHold??C.rain)+run*1.25*W; C.hold=C.wHold; C.holdR=C.rHold }
    G.t=t; const keep=near(x); if(Math.random()<.02)G.keep(keep); G.feed(1);
    let i=PLACES.length-1; while(i>0&&x<PLACES[i].a-TURN)i--; const p=PLACES[i],q=PLACES[i-1],tn=q&&x<p.a?span(p.a-TURN,p.a,x):0;
    if(tn>0&&tn<1){ const k=q.id+G.W+'x'+G.H+G.ver; if(k!==key){ G.keepPage(()=>paint(q,q.len)); key=G.busy()?'':q.id+G.W+'x'+G.H+G.ver } G.begin(); paint(p,x-p.a); G.turn(ss(0,1,tn)*.35+tn*.65,q.way,t) } else{ G.begin(); paint(p,x-p.a); if(tn<=0)key='' }
    /* the opening: the title, and the book */
    const o=span(.55,1.75,x); tl.forEach((L,k)=>blow(L,1,clamp(o*1.25-k*.12),w)); sub.forEach((e,k)=>{ const v=1-ss(.30+k*.05,.70+k*.05,x); e.style.opacity=v.toFixed(3); e.style.transform=v<1?`translate3d(${((1-v)*w*.10).toFixed(1)}px,0,0)`:''; e.style.visibility=v>0?'':'hidden' }); if(x<OPEN+.4){ book(span(.0,1.70,x)*78); const z=ss(1.62,2.35,x); bk.style.opacity=(1-ss(.35,.95,z)).toFixed(3); bk.style.transform=`translate(-50%,-50%) translate3d(0,${(z*h*.10+(C.T?.02:.25)*h*(1-ss(0,1.05,x))).toFixed(1)}px,0) scale(${(1+z*1.5).toFixed(4)})`; bk.style.visibility=z<1?'visible':'hidden' } else bk.style.visibility='hidden';
    for(const y of says){ const l=x-y.p.a,a=ss(y.a-.26,y.a+.20,l),b=ss(y.b-.36,y.b-.05,l),k=a*2-b; if(Math.abs(k-y.v)<1e-4&&y.w===w)continue; y.v=k; y.w=w; blow(y.h,a,b,w); y.r.forEach((e,j)=>{ const u=clamp(a*1.6-.25-j*.07,0,1),z=clamp(b*2-j*.04,0,1); e.style.opacity=(ss(0,1,u)*(1-ss(0,.7,z))).toFixed(3); e.style.transform=u<1||z>0?`translate3d(${(-(1-u)*(1-u)*w*.05+z*z*w*.16).toFixed(1)}px,0,0)`:'' }) }
    const nowp=tn>0&&tn<.5?q:p; if(top)top.style.opacity=tn>0&&tn<1?(1-ss(.02,.14,tn)*(1-ss(.74,.94,tn))).toFixed(3):''; const lit=nowp.id==='east'||(nowp.id==='climb'&&x-nowp.a>2.3); S.bar(lit?'ink':'paper'); if(lit!==day){ day=lit; stage.style.setProperty('--sc',lit?'rgba(240,231,212,.6)':'rgba(7,22,30,.66)') }
    if(!window.__shot){ slow=dt>30?slow+1:Math.max(0,slow-.25); if(slow>45&&Qd>.6){ Qd*=.8; slow=0 } } },.14);
  G.at=(id,l)=>PLACES.find(p=>p.id===id).a+l; if(window.__shot)window.__gale={G,PLACES,OPEN,TURN,LEN,C,SEQ} }

/* ================= after the storm: the same wind is still in everything ================= */
if(!S.reduce){ let was=scrollY,v=0,t=0,lean=0,ropes=[],w0=0; const list=$('.voices ol'),line=$('.rope'),papers=$$('.rope figure'),NS='http://www.w3.org/2000/svg',svg=d.createElementNS(NS,'svg');
  svg.setAttribute('aria-hidden','true'); if(line)line.prepend(svg);
  const lay=()=>{ w0=line.clientWidth; const rows=new Map(),r=parseFloat(getComputedStyle(d.documentElement).fontSize),L=line.getBoundingClientRect(); papers.forEach((f,i)=>{ const b=f.parentNode.getBoundingClientRect(),y=Math.round(b.top-L.top); if(!rows.has(y))rows.set(y,[]); rows.get(y).push({f,i,x:b.left-L.left+b.width/2,y:y-r*.28}) }); svg.replaceChildren(); ropes=[...rows.values()].map(k=>{ const p=d.createElementNS(NS,'path'); svg.append(p); return {k,p} }) };
  S.follow((y,dt)=>{ const s=Math.min(dt,50)/1000; v=S.lerp(v,clamp((y-was)/Math.max(s,.004)/innerHeight,-6,6),Math.min(1,s*7)); was=y; t+=s; let on=false;
    if(list&&S.seen(list)){ const l=clamp(v*2.6,-13,13); if(Math.abs(l-lean)>.02){ lean=l; list.style.setProperty('--lean',(-l).toFixed(2)+'deg') } on=Math.abs(v)>.01 }
    if(line&&S.seen(line,200)){ if(w0!==line.clientWidth)lay(); on=true;
      for(const {k,p} of ropes){ const q=k.map(o=>{ const a=(1.6*Math.sin(t*1.15+o.i*1.9)+.8*Math.sin(t*2.3+o.i*4.1))*(1+Math.abs(v)*.5)+v*3.2,dy=2.4*Math.sin(t*1.5+o.i*1.3)+v*2; o.f.style.transform=`translate3d(0,${dy.toFixed(2)}px,0) rotate(${a.toFixed(2)}deg) skewX(${(a*.35).toFixed(2)}deg)`; return [o.x,o.y+dy] }),e=q[q.length-1],g=q.length>1?(q[1][0]-q[0][0])*.055:30;
        let D=`M-30 ${q[0][1]-g*.9}Q${q[0][0]*.45} ${q[0][1]+g*.35} ${q[0][0]} ${q[0][1]}`; for(let i=1;i<q.length;i++)D+=`Q${(q[i][0]+q[i-1][0])/2} ${(q[i][1]+q[i-1][1])/2+g*2} ${q[i][0]} ${q[i][1]}`; D+=`Q${e[0]+(w0-e[0])*.55} ${e[1]+g*.35} ${w0+30} ${e[1]-g*.9}`; p.setAttribute('d',D) } }
    return on }) }
})();
