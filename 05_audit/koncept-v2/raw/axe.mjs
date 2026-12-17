import { chromium } from 'playwright-core';
import { AxeBuilder } from '@axe-core/playwright';
import fs from 'fs';
const R='/home/claude/rea-sjever-web/05_audit/koncept-v2/raw';
const U='http://127.0.0.1:8765/index-v2.html';
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
const out={};
for(const [vw,vh] of [[1440,900],[390,844]]){
  const ctx=await browser.newContext({viewport:{width:vw,height:vh},isMobile:vw<500,deviceScaleFactor:1});
  const p=await ctx.newPage();
  const cons=[];p.on('console',m=>{if(['error','warning'].includes(m.type()))cons.push(m.type()+': '+m.text().slice(0,200))});p.on('pageerror',e=>cons.push('pageerror: '+e.message));
  await p.goto(U,{waitUntil:'load'});await p.waitForTimeout(2500);
  const pos=await p.evaluate(()=>{const f=id=>{const e=document.getElementById(id);const t=e.getBoundingClientRect().top+scrollY;return [t,e.offsetHeight]};return {mreza:f('mreza'),ojn:f('ojn'),vh:innerHeight,docH:document.documentElement.scrollHeight,sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}});
  out[vw]={pos,states:{},console:cons};
  const states={top:0,'mreza-40':pos.mreza[0]+0.4*(pos.mreza[1]-pos.vh),'ojn-40':pos.ojn[0]+0.4*(pos.ojn[1]-pos.vh),bottom:pos.docH};
  for(const [k,y] of Object.entries(states)){
    await p.evaluate(y=>window.scrollTo(0,y),y);await p.waitForTimeout(1800);
    const sy=await p.evaluate(()=>scrollY);
    const ax=await new AxeBuilder({page:p}).withTags(['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa','best-practice']).analyze();
    const v=ax.violations.map(v=>({id:v.id,impact:v.impact,help:v.help,nodes:v.nodes.length,sample:v.nodes.slice(0,4).map(x=>({target:x.target,html:x.html.slice(0,200),msg:(x.any[0]||x.all[0]||x.none[0]||{}).message}))}));
    out[vw].states[k]={scrollY:sy,violations:v,incomplete:ax.incomplete.map(i=>({id:i.id,n:i.nodes.length})),passes:ax.passes.length};
    await p.screenshot({path:`${R}/snimke/${vw}-${k}.png`});
    console.log(vw,k,sy,v.map(x=>x.id+':'+x.impact+':'+x.nodes).join(' | ')||'none');
  }
  await ctx.close();
}
fs.writeFileSync(R+'/axe-states.json',JSON.stringify(out,null,1));
await browser.close();
