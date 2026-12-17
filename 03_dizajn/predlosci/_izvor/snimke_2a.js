// Snimke i automatske provjere predložaka F3, dio 2a (kopija logike snimke.js).
// NODE_PATH=/opt/npm-tools/node_modules node snimke.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const ROOT = path.resolve(__dirname, '..');           // 03_dizajn/predlosci
const DS = path.resolve(ROOT, '..', 'design-system');
const OUT = path.join(ROOT, 'snimke');
const url = (f, q = '') => 'file://' + f + q;
const PAGES = ['publika-javne-ustanove', 'reference', 'referenca-secap-sredisnja-podravina', 'projekti', 'projekt', 'novosti', 'vijest'];

async function ready(page) {
  await page.evaluate(() => document.fonts.ready);
  await page.waitForTimeout(250);
}
async function checks(page, name, w) {
  return page.evaluate(([name, w]) => {
    const r = { page: name, width: w };
    r.h1 = document.querySelectorAll('h1').length;
    r.overflowX = document.documentElement.scrollWidth > window.innerWidth;
    const small = [];
    document.querySelectorAll('a,button,input,select,summary,textarea').forEach(el => {
      const s = getComputedStyle(el);
      if (s.display === 'none' || s.visibility === 'hidden' || el.closest('[hidden]')) return;
      const b = el.getBoundingClientRect();
      if (!b.width || !b.height) return;
      // iznimka WCAG 2.5.8: poveznica unutar rečenice (inline u tekstu)
      const inline = s.display === 'inline' && el.tagName === 'A' && el.parentElement && /^(P|LI|SPAN|DD|TD|FIGCAPTION|CAPTION|B)$/.test(el.parentElement.tagName) && el.parentElement.textContent.trim().length > el.textContent.trim().length + 3;
      if (!inline && (b.height < 24 || b.width < 24)) small.push((el.textContent || el.getAttribute('aria-label') || el.id || el.tagName).trim().slice(0, 40) + ` (${Math.round(b.width)}×${Math.round(b.height)})`);
    });
    r.smallTargets = small;
    r.h1Top = Math.round(document.querySelector('h1').getBoundingClientRect().top);
    r.h1Bottom = Math.round(document.querySelector('h1').getBoundingClientRect().bottom);
    r.height = document.documentElement.scrollHeight;
    return r;
  }, [name, w]);
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const report = [];
  const errors = [];
  for (const [w, h, tag] of [[1440, 900, '1440'], [390, 844, '390']]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    for (const p of PAGES) {
      await page.goto(url(path.join(ROOT, p + '.html')), { waitUntil: 'networkidle' });
      await ready(page);
      await page.screenshot({ path: path.join(OUT, `${p}-${tag}-prvi-ekran.png`) });
      await page.screenshot({ path: path.join(OUT, `${p}-${tag}-cijela.png`), fullPage: true });
      report.push(await checks(page, p, w));
    }
    await ctx.close();
  }
  // 320 px: samo bočno pomicanje
  {
    const ctx = await browser.newContext({ viewport: { width: 320, height: 640 } });
    const page = await ctx.newPage();
    for (const p of PAGES) {
      await page.goto(url(path.join(ROOT, p + '.html')), { waitUntil: 'networkidle' });
      await ready(page);
      const o = await page.evaluate(() => {
        const out = [];
        document.querySelectorAll('body *').forEach(el => { const b = el.getBoundingClientRect(); if (b.right > window.innerWidth + 1 && b.width > 0 && !el.closest('.vh')) out.push(el.tagName + '.' + el.className); });
        return { overflow: document.documentElement.scrollWidth > window.innerWidth, culprits: out.slice(0, 5) };
      });
      report.push({ page: p, width: 320, ...o });
    }
    await ctx.close();
  }
    // Stanja 2a: fokus na retku novosti, bez JS-a (projekti)
  {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
    const page = await ctx.newPage();
    await page.goto(url(path.join(ROOT, 'novosti.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.locator('.news-item h3 a').first().focus();
    await page.locator('.news-list').scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(OUT, 'novosti-1440-fokus-redak.png') });
    await page.goto(url(path.join(ROOT, 'projekt.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.evaluate(() => document.getElementById('rezultati').scrollIntoView()); await page.waitForTimeout(200);
    await page.screenshot({ path: path.join(OUT, 'projekt-1440-ostvareno-ljepljivo.png') });
    await ctx.close();
  }
  {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, javaScriptEnabled: false });
    const page = await ctx.newPage();
    await page.goto(url(path.join(ROOT, 'projekti.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.screenshot({ path: path.join(OUT, 'projekti-390-bez-js.png') });
    await ctx.close();
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT, 'provjere-2a.json'), JSON.stringify({ report, errors }, null, 1));
  console.log(JSON.stringify({ report, errors }, null, 1));
})();
