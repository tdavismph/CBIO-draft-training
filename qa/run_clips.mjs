// Opens each built site-visit clip in headless Chrome and checks that the video loads, subtitles are present and each question stop appears.
// Usage (docs/ served on port 8765): node qa/run_clips.mjs
import { chromium } from 'playwright';
import fs from 'fs';
const BASEURL = process.env.COURSE_URL || 'http://localhost:8765/';
const course = JSON.parse(fs.readFileSync('docs/content/en/course.json', 'utf8'));
const browser = await chromium.launch({ executablePath: process.env.CHROME || '/usr/bin/google-chrome', args: ['--no-sandbox', '--autoplay-policy=no-user-gesture-required', '--disable-background-networking', '--disable-sync', '--no-first-run'] });
let bad = 0;
for (const c of (course.clips || []).filter(c => c.built)) {
  const ctx = await browser.newContext({ viewport: { width: 1200, height: 900 } }); const page = await ctx.newPage(); const errs = [];
  page.on('pageerror', e => errs.push(e.message));
  await page.goto(BASEURL + 'index.html'); await page.waitForSelector('.roles button');
  await page.evaluate(() => localStorage.setItem('cbio-course-v1', JSON.stringify({ role: 'M', opts: { cg: true, cbc: true }, name: 'Test', lessons: {}, tests: {}, sup: {}, set: { subs: true } })));
  await page.goto(BASEURL + 'index.html#/clips/' + c.id); await page.reload(); await page.waitForSelector('#cv');
  const dur = await page.evaluate(() => new Promise(r => { const v = document.querySelector('#cv'); if (v.readyState >= 1) r(v.duration); else { v.onloadedmetadata = () => r(v.duration); v.onerror = () => r(-1); setTimeout(() => r(-2), 8000); } }));
  let stopsSeen = 0;
  for (const st of c.stops || []) {
    // the test server cannot seek in a video, so the playing position is set directly for the check
    await page.evaluate(t => { const v = document.querySelector('#cv'); v.muted = true; Object.defineProperty(v, 'currentTime', { get: () => t + 0.2, set: () => { }, configurable: true }); v.dispatchEvent(new Event('timeupdate')); }, st.t);
    await page.waitForTimeout(300);
    const box = await page.$('#cq .act'); if (!box) continue; stopsSeen++;
    const good = st.q.opts.find(o => o.ok).t;
    for (const o of await box.$$('.opt')) { if ((await o.innerText()).trim() === good) { await o.click(); break; } }
    await page.waitForTimeout(1100);
    await page.evaluate(() => { const q = document.querySelector('#cq'); if (q) q.innerHTML = ''; });
  }
  const ok = dur > 60 && (c.subs || []).length > 10 && stopsSeen === (c.stops || []).length && !errs.length; if (!ok) bad++;
  console.log((ok ? 'PASS ' : 'FAIL ') + c.id + ` (${Math.round(dur)} s, ${(c.subs || []).length} subtitle lines, ${stopsSeen} of ${(c.stops || []).length} question stops shown) ` + errs.join(' | '));
  await ctx.close();
}
await browser.close(); process.exit(bad ? 1 : 0);
