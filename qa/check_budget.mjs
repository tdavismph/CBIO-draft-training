// Checks the budget slider exercises.
// 1. Compares docs/budget.js with the Budget Calculator itself for 300 random plans (the copy kept with the course at docs/tools/budget-calculator, or set CALC=/path/to/index.html).
// 2. For every budget exercise in the built lessons: the starting plan must not already pass, the model plan must pass,
//    and the exercise must not be solvable by one slider alone unless the source says so (a warning, not a failure).
// Usage: node qa/check_budget.mjs      Writes qa/budget-check.md. Exit code 1 on a failure.
import fs from 'fs';
import path from 'path';
import { createRequire } from 'module';
import { fileURLToPath } from 'url';
const require = createRequire(import.meta.url);
const ROOT = path.dirname(path.dirname(fileURLToPath(import.meta.url)));
const B = require(path.join(ROOT, 'docs/budget.js'));
const out = ['# Budget exercise check', '', 'Run by `qa/check_budget.mjs`.', '']; let fail = 0;
const calc = process.env.CALC || path.join(ROOT, 'docs/tools/budget-calculator/index.html');
if (fs.existsSync(calc)) {
  const { chromium } = await import('playwright');
  const b = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--disable-background-networking', '--no-first-run'] });
  const p = await b.newPage(); await p.goto('file://' + path.resolve(calc)); await p.waitForSelector('#shape');
  const rnd = (a, z, s) => a + Math.floor(Math.random() * ((z - a) / s + 1)) * s, plans = [{}];
  for (let i = 0; i < 300; i++) plans.push({ pop: rnd(5000, 60000, 1000), years: rnd(1, 7, 1), hhPerCHV: rnd(20, 300, 10), commPerCoord: rnd(2, 20, 1), womenPerCGV: rnd(5, 15, 1), cgvPerGroup: rnd(6, 16, 1), groupsPerProm: rnd(1, 9, 1), careGroups: rnd(0, 1, 1), kpc: rnd(0, 1, 1), ba: rnd(0, 1, 1), vitalEvents: rnd(0, 1, 1), vhc: rnd(0, 1, 1), cbc: rnd(0, 1, 1), homeVisits: rnd(0, 1, 1), meaningful: rnd(0, 1, 1), tba: rnd(0, 1, 1), dissem: rnd(0, 1, 1) });
  const theirs = await p.evaluate(plans => plans.map(set => { const keep = Object.assign({}, V); for (const [k, v] of Object.entries(set)) V['m_' + k] = v; const m = modelMCHN(), sub = m.lines.reduce((s, l) => s + l.total, 0); const sh = m.shape; Object.assign(V, keep); for (const k of Object.keys(V)) if (!(k in keep)) delete V[k]; return { total: sub * (1 + m.contPct / 100), chw: sh['Paid/stipended CHWs/CHVs'], coord: sh['Coordinators / field officers'], cgv: sh['Care Group Volunteers'] || '0' }; }), plans);
  await b.close();
  let worst = 0, bad = 0;
  plans.forEach((set, i) => { const m = B.model(set), d = Math.abs(m.total - theirs[i].total) / theirs[i].total; worst = Math.max(worst, d); const n = s => +String(s).replace(/,/g, ''); if (d > 1e-9 || n(theirs[i].chw) !== m.CHV || n(theirs[i].coord) !== m.coordinators || n(theirs[i].cgv) !== m.CGV) { bad++; if (bad < 4) console.log('DIFFERENT', JSON.stringify(set), m.total, theirs[i].total, m.CHV, theirs[i].chw); } });
  out.push(`- Plans compared with the Budget Calculator: ${plans.length}. Different: ${bad}. Largest difference in the total: ${(worst * 100).toFixed(6)} percent.`); if (bad) fail++;
  console.log(`calculator comparison: ${plans.length} plans, ${bad} different`);
} else { out.push('- No copy of the Budget Calculator on this machine, so the comparison was skipped.'); console.log('calculator comparison skipped'); }
// the exercises
// a.unit 'year' or 'total': the target is in dollars for one year or for the whole project. No unit: a number where the example project is 100.
const ok = (a, set) => { const m = B.model(set), idx = a.unit === 'year' ? m.total / m.years : a.unit === 'total' ? m.total : m.total / B.model({}).total * 100, broken = (a.limits || []).filter(l => !({ '<=': m[l.k] <= l.v + 1e-9, '>=': m[l.k] >= l.v - 1e-9, '=': Math.abs(m[l.k] - l.v) < 1e-9 })[l.op]); return { idx, pass: Math.abs(idx - a.target) <= a.tol + 1e-9 && !broken.length, broken }; };
let n = 0; const dir = path.join(ROOT, 'docs/content/en/lessons');
out.push('', '| Lesson | Target | Start | Model plan | One slider alone |', '|---|---|---|---|---|');
for (const f of fs.readdirSync(dir).sort()) {
  const L = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
  for (const s of L.slides) for (const a of (s.acts || [])) if (a.type === 'budget') {
    n++; const start = ok(a, a.start), model = ok(a, Object.assign({}, a.start, a.model)); const solo = [];
    for (const c of a.controls) { if (c.toggle) { const r = ok(a, Object.assign({}, a.start, { [c.k]: a.start[c.k] ? 0 : 1 })); if (r.pass) solo.push(c.k); } else for (let v = c.min; v <= c.max + 1e-9; v += c.step) { if (ok(a, Object.assign({}, a.start, { [c.k]: v })).pass) { solo.push(c.k + '=' + v); break; } } }
    const probs = []; if (start.pass) probs.push('the starting plan already passes'); if (!model.pass) probs.push('the model plan does not pass (cost ' + model.idx.toFixed(1) + ', broken: ' + model.broken.map(l => l.k).join(' ') + ')');
    for (const k of Object.keys(a.model)) if (!a.controls.find(c => c.k === k)) probs.push('the model plan changes ' + k + ', which has no control');
    if (probs.length) { fail++; console.log('PROBLEM', L.id, s.id, probs.join('; ')); }
    const sh = x => a.unit ? '$' + Math.round(x).toLocaleString('en-US') : x.toFixed(1), un = a.unit === 'year' ? ' a year' : a.unit === 'total' ? ' in all' : ' (example project = 100)';
    out.push(`| ${L.id} ${s.id} | ${sh(a.target)}${un}, within ${sh(a.tol)} | ${sh(start.idx)} | ${sh(model.idx)}${model.pass ? '' : ' FAILS'} | ${solo.join(', ') || 'none'} |`);
  }
}
out.push('', `Budget exercises: ${n}. Failures: ${fail}.`);
fs.writeFileSync(path.join(ROOT, 'qa/budget-check.md'), out.join('\n') + '\n');
console.log(`${n} budget exercises; ${fail} failures`); process.exit(fail ? 1 : 0);
