/* What the book pages share: a book that opens as you scroll, a clock made of scroll, and a few small tools. */
(function(){
'use strict';
const S=window.SK,F=S.base+'assets/frames/';
/* phones get smaller pictures and every second one */
S.book=(cv,key,n,first)=>{ const small=Math.min(innerWidth,innerHeight)<700&&innerWidth<1000,fr=new S.Frames(cv,small?{dir:F+key+'-s/',n:Math.ceil(n/2),step:2,w:960,h:640,keep:14,first}:{dir:F+key+'/',n,w:1440,h:960,keep:18,first}).start(); return i=>fr.go(small?i/2:i) };
/* a pinned section: calls f(x) with how many screens have been scrolled through it; sleeps when it is out of sight */
S.pin=(sec,len,f,k=.15)=>{ sec.style.height=(len+1)*100+'vh'; let X=null; S.follow((y,dt)=>{ const r=sec.getBoundingClientRect(); if(r.bottom<-60||r.top>innerHeight+60)return false; const h=r.height-innerHeight,x=S.clamp(-r.top/h)*len; X=X===null?x:S.near(X,x,dt,k); f(X,performance.now()/1000,dt); return true }) };
S.span=(a,b,x)=>S.clamp((x-a)/(b-a));
/* up at a, down by b, with soft shoulders */
S.hump=(a,b,x,e=.22)=>Math.min(S.ss(a,a+e,x),1-S.ss(b-e,b,x));
/* fit a canvas to its box and hand back the size in css pixels */
S.fit=(cv,max=2)=>{ const d=Math.min(devicePixelRatio||1,max),w=cv.clientWidth,h=cv.clientHeight,W=Math.round(w*d),H=Math.round(h*d); if(cv.width!==W||cv.height!==H){ cv.width=W; cv.height=H } const c=cv.getContext('2d'); c.setTransform(d,0,0,d,0,0); return {c,w,h,d} };
S.pic=src=>{ const m=new Image(); m.decoding='async'; m.src=S.base+'assets/'+src; return m };
})();
