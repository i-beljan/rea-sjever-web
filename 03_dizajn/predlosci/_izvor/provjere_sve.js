// Provjere svih predložaka (F3 integracija): axe, H1, ciljevi dodira, bočno pomicanje, JS greške, snimke prvog ekrana.
// NODE_PATH=/tmp/a5/node_modules:/opt/npm-tools/node_modules node provjere_sve.js
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const ROOT = path.resolve(__dirname, '..'); const OUT = path.join(ROOT, 'snimke');
const PAGES = ['naslovnica', 'publika-gradovi-i-opcine', 'publika-javne-ustanove', 'publika-gradani', 'usluga-ojn', 'vodic', 'reference', 'referenca-secap-sredisnja-podravina', 'projekti', 'projekt', 'novosti', 'vijest', 'dokumenti', 'kontakt', 'alati', 'alat-pitai', 'javni-pozivi', 'pretraga', 'pretraga-prazno', '404', 'en-naslovnica', 'izjava-o-pristupacnosti'];
const EXTRA = [['index', ROOT], ['komponente', path.join(ROOT, '..', 'design-system')]];
const url = (f, dir = ROOT, q = '') => 'file://' + path.join(dir, f + '.html') + q;
const ready = async p => { await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200); };

function checks() {
  const r = {};
  r.h1 = document.querySelectorAll('h1').length;
  r.lang = document.documentElement.lang;
  r.overflowX = document.documentElement.scrollWidth > window.innerWidth;
  const small = [];
  document.querySelectorAll('a,button,input,select,summary,textarea').forEach(el => {
    const s = getComputedStyle(el);
    if (s.display === 'none' || s.visibility === 'hidden' || el.closest('[hidden]') || el.closest('.vh')) return;
    if (el.closest('details:not([open])') && el.tagName !== 'SUMMARY' && !el.closest('summary')) return;
    const b = el.getBoundingClientRect();
    if (!b.width || !b.height) return;
    const inline = s.display === 'inline' && el.tagName === 'A' && el.parentElement && /^(P|LI|SPAN|DD|TD|FIGCAPTION|CAPTION|B)$/.test(el.parentElement.tagName) && el.parentElement.textContent.trim().length > el.textContent.trim().length + 3;
    if (!inline && (b.height < 24 || b.width < 24)) small.push((el.textContent || el.getAttribute('aria-label') || el.id || el.tagName).trim().slice(0, 40) + ` (${Math.round(b.width)}x${Math.round(b.height)})`);
  });
  r.smallTargets = small;
  return r;
}

