#!/usr/bin/env node
// Provjera koncepta s pričama. Upotreba:  node 12_iteracije-price/provjera.js [mapa_dist] [--brzo] [--v] [--json=datoteka]
// Puna provjera traje 6-9 min (pokrenuti u pozadini), --brzo (7 stranica, bez performansi) za međukorake. Izlaz 0 = nema grešaka (upozorenja ne ruše), 1 = greške, 2 = skripta nije mogla raditi. noindex/oznaka koncepta se ne provjeravaju.
const fs = require('fs'), path = require('path'), http = require('http'), zlib = require('zlib');
const req = (n, alts) => { for (const p of [n, ...alts]) { try { return require(p); } catch {} } console.error('Nedostaje modul ' + n); process.exit(2); };
const { chromium } = req('playwright', ['/opt/npm-tools/node_modules/playwright']);
const AXE = [process.env.AXE_PATH, '/tmp/a5/node_modules/pa11y/node_modules/axe-core/axe.min.js', '/tmp/a5/node_modules/axe-core/axe.min.js', '/tmp/a6tools/node_modules/axe-core/axe.min.js'].find((p) => p && fs.existsSync(p));
if (!AXE) { console.error('Nedostaje axe-core (AXE_PATH)'); process.exit(2); }
const args = process.argv.slice(2), VERB = args.includes('--v'), JSONOUT = (args.find((a) => a.startsWith('--json=')) || '').slice(7);
const DIST = path.resolve(args.find((a) => !a.startsWith('--')) || path.join(__dirname, '..', '10_koncept-price', 'dist'));
const BRZO = args.includes('--brzo'), SKUP = ['index.html', 'index-kkz.html', 'price-iz-prakse.html', 'prica-virovitica-putovnice-za-obnovu.html', 'prica-objedinjena-nabava-36-suncanih-elektrana.html', 'usluge.html', 'kontakt.html'];
const pages = fs.readdirSync(DIST).filter((f) => f.endsWith('.html') && (!BRZO || SKUP.includes(f))).sort();
const TYPES = { '.html': 'text/html; charset=utf-8', '.jpg': 'image/jpeg', '.png': 'image/png', '.svg': 'image/svg+xml', '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.webp': 'image/webp' };
const server = http.createServer((rq, rs) => {
  const f = path.join(DIST, decodeURIComponent(rq.url.split(/[?#]/)[0]).replace(/\/$/, '/index.html'));
  if (rq.url === '/favicon.ico') { rs.writeHead(204); return rs.end(); }
  if (!f.startsWith(DIST) || !fs.existsSync(f) || !fs.statSync(f).isFile()) { rs.writeHead(404); return rs.end(); }
  const type = TYPES[path.extname(f)] || 'application/octet-stream'; let body = fs.readFileSync(f); const h = { 'content-type': type };
  if (/text|svg/.test(type)) { body = zlib.gzipSync(body); h['content-encoding'] = 'gzip'; }
  h['content-length'] = body.length; rs.writeHead(200, h); rs.end(body);
});
const errs = {}, warns = {}, perf = [];
const T0 = Date.now(), step = (n) => process.stderr.write(`[${Math.round((Date.now() - T0) / 1000)} s] ${n}\n`);
const add = (o, k, m) => (o[k] ||= new Set()).add(m), E = (k, m) => add(errs, k, m), W = (k, m) => add(warns, k, m);
const pool = async (items, n, fn) => { let i = 0; await Promise.all(Array.from({ length: n }, async () => { while (i < items.length) { const it = items[i++]; try { await fn(it); } catch (e) { E('skripta', `${it}: ${e.message.split('\n')[0]}`); } } })); };
const scrollAll = async (p) => { await p.evaluate(async () => { document.documentElement.style.scrollBehavior = 'auto'; for (let y = 0; y < document.body.scrollHeight; y += innerHeight * 0.6) { scrollTo(0, y); await new Promise((r) => setTimeout(r, 90)); } scrollTo(0, document.body.scrollHeight); }); await p.waitForTimeout(2500); };
const overflow = () => {
  const w = document.documentElement.clientWidth, out = [];
  if (document.documentElement.scrollWidth > w + 1) out.push(`stranica ${document.documentElement.scrollWidth}px > ${w}px`);
  for (const el of document.querySelectorAll('h1,h2,h3,p,li,a,button,b,figcaption,label')) {
    const r = el.getBoundingClientRect(); if (!r.width || !el.textContent.trim()) continue;
    if (r.right <= w + 2 && r.left >= -2) continue;
    let a = el, ok = false; while ((a = a.parentElement) && a !== document.body) { const s = getComputedStyle(a); if (/auto|scroll|hidden|clip/.test(s.overflowX) && a.getBoundingClientRect().right <= w + 2) { ok = true; break; } }
    const s = getComputedStyle(el); if (!ok && s.visibility !== 'hidden' && s.position !== 'fixed' && !el.closest('.sr-only,.skip,[aria-hidden=true],[inert]')) out.push(`izvan kadra: ${el.tagName.toLowerCase()}.${el.className} "${el.textContent.trim().slice(0, 40)}" (${Math.round(r.left)}..${Math.round(r.right)})`);
  }
  return out.slice(0, 4);
};
const hiddenText = () => [...document.querySelectorAll('main h1,main h2,main h3,main p,main li,main b,footer a')].filter((el) => {
  if (!el.textContent.trim() || el.closest('[aria-hidden=true],.sr-only,[hidden],template,noscript,details:not([open])')) return false;
  for (let a = el; a; a = a.parentElement) { const s = getComputedStyle(a); if (+s.opacity < 0.1 || s.visibility === 'hidden') return true; }
  return false;
}).map((el) => `${el.tagName.toLowerCase()} "${el.textContent.trim().slice(0, 40)}"`);

const overlaps = () => {
  const vis = [];
  const box = (el) => { let a = el; while (a.parentElement && !/absolute|fixed|sticky/.test(getComputedStyle(a).position)) a = a.parentElement; return a; };
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  for (let n; (n = tw.nextNode());) {
    const el = n.parentElement; if (!n.textContent.trim() || el.closest('svg,script,style,noscript,.sr-only,[aria-hidden=true],[inert]')) continue;
    let fx = false; for (let a = el; a; a = a.parentElement) if (getComputedStyle(a).position === 'fixed') fx = true; if (fx) continue;
    let clipped = false; for (let a = el; a && a !== document.body; a = a.parentElement) { const c = getComputedStyle(a); if (c.clip !== 'auto' || a.offsetWidth === 1) clipped = true; } if (clipped) continue; // vizualno skriveni tekst
    let o = 1; for (let a = el; a; a = a.parentElement) { const c = getComputedStyle(a); o *= +c.opacity; if (c.visibility === 'hidden' || c.display === 'none') o = 0; }
    if (o < 0.6) continue; const rg = document.createRange(); rg.selectNodeContents(n);
    for (const r of rg.getClientRects()) if (r.width > 4 && r.bottom > 0 && r.top < innerHeight) vis.push({ el, r, t: n.textContent.trim().slice(0, 30) });
  }
  const out = [];
  for (let i = 0; i < vis.length; i++) for (let j = i + 1; j < vis.length; j++) {
    const a = vis[i], b = vis[j]; if (a.el === b.el || a.el.contains(b.el) || b.el.contains(a.el) || box(a.el) === box(b.el)) continue; // isti tok teksta se ne uspoređuje
    const x = Math.min(a.r.right, b.r.right) - Math.max(a.r.left, b.r.left), y = Math.min(a.r.bottom, b.r.bottom) - Math.max(a.r.top, b.r.top);
    if (x > 8 && y > Math.min(a.r.height, b.r.height) * 0.35) out.push(`"${a.t}" preko "${b.t}"`);
  }
  return out.slice(0, 3);
};

(async () => {
  await new Promise((r) => server.listen(0, '127.0.0.1', r));
  const BASE = `http://127.0.0.1:${server.address().port}/`;
  const browser = await chromium.launch({ executablePath: fs.existsSync('/usr/bin/google-chrome') ? '/usr/bin/google-chrome' : undefined });
  const meta = {}, links = [], ids = {};
  const open = async (file, ctxOpts, label) => {
    const ctx = await browser.newContext(ctxOpts), p = await ctx.newPage();
    p.on('pageerror', (e) => E('js', `${file}: ${e.message}`));
    p.on('console', (m) => { if (m.type() === 'error') E('js', `${file}: konzola ${m.text().slice(0, 140)}`); });
    p.on('response', (r) => { if (r.status() >= 400) E('resursi', `${file}: ${r.status()} ${r.url().replace(BASE, '')}`); });
    p.on('request', (r) => { if (!r.url().startsWith(BASE) && !r.url().startsWith('data:') && !r.url().startsWith('blob:')) W('vanjski zahtjevi', `${new URL(r.url()).host} (${file})`); });
    await p.goto(BASE + file, { waitUntil: 'load' });
    return { p, ctx };
  };
  try {
  step('1) axe');
  // 1) axe + DOM na 1440 i 390; prelijevanje na 390 i 1440
  await pool(pages.flatMap((f) => [`${f}|1440`, `${f}|390`]), 4, async (job) => {
    const [f, w] = job.split('|'); const { p, ctx } = await open(f, { viewport: { width: +w, height: w === '390' ? 844 : 900 } });
    await scrollAll(p);
    for (const o of await p.evaluate(overflow)) E('prelijevanje', `${f} @${w}: ${o}`);
    await p.addScriptTag({ path: AXE });
    const v = await p.evaluate(async () => (await axe.run(document, { runOnly: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa', 'best-practice'] })).violations.map((x) => ({ id: x.id, impact: x.impact, n: x.nodes.length, t: x.nodes.slice(0, 2).map((n) => n.target.join(' ')).join(' ; ') })));
    for (const x of v) (/serious|critical/.test(x.impact) ? E : W)('axe', `${x.id} [${x.impact}] ${f} @${w} x${x.n}: ${x.t}`);
    if (w === '1440') {
      const d = await p.evaluate(() => ({
        title: document.title, desc: document.querySelector('meta[name=description]')?.content || '', canon: document.querySelector('link[rel=canonical]')?.href || '',
        lang: document.documentElement.lang, h1: document.querySelectorAll('h1').length,
        ld: [...document.querySelectorAll('script[type="application/ld+json"]')].map((s) => s.textContent),
        hrefs: [...document.querySelectorAll('a[href],img[src],link[href]:not([rel=canonical])')].map((a) => a.getAttribute('href') ?? a.getAttribute('src')),
        ids: [...document.querySelectorAll('[id]')].map((e) => e.id),
        badImg: [...document.images].filter((i) => !i.complete || !i.naturalWidth).map((i) => i.getAttribute('src')),
        noDim: [...document.querySelectorAll('img:not([width])')].length,
        counts: [...document.querySelectorAll('.case-figs [data-count]')].filter((e) => e.textContent.replace(/\./g, '').replace(',', '.') !== e.dataset.count).map((e) => `${e.textContent}≠${e.dataset.count}`),
      }));
      meta[f] = d; ids[f] = new Set(d.ids); d.hrefs.forEach((h) => links.push([f, h]));
      d.ids.filter((x, i) => d.ids.indexOf(x) !== i).forEach((x) => E('html', `${f}: dupli id "${x}"`));
      if (d.h1 !== 1) E('html', `${f}: broj h1 = ${d.h1}`);
      if (d.lang !== 'hr') E('html', `${f}: lang="${d.lang}"`);
      d.badImg.forEach((s) => E('resursi', `${f}: slika se ne učitava ${s}`));
      if (d.noDim) W('img bez width/height', `${f}: ${d.noDim}`);
      d.counts.forEach((c) => E('brojači', `${f}: nakon animacije ${c}`));
    }
    await ctx.close();
  });
  step('2) ostale');
  // 2) ostale širine + 200 % zoom (1440x900 -> 720x450) + reflow 320
  await pool(pages.flatMap((f) => ['360x800', '768x1024', '1024x768', '720x450', '320x640'].map((s) => `${f}|${s}`)), 6, async (job) => {
    const [f, s] = job.split('|'), [width, height] = s.split('x').map(Number); const { p, ctx } = await open(f, { viewport: { width, height }, reducedMotion: 'reduce' });
    await p.waitForTimeout(400);
    for (const o of await p.evaluate(overflow)) E('prelijevanje', `${f} @${s === '720x450' ? '200% (720)' : width}: ${o}`);
    await ctx.close();
  });
  // 3) meta, poveznice, sidra, JSON-LD
  for (const k of ['title', 'desc', 'canon']) {
    const by = {}; for (const f of pages) if (meta[f]) (by[meta[f][k]] ||= []).push(f);
    for (const [v, fs_] of Object.entries(by)) { if (!v) E('meta', `nema ${k}: ${fs_}`); else if (fs_.length > 1) E('meta', `dupli ${k} "${v.slice(0, 60)}": ${fs_.join(', ')}`); }
  }
  for (const f of pages) { const d = meta[f]; if (!d) continue;
    if (d.title.length > 65) W('naslov > 65', `${f}: ${d.title.length}`);
    if (d.desc.length > 160) W('opis > 160', `${f}: ${d.desc.length}`);
    const nodes = []; for (const t of d.ld) { try { const j = JSON.parse(t); nodes.push(...(j['@graph'] || [j])); } catch (e) { E('JSON-LD', `${f}: neispravan JSON`); } }
    if (f.startsWith('prica-')) {
      const art = nodes.find((n) => n['@type'] === 'Article'), bc = nodes.find((n) => n['@type'] === 'BreadcrumbList');
      if (!art) E('JSON-LD', `${f}: nema Article`); else for (const k of ['headline', 'image', 'datePublished', 'author']) if (!art[k]) W('Article bez ' + k, f);
      if (!bc) E('JSON-LD', `${f}: nema BreadcrumbList`); else if (bc.itemListElement.some((x, i) => x.position !== i + 1 || !x.name || !x.item)) E('JSON-LD', `${f}: Breadcrumb nepotpun`);
    }
  }
  for (const [f, h] of links) {
    if (!h || h === '#') { E('poveznice', `${f}: prazan href`); continue; }
    if (/^(https?:|mailto:|tel:|data:)/.test(h)) continue;
    const [file, hash] = h.split('#'); const target = (file.split('?')[0]) || f;
    if (!fs.existsSync(path.join(DIST, target))) E('poveznice', `${f}: nema datoteke ${h}`);
    else if (hash && ids[target] && !ids[target].has(decodeURIComponent(hash))) E('sidra', `${f}: nema sidra ${h}`);
  }
  step('2b) preklapanje teksta u scenama');
  await pool(['index.html', 'index-kkz.html'].filter((f) => pages.includes(f)).flatMap((f) => ['720x450', '390x844', '1440x900'].map((s) => `${f}|${s}`)), 6, async (job) => {
    const [f, s] = job.split('|'), [width, height] = s.split('x').map(Number); const { p, ctx } = await open(f, { viewport: { width, height } });
    const found = new Map();
    for (let k = 0; k <= 8; k += 0.5) { await p.evaluate((y) => scrollTo({ top: y, behavior: 'instant' }), k * height); await p.waitForTimeout(1100); for (const o of await p.evaluate(overlaps)) if (!found.has(o)) found.set(o, k); }
    [...found].slice(0, 4).forEach(([o, k]) => E('preklapanje', `${f} @${s === '720x450' ? '200% (720x450)' : s}, skrol ${k} visina: ${o}`));
    await ctx.close();
  });
  step('4) tipk');
  // 4) tipkovnica: mobilni/kompaktni izbornik i vidljivost fokusa
  await pool(pages.flatMap((f) => [`${f}|390`, `${f}|1024`]), 4, async (job) => {
    const [f, w] = job.split('|'); const { p, ctx } = await open(f, { viewport: { width: +w, height: 800 } });
    const btn = await p.$('.menu-btn'), k = `${f} @${w}`;
    if (!btn || !(await btn.isVisible())) { E('izbornik', `${k}: nema vidljiv gumb izbornika`); return ctx.close(); }
    await btn.focus(); await p.keyboard.press('Enter'); await p.waitForTimeout(250);
    const inMenu = () => p.evaluate(() => !!document.activeElement.closest('#menu'));
    if ((await btn.getAttribute('aria-expanded')) !== 'true') E('izbornik', `${k}: Enter ne otvara`);
    if (!(await inMenu())) E('izbornik', `${k}: fokus ne ulazi u izbornik`);
    const n = await p.$$eval('#menu a, #menu button, #menu summary', (a) => a.length);
    for (let i = 0; i < n + 2; i++) { await p.keyboard.press('Tab'); if (!(await inMenu())) { E('izbornik', `${k}: Tab izlazi iz otvorenog izbornika (aria-modal bez zamke fokusa)`); break; } }
    await p.keyboard.press('Escape'); await p.waitForTimeout(250);
    if ((await btn.getAttribute('aria-expanded')) !== 'false' || (await p.isVisible('#menu .close'))) E('izbornik', `${k}: Escape ne zatvara`);
    if (!(await p.evaluate(() => document.activeElement.classList.contains('menu-btn')))) E('izbornik', `${k}: fokus se ne vraća na gumb`);
    await ctx.close();
  });
  await pool(['index.html', 'index-kkz.html', 'price-iz-prakse.html', 'prica-virovitica-putovnice-za-obnovu.html', 'usluge.html', 'kontakt.html', 'projekti.html'].filter((f) => pages.includes(f)).flatMap((f) => [`${f}|1440`, `${f}|390`]), 4, async (job) => {
    const [f, w] = job.split('|'); const { p, ctx } = await open(f, { viewport: { width: +w, height: 800 } });
    const bad = new Set();
    for (let i = 0; i < 90; i++) {
      await p.keyboard.press('Tab'); await p.waitForTimeout(i ? 130 : 400);
      const r = await p.evaluate(async () => {
        const el = document.activeElement; if (!el || el === document.body) return null;
        let b = el.getBoundingClientRect(); const faded = () => { for (let a = el; a; a = a.parentElement) if (+getComputedStyle(a).opacity < 0.9) return true; return false; };
        if (b.bottom < 0 || b.top > innerHeight || faded()) { await new Promise((r) => setTimeout(r, 1400)); b = el.getBoundingClientRect(); }
        const name = `${el.tagName.toLowerCase()} "${(el.textContent || el.getAttribute('aria-label') || '').trim().slice(0, 30)}"`, s = getComputedStyle(el);
        const ring = (s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0) || s.boxShadow !== 'none' || el.matches('.skip,.skip-link,input,textarea,select');
        if (b.bottom < 0 || b.top > innerHeight || b.right < 0 || b.left > innerWidth) return `fokus izvan kadra: ${name}`;
        for (let a = el; a; a = a.parentElement) if (+getComputedStyle(a).opacity < 0.1) return `fokus na nevidljivom: ${name}`;
        // WCAG 2.4.11: greška tek kad je fokusirani element posve prekriven
        const pts = [[0.1, 0.2], [0.5, 0.5], [0.9, 0.8], [0.1, 0.8], [0.9, 0.2]].map(([x, y]) => document.elementFromPoint(Math.min(innerWidth - 1, Math.max(0, b.left + b.width * x)), Math.min(innerHeight - 1, Math.max(0, b.top + b.height * y))));
        if (pts.every((h) => h && !el.contains(h) && !h.contains(el))) return `fokus prekriven (${pts[1].tagName.toLowerCase()}.${String(pts[1].className).slice(0, 30)}): ${name}`;
        return ring ? '' : `nema vidljivog obruba fokusa: ${name}`;
      });
      if (r === null) break; if (r) bad.add(r);
    }
    [...bad].slice(0, 5).forEach((b) => E('fokus', `${f} @${w}: ${b}`));
    await ctx.close();
  });
  step('5) smanj');
  // 5) smanjeni pokret i bez JS-a
  await pool(pages.flatMap((f) => [`${f}|rm`, `${f}|nojs`]), 6, async (job) => {
    const [f, m] = job.split('|'); const { p, ctx } = await open(f, { viewport: { width: 390, height: 844 }, ...(m === 'rm' ? { reducedMotion: 'reduce' } : { javaScriptEnabled: false }) });
    await p.waitForTimeout(700); const k = m === 'rm' ? 'smanjeni pokret' : 'bez JS';
    const h = await p.evaluate(hiddenText); if (h.length) E(k, `${f}: ${h.length} nevidljivih tekstova, npr. ${h.slice(0, 2).join(', ')}`);
    if (m === 'rm') { const n = await p.evaluate(() => document.getAnimations().filter((a) => a.playState === 'running' && a.effect.getComputedTiming().duration > 200).length); if (n) E(k, `${f}: ${n} animacija i dalje radi`); }
    else {
      const nav = await p.evaluate(() => [...document.querySelectorAll('a[href]')].filter((a) => /(usluge|price-iz-prakse)\.html/.test(a.getAttribute('href')) && a.checkVisibility({ visibilityProperty: true, opacityProperty: true })).length);
      const btn = await p.isVisible('.menu-btn').catch(() => false);
      if (btn) E(k, `${f}: vidljiv gumb Izbornik koji ne radi`);
      if (!nav) E(k, `${f}: nema vidljive navigacije prema uslugama/pričama`);
      for (const o of await p.evaluate(overflow)) E(k, `${f}: ${o}`);
    }
    await ctx.close();
  });
  step('6) perf');
  // 6) performanse: Performance API, 390 px, CPU 4x, 1,6 Mbit/s, 150 ms RTT (laboratorijski)
  for (const f of ['index.html', 'price-iz-prakse.html', 'prica-objedinjena-nabava-36-suncanih-elektrana.html', 'prica-virovitica-putovnice-za-obnovu.html'].filter((f) => !BRZO && pages.includes(f))) {
    const runs = [];
    for (let i = 0; i < 3; i++) {
      const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true }), p = await ctx.newPage(), cdp = await ctx.newCDPSession(p);
      await cdp.send('Network.enable'); await cdp.send('Network.emulateNetworkConditions', { offline: false, latency: 150, downloadThroughput: 200000, uploadThroughput: 94000 }); await cdp.send('Emulation.setCPUThrottlingRate', { rate: 4 });
      await p.addInitScript(() => { window.__m = { lcp: 0, cls: 0, el: '' }; new PerformanceObserver((l) => l.getEntries().forEach((e) => { __m.lcp = e.startTime; __m.el = `${e.element?.tagName}.${e.element?.className || ''} ${e.url ? e.url.split('/').pop() : ''}`; })).observe({ type: 'largest-contentful-paint', buffered: true }); new PerformanceObserver((l) => l.getEntries().forEach((e) => { if (!e.hadRecentInput) __m.cls += e.value; })).observe({ type: 'layout-shift', buffered: true }); });
      await p.goto(BASE + f, { waitUntil: 'load', timeout: 90000 }); await p.waitForTimeout(2500);
      const first = await p.evaluate(() => ({ lcp: __m.lcp, el: __m.el, cls: __m.cls, fcp: performance.getEntriesByName('first-contentful-paint')[0]?.startTime, kb0: (performance.getEntriesByType('resource').reduce((s, r) => s + r.transferSize, 0) + performance.getEntriesByType('navigation')[0].transferSize) / 1024 }));
      await scrollAll(p);
      const end = await p.evaluate(() => { const all = [...performance.getEntriesByType('navigation'), ...performance.getEntriesByType('resource')]; return { cls: __m.cls, kb: all.reduce((s, r) => s + r.transferSize, 0) / 1024, img: all.filter((r) => /\.(jpe?g|png|webp|avif)/.test(r.name)).reduce((s, r) => s + r.transferSize, 0) / 1024, html: all[0].transferSize / 1024 }; });
      runs.push({ ...first, cls: end.cls, kb: end.kb, img: end.img, html: end.html }); await ctx.close();
    }
    const med = (k) => runs.map((r) => r[k]).sort((a, b) => a - b)[1];
    const r = { f, fcp: Math.round(med('fcp')), lcp: Math.round(med('lcp')), cls: +med('cls').toFixed(3), kb0: Math.round(med('kb0')), kb: Math.round(med('kb')), img: Math.round(med('img')), html: Math.round(med('html')), el: runs[1].el };
    perf.push(r); if (r.lcp > 2500) E('performanse', `${f}: LCP ${r.lcp} ms`); if (r.cls > 0.1) E('performanse', `${f}: CLS ${r.cls}`); if (r.kb > 1500) W('težina > 1,5 MB', `${f}: ${r.kb} KB`);
  }
  for (const f of fs.readdirSync(path.join(DIST, 'img'))) { const kb = Math.round(fs.statSync(path.join(DIST, 'img', f)).size / 1024); if (kb > 250) W('slika > 250 KB', `${f}: ${kb} KB`); }
  } finally { await browser.close(); server.close(); }
  const show = (o, t) => { for (const [k, s] of Object.entries(o)) { const a = [...s]; console.log(`${t} ${k} (${a.length})`); (VERB ? a : a.slice(0, 4)).forEach((m) => console.log('   ' + m)); if (!VERB && a.length > 4) console.log(`   … +${a.length - 4} (--v)`); } };
  console.log(`Stranica: ${pages.length}`); show(errs, 'GREŠKA'); show(warns, 'upozorenje');
  console.table(perf);
  if (JSONOUT) fs.writeFileSync(JSONOUT, JSON.stringify({ errs, warns, perf }, (k, v) => (v instanceof Set ? [...v] : v), 1));
  const n = Object.values(errs).reduce((s, x) => s + x.size, 0); console.log(n ? `NE PROLAZI: ${n} grešaka` : 'PROLAZI'); process.exitCode = n ? 1 : 0;
})().catch((e) => { console.error(e); server.close(); process.exit(2); });
