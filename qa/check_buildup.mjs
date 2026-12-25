// Checks the build-up of diagrams with the voice: for every slide with a diagram in parts and a recording,
// reads the point in the narration (in percent) at which each part appears. Reports slides where the parts could not be placed
// from the words of the narration (they are then spread evenly), and slides where all parts appear in the last tenth.
// Usage (docs/ served on port 8765): node qa/check_buildup.mjs     Writes qa/buildup-check.md.
import { chromium } from 'playwright';
import fs from 'fs';
const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-background-networking', '--no-first-run'] });
const p = await b.newPage({ viewport: { width: 1200, height: 900 } }); const errs = []; p.on('pageerror', e => errs.push(String(e)));
await p.goto('http://localhost:8765/index.html'); await p.waitForSelector('.roles button');
await p.evaluate(() => localStorage.setItem('cbio-course-v1', JSON.stringify({ role: 'M', opts: { ba: true, pdi: true, cg: true, cbc: true }, name: 'T', lessons: {}, tests: {}, sup: {}, set: { subs: false } })));
const rows = []; let n = 0, late = 0, even = 0;
for (const f of fs.readdirSync('docs/content/en/lessons').sort()) {
  const L = JSON.parse(fs.readFileSync('docs/content/en/lessons/' + f, 'utf8')), main = L.slides.filter(s => s.sec !== 'faith');
  for (let i = 0; i < main.length; i++) { const t = main[i].visual && main[i].visual.type; if (!['steps', 'cascade', 'compare', 'bars', 'cycle', 'formula'].includes(t)) continue;
    await p.evaluate(r => { const s = JSON.parse(localStorage.getItem('cbio-course-v1')); s.role = r; localStorage.setItem('cbio-course-v1', JSON.stringify(s)); }, L.kind === 'chw' ? 'C' : 'M');
    await p.goto(`http://localhost:8765/index.html#/lesson/${L.id}/${i}`); await p.reload(); await p.waitForSelector('.vis');
    const at = await p.$eval('.vis', e => e.dataset.at || ''); if (!at) continue; n++; const v = at.split(' ').map(Number), steps = v.slice(1).map((x, k) => x - v[k]), isEven = v.length > 2 && steps.every(s => Math.abs(s - steps[0]) <= 1), isLate = v[0] >= 90;
    if (isEven) even++; if (isLate) late++; if (isEven || isLate) rows.push(`| ${L.id} ${main[i].id} | ${t} | ${at} | ${isLate ? 'all parts appear in the last tenth' : 'spread evenly'} |`); }
}
await b.close();
fs.writeFileSync('qa/buildup-check.md', ['# Build-up of diagrams with the voice', '', 'Run by `qa/check_buildup.mjs`.', '', `- Diagrams in parts, on slides with a recording: ${n}`, `- Parts spread evenly because the narration does not use their words: ${even}`, `- All parts appear in the last tenth of the narration: ${late}`, '', '| Slide | Kind | Each part appears at (percent of the narration) | Note |', '|---|---|---|---|'].concat(rows).join('\n') + '\n');
console.log(`${n} diagrams; ${even} spread evenly; ${late} late; page errors ${errs.length}`);
