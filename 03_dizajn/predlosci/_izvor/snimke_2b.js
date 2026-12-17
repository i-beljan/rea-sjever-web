// Snimke i automatske provjere predložaka dijela 2b (T10–T17).
// NODE_PATH=/opt/npm-tools/node_modules node snimke_2b.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const ROOT = path.resolve(__dirname, '..');
const OUT = path.join(ROOT, 'snimke');
const url = (f, q = '') => 'file://' + path.join(ROOT, f + '.html') + q;
const PAGES = ['dokumenti', 'kontakt', 'alati', 'alat-pitai', 'javni-pozivi', 'pretraga', 'pretraga-prazno', '404', 'en-naslovnica', 'izjava-o-pristupacnosti'];

async function ready(page) { await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(250); }
async function checks(page, name, w) {
  return page.evaluate(([name, w]) => {
    const r = { page: name, width: w };
    r.h1 = document.querySelectorAll('h1').length;
    r.lang = document.documentElement.lang;
    r.overflowX = document.documentElement.scrollWidth > window.innerWidth;
    const small = [];
    document.querySelectorAll('a,button,input,select,summary,textarea').forEach(el => {
      const s = getComputedStyle(el);
      if (s.display === 'none' || s.visibility === 'hidden' || el.closest('[hidden]') || el.closest('.vh')) return;
      const b = el.getBoundingClientRect();
      if (!b.width || !b.height) return;
      const inline = s.display === 'inline' && el.tagName === 'A' && el.parentElement && /^(P|LI|SPAN|DD|TD|FIGCAPTION|CAPTION|B)$/.test(el.parentElement.tagName) && el.parentElement.textContent.trim().length > el.textContent.trim().length + 3;
      if (!inline && (b.height < 24 || b.width < 24)) small.push((el.textContent || el.getAttribute('aria-label') || el.id || el.tagName).trim().slice(0, 40) + ` (${Math.round(b.width)}×${Math.round(b.height)})`);
    });
    r.smallTargets = small;
    const btns = [...document.querySelectorAll('.btn:not(.btn--secondary):not(.btn--ghost-dark)')].filter(b => { const x = b.getBoundingClientRect(); return x.top < window.innerHeight && x.bottom > 0 && x.width && !b.closest('[hidden]'); });
    r.primaryOnFirstScreen = btns.length;
    r.h1Bottom = Math.round(document.querySelector('h1').getBoundingClientRect().bottom);
    r.height = document.documentElement.scrollHeight;
    return r;
  }, [name, w]);
}

(async () => {
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const report = [], errors = [];
  for (const [w, h, tag] of [[1440, 900, '1440'], [390, 844, '390']]) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    const page = await ctx.newPage();
    page.on('pageerror', e => errors.push(e.message));
    page.on('console', m => { if (m.type() === 'error') errors.push(m.text()); });
    for (const p of PAGES) {
      await page.goto(url(p), { waitUntil: 'networkidle' }); await ready(page);
      await page.screenshot({ path: path.join(OUT, `${p}-${tag}-prvi-ekran.png`) });
      await page.screenshot({ path: path.join(OUT, `${p}-${tag}-cijela.png`), fullPage: true });
      report.push(await checks(page, p, w));
    }
    await ctx.close();
  }
  { // 320 px: bočno pomicanje
    const ctx = await browser.newContext({ viewport: { width: 320, height: 640 } });
    const page = await ctx.newPage();
    for (const p of PAGES) {
      await page.goto(url(p), { waitUntil: 'networkidle' }); await ready(page);
      const o = await page.evaluate(() => {
        const out = [];
        document.querySelectorAll('body *').forEach(el => { const b = el.getBoundingClientRect(); if (b.right > window.innerWidth + 1 && b.width > 0 && !el.closest('.vh')) out.push(el.tagName + '.' + el.className); });
        return { overflow: document.documentElement.scrollWidth > window.innerWidth, culprits: out.slice(0, 5) };
      });
      report.push({ page: p, width: 320, ...o });
    }
    await ctx.close();
  }
  { // Stanja na 390
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
    const page = await ctx.newPage();
    page.on('pageerror', e => errors.push(e.message));
    await page.goto(url('kontakt'), { waitUntil: 'networkidle' }); await ready(page);
    await page.click('#upit button[type=submit]'); await page.waitForTimeout(200);
    await page.screenshot({ path: path.join(OUT, 'kontakt-390-obrazac-greske.png') });
    report.push({ page: 'kontakt-greske', focused: await page.evaluate(() => document.activeElement.className), errors: await page.evaluate(() => document.querySelectorAll('.field--error').length) });
    await page.fill('#k-ime', 'Ime Prezime'); await page.fill('#k-mail', 'ime@primjer.hr'); await page.fill('#k-poruka', 'Upit'); await page.selectOption('#k-usluga', 'isge');
    await page.click('#upit button[type=submit]'); await page.waitForTimeout(200);
    await page.screenshot({ path: path.join(OUT, 'kontakt-390-potvrda.png') });
    await page.goto(url('kontakt', '?usluga=pitai#upit'), { waitUntil: 'networkidle' }); await ready(page);
    await page.locator('#upit .field').first().scrollIntoViewIfNeeded();
    await page.screenshot({ path: path.join(OUT, 'kontakt-390-prepopunjeno-pitai.png') });
    report.push({ page: 'kontakt-prepopunjeno', value: await page.inputValue('#k-usluga') });
    await page.goto(url('alati'), { waitUntil: 'networkidle' }); await ready(page);
    await page.click('[data-ai-launch]'); await page.waitForTimeout(150);
    await page.locator('#gradani').screenshot({ path: path.join(OUT, 'alati-390-vireas-na-klik.png') });
    await ctx.close();
  }
  { // Stanja na 1440
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
    const page = await ctx.newPage();
    await page.goto(url('alat-pitai'), { waitUntil: 'networkidle' }); await ready(page);
    await page.evaluate(() => window.scrollTo(0, 1600)); await page.waitForTimeout(200);
    await page.screenshot({ path: path.join(OUT, 'alat-pitai-1440-ljepljivo-ukratko.png') });
    await page.goto(url('dokumenti'), { waitUntil: 'networkidle' }); await ready(page);
    await page.focus('#f-q'); for (let i = 0; i < 5; i++) await page.keyboard.press('Tab');
    await page.waitForTimeout(100);
    await page.screenshot({ path: path.join(OUT, 'dokumenti-1440-fokus-tablica.png') });
    await page.goto(url('pretraga'), { waitUntil: 'networkidle' }); await ready(page);
    await page.focus('a[href="usluga-ojn.html"].tlink, .rgroup a'); await page.keyboard.press('Tab'); await page.keyboard.press('Shift+Tab');
    await page.screenshot({ path: path.join(OUT, 'pretraga-1440-fokus-rezultat.png') });
    await page.goto(url('en-naslovnica', '?kolacici'), { waitUntil: 'networkidle' }); await ready(page);
    await page.screenshot({ path: path.join(OUT, 'en-naslovnica-1440-kolacici.png') });
    await ctx.close();
  }
  { // Bez JavaScripta
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, javaScriptEnabled: false });
    const page = await ctx.newPage();
    await page.goto(url('javni-pozivi'), { waitUntil: 'networkidle' }); await ready(page);
    await page.screenshot({ path: path.join(OUT, 'javni-pozivi-390-bez-js.png') });
    await ctx.close();
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT, 'provjere-2b.json'), JSON.stringify({ report, errors }, null, 1));
  console.log(JSON.stringify({ report, errors }));
})();
