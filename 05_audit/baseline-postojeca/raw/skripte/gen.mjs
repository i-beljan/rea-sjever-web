import fs from 'fs';
const B='/home/claude/rea-sjever-web/05_audit/baseline-postojeca',R=B+'/raw';
const L=JSON.parse(fs.readFileSync(R+'/lighthouse-medijani.json')).medians,M=JSON.parse(fs.readFileSync(R+'/meta.json')),P=JSON.parse(fs.readFileSync(R+'/playwright.json'));
const names=Object.keys(L);let s='';
s+='| Stranica | Perf | A11y | BP | SEO | FCP s | LCP s | CLS | TBT ms | SI s | Težina KB | Zahtjeva |\n|---|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|\n';
for(const n of names){const o=L[n];s+=`| ${n} | ${Math.round(o.perf)} | ${Math.round(o.a11y)} | ${Math.round(o.bp)} | ${Math.round(o.seo)} | ${(o.fcp/1000).toFixed(1)} | ${(o.lcp/1000).toFixed(1)} | ${o.cls.toFixed(3)} | ${Math.round(o.tbt)} | ${(o.si/1000).toFixed(1)} | ${Math.round(o.kb)} | ${o.req} |\n`}
let m='| Stranica | HTTP | lang | title (znakova) | description (znakova) | canonical | hreflang | h1 | preskočeni nivoi naslova | JSON-LD tipovi | img bez alt |\n|---|--:|---|--:|--:|---|--:|--:|--:|---|--:|\n';
for(const n of names){const o=M[n];m+=`| ${n} | ${o.status} | ${o.lang} | ${o.titleLen} | ${o.description?o.description.length:'**nema**'} | ${o.canonical?'da':'**ne**'} | ${o.hreflang.length} | ${o.h1Count} | ${o.headingSkips} | ${[...new Set(o.jsonldTypes)].join(', ')} | ${o.imgsNoAlt}/${o.imgs} |\n`}
let a='| Stranica | axe 390 (crit/ser/mod/min) | axe 1440 | pa11y errori | W3C greške | Bočno pomicanje 390 | Mali ciljevi (<24 px) 390 | Konzolne greške/upozorenja |\n|---|---|---|--:|--:|---|--:|--:|\n';
for(const n of names){const f=x=>`${x.critical}/${x.serious}/${x.moderate}/${x.minor}`;const w=JSON.parse(fs.readFileSync(`${R}/w3c-${n}.json`)).messages.filter(x=>x.type==='error').length;const pa=JSON.parse(fs.readFileSync(`${R}/pa11y-${n}.json`)).length;
a+=`| ${n} | ${f(P[n]['390'].axe)} | ${f(P[n]['1440'].axe)} | ${pa} | ${w} | ${P[n]['390'].hScroll?'**DA** ('+P[n]['390'].scrollW+' > '+P[n]['390'].clientW+')':'ne'} | ${P[n]['390'].smallTargets} | ${P[n]['390'].console.length} |\n`}
fs.writeFileSync('/tmp/a5/tables.md','### Lighthouse (medijan 3)\n'+s+'\n### Meta/SEO\n'+m+'\n### Pristupačnost, valjanost, mobilno\n'+a);console.log(s,m,a);
