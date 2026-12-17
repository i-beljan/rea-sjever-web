// axe-core (WCAG 2.0/2.1/2.2 A i AA) na predlošcima dijela 2b, 1440 i 390 px.
// NODE_PATH=/tmp/a5/node_modules:/opt/npm-tools/node_modules node axe_2b.js
const { chromium } = require('playwright');
const path = require('path'); const fs = require('fs');
const axeSrc = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const ROOT = path.resolve(__dirname, '..');
const files = ['dokumenti', 'kontakt', 'alati', 'alat-pitai', 'javni-pozivi', 'pretraga', 'pretraga-prazno', '404', 'en-naslovnica', 'izjava-o-pristupacnosti'].map(f => path.join(ROOT, f + '.html'));
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
  const out = [];
  for (const w of [1440, 390]) {
    const p = await b.newPage({ viewport: { width: w, height: 900 } });
    for (const f of files) {
      await p.goto('file://' + f, { waitUntil: 'networkidle' });
      await p.evaluate(() => document.fonts.ready);
      await p.addScriptTag({ content: axeSrc });
      const r = await p.evaluate(async () => {
        const res = await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } });
        return { v: res.violations.map(v => ({ id: v.id, impact: v.impact, n: v.nodes.length, t: v.nodes.slice(0, 3).map(n => n.target.join(' ')) })), inc: res.incomplete.map(v => v.id) };
      });
      out.push({ file: path.basename(f), w, violations: r.v, incomplete: r.inc });
    }
    await p.close();
  }
  await b.close();
  fs.writeFileSync(path.join(ROOT, 'snimke', 'axe-2b.json'), JSON.stringify(out, null, 1));
  out.forEach(o => console.log(o.file, o.w, 'kršenja:', o.violations.length, JSON.stringify(o.violations), 'nepotpuno:', o.incomplete.join(',')));
})();
