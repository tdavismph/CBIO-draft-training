// CHW lessons: every question must be introduced by the voice.
// For each slide with more than one question this opens the slide as a CHW, answers the first question, and checks that
//   - the second question's own recording exists and starts to play by itself,
//   - the answers of the second question are on screen in the order the narration reads them,
//   - the Listen button on the second question plays the same recording.
// Usage (from the repository root, with docs/ served on port 8765):  qa/serve.sh node qa/check_qnarr.mjs
// Needs Playwright and Chrome. Writes qa/qnarr-check.md.
import { chromium } from 'playwright';
import fs from 'fs';
const BASEURL = process.env.COURSE_URL || 'http://localhost:8765/';
const course = JSON.parse(fs.readFileSync('docs/content/en/course.json', 'utf8'));
const ids = course.modules.flatMap(m => m.lessons).filter(l => l.built && l.kind === 'chw').map(l => l.id);
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--disable-background-networking', '--no-first-run'] });
const flat = t => t.toLowerCase().replace(/[^a-z0-9]+/g, ' ').trim();
const rows = []; let fails = 0, checked = 0;
for (const id of ids) {
  const L = JSON.parse(fs.readFileSync(`docs/content/en/lessons/${id}.json`, 'utf8'));
  // a lesson with slides for one kind of project only is checked as each kind of learner sees it
  for (const mode of (L.slides.some(s => s.only) ? ['register', 'paper'] : ['register'])) {
  const main = L.slides.filter(s => s.sec !== 'faith' && (!s.only || s.only === mode));
  for (let i = 0; i < main.length; i++) {
    if (mode === 'paper' && !main[i].only) continue;   // already checked as a Register learner
    const s = main[i]; if (s.sec === 'check' || (s.acts || []).length < 2) continue;
    for (let k = 1; k < s.acts.length; k++) {
      checked++; const a = s.acts[k], file = `audio/en/${id}/${s.id}-q${k + 1}.mp3`, probs = [];
      if (!a.nar) probs.push('no narration of its own');
      if (!fs.existsSync('docs/' + file)) probs.push('no recording ' + file);
      const ctx = await browser.newContext({ viewport: { width: 390, height: 800 }, hasTouch: true }), page = await ctx.newPage();
      await page.addInitScript(() => { window.__played = []; const p = HTMLMediaElement.prototype.play; HTMLMediaElement.prototype.play = function () { window.__played.push(this.src); return p.call(this); }; });
      await page.goto(BASEURL + 'index.html'); await page.waitForSelector('.roles button');
      await page.evaluate(m => localStorage.setItem('cbio-course-v1', JSON.stringify({ role: 'C', opts: {}, name: 'Test Learner', lessons: {}, tests: {}, sup: {}, set: { subs: true, reg: m !== 'paper' } })), mode);
      await page.goto(BASEURL + 'index.html#/lesson/' + id + '/' + i); await page.reload(); await page.waitForSelector('#acts .act');
      const boxes = await page.$$('#acts .act');
      // the order on screen must be the order the narration reads
      const shown = await boxes[k].$$eval('.opt span', els => els.map(e => e.textContent.trim()));
      const segs = flat(a.nar || '').split(/\bthe (?:first|second|third|fourth|fifth) answer is\b/).slice(1).map(x => x.trim());
      if (segs.length !== shown.length || shown.some((t, n) => flat(t) !== segs[n])) probs.push('answers on screen are not in the order, or not in the words, that the narration reads');
      // answer the questions before it; its recording must then start by itself
      for (let j = 0; j < k; j++) { const right = s.acts[j].opts.find(o => o.ok).t; for (const o of await boxes[j].$$('.opt')) if ((await o.innerText()).trim() === right) { await o.click(); break; } }
      const auto = await page.waitForFunction(f => window.__played.some(u => u.endsWith(f)), file, { timeout: 6000 }).then(() => true).catch(() => false);
      if (!auto) probs.push('its recording did not start when the question before it was finished');
      await page.evaluate(() => { window.__played = []; });
      await (await boxes[k].$('.spk')).click();
      const listen = await page.waitForFunction(f => window.__played.some(u => u.endsWith(f)), file, { timeout: 3000 }).then(() => true).catch(() => false);
      if (!listen) probs.push('Listen did not play its recording');
      await ctx.close();
      if (probs.length) fails++;
      rows.push(`| ${id} | ${s.id} | ${k + 1} | ${a.q} | ${probs.length ? 'FAIL: ' + probs.join('; ') : 'pass'} |`);
      console.log((probs.length ? 'FAIL ' : 'PASS ') + id + ' ' + s.id + ' question ' + (k + 1) + (probs.length ? ': ' + probs.join('; ') : ''));
    }
  }
  }
}
await browser.close();
fs.writeFileSync('qa/qnarr-check.md', ['# Narration of every question in the CHW lessons', '', 'Run by `qa/check_qnarr.mjs` in headless Chrome. It answers the first question on each slide that has more than one, and checks that the next question\'s own recording exists and starts by itself, that its answers are on screen in the order and the words the narration reads, and that Listen plays the same recording. It does not listen to the sound.', '', `Questions after the first on a slide: ${checked}. Failed: ${fails}.`, '', '| Lesson | Slide | Question | Text | Result |', '|---|---|---|---|---|', ...rows, ''].join('\n'));
console.log(`${checked} questions checked; ${fails} failed`);
process.exit(fails ? 1 : 0);
