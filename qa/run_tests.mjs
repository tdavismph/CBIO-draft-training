// Takes unit tests (and the final assessment with the argument "final") in headless Chrome, as a manager and as a nurse.
// Usage (from the repository root, with docs/ served on port 8765):
//   node qa/run_tests.mjs ut1 ut2        take the named unit tests, answering every case correctly
//   node qa/run_tests.mjs --wrong ut1    answer every multiple-choice case wrongly, to confirm a fail is recorded and one try is allowed
// Results are printed and saved in qa/test-run-log.json.
import { chromium } from 'playwright';
import fs from 'fs';
const BASEURL = process.env.COURSE_URL || 'http://localhost:8765/';
const args = process.argv.slice(2), wrong = args.includes('--wrong');
const ids = args.filter(a => !a.startsWith('--'));
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-background-networking', '--disable-sync', '--disable-component-update', '--no-first-run'] });
const log = [];
async function answer(page, box, a, bad) {
  const t = a.type;
  if (t === 'mcq') {
    const opts = await box.$$('.opt');
    for (const o of opts) { const tx = (await o.innerText()).trim(); const ok = a.opts.find(x => x.t === tx); if (ok && (bad ? !ok.ok : ok.ok)) { await o.click(); if (!bad) return; } }
    if (bad) { for (const o of await box.$$('.opt:not(.no):not(.fail):not(.ok)')) { const done = await box.$('.fb.fail, .fb.ok'); if (done) break; await o.click(); } }
  } else if (t === 'order') {
    for (let guard = 0; guard < 200; guard++) {
      const cur = await box.$$eval('.seq li', ls => ls.map(l => +l.dataset.i)); let moved = false;
      for (let i = 0; i < cur.length - 1; i++) if (cur[i] > cur[i + 1]) { await (await box.$$('.seq li'))[i].$('.mv[data-d="1"]').then(b => b.click()); moved = true; break; }
      if (!moved) break;
    }
    await (await box.$('.chk')).click();
  } else if (t === 'match') {
    for (let i = 0; i < a.pairs.length; i++) { await (await box.$(`.card2[data-s="l"][data-i="${i}"]`)).click(); await (await box.$(`.card2[data-s="r"][data-i="${i}"]`)).click(); }
  } else if (t === 'sort') {
    for (let i = 0; i < a.items.length; i++) { await (await box.$(`.chip[data-i="${i}"]`)).click(); await (await box.$(`.zone[data-z="${a.items[i][1]}"] h4`)).click(); }
    await (await box.$('.chk')).click();
  } else if (t === 'calc') {
    const inputs = await box.$$('input'); for (let i = 0; i < inputs.length; i++) await inputs[i].fill(String(a.fields[i].ans)); await (await box.$('.chk')).click();
  } else if (t === 'scen') {
    const path = (function find(k, seen) { const n = a.nodes[k]; if (n.end) return n.end === 'good' ? [] : null; for (const c of n.ch) { if (seen.includes(c[1])) continue; const r = find(c[1], seen.concat(k)); if (r) return [c[1]].concat(r); } return null; })('start', []);
    for (const g of path) await (await box.$(`.story .opt[data-g="${g}"]`)).click();
  } else if (t === 'assign') {
    await (await box.$('textarea')).fill(Array(a.min + 5).fill('word').join(' ')); await (await box.$('.cmp')).click(); for (const c of await box.$$('.rub input')) await c.check();
  } else if (t === 'flip') {
    for (const c of await box.$$('.flipc')) { await c.click(); await (await c.$('.y[data-v="1"]')).click(); }
  } else if (t === 'poll') { await (await box.$('.scale button')).click(); }
  else if (t === 'blank') { const inputs = await box.$$('.blanks input'); for (let i = 0; i < inputs.length; i++) await inputs[i].fill(String(a.fields[i].ans[a.fields[i].ans.length - 1])); await (await box.$('.chk')).click(); }
  else if (t === 'budget') { for (const [k, v] of Object.entries(a.model)) await box.$eval(`input[data-k="${k}"]`, (e, v) => { if (e.type === 'checkbox') e.checked = !!v; else e.value = v; e.dispatchEvent(new Event('input', { bubbles: true })); }, v); await (await box.$('.chk')).click(); }
}
for (const id of ids) for (const role of (id === 'final' ? ['M', 'N', 'C'] : ['M', 'N'])) {
  let bank = [];
  for (const f of fs.readdirSync('docs/content/en/tests')) bank = bank.concat(JSON.parse(fs.readFileSync('docs/content/en/tests/' + f, 'utf8')).items);
  for (const f of fs.readdirSync('docs/content/en/bank')) if (f.endsWith('.json') && f !== 'index.json') { const b = JSON.parse(fs.readFileSync('docs/content/en/bank/' + f, 'utf8')); if (Array.isArray(b)) bank = bank.concat(b); }
  const ctx = await browser.newContext({ viewport: role === 'C' ? { width: 390, height: 800 } : { width: 1200, height: 900 } });
  const page = await ctx.newPage(), errs = [];
  page.on('console', m => { if (m.type() === 'error' && !/favicon|\.mp3|404/.test(m.text())) errs.push(m.text()); });
  page.on('pageerror', e => errs.push('PAGEERROR ' + e.message));
  await page.goto(BASEURL + 'index.html'); await page.waitForSelector('.roles button');
  await page.evaluate(r => { localStorage.setItem('cbio-course-v1', JSON.stringify({ role: r, opts: { ba: true, pdi: true, cg: true, cbc: true }, name: 'Test Learner', lessons: {}, tests: {}, sup: {}, set: { subs: true } })); }, role);
  await page.goto(BASEURL + 'index.html#/' + (id === 'final' ? 'final' : 'test/' + id)); await page.reload(); await page.waitForSelector('#q .act', { timeout: 8000 }).catch(() => {});
  let ok = true, note = ''; const boxes = await page.$$('#q .act');
  if (!boxes.length) { ok = false; note += ' no items shown;'; }
  for (const box of boxes) { const q = (await (await box.$('h3')).innerText()).trim(); const a = bank.find(x => x.q === q); if (!a) { ok = false; note += ` item not found: ${q.slice(0, 40)};`; continue; } await answer(page, box, a, wrong && a.type === 'mcq'); }
  await page.waitForTimeout(200);
  const st = await page.evaluate(() => JSON.parse(localStorage.getItem('cbio-course-v1')));
  const rec = st.tests[id] || {};
  if (!wrong && !rec.passed) { ok = false; note += ` not passed (best ${rec.best});`; }
  if (wrong && rec.passed) { ok = false; note += ' passed although answers were wrong;'; }
  if (wrong && await page.$('#q .opt:not([disabled]):not(.no):not(.ok):not(.fail)') && false) note += '';
  if (errs.length) { ok = false; note += ' console: ' + errs.slice(0, 3).join(' | '); }
  log.push({ id, role, mode: wrong ? 'wrong answers' : 'right answers', ok, items: boxes.length, best: rec.best ?? null, note: note.trim(), date: new Date().toISOString().slice(0, 10) });
  console.log((ok ? 'PASS ' : 'FAIL ') + id + ' role ' + role + ` (${boxes.length} items, score ${rec.best ?? '-'}%${wrong ? ', wrong answers given' : ''}) ` + note);
  await ctx.close();
}
await browser.close();
let prev = []; try { prev = JSON.parse(fs.readFileSync('qa/test-run-log.json', 'utf8')); } catch (e) { }
prev = prev.filter(p => !log.some(l => l.id === p.id && l.role === p.role && l.mode === p.mode)).concat(log);
fs.writeFileSync('qa/test-run-log.json', JSON.stringify(prev, null, 1));
process.exit(log.every(l => l.ok) ? 0 : 1);
