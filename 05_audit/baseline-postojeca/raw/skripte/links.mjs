import * as cheerio from 'cheerio';import fs from 'fs';
const pages=JSON.parse(fs.readFileSync('/tmp/a5/pages.json'));const set=new Map();
for(const [n,u] of pages){const $=cheerio.load(fs.readFileSync(`/tmp/a5/html-${n}.html`,'utf8'));
 $('a[href]').each((i,e)=>{let h=$(e).attr('href');if(!h||/^(mailto:|tel:|#|javascript:)/.test(h))return;try{h=new URL(h,u).href.split('#')[0]}catch{return}if(!set.has(h))set.set(h,[]);set.get(h).push(n)})}
const urls=[...set.keys()];const out=[];
for(const h of urls){let st;try{const r=await fetch(h,{method:'HEAD',redirect:'manual',headers:{'user-agent':'rea-audit/1.0'},signal:AbortSignal.timeout(20000)});st=r.status;if(st===405||st===403){const g=await fetch(h,{redirect:'manual',signal:AbortSignal.timeout(20000)});st=g.status}}catch(e){st='ERR '+e.message.slice(0,40)}
 out.push({url:h,status:st,from:[...new Set(set.get(h))]});await new Promise(r=>setTimeout(r,250))}
fs.writeFileSync('/home/claude/rea-sjever-web/05_audit/baseline-postojeca/raw/linkcheck.json',JSON.stringify(out,null,1));
const bad=out.filter(o=>!(o.status>=200&&o.status<300));console.log(urls.length,'unique links; non-2xx:',bad.length);bad.slice(0,40).forEach(b=>console.log(b.status,b.url,b.from.join(',')));
