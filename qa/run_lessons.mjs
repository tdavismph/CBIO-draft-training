// Loads lessons in headless Chrome and completes each one from start to finish as a learner would.
// Usage (from the repository root, with docs/ served on port 8765):
//   node qa/run_lessons.mjs m01-l1 m01-c1          complete the named lessons
//   node qa/run_lessons.mjs --all                  every built lesson
//   node qa/run_lessons.mjs --wrong m01-l1         also answer the first check wrongly, to test retries and the red reveal
//   MODE=paper node qa/run_lessons.mjs m07-c1      as a learner whose project uses paper (the default is the Register)
// Needs Playwright and Chrome. Results are printed and appended to qa/lesson-run-log.json.
import { chromium } from 'playwright';
import fs from 'fs';
const BASEURL = process.env.COURSE_URL || 'http://localhost:8765/', MODE = process.env.MODE === 'paper' ? 'paper' : 'register';
const args = process.argv.slice(2), wrong = args.includes('--wrong'), all = args.includes('--all');
const course = JSON.parse(fs.readFileSync('docs/content/en/course.json', 'utf8'));
let ids = args.filter(a => !a.startsWith('--'));
if (all) ids = course.modules.flatMap(m => m.lessons).filter(l => l.built).map(l => l.id).concat(course.values ? ['values'] : []);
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
for (const id of ids) {
  const L = JSON.parse(fs.readFileSync(`docs/content/en/lessons/${id}.json`, 'utf8')), acts = L.slides.flatMap(s => s.acts || []);
  const role = L.kind === 'chw' ? 'C' : (process.env.ROLE || 'M');
  const ctx = await browser.newContext({ viewport: L.kind === 'chw' ? { width: 390, height: 800 } : { width: 1200, height: 900 }, hasTouch: L.kind === 'chw' });
  const page = await ctx.newPage(), errs = [];
  page.on('console', m => { if (m.type() === 'error' && !/favicon|\.mp3|404/.test(m.text())) errs.push(m.text()); });
  page.on('pageerror', e => errs.push('PAGEERROR ' + e.message));
  await page.goto(BASEURL + 'index.html'); await page.waitForSelector('.roles button');
  await page.evaluate(([r, m]) => { localStorage.setItem('cbio-course-v1', JSON.stringify({ role: r, opts: { ba: true, pdi: true, cg: true, cbc: true }, name: 'Test Learner', lessons: {}, tests: {}, sup: {}, set: { subs: true, reg: m !== 'paper' } })); }, [role, MODE]);
  await page.goto(BASEURL + 'index.html#/lesson/' + id + '/0'); await page.reload(); await page.waitForSelector('#nx');
  const main = L.slides.filter(s => s.sec !== 'faith' && (!s.only || s.only === MODE)); let ok = true, note = '', firstCheck = true;
  for (let i = 0; i < main.length; i++) {
    const s = main[i]; await page.waitForFunction(t => document.querySelector('main h2') && document.querySelector('main h2').textContent === t, s.title, { timeout: 5000 }).catch(() => { ok = false; note += ` slide ${s.id} title not shown;`; });
    if (s.nar) { const sub = await page.$('#subs'); if (!sub) { ok = false; note += ` slide ${s.id} no subtitles;`; } }
    const boxes = await page.$$('#acts .act');
    for (const box of boxes) { const q = (await (await box.$('h3')).innerText()).trim(); const a = acts.find(x => x.q === q); if (!a) { ok = false; note += ` activity not found: ${q.slice(0, 40)};`; continue; } await answer(page, box, a, wrong && s.sec === 'check' && firstCheck); }
    if (s.sec === 'check' && boxes.length) {
      await page.waitForSelector('#again', { timeout: 5000 }).catch(() => { ok = false; note += ' check did not finish;'; });
      if (wrong && firstCheck) { firstCheck = false; const failShown = await page.$('.fb.fail'); if (!failShown) { ok = false; note += ' red reveal not shown after wrong answers;'; } await page.click('#again'); await page.waitForTimeout(100); for (const box of await page.$$('#acts .act')) { const q = (await (await box.$('h3')).innerText()).trim(); await answer(page, box, acts.find(x => x.q === q), false); } await page.waitForSelector('#again'); }
    }
    if (s.whatif) { for (const d of await page.$$('.whatif details summary')) await d.click(); }
    if (i === main.length - 1 && L.slides.some(x => x.sec === 'faith')) { await page.click('#fbtn'); if (!(await page.$('#fbody .subs'))) { ok = false; note += ' faith content not revealed;'; } }
    await page.click('#nx');
  }
  await page.waitForTimeout(150);
  const st = await page.evaluate(() => JSON.parse(localStorage.getItem('cbio-course-v1')));
  const rec = st.lessons[id] || {}; if (!rec.passed && !/^m20-/.test(id)) { ok = false; note += ` not marked passed (best ${rec.best});`; }
  if (errs.length) { ok = false; note += ' console: ' + errs.slice(0, 3).join(' | '); }
  log.push({ id: id + (MODE === 'paper' ? ' (paper)' : ''), ok, slides: main.length, activities: acts.length, best: rec.best ?? null, note: note.trim(), date: new Date().toISOString().slice(0, 10) });
  console.log((ok ? 'PASS ' : 'FAIL ') + id + (MODE === 'paper' ? ' (paper)' : '') + ` (${main.length} slides, ${acts.length} activities, check ${rec.best ?? '-'}%) ` + note);
  await ctx.close();
}
await browser.close();
let prev = []; try { prev = JSON.parse(fs.readFileSync('qa/lesson-run-log.json', 'utf8')); } catch (e) { }
prev = prev.filter(p => !log.some(l => l.id === p.id)).concat(log).sort((a, b) => a.id.localeCompare(b.id));
fs.writeFileSync('qa/lesson-run-log.json', JSON.stringify(prev, null, 1));
process.exit(log.every(l => l.ok) ? 0 : 1);
