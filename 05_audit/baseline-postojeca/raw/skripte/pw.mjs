import { chromium } from 'playwright-core';
import { AxeBuilder } from '@axe-core/playwright';
import fs from 'fs';
const pages=JSON.parse(fs.readFileSync('/tmp/a5/pages.json'));
const B='/home/claude/rea-sjever-web/05_audit/baseline-postojeca';
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox'],proxy:{server:'http://127.0.0.1:41687'}});
const res={};
for(const [n,u] of pages){
  res[n]={};
  for(const [vw,vh,tag] of [[390,844,'390'],[1440,900,'1440']]){
    const ctx=await browser.newContext({viewport:{width:vw,height:vh},isMobile:vw<500,deviceScaleFactor:1});
    const p=await ctx.newPage();
    const cons=[],failed=[];
    p.on('console',m=>{if(['error','warning'].includes(m.type()))cons.push(m.type()+': '+m.text().slice(0,200))});
    p.on('pageerror',e=>cons.push('pageerror: '+e.message.slice(0,200)));
    p.on('requestfailed',r=>failed.push(new URL(r.url()).host+' '+(r.failure()?.errorText||'')));
    p.on('response',r=>{if(r.status()>=400)failed.push(r.status()+' '+r.url().slice(0,120))});
    try{await p.goto(u,{waitUntil:'load',timeout:45000});await p.waitForTimeout(2500);}catch(e){cons.push('goto: '+e.message.slice(0,100))}
    const m=await p.evaluate(()=>{
      const de=document.documentElement;
      const small=[...document.querySelectorAll('a,button,input,select,textarea,[role=button]')].filter(e=>{const r=e.getBoundingClientRect();const cs=getComputedStyle(e);return r.width>0&&r.height>0&&cs.visibility!=='hidden'&&(r.width<24||r.height<24)&&!(e.tagName==='A'&&e.closest('p,li,span')&&getComputedStyle(e).display==='inline')}).length;
      const overflowers=[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>de.clientWidth+1).slice(0,5).map(e=>e.tagName+'.'+(e.className||'').toString().slice(0,40));
      return {scrollW:de.scrollWidth,clientW:de.clientWidth,hScroll:de.scrollWidth>de.clientWidth+1,smallTargets:small,overflowers};
    });
    // keyboard: first 12 tabs
    const tabs=[];
    for(let i=0;i<12;i++){await p.keyboard.press('Tab');tabs.push(await p.evaluate(()=>{const a=document.activeElement;if(!a||a===document.body)return 'BODY';const cs=getComputedStyle(a);return a.tagName+':'+(a.innerText||a.getAttribute('aria-label')||a.href||'').trim().slice(0,30).replace(/\n/g,' ')+' | outline='+cs.outlineStyle+' '+cs.outlineWidth+' shadow='+(cs.boxShadow!=='none')}))}
    m.tabs=tabs;m.console=cons;m.failed=[...new Set(failed)].slice(0,40);
    if(tag==='1440'||true){
      const ax=await new AxeBuilder({page:p}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']).analyze();
      fs.writeFileSync(`${B}/raw/axe-${n}-${tag}.json`,JSON.stringify({url:u,violations:ax.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,tags:v.tags.filter(t=>t.startsWith('wcag')),nodes:v.nodes.length,sample:v.nodes.slice(0,3).map(x=>({target:x.target,html:x.html.slice(0,160)}))})),passes:ax.passes.length,incomplete:ax.incomplete.map(i=>i.id)},null,1));
      m.axe=Object.fromEntries(['critical','serious','moderate','minor'].map(k=>[k,ax.violations.filter(v=>v.impact===k).length]));
    }
    if(['home-hr','usluga-ojn'].includes(n)) await p.screenshot({path:`${B}/snimke/${n}-${tag}.png`,fullPage:false});
    if(['home-hr','usluga-ojn'].includes(n)) await p.screenshot({path:`${B}/snimke/${n}-${tag}-full.png`,fullPage:true,timeout:30000}).catch(()=>{});
    res[n][tag]=m;await ctx.close();
    console.log(n,tag,'hScroll',m.hScroll,'small',m.smallTargets,JSON.stringify(m.axe),'cons',cons.length,'failed',m.failed.length);
  }
}
fs.writeFileSync(B+'/raw/playwright.json',JSON.stringify(res,null,1));
await browser.close();
