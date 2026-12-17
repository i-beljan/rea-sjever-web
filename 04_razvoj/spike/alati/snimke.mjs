// Snimke zaslona za kratku provjeru spikea. Upotreba:
//   node alati/snimke.mjs <izlazna-mapa> <naziv>=<url>[@mobilno|@desktop] ... [--kolacici=datoteka.json]
import { createRequire } from 'node:module';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { pw = require('/opt/npm-tools/node_modules/playwright'); }
const args = process.argv.slice(2);
const izlaz = args.shift();
const kol = args.find(a => a.startsWith('--kolacici='));
const browser = await pw.chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
for (const a of args.filter(a => !a.startsWith('--'))) {
  const [naziv, ostatak] = a.split(/=(.*)/s);
  const [url, profil = 'desktop'] = ostatak.split('@');
  const ctx = await browser.newContext(profil === 'mobilno'
    ? { viewport: { width: 390, height: 844 }, deviceScaleFactor: 1, isMobile: true, hasTouch: true }
    : { viewport: { width: 1366, height: 900 } });
  if (kol) ctx.addCookies(JSON.parse((await import('node:fs')).readFileSync(kol.split('=')[1], 'utf8')));
  const p = await ctx.newPage();
  const greske = []; p.on('console', m => m.type() === 'error' && greske.push(m.text()));
  await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 });
  await p.waitForTimeout(1500);
  await p.screenshot({ path: `${izlaz}/${naziv}.png`, fullPage: false });
  console.log(`${naziv}: ${await p.title()} | konzola-greške: ${greske.length}${greske.length ? ' – ' + greske.slice(0, 2).join(' | ') : ''}`);
  await ctx.close();
}
await browser.close();
