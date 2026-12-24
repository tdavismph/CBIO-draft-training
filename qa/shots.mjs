// Takes screenshots of chosen views for a visual check. Usage: node qa/shots.mjs <outdir> <role> <hash> [width] ...
import { chromium } from 'playwright';
const [out, ...rest] = process.argv.slice(2);
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-background-networking', '--disable-sync', '--disable-component-update', '--no-first-run'] });
for (let i = 0; i < rest.length; i += 3) {
  const role = rest[i], hash = rest[i + 1], w = +rest[i + 2];
  const ctx = await b.newContext({ viewport: { width: w, height: w < 500 ? 800 : 900 } }); const p = await ctx.newPage();
  await p.goto('http://localhost:8765/index.html');
  if (role !== '-') await p.evaluate(r => localStorage.setItem('cbio-course-v1', JSON.stringify({ role: r, opts: { cg: true, cbc: true, ba: true, pdi: true }, name: 'Test', lessons: {}, tests: {}, sup: {}, set: { subs: true } })), role);
  await p.goto('http://localhost:8765/index.html' + hash); await p.reload(); await p.waitForTimeout(500);
  await p.screenshot({ path: `${out}/shot${i / 3}.png`, fullPage: true }); await ctx.close();
}
await b.close();
