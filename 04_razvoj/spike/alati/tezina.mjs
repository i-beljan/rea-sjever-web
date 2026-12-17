// Zbraja prenesene bajtove po vrsti resursa za zadane URL-ove (mobilni prikaz). Lokalno, laboratorijski.
import { createRequire } from 'node:module'; const require = createRequire(import.meta.url);
const pw = require('/opt/npm-tools/node_modules/playwright');
const b = await pw.chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox'] });
for (const url of process.argv.slice(2)) {
  const ctx = await b.newContext({ viewport: { width: 390, height: 844 }, isMobile: true });
  const p = await ctx.newPage(); const zbroj = {}; const broj = {};
  p.on('response', async (r) => { try { const t = r.request().resourceType(); const n = (await r.body()).length; zbroj[t] = (zbroj[t] || 0) + n; broj[t] = (broj[t] || 0) + 1; } catch {} });
  await p.goto(url, { waitUntil: 'networkidle' }); await p.waitForTimeout(800);
  const kb = Object.fromEntries(Object.entries(zbroj).map(([k, v]) => [k, `${broj[k]}× ${(v / 1024).toFixed(0)} kB`]));
  console.log(url, JSON.stringify(kb)); await ctx.close();
}
await b.close();
