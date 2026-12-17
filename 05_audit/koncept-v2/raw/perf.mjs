import { chromium } from 'playwright-core';
import fs from 'fs';
const R='/home/claude/rea-sjever-web/05_audit/koncept-v2/raw';
const U='http://127.0.0.1:8765/index-v2.html';
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const out={};
const pct=(a,q)=>{const s=[...a].sort((x,y)=>x-y);return s[Math.min(s.length-1,Math.floor(q*s.length))]};
for(const [vw,vh] of [[1440,900],[390,844]]){
 for(const thr of [1,4]){
  const ctx=await browser.newContext({viewport:{width:vw,height:vh},isMobile:vw<500});
  const p=await ctx.newPage();await p.goto(U,{waitUntil:'load'});await p.waitForTimeout(2500);
  const cdp=await ctx.newCDPSession(p);await cdp.send('Emulation.setCPUThrottlingRate',{rate:thr});
  for(const id of ['mreza','ojn']){
    const r=await p.evaluate(async(id)=>{
      const e=document.getElementById(id);const top=e.getBoundingClientRect().top+scrollY;const len=e.offsetHeight-innerHeight;
      window.scrollTo(0,top-50);await new Promise(r=>setTimeout(r,800));
      const dts=[];const lt=[];try{new PerformanceObserver(l=>l.getEntries().forEach(x=>lt.push(x.duration))).observe({type:'longtask',buffered:false})}catch(_){}
      const dur=7000;const t0=performance.now();let last=t0;
      await new Promise(res=>{function f(t){dts.push(t-last);last=t;const k=Math.min(1,(t-t0)/dur);window.scrollTo(0,top+k*len);if(k<1)requestAnimationFrame(f);else res()}requestAnimationFrame(f)});
      await new Promise(r=>setTimeout(r,100));
      dts.shift();return {dts,lt,len};
    },id);
    const d=r.dts;const avg=d.reduce((a,b)=>a+b,0)/d.length;
    out[`${vw}_x${thr}_${id}`]={frames:d.length,avgMs:+avg.toFixed(2),p95Ms:+pct(d,.95).toFixed(2),p99Ms:+pct(d,.99).toFixed(2),maxMs:+Math.max(...d).toFixed(1),over33:d.filter(x=>x>33.4).length,over50:d.filter(x=>x>50).length,longTasks:r.lt.length,longTaskMaxMs:r.lt.length?+Math.max(...r.lt).toFixed(0):0,scrollLenPx:Math.round(r.len)};
    console.log(vw,'x'+thr,id,JSON.stringify(out[`${vw}_x${thr}_${id}`]));
  }
  await ctx.close();
 }
}
fs.writeFileSync(R+'/scroll-perf.json',JSON.stringify(out,null,1));
await browser.close();
