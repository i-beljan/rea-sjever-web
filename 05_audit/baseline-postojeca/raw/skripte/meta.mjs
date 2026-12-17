import * as cheerio from 'cheerio';
import fs from 'fs';
const pages=JSON.parse(fs.readFileSync('/tmp/a5/pages.json'));
const out={};
const R='/home/claude/rea-sjever-web/05_audit/baseline-postojeca/raw';
for(const [n,u] of pages){
  const t0=Date.now();
  const res=await fetch(u,{redirect:'manual'});
  const html=await res.text();
  fs.writeFileSync(`/tmp/a5/html-${n}.html`,html);
  const $=cheerio.load(html);
  const heads=$('h1,h2,h3,h4,h5,h6').map((i,e)=>({l:+e.tagName[1],t:$(e).text().trim().replace(/\s+/g,' ').slice(0,90)})).get();
  let skips=0,prev=0; for(const h of heads){ if(prev&&h.l>prev+1)skips++; prev=h.l;}
  const ld=[];const ldErr=[];
  $('script[type="application/ld+json"]').each((i,e)=>{try{const j=JSON.parse($(e).text());const walk=x=>{if(Array.isArray(x))x.forEach(walk);else if(x&&typeof x==='object'){if(x['@type'])ld.push([].concat(x['@type']).join('|'));if(x['@graph'])walk(x['@graph']);}};walk(j);}catch(err){ldErr.push(err.message)}});
  const imgs=$('img');const noAlt=imgs.filter((i,e)=>$(e).attr('alt')===undefined).length;
  const links=$('a[href]').map((i,e)=>$(e).attr('href')).get();
  out[n]={url:u,status:res.status,bytesHtml:html.length,lang:$('html').attr('lang'),title:$('title').first().text().trim(),titleLen:$('title').first().text().trim().length,
   description:$('meta[name=description]').attr('content')||null,canonical:$('link[rel=canonical]').attr('href')||null,
   robots:$('meta[name=robots]').attr('content')||null,viewport:$('meta[name=viewport]').attr('content')||null,
   hreflang:$('link[rel=alternate][hreflang]').map((i,e)=>$(e).attr('hreflang')+' '+$(e).attr('href')).get(),
   og:$('meta[property^="og:"]').map((i,e)=>$(e).attr('property')).get(),
   h1Count:$('h1').length,h1:$('h1').map((i,e)=>$(e).text().trim().replace(/\s+/g,' ')).get(),headingSkips:skips,headings:heads.slice(0,40),
   jsonldTypes:ld,jsonldErrors:ldErr,imgs:imgs.length,imgsNoAlt:noAlt,imgsEmptyAlt:imgs.filter((i,e)=>$(e).attr('alt')==='').length,
   internalLinks:links.filter(h=>h.startsWith('/')||h.includes('rea-sjever.hr')).length,totalLinks:links.length,
   forms:$('form').length,landmarks:{main:$('main,[role=main]').length,nav:$('nav').length,header:$('header').length,footer:$('footer').length},
   skipLink:$('a[href^="#"]').filter((i,e)=>/preskoči|skip|sadržaj/i.test($(e).text())).length};
}
fs.writeFileSync(R+'/meta.json',JSON.stringify(out,null,1));
console.log(Object.entries(out).map(([n,o])=>`${n} ${o.status} lang=${o.lang} t=${o.titleLen} d=${o.description?.length} can=${o.canonical} h1=${o.h1Count} ld=${o.jsonldTypes} hl=${o.hreflang.length} noalt=${o.imgsNoAlt}/${o.imgs}`).join('\n'));
