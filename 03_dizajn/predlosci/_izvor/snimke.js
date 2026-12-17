// Snimke i automatske provjere predložaka F3.
// NODE_PATH=/opt/npm-tools/node_modules node snimke.js
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');
const ROOT = path.resolve(__dirname, '..');           // 03_dizajn/predlosci
const DS = path.resolve(ROOT, '..', 'design-system');
const OUT = path.join(ROOT, 'snimke');
const url = (f, q = '') => 'file://' + f + q;
const PAGES = ['naslovnica', 'usluga-ojn', 'publika-gradovi-i-opcine', 'publika-gradani', 'vodic'];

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
    await page.goto(url(path.join(DS, 'komponente.html')), { waitUntil: 'networkidle' });
    await ready(page);
    await page.screenshot({ path: path.join(OUT, `komponente-${tag}-cijela.png`), fullPage: true });
    report.push(await checks(page, 'komponente', w));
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
  // Stanja
  {
    const ctx = await browser.newContext({ viewport: { width: 1440, height: 900 } });
    const page = await ctx.newPage();
    await page.goto(url(path.join(ROOT, 'naslovnica.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.click('.nav__toggle'); await page.waitForTimeout(150);
    await page.screenshot({ path: path.join(OUT, 'naslovnica-1440-izbornik-usluge.png') });
    await page.keyboard.press('Escape');
    await page.goto(url(path.join(ROOT, 'naslovnica.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.keyboard.press('Tab');
    await page.screenshot({ path: path.join(OUT, 'naslovnica-1440-fokus-preskocna.png'), clip: { x: 0, y: 0, width: 1440, height: 200 } });
    for (let i = 0; i < 6; i++) await page.keyboard.press('Tab');
    await page.screenshot({ path: path.join(OUT, 'naslovnica-1440-fokus-izbornik.png'), clip: { x: 0, y: 0, width: 1440, height: 200 } });
    await page.selectOption('#jls', 'Legrad');
    await page.locator('.map').scrollIntoViewIfNeeded();
    await page.click('#case-btn'); await page.waitForTimeout(300);
    await page.locator('.map__fig').screenshot({ path: path.join(OUT, 'naslovnica-1440-karta-7-opcina.png') });
    await page.goto(url(path.join(ROOT, 'naslovnica.html'), '?kolacici'), { waitUntil: 'networkidle' }); await ready(page);
    await page.screenshot({ path: path.join(OUT, 'naslovnica-1440-kolacici.png') });
    await page.goto(url(path.join(ROOT, 'usluga-ojn.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.evaluate(() => window.scrollTo(0, 1500)); await page.waitForTimeout(200);
    await page.screenshot({ path: path.join(OUT, 'usluga-ojn-1440-ljepljivo-ukratko.png') });
    await ctx.close();
  }
  {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 } });
    const page = await ctx.newPage();
    await page.goto(url(path.join(ROOT, 'naslovnica.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.click('#mnav-btn'); await page.waitForTimeout(150);
    await page.screenshot({ path: path.join(OUT, 'naslovnica-390-izbornik-otvoren.png') });
    await page.goto(url(path.join(ROOT, 'usluga-ojn.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.click('#iskaz button[type=submit]'); await page.waitForTimeout(200);
    await page.screenshot({ path: path.join(OUT, 'usluga-ojn-390-obrazac-greske.png') });
    await page.goto(url(path.join(ROOT, 'publika-gradani.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.check('input[value="Varaždin"]'); await page.waitForTimeout(150);
    await page.screenshot({ path: path.join(OUT, 'publika-gradani-390-gdje-zivite-odabrano.png') });
    await page.check('input[value="drugo"]'); await page.waitForTimeout(150);
    await page.locator('.where').screenshot({ path: path.join(OUT, 'publika-gradani-390-drugo-mjesto.png') });
    await ctx.close();
  }
  // Bez JavaScripta (mobilni izbornik otvoren, filtri kao obrasci)
  {
    const ctx = await browser.newContext({ viewport: { width: 390, height: 844 }, javaScriptEnabled: false });
    const page = await ctx.newPage();
    await page.goto(url(path.join(ROOT, 'naslovnica.html')), { waitUntil: 'networkidle' }); await ready(page);
    await page.screenshot({ path: path.join(OUT, 'naslovnica-390-bez-js.png') });
    await ctx.close();
  }
  await browser.close();
  fs.writeFileSync(path.join(OUT, 'provjere.json'), JSON.stringify({ report, errors }, null, 1));
  console.log(JSON.stringify({ report, errors }, null, 1));
})();
