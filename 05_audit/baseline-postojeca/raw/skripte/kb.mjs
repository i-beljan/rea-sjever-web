import { chromium } from 'playwright-core';import fs from 'fs';
const B='/home/claude/rea-sjever-web/05_audit/baseline-postojeca';
const browser=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox'],proxy:{server:'http://127.0.0.1:41687'}});
const out={};
for(const [n,u] of [['home-hr','https://rea-sjever.hr/'],['usluga-ojn','https://rea-sjever.hr/objedinjena-javna-nabava-elektricne-energije-i-prirodnog-plina/'],['kontakt','https://rea-sjever.hr/kontakt/']]){
 const ctx=await browser.newContext({viewport:{width:1440,height:900}});const p=await ctx.newPage();
 await p.goto(u,{waitUntil:'load'});await p.waitForTimeout(2000);
 const o={};
 o.h1Rendered=await p.locator('h1').count();
 o.skipLinkFirstTab=null;
 const deny=p.getByRole('button',{name:/Zabrani/i});if(await deny.count()){await deny.first().click();await p.waitForTimeout(800)}
 await p.mouse.click(5,5).catch(()=>{});await p.evaluate(()=>{document.activeElement&&document.activeElement.blur();window.scrollTo(0,0)});
 const seq=[];
 for(let i=0;i<45;i++){await p.keyboard.press('Tab');seq.push(await p.evaluate(()=>{const a=document.activeElement;if(!a||a===document.body)return 'BODY';const r=a.getBoundingClientRect();const cs=getComputedStyle(a);const vis=(cs.outlineStyle!=='none'&&parseFloat(cs.outlineWidth)>0)||cs.boxShadow!=='none';return a.tagName+':'+(a.innerText||a.getAttribute('aria-label')||a.getAttribute('href')||'').trim().replace(/\s+/g,' ').slice(0,28)+(vis?'':' [NO-FOCUS-STYLE]')+(r.width===0?' [HIDDEN]':'')}))}
 o.first45=seq;o.noFocusStyle=seq.filter(s=>s.includes('NO-FOCUS')).length;o.hidden=seq.filter(s=>s.includes('HIDDEN')).length;o.reachedMenu=seq.some(s=>/Usluge|O nama|Novosti/.test(s));
 // submenu via keyboard: focus 'Usluge'
 o.submenuKeyboard=await p.evaluate(()=>{const a=[...document.querySelectorAll('nav a.has-submenu')].find(x=>/Usluge/.test(x.textContent));if(!a)return 'no Usluge';a.focus();return 'focused'});
 await p.keyboard.press('Enter');await p.waitForTimeout(500);await p.keyboard.press('Tab');
 o.afterEnterTab=await p.evaluate(()=>{const a=document.activeElement;return a.tagName+':'+(a.innerText||'').trim().slice(0,40)+' visible='+(a.getBoundingClientRect().height>0)});
 // zoom 200 ~ 720x450 ; 400 ~ 360x225
 for(const [w,h,t] of [[720,450,'z200'],[320,256,'z400']]){await p.setViewportSize({width:w,height:h});await p.waitForTimeout(700);o[t]=await p.evaluate(()=>({hScroll:document.documentElement.scrollWidth>document.documentElement.clientWidth+1,sw:document.documentElement.scrollWidth,cw:document.documentElement.clientWidth}))}
 out[n]=o;await ctx.close();console.log(n,JSON.stringify({...o,first45:undefined}));
}
fs.writeFileSync(B+'/raw/tipkovnica-zoom.json',JSON.stringify(out,null,1));await browser.close();
