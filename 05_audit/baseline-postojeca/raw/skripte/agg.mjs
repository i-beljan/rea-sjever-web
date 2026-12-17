import fs from 'fs';
const R='/home/claude/rea-sjever-web/05_audit/baseline-postojeca/raw';
const med=a=>{const s=[...a].sort((x,y)=>x-y);return s[1]};
const out={};const blocked={};
for(const [n] of JSON.parse(fs.readFileSync('/tmp/a5/pages.json'))){
 const runs=[1,2,3].map(i=>JSON.parse(fs.readFileSync(`${R}/lighthouse-${n}-run${i}.json`)));
 const g=(r,id)=>r.audits[id].numericValue;
 const m=k=>med(runs.map(r=>k(r)));
 const hosts={};runs[0].audits['network-requests'].details.items.forEach(it=>{const h=new URL(it.url).host;hosts[h]=hosts[h]||{n:0,fail:0};hosts[h].n++;if(it.statusCode>=400||it.statusCode===-1||it.failed)hosts[h].fail++});
 out[n]={perf:m(r=>r.categories.performance.score*100),a11y:m(r=>r.categories.accessibility.score*100),bp:m(r=>r.categories['best-practices'].score*100),seo:m(r=>r.categories.seo.score*100),
  fcp:m(r=>g(r,'first-contentful-paint')),lcp:m(r=>g(r,'largest-contentful-paint')),cls:m(r=>g(r,'cumulative-layout-shift')),tbt:m(r=>g(r,'total-blocking-time')),si:m(r=>g(r,'speed-index')),
  kb:m(r=>g(r,'total-byte-weight'))/1024,req:m(r=>r.audits['network-requests'].details.items.length),lcpRuns:runs.map(r=>Math.round(g(r,'largest-contentful-paint'))),
  failedAudits:Object.values(runs[0].audits).filter(a=>a.score!==null&&a.score<1&&a.scoreDisplayMode!=='informative'&&a.scoreDisplayMode!=='notApplicable'&&a.scoreDisplayMode!=='manual').map(a=>a.id+'('+Math.round(a.score*100)+')'),hosts,warn:runs[0].runWarnings.length};
 for(const [h,v] of Object.entries(hosts)){blocked[h]=blocked[h]||{n:0,fail:0};blocked[h].n+=v.n;blocked[h].fail+=v.fail}
}
fs.writeFileSync(R+'/lighthouse-medijani.json',JSON.stringify({medians:out,hostsAll:blocked},null,1));
for(const [n,o] of Object.entries(out))console.log(n,o.perf,o.a11y,o.bp,o.seo,'FCP',(o.fcp/1000).toFixed(1),'LCP',(o.lcp/1000).toFixed(1),'CLS',o.cls.toFixed(3),'TBT',Math.round(o.tbt),'SI',(o.si/1000).toFixed(1),'KB',Math.round(o.kb),'req',o.req,o.lcpRuns.join('/'));
console.log(blocked);console.log(out['home-hr'].failedAudits.join(' '));console.log(out['novosti'].failedAudits.join(' '));