(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const report = [], axe = [], errors = [];
  const all = PAGES.map(p => [p, ROOT]).concat(EXTRA);
  for (const [w, h] of [[1440, 900], [390, 844]]) {
    const ctx = await b.newContext({ viewport: { width: w, height: h } });
    const p = await ctx.newPage();
    let cur = '', inAxe = false;
    p.on('pageerror', e => errors.push(`${cur} ${w}: ${e.message}`));
    p.on('console', m => { if (!inAxe && m.type() === 'error' && !/fonts\.g|ERR_(INTERNET|NAME|CONNECTION|PROXY|TUNNEL)|Failed to load resource/i.test(m.text())) errors.push(`${cur} ${w}: ${m.text()}`); });
    for (const [f, dir] of all) {
      cur = f;
      await p.goto(url(f, dir), { waitUntil: 'networkidle' }); await ready(p);
      if (dir === ROOT && f !== 'index') await p.screenshot({ path: path.join(OUT, `${f}-${w}-prvi-ekran.png`) });
      const c = await p.evaluate(checks);
      const folds = await p.evaluate(() => [...document.querySelectorAll('.filter__fold')].map(d => ({ open: d.open, sumVisible: getComputedStyle(d.querySelector('summary')).display !== 'none', count: d.querySelector('.filter__count').textContent })));
      report.push({ page: f, width: w, ...c, filterFolds: folds });
      inAxe = true;
      await p.addScriptTag({ content: axeSrc });
      const r = await p.evaluate(async () => {
        const res = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } });
        return { v: res.violations.map(v => ({ id: v.id, impact: v.impact, n: v.nodes.length, t: v.nodes.slice(0, 3).map(n => n.target.join(' ')) })), inc: res.incomplete.map(v => v.id) };
      });
      inAxe = false;
      axe.push({ file: f, w, violations: r.v, incomplete: r.inc });
    }
    await ctx.close();
  }
  { // 320 px, bez bočnog pomicanja
    const ctx = await b.newContext({ viewport: { width: 320, height: 640 } }); const p = await ctx.newPage();
    for (const [f, dir] of all) {
      await p.goto(url(f, dir), { waitUntil: 'networkidle' }); await ready(p);
      const o = await p.evaluate(() => { const out = []; document.querySelectorAll('body *').forEach(el => { const r = el.getBoundingClientRect(); if (r.right > window.innerWidth + 1 && r.width > 0 && !el.closest('.vh')) out.push(el.tagName + '.' + el.className); }); return { overflow: document.documentElement.scrollWidth > window.innerWidth, culprits: out.slice(0, 5) }; });
      report.push({ page: f, width: 320, ...o });
    }
    await ctx.close();
  }
  const extra = {};
  { // Filtar na 390: sklopljen, otvara se, bez JS-a otvoren; 1440 otvoren
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    await p.goto(url('novosti'), { waitUntil: 'networkidle' }); await ready(p);
    extra.filtar390 = { closedInitially: !(await p.$eval('.filter__fold', d => d.open)) };
    await p.screenshot({ path: path.join(OUT, 'novosti-390-filtar-sklopljen.png') });
    await p.click('.filter__sum'); await p.waitForTimeout(100);
    extra.filtar390.opensOnClick = await p.$eval('.filter__fold', d => d.open);
    await p.selectOption('#n-vr', { index: 1 });
    extra.filtar390.countAfterSelect = await p.$eval('.filter__count', e => e.textContent);
    await p.screenshot({ path: path.join(OUT, 'novosti-390-filtar-otvoren.png') });
    await p.keyboard.press('Tab');
    await p.goto(url('projekti'), { waitUntil: 'networkidle' }); await p.focus('.filter__sum'); await p.screenshot({ path: path.join(OUT, 'projekti-390-fokus-filtar.png') });
    await ctx.close();
    const c2 = await b.newContext({ viewport: { width: 390, height: 844 }, javaScriptEnabled: false }); const q = await c2.newPage();
    await q.goto(url('reference'), { waitUntil: 'networkidle' }); await ready(q);
    extra.filtar390BezJS = { open: await q.$eval('.filter__fold', d => d.open), fieldsVisible: await q.$eval('#r-usl', e => e.getBoundingClientRect().height > 0) };
    await q.screenshot({ path: path.join(OUT, 'reference-390-bez-js.png') });
    await c2.close();
  }
  { // kontakt: obrazac, prepopunjen
    const ctx = await b.newContext({ viewport: { width: 390, height: 844 } }); const p = await ctx.newPage();
    await p.goto(url('kontakt'), { waitUntil: 'networkidle' });
    await p.click('#upit button[type=submit]'); await p.waitForTimeout(150);
    extra.kontaktGreske = { errors: await p.evaluate(() => document.querySelectorAll('.field--error').length), focus: await p.evaluate(() => document.activeElement.className) };
    await p.goto(url('kontakt', ROOT, '?usluga=pitai'), { waitUntil: 'networkidle' });
    extra.kontaktPrepopunjeno = await p.inputValue('#k-usluga');
    await ctx.close();
  }
  { // poveznice: ostalo '#'
    const ctx = await b.newContext(); const p = await ctx.newPage();
    const left = {}; const broken = [];
    for (const [f, dir] of all) {
      await p.goto(url(f, dir)); 
      const l = await p.evaluate(() => [...document.querySelectorAll('a[href]')].map(a => a.getAttribute('href')));
      left[f] = l.filter(x => x === '#').length;
      for (const h of new Set(l.filter(x => /^[a-z0-9-]+\.html/.test(x)))) { const fp = path.join(dir === ROOT ? ROOT : ROOT, h.split(/[?#]/)[0]); if (!fs.existsSync(fp) && !fs.existsSync(path.join(dir, h.split(/[?#]/)[0]))) broken.push(f + ' -> ' + h); }
    }
    extra.hashLinks = left; extra.brokenLinks = broken;
    await ctx.close();
  }
  await b.close();
  const summary = {
    pages: all.length, axeViolations: axe.reduce((n, x) => n + x.violations.length, 0),
    notOneH1: report.filter(r => r.h1 !== undefined && r.h1 !== 1).map(r => r.page + '@' + r.width),
    smallTargets: report.filter(r => r.smallTargets && r.smallTargets.length).map(r => ({ p: r.page + '@' + r.width, t: r.smallTargets })),
    overflow: report.filter(r => r.overflow || r.overflowX).map(r => r.page + '@' + r.width),
    jsErrors: errors,
  };
  fs.writeFileSync(path.join(OUT, 'provjere-sve.json'), JSON.stringify({ datum: '2026-12-17', summary, extra, report, errors }, null, 1));
  fs.writeFileSync(path.join(OUT, 'axe-sve.json'), JSON.stringify(axe, null, 1));
  console.log(JSON.stringify({ summary, extra }, null, 1));
  axe.filter(a => a.violations.length).forEach(a => console.log('AXE', a.file, a.w, JSON.stringify(a.violations)));
})();
