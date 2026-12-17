import { chromium } from 'playwright-core';
import fs from 'fs';
const R='/home/claude/rea-sjever-web/05_audit/koncept-v2/raw';
const U='http://127.0.0.1:8765/index-v2.html';
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const out={};
for(const [vw,vh] of [[1440,900],[390,844]]){
  const ctx=await browser.newContext({viewport:{width:vw,height:vh},isMobile:vw<500});
  const p=await ctx.newPage();await p.goto(U,{waitUntil:'load'});await p.waitForTimeout(2000);
  const total=await p.evaluate(()=>document.querySelectorAll('a[href],button,input,select,textarea,[tabindex]').length);
  const seq=[];
  for(let i=0;i<70;i++){await p.keyboard.press('Tab');await p.waitForTimeout(120);
    seq.push(await p.evaluate(()=>{const a=document.activeElement;if(!a||a===document.body)return {t:'BODY'};const r=a.getBoundingClientRect();const cs=getComputedStyle(a);const vis=r.bottom>0&&r.top<innerHeight&&r.right>0&&r.left<innerWidth;
      return {t:a.tagName,txt:(a.innerText||a.getAttribute('aria-label')||a.href||'').trim().slice(0,40).replace(/\n/g,' '),vis,outline:cs.outlineStyle+' '+cs.outlineWidth+' '+cs.outlineColor,shadow:cs.boxShadow!=='none',sy:Math.round(scrollY),w:Math.round(r.width),h:Math.round(r.height),inAriaHidden:!!a.closest('[aria-hidden=true]')}}));}
  out[vw]={focusables:total,seq,offscreenFocus:seq.filter(s=>s.t!=='BODY'&&!s.vis).length,noIndicator:seq.filter(s=>s.t!=='BODY'&&s.outline.startsWith('none')&&!s.shadow).length};
  console.log(vw,'focusables',total,'offscreen',out[vw].offscreenFocus,'noIndicator',out[vw].noIndicator);
  // targets
  out[vw].small=await p.evaluate(()=>[...document.querySelectorAll('a,button')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&(r.width<24||r.height<24)&&getComputedStyle(e).display!=='inline'}).map(e=>e.tagName+':'+(e.innerText||'').trim().slice(0,30)+' '+Math.round(e.getBoundingClientRect().width)+'x'+Math.round(e.getBoundingClientRect().height)).slice(0,20));
  await ctx.close();
}
// zoom 200%: 1440 viewport at deviceScaleFactor 2 equals 720 css px; emulate 720x450 css
const ctx=await browser.newContext({viewport:{width:720,height:450}});const p=await ctx.newPage();await p.goto(U,{waitUntil:'load'});await p.waitForTimeout(2000);
out.zoom200={hscroll:await p.evaluate(()=>document.documentElement.scrollWidth>document.documentElement.clientWidth+1)};
await p.screenshot({path:R+'/snimke/zoom200-top.png'});
// 320 reflow
const c2=await browser.newContext({viewport:{width:320,height:640},isMobile:true});const p2=await c2.newPage();await p2.goto(U,{waitUntil:'load'});await p2.waitForTimeout(2000);
out.w320={hscroll:await p2.evaluate(()=>[document.documentElement.scrollWidth,document.documentElement.clientWidth])};
// reduced motion
const c3=await browser.newContext({viewport:{width:1440,height:900},reducedMotion:'reduce'});const p3=await c3.newPage();await p3.goto(U,{waitUntil:'load'});await p3.waitForTimeout(2000);
out.reduced=await p3.evaluate(()=>({docH:document.documentElement.scrollHeight,mrezaH:document.getElementById('mreza').offsetHeight,ojnH:document.getElementById('ojn').offsetHeight,vh:innerHeight}));
await p3.screenshot({path:R+'/snimke/reduced-motion-top.png'});
// h-scroll check for pinned states already in axe; headings
out.headings=await p.evaluate(()=>[...document.querySelectorAll('h1,h2,h3,h4')].map(h=>h.tagName+' '+h.innerText.trim().slice(0,60).replace(/\n/g,' ')+(h.closest('.sr-only')?' [sr-only]':'')+(h.closest('[aria-hidden=true]')?' [aria-hidden]':'')));
out.landmarks=await p.evaluate(()=>[...document.querySelectorAll('header,nav,main,footer,[role=banner],[role=navigation],[role=main],a.skip,[href="#main"],[href="#sadrzaj"]')].map(e=>e.tagName+'.'+(e.className||'')+' '+(e.getAttribute('aria-label')||'')));
out.imgs=await p.evaluate(()=>({img:document.images.length,noAlt:[...document.images].filter(i=>!i.hasAttribute('alt')).length,svg:document.querySelectorAll('svg').length}));
fs.writeFileSync(R+'/keyboard-zoom.json',JSON.stringify(out,null,1));
console.log(JSON.stringify({zoom:out.zoom200,w320:out.w320,reduced:out.reduced,landmarks:out.landmarks,imgs:out.imgs},null,0));
await browser.close();
