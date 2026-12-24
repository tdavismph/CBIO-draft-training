// Checks every fill-in-the-blank item in the built lessons and tests, using the player's own matching rule.
// - every accepted answer is accepted, also in capitals and with a full stop
// - the answer is not given away in the heading or in the sentence itself
// - no other blank's answer in the same lesson is accepted by mistake
// Usage (docs/ served on port 8765): node qa/check_blanks.mjs     Writes qa/blank-check.md. Exit code 1 on a problem.
import { chromium } from 'playwright';
import fs from 'fs';
const BASEURL = process.env.COURSE_URL || 'http://localhost:8765/';
const items = [];
for (const dir of ['lessons', 'tests']) for (const f of fs.readdirSync('docs/content/en/' + dir).sort()) { const L = JSON.parse(fs.readFileSync(`docs/content/en/${dir}/${f}`, 'utf8')); const acts = dir === 'lessons' ? L.slides.flatMap(s => (s.acts || []).map(a => [s.id, a])) : L.items.map(a => ['', a]); acts.forEach(([sid, a]) => { if (a.type === 'blank') a.fields.forEach(fl => items.push({ where: (L.id + ' ' + sid).trim(), lesson: L.id, q: a.q, pre: fl.pre, post: fl.post, ans: fl.ans })); }); }
const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-background-networking', '--no-first-run'] });
const p = await b.newPage(); await p.goto(BASEURL + 'index.html'); await p.waitForFunction(() => window.__cbioTest);
const probs = await p.evaluate(items => {
  const { blankOK, normAns } = window.__cbioTest, out = [];
  items.forEach(it => {
    it.ans.forEach(x => { if (!blankOK(x, it.ans) || !blankOK(' ' + x.toUpperCase() + '. ', it.ans)) out.push(it.where + ': the accepted answer "' + x + '" is not accepted'); });
    const k = normAns(it.ans[0]), hay = ' ' + normAns(it.q + ' ' + it.pre + ' ' + it.post) + ' ';
    if (k.length > 2 && hay.includes(' ' + k + ' ')) out.push(it.where + ': the answer "' + it.ans[0] + '" appears in the heading or the sentence');
    if (blankOK('', it.ans) || blankOK('x', it.ans)) out.push(it.where + ': an empty or one-letter answer is accepted');
    items.filter(o => o.lesson === it.lesson && o !== it && normAns(o.ans[0]) !== k && !it.ans.some(z => normAns(z) === normAns(o.ans[0]))).forEach(o => { if (blankOK(o.ans[0], it.ans)) out.push(it.where + ': "' + o.ans[0] + '" (the answer to another blank) is accepted for "' + it.ans[0] + '"'); });
  });
  return out;
}, items);
await b.close();
fs.writeFileSync('qa/blank-check.md', ['# Fill-in-the-blank check', '', 'Run by `qa/check_blanks.mjs`.', '', `- Blanks checked: ${items.length}`, `- Problems: ${probs.length}`, ''].concat(probs.map(x => '- ' + x)).join('\n') + '\n');
probs.forEach(x => console.log('PROBLEM', x)); console.log(`${items.length} blanks; ${probs.length} problems`); process.exit(probs.length ? 1 : 0);
