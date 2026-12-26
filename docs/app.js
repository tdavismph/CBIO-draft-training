/* CBIO+ course player. Static, no build step, no data sent anywhere.
   All text comes from content/<lang>/ (course.json holds the interface strings). */
(() => {
'use strict';
const LANG = 'en', BASE = 'content/' + LANG + '/', KEY = 'cbio-course-v1', PASS = 80;
const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const esc = s => String(s == null ? '' : s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const el = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
const shuffle = a => { const b = a.slice(); for (let i = b.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [b[i], b[j]] = [b[j], b[i]]; } return b; };
let C = null, UI = {}, ST = load();
const T = (k, ...a) => { let s = UI[k] == null ? k : UI[k]; a.forEach((v, i) => { s = s.split('{' + i + '}').join(v); }); return s; };
function load() { try { return Object.assign({ role: null, opts: {}, name: '', lessons: {}, tests: {}, sup: {}, set: { subs: true } }, JSON.parse(localStorage.getItem(KEY) || '{}')); } catch (e) { return { role: null, opts: {}, name: '', lessons: {}, tests: {}, sup: {}, set: { subs: true } }; } }
function save() { try { localStorage.setItem(KEY, JSON.stringify(ST)); } catch (e) { } }
const cache = {};
async function getJSON(p) { if (cache[p]) return cache[p]; const r = await fetch(BASE + p); if (!r.ok) throw new Error(p); return (cache[p] = await r.json()); }
const LS = id => (ST.lessons[id] = ST.lessons[id] || { slide: 0, pts: {} });

/* ---------- course structure for the chosen role ---------- */
const modVisible = m => m.n > 0 && m.paths.includes(ST.role) && (!m.opt || ST.opts[m.opt]);
const lessonsOf = m => m.lessons.filter(l => l.paths.includes(ST.role));
const myModules = () => C.modules.filter(modVisible).filter(m => lessonsOf(m).length);
const allMyLessons = () => myModules().flatMap(m => lessonsOf(m).map(l => Object.assign({ mod: m }, l)));
const passed = id => !!(ST.lessons[id] && ST.lessons[id].passed);
function nextLesson(id) { const a = allMyLessons(), i = a.findIndex(l => l.id === id); return i >= 0 && a[i + 1] ? a[i + 1] : null; }
function myTests() { if (ST.role === 'C') return []; return Object.keys(C.tests).filter(t => C.tests[t].modules.some(n => myModules().some(m => m.n === n))); }

/* ---------- pictures: simple drawings only, no photographs ---------- */
const SK = ['#8a5a3b', '#6b4226', '#a06a45', '#5a3820'], WR = ['#c43d6b', '#e8a33d', '#2f8f3a', '#7a3fb0', '#1f8fa3', '#d6453d'];
const per = (x, y, s, shirt, skin, wrap, seated) => { const hy = seated ? -46 : -58; return `<g transform="translate(${x} ${y}) scale(${s})"><ellipse cx="0" cy="${seated ? 4 : 28}" rx="${seated ? 24 : 16}" ry="4" fill="rgba(0,0,0,.15)"/>${seated ? `<path d="M-24 4 q2 -14 24 -14 q22 0 24 14z" fill="${shirt}" opacity=".75"/><path d="M-16 0 q0 -36 16 -36 q16 0 16 36z" fill="${shirt}"/>` : `<rect x="-10" y="-2" width="8" height="28" rx="3" fill="${skin}"/><rect x="2" y="-2" width="8" height="28" rx="3" fill="${skin}"/><path d="M-17 2 l5 -46 q12 -8 24 0 l5 46z" fill="${shirt}"/>`}<rect x="-4" y="${hy + 8}" width="8" height="8" fill="${skin}"/><circle cx="0" cy="${hy}" r="12" fill="${skin}"/>${wrap ? `<path d="M-13 ${hy - 2} q1 -16 13 -16 q12 0 13 16 q-13 -7 -26 0z" fill="${wrap}"/>` : `<path d="M-12 ${hy - 3} q2 -12 12 -12 q10 0 12 12 q-12 -5 -24 0z" fill="#2a1a10"/>`}</g>`; };
const house = (x, y, s, w = '#f3e1c0', r = '#b5532f') => `<g transform="translate(${x} ${y}) scale(${s})"><rect x="-34" y="-46" width="68" height="46" fill="${w}"/><path d="M-42 -44 L0 -78 L42 -44z" fill="${r}"/><rect x="-8" y="-28" width="16" height="28" fill="#5a3a22"/><rect x="14" y="-36" width="12" height="10" fill="#f6e2a8"/></g>`;
const tree = (x, y, s) => `<g transform="translate(${x} ${y}) scale(${s})"><path d="M-8 0 L-5 -70 L5 -70 L8 0z" fill="#6b4a2b"/><circle cx="-26" cy="-84" r="34" fill="#2f7d3a"/><circle cx="22" cy="-92" r="40" fill="#3b9147"/><circle cx="0" cy="-122" r="32" fill="#46a352"/></g>`;
const sky = '<rect width="400" height="260" fill="#fbe7c1"/><rect y="170" width="400" height="90" fill="#d9b77a"/>';
const ICONS = {
  house: house(100, 150, 1.6),
  houses: house(55, 150, .95) + house(105, 120, .8, '#e9c9a0', '#7a4b2a') + house(150, 152, .95, '#f7efe0', '#8f3b2b'),
  person: per(100, 150, 1.7, '#1f3a93', SK[0], '#1f3a93'),
  guide: per(100, 150, 1.7, '#1f3a93', SK[2], null) + '<path d="M150 60 h30 v26 h-18 l-8 10 v-10 h-4z" fill="#fff" stroke="#1f3a93" stroke-width="3"/>',
  chw: per(100, 150, 1.7, '#2f8f3a', SK[2], '#e8a33d') + '<rect x="128" y="96" width="34" height="44" rx="4" fill="#fff" stroke="#1f3a93" stroke-width="3"/><path d="M135 108h20M135 118h20M135 128h12" stroke="#1f3a93" stroke-width="3"/>',
  volunteer: per(100, 150, 1.7, '#c43d6b', SK[1], '#7a3fb0'),
  mother: per(92, 150, 1.7, '#c43d6b', SK[1], '#e8a33d') + '<ellipse cx="118" cy="104" rx="20" ry="12" fill="#f3e1c0"/><circle cx="134" cy="98" r="9" fill="' + SK[2] + '"/>',
  baby: '<ellipse cx="100" cy="120" rx="52" ry="30" fill="#f3e1c0"/><circle cx="142" cy="96" r="24" fill="' + SK[2] + '"/><circle cx="150" cy="92" r="3" fill="#2a1a10"/><path d="M146 104 q6 4 10 -2" stroke="#2a1a10" stroke-width="2" fill="none"/>',
  pregnant: per(100, 150, 1.7, '#7a3fb0', SK[1], '#e8a33d') + '<circle cx="112" cy="112" r="18" fill="#7a3fb0"/>',
  group: [0, 1, 2, 3, 4].map(i => per(40 + i * 30, 150 + (i % 2) * 8, 1, WR[i], SK[i % 4], WR[(i + 2) % 6], 1)).join(''),
  family: per(70, 150, 1.4, '#1f8fa3', SK[0], null) + per(112, 150, 1.4, '#c43d6b', SK[1], '#e8a33d') + per(146, 156, .9, '#e8a33d', SK[2], null),
  leader: per(100, 150, 1.7, '#7a4b2a', SK[3], null) + '<path d="M78 32 l8 -14 l8 10 l6 -14 l6 14 l8 -10 l8 14z" fill="#e8a33d"/>',
  nurse: per(100, 150, 1.7, '#fff', SK[2], '#fff') + '<path d="M94 78h12M100 72v12" stroke="#c0362c" stroke-width="4"/>',
  clinic: '<rect x="40" y="70" width="120" height="90" fill="#fff" stroke="#1f3a93" stroke-width="4"/><path d="M30 72 L100 30 L170 72z" fill="#1f3a93"/><path d="M88 100h24M100 88v24" stroke="#c0362c" stroke-width="8"/><rect x="88" y="124" width="24" height="36" fill="#5a3a22"/>',
  map: '<path d="M30 50 l46 -16 l48 16 l46 -16 v110 l-46 16 l-48 -16 l-46 16z" fill="#e3f4e6" stroke="#22803a" stroke-width="4"/><path d="M76 34v110M124 50v110" stroke="#22803a" stroke-width="2"/><path d="M100 72 a14 14 0 1 1 .1 0 M100 100 l-10 -18 h20z" fill="#c0362c"/>',
  clipboard: '<rect x="50" y="36" width="100" height="130" rx="8" fill="#fff" stroke="#1f3a93" stroke-width="4"/><rect x="78" y="26" width="44" height="22" rx="6" fill="#1f3a93"/><path d="M66 74h68M66 96h68M66 118h68M66 140h40" stroke="#4d577a" stroke-width="5"/>',
  register: '<rect x="62" y="20" width="76" height="150" rx="12" fill="#141b33"/><rect x="68" y="34" width="64" height="116" rx="4" fill="#fff"/><rect x="68" y="34" width="64" height="18" fill="#1f3a93"/><g fill="#2f8f3a"><rect x="74" y="62" width="12" height="12" rx="3"/><rect x="74" y="84" width="12" height="12" rx="3"/><rect x="74" y="106" width="12" height="12" rx="3"/></g><path d="M92 68h32M92 90h32M92 112h32" stroke="#4d577a" stroke-width="4"/>',
  phone: '<rect x="62" y="20" width="76" height="150" rx="12" fill="#141b33"/><rect x="68" y="34" width="64" height="116" rx="4" fill="#e4eafb"/><circle cx="100" cy="160" r="5" fill="#fff"/>',
  calendar: '<rect x="40" y="44" width="120" height="110" rx="8" fill="#fff" stroke="#1f3a93" stroke-width="4"/><rect x="40" y="44" width="120" height="28" rx="8" fill="#1f3a93"/><g fill="#22803a"><circle cx="66" cy="94" r="7"/><circle cx="100" cy="94" r="7"/><circle cx="134" cy="94" r="7"/><circle cx="66" cy="126" r="7"/></g><circle cx="100" cy="126" r="7" fill="#b45309"/>',
  chart: '<path d="M40 30v130h130" stroke="#141b33" stroke-width="4" fill="none"/><rect x="58" y="100" width="22" height="60" fill="#1f3a93"/><rect x="92" y="70" width="22" height="90" fill="#5b7be0"/><rect x="126" y="120" width="22" height="40" fill="#22803a"/>',
  down: '<path d="M40 30v130h130" stroke="#141b33" stroke-width="4" fill="none"/><path d="M52 52 L90 84 L120 104 L160 140" stroke="#22803a" stroke-width="7" fill="none"/><path d="M160 140 l-18 -4 l10 -12z" fill="#22803a"/>',
  check: '<circle cx="100" cy="100" r="70" fill="#e3f4e6" stroke="#22803a" stroke-width="6"/><path d="M66 102 l24 24 l46 -54" stroke="#22803a" stroke-width="14" fill="none" stroke-linecap="round"/>',
  cross: '<circle cx="100" cy="100" r="70" fill="#fbe9e7" stroke="#c0362c" stroke-width="6"/><path d="M70 70 l60 60 M130 70 l-60 60" stroke="#c0362c" stroke-width="14" stroke-linecap="round"/>',
  warning: '<path d="M100 26 L176 160 H24z" fill="#fdf0dc" stroke="#b45309" stroke-width="6"/><path d="M100 70v46" stroke="#b45309" stroke-width="12" stroke-linecap="round"/><circle cx="100" cy="138" r="8" fill="#b45309"/>',
  heart: '<path d="M100 160 l-54 -56 q-22 -30 4 -50 q28 -16 50 14 q22 -30 50 -14 q26 20 4 50z" fill="#d6453d"/>',
  handshake: per(66, 150, 1.5, '#1f3a93', SK[0], null) + per(134, 150, 1.5, '#2f8f3a', SK[2], '#e8a33d') + '<path d="M84 104 h32" stroke="#8a5a3b" stroke-width="9" stroke-linecap="round"/>',
  talk: per(70, 150, 1.5, '#2f8f3a', SK[2], '#e8a33d', 1) + per(134, 150, 1.5, '#c43d6b', SK[1], '#7a3fb0', 1) + '<path d="M84 30 h44 v28 h-24 l-8 10 v-10 h-12z" fill="#fff" stroke="#1f3a93" stroke-width="3"/>',
  listen: per(100, 150, 1.7, '#2f8f3a', SK[2], '#e8a33d') + '<path d="M140 70 q16 16 0 32 M150 60 q26 26 0 52" stroke="#1f3a93" stroke-width="5" fill="none"/>',
  scale: '<path d="M100 40v110M60 150h80" stroke="#141b33" stroke-width="6"/><path d="M50 60h100" stroke="#141b33" stroke-width="6"/><path d="M50 60 l-18 44 h36z M150 60 l-18 44 h36z" fill="#e4eafb" stroke="#1f3a93" stroke-width="4"/>',
  book: '<path d="M30 50 q36 -14 70 6 q34 -20 70 -6 v100 q-36 -14 -70 6 q-34 -20 -70 -6z" fill="#fff" stroke="#1f3a93" stroke-width="5"/><path d="M100 56v100" stroke="#1f3a93" stroke-width="4"/>',
  flipchart: '<path d="M70 170 L86 60 M130 170 L114 60 M100 160V60" stroke="#6b4a2b" stroke-width="6"/><rect x="52" y="22" width="96" height="76" rx="4" fill="#fff" stroke="#c9c2b0" stroke-width="4"/><circle cx="82" cy="52" r="11" fill="#a06a45"/><path d="M68 90 q0 -24 14 -24 q14 0 14 24z" fill="#c43d6b"/><path d="M108 46h28M108 60h28M108 74h18" stroke="#1f3a93" stroke-width="5"/>',
  road: '<rect width="200" height="200" fill="#e3f4e6"/><path d="M100 200 C80 150 120 100 100 40" stroke="#d9b77a" stroke-width="40" fill="none"/>' + house(46, 96, .7) + house(160, 150, .7),
  bed: '<rect x="30" y="100" width="140" height="30" rx="6" fill="#e4eafb" stroke="#1f3a93" stroke-width="4"/><rect x="30" y="70" width="14" height="80" fill="#1f3a93"/><rect x="156" y="90" width="14" height="60" fill="#1f3a93"/><rect x="48" y="84" width="40" height="18" rx="8" fill="#fff" stroke="#1f3a93" stroke-width="3"/>',
  money: '<circle cx="80" cy="110" r="44" fill="#f6b65a" stroke="#b45309" stroke-width="5"/><circle cx="124" cy="92" r="44" fill="#fdf0dc" stroke="#b45309" stroke-width="5"/>',
  question: '<circle cx="100" cy="100" r="70" fill="#e4eafb" stroke="#1f3a93" stroke-width="6"/><path d="M78 80 q2 -26 24 -26 q24 2 22 24 q-2 14 -22 22 v12" stroke="#1f3a93" stroke-width="12" fill="none" stroke-linecap="round"/><circle cx="102" cy="142" r="8" fill="#1f3a93"/>',
  water: '<path d="M100 30 q50 64 50 94 a50 50 0 0 1 -100 0 q0 -30 50 -94z" fill="#5b9be0" stroke="#1f3a93" stroke-width="5"/>',
  sun: '<circle cx="100" cy="100" r="36" fill="#f6b65a"/><g stroke="#f6b65a" stroke-width="8" stroke-linecap="round"><path d="M100 30v20M100 150v20M30 100h20M150 100h20M50 50l14 14M136 136l14 14M150 50l-14 14M64 136l-14 14"/></g>'
};
const icon = (n, size) => `<svg viewBox="0 0 200 200" width="${size || 160}" height="${size || 160}" role="img" aria-label="${esc(n)}">${ICONS[n] || ICONS.question}</svg>`;
const SCENES = {
  village: sky + tree(60, 175, .8) + house(150, 175, 1) + house(230, 165, .85, '#e9c9a0', '#7a4b2a') + house(310, 180, 1, '#f7efe0', '#8f3b2b') + per(200, 215, 1, '#2f8f3a', SK[2], '#e8a33d'),
  visit: '<rect width="400" height="260" fill="#ecd9b8"/><rect y="180" width="400" height="80" fill="#c89f6a"/><rect x="60" y="50" width="70" height="56" fill="#bfe0ef" stroke="#7a4b2a" stroke-width="6"/>' + per(150, 215, 1.4, '#c43d6b', SK[1], '#e8a33d', 1) + '<ellipse cx="166" cy="162" rx="16" ry="10" fill="#f3e1c0"/><circle cx="178" cy="157" r="7" fill="' + SK[2] + '"/>' + per(250, 215, 1.4, '#2f8f3a', SK[2], '#e8a33d', 1) + '<rect x="200" y="138" width="40" height="30" rx="3" fill="#fff" stroke="#c9c2b0" stroke-width="2"/>',
  meeting: sky + tree(50, 180, .9) + [0, 1, 2, 3, 4, 5, 6].map(i => { const a = Math.PI * (0.12 + 0.76 * i / 6); return per(210 - Math.cos(a) * 130, 200 + Math.sin(a) * 40, .85, WR[i % 6], SK[i % 4], WR[(i + 3) % 6], 1); }).join('') + per(330, 215, 1.1, '#1f3a93', SK[0], null),
  census: sky + house(110, 185, 1.3) + per(200, 225, 1.2, '#c43d6b', SK[1], '#e8a33d') + per(260, 225, 1.2, '#2f8f3a', SK[2], '#e8a33d') + '<rect x="268" y="170" width="24" height="30" rx="3" fill="#fff" stroke="#1f3a93" stroke-width="2"/><text x="92" y="150" font-size="16" font-weight="700" fill="#1f3a93">A-014</text>',
  map: '<rect width="400" height="260" fill="#e3f4e6"/><path d="M0 130 C100 110 300 160 400 120" stroke="#d9b77a" stroke-width="26" fill="none"/><path d="M200 0 C190 80 220 180 200 260" stroke="#d9b77a" stroke-width="20" fill="none"/>' + [[60, 80], [120, 70], [300, 70], [340, 100], [70, 210], [130, 220], [290, 210], [340, 230]].map((p, i) => house(p[0], p[1], .5) + `<text x="${p[0] - 8}" y="${p[1] + 14}" font-size="11" fill="#141b33">${i + 1}</text>`).join('') + '<rect x="230" y="20" width="44" height="34" fill="#fff" stroke="#1f3a93" stroke-width="3"/><path d="M244 37h16M252 29v16" stroke="#c0362c" stroke-width="5"/>',
  caregroup: sky + tree(40, 180, .8) + '<g transform="translate(320 215)"><path d="M-20 0 L-10 -80 M20 0 L10 -80 M0 -6V-80" stroke="#6b4a2b" stroke-width="4"/><rect x="-32" y="-126" width="64" height="50" rx="3" fill="#fff" stroke="#c9c2b0" stroke-width="3"/></g>' + per(365, 222, 1, '#1f3a93', SK[0], '#1f3a93') + [0, 1, 2, 3, 4, 5, 6, 7].map(i => { const a = Math.PI * (0.1 + 0.8 * i / 7); return per(180 - Math.cos(a) * 120, 205 + Math.sin(a) * 40, .8, WR[i % 6], SK[i % 4], WR[(i + 3) % 6], 1); }).join(''),
  clinic: sky + '<rect x="130" y="80" width="150" height="110" fill="#fff" stroke="#1f3a93" stroke-width="4"/><path d="M118 82 L205 34 L292 82z" fill="#1f3a93"/><path d="M190 112h30M205 97v30" stroke="#c0362c" stroke-width="9"/><rect x="192" y="146" width="28" height="44" fill="#5a3a22"/>' + per(90, 222, 1.1, '#7a3fb0', SK[1], '#e8a33d') + per(320, 222, 1.1, '#fff', SK[2], '#fff'),
  review: '<rect width="400" height="260" fill="#f3f6fc"/><rect x="40" y="30" width="170" height="120" fill="#fff" stroke="#1f3a93" stroke-width="4"/><rect x="60" y="100" width="24" height="36" fill="#1f3a93"/><rect x="98" y="70" width="24" height="66" fill="#5b7be0"/><rect x="136" y="110" width="24" height="26" fill="#22803a"/>' + per(260, 220, 1.1, '#1f3a93', SK[0], null) + per(310, 226, 1, '#2f8f3a', SK[2], '#e8a33d', 1) + per(356, 226, 1, '#c43d6b', SK[1], '#7a3fb0', 1)
};
/* The built-in drawings. Each part of a diagram carries data-step, so that it can be built up in time with the voice (see buildUp). */
const PAL = ['#1f3a93', '#22803a', '#b45309', '#7a3fb0', '#00838f', '#c43d6b'];
function visual(v) {
  if (!v) return '';
  const a = v.args || [], list = s => (s || '').split(';').map(x => x.trim()).filter(Boolean);
  let h = '', cap = '', kind = v.type;
  if (v.type === 'icon') { h = '<div class="vicons">' + list(a[0]).map((n, i) => `<span class="tile t${i % 3}">${icon(n, 132)}</span>`).join('') + '</div>'; cap = T('illustration'); }
  else if (v.type === 'pic') { h = `<img class="vpic" src="${esc(a[0])}" alt="${esc(a[1] || '')}">`; cap = T(/^img\/cp\//.test(a[0]) ? 'cpCredit' : 'illustration'); }
  else if (v.type === 'scene') { h = `<svg class="vscene" viewBox="0 0 400 260" role="img" aria-label="${esc(a[0])}">${SCENES[a[0]] || SCENES.village}</svg>`; cap = T('illustration'); }
  else if (v.type === 'steps') { h = '<ol class="vsteps">' + list(a[0]).map((s, i) => `<li data-step style="--c:${PAL[i % PAL.length]}"><b>${i + 1}</b><span>${esc(s)}</span></li>`).join('') + '</ol>'; }
  else if (v.type === 'cycle') { const it = list(a[0]), n = it.length, R = 138, W = n > 6 ? 108 : 124; h = `<svg viewBox="0 0 440 370" role="img" aria-label="cycle"><defs><marker id="arw" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.2" markerHeight="3.2" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#9fb0e6"/></marker></defs><circle cx="220" cy="185" r="${R}" fill="none" stroke="#c3cff2" stroke-width="5"/>` + it.map((s, i) => { const am = -Math.PI / 2 + 2 * Math.PI * (i + .5) / n; return `<path d="M${220 + Math.cos(am - .02) * R} ${185 + Math.sin(am - .02) * R} L${220 + Math.cos(am + .02) * R} ${185 + Math.sin(am + .02) * R}" stroke="#9fb0e6" stroke-width="5" marker-end="url(#arw)"/>`; }).join('') + it.map((s, i) => { const an = -Math.PI / 2 + 2 * Math.PI * i / n, x = 220 + Math.cos(an) * R, y = 185 + Math.sin(an) * R, w = s.split(' '), l1 = w.slice(0, Math.ceil(w.length / 2)).join(' '), l2 = w.slice(Math.ceil(w.length / 2)).join(' '), c = PAL[i % PAL.length]; return `<g data-step><rect x="${x - W / 2}" y="${y - 22}" width="${W}" height="44" rx="12" fill="#fff" stroke="${c}" stroke-width="2.5"/><circle cx="${x - W / 2}" cy="${y - 22}" r="12" fill="${c}"/><text x="${x - W / 2}" y="${y - 18}" text-anchor="middle" font-size="12" font-weight="700" fill="#fff">${i + 1}</text><text x="${x}" y="${l2 ? y - 3 : y + 4}" text-anchor="middle" font-size="11" font-weight="600" fill="#141b33">${esc(l1)}</text>${l2 ? `<text x="${x}" y="${y + 11}" text-anchor="middle" font-size="11" font-weight="600" fill="#141b33">${esc(l2)}</text>` : ''}</g>`; }).join('') + '</svg>'; }
  else if (v.type === 'cascade') { const it = list(a[0]); h = '<div class="vcasc">' + it.map((s, i) => `<div class="lvl" data-step style="--c:${['#1f3a93', '#3f5fc4', '#22803a', '#5aa63a', '#b45309'][i % 5]};width:${Math.min(100, 64 + i * (36 / Math.max(1, it.length - 1)))}%"><span class="dots" aria-hidden="true">${'<i></i>'.repeat(Math.min(7, i * 2 + 1))}</span><span>${esc(s)}</span></div>`).join('') + '</div>'; }
  else if (v.type === 'bars') { const it = list(a[0]).map(s => { const p = s.split('='); return [p[0].trim(), parseFloat(p[1])]; }), mx = Math.max(...it.map(x => x[1])) || 1; h = '<div class="vbars">' + it.map((x, i) => `<div class="b" data-step style="--c:${PAL[i % PAL.length]}"><div class="lab">${esc(x[0])}</div><div class="row2"><div class="track"><i style="width:${Math.max(2, x[1] / mx * 100)}%"></i></div><b>${x[1]}</b></div></div>`).join('') + (a[1] ? `<div class="unit">${esc(a[1])}</div>` : '') + '</div>'; }
  else if (v.type === 'compare') { const cols = (a.join('|')).split('||').map(c => { const i = c.indexOf(':'); return [c.slice(0, i).trim(), c.slice(i + 1).split(c.includes(';') ? ';' : ',').map(x => x.trim()).filter(Boolean)]; }); h = `<div class="vcmp n${cols.length}">` + cols.map((c, i) => `<div class="col c${i % 3}"><h4>${esc(c[0])}</h4><ul>${c[1].map(x => `<li data-step>${esc(x)}</li>`).join('')}</ul></div>`).join('') + '</div>'; }
  else if (v.type === 'formula') { h = `<div class="vform">${a.map(x => `<div data-step>${esc(x)}</div>`).join('')}</div>`; }
  return `<figure class="vis k-${kind}">${h}${cap ? `<figcaption>${cap}</figcaption>` : ''}</figure>`;
}
/* Build a diagram up in time with the voice. Each part appears when the voice reaches the words it shows.
   Nothing is hidden unless the voice is playing: a learner who reads without the voice sees the whole diagram. */
function buildUp(audio, fig, nar) {
  const parts = fig ? $$('[data-step]', fig) : []; if (parts.length < 2 || !audio || SET('build') === false || (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches)) return;
  const norm = t => String(t).toLowerCase().replace(/[^a-z0-9 ]+/g, ' ').replace(/\s+/g, ' ').trim(), text = norm(nar || ''), SMALL = new Set('the a an and or of to in for with by is are be as at on it its each every one that this from not no'.split(' '));
  // where in the narration each part is spoken: the first place, after the part before it, where one of its longer words occurs
  let from = 0; const at = parts.map((p, i) => { const words = norm(p.textContent).split(' ').filter(w => w.length > 3 && !SMALL.has(w)); let best = -1; for (const w of words) { const k = text.indexOf(w.slice(0, Math.max(4, w.length - 2)), from); if (k >= 0 && (best < 0 || k < best)) best = k; } if (best >= 0) from = best + 1; return best; });
  const n = parts.length, frac = at.map((k, i) => k >= 0 && text.length ? k / text.length : null);
  for (let i = 0; i < n; i++) if (frac[i] == null) { let lo = i - 1, hi = i + 1; while (hi < n && frac[hi] == null) hi++; const a0 = lo >= 0 ? frac[lo] : 0, b0 = hi < n ? frac[hi] : .92; frac[i] = a0 + (b0 - a0) / (hi - lo); }
  for (let i = 1; i < n; i++) if (frac[i] < frac[i - 1]) frac[i] = frac[i - 1];
  fig.dataset.at = frac.map(x => Math.round(x * 100)).join(' ');   // percent of the narration at which each part appears (read by the checks)
  const show = () => { const d = audio.duration || 0, t = audio.currentTime || 0; if (!d) return; parts.forEach((p, i) => p.classList.toggle('wait', t < Math.max(0, frac[i] * d - .6))); };
  const all = () => parts.forEach(p => p.classList.remove('wait'));
  audio.addEventListener('play', () => { fig.classList.add('anim'); show(); }); audio.addEventListener('timeupdate', show); audio.addEventListener('seeked', show); audio.addEventListener('ended', all); audio.addEventListener('pause', () => { if (audio.currentTime < .2) all(); });
}
const table = rows => rows ? '<div class="tw"><table class="t"><thead><tr>' + rows[0].map(c => `<th>${esc(c)}</th>`).join('') + '</tr></thead><tbody>' + rows.slice(1).map(r => '<tr>' + r.map(c => `<td>${esc(c)}</td>`).join('') + '</tr>').join('') + '</tbody></table></div>' : '';

/* ---------- speech fallback (device voice) ---------- */
const synth = window.speechSynthesis;
function say(text) { try { if (!synth || !window.SpeechSynthesisUtterance) return; synth.cancel(); const u = new SpeechSynthesisUtterance(text); u.lang = LANG; u.rate = .92 * (+SET('rate') || 1); synth.speak(u); } catch (e) { } }
function hush() { try { synth && synth.cancel(); } catch (e) { } }
/* ---------- recorded narration of one question (CHW lessons). Where a slide has more than one question, each question
   after the first has its own recording (<slide>-q<number>.mp3). It plays when the question before it is finished,
   once the device voice has read that question's explanation, and again whenever the learner taps Listen. ---------- */
let QCLIP = null, QT = 0;
function stopClip() { clearTimeout(QT); if (QCLIP) { try { QCLIP.pause(); } catch (e) { } QCLIP = null; } }
function afterSpeech(fn) { clearTimeout(QT); let n = 0; const tick = () => { n++; if (synth && (synth.speaking || synth.pending) && n < 75) QT = setTimeout(tick, 400); else fn(); }; QT = setTimeout(tick, 1200); }

/* ---------- drag helper: pointer drag with tap alternative ---------- */
function makeDraggable(item, onDrop, onTap) {
  let sx, sy, ghost = null, moved = false;
  item.addEventListener('pointerdown', e => {
    if (e.target.closest('.mv') || item.dataset.lock) return; sx = e.clientX; sy = e.clientY; moved = false;
    const mv = ev => {
      if (!moved && Math.hypot(ev.clientX - sx, ev.clientY - sy) < 8) return;
      if (!moved) { moved = true; const r = item.getBoundingClientRect(); ghost = item.cloneNode(true); ghost.classList.add('ghostdrag'); ghost.style.width = r.width + 'px'; ghost.dataset.ox = sx - r.left; ghost.dataset.oy = sy - r.top; document.body.appendChild(ghost); item.classList.add('dragging'); }
      ghost.style.left = (ev.clientX - ghost.dataset.ox) + 'px'; ghost.style.top = (ev.clientY - ghost.dataset.oy) + 'px'; ev.preventDefault();
    };
    const up = ev => {
      document.removeEventListener('pointermove', mv); document.removeEventListener('pointerup', up); document.removeEventListener('pointercancel', up);
      if (moved) { ghost.remove(); item.classList.remove('dragging'); const t = document.elementFromPoint(ev.clientX, ev.clientY); onDrop(t, ev); } else if (onTap) onTap();
    };
    document.addEventListener('pointermove', mv, { passive: false }); document.addEventListener('pointerup', up); document.addEventListener('pointercancel', up);
  });
}
const fb = (cls, title, text) => `<div class="fb ${cls}" role="status"><strong>${esc(title)}</strong>${esc(text || '')}</div>`;

/* ---------- activities. Each returns an element and reports {pts,max,done} through cb ---------- */
const ACT = {};
ACT.mcq = (a, cb, o = {}) => {
  const box = el('div', 'act'), order = (a.fixed && !o.single) ? a.fixed.slice() : shuffle(a.opts.map((x, i) => i)), maxTry = o.single ? 1 : Math.min(3, a.opts.length - 1);
  let tries = 0, done = false;
  box.innerHTML = `<h3>${esc(a.q)}</h3>${o.chw ? `<button class="ghost spk" aria-label="${T('listenQ')}">&#128266; ${T('listenQ')}</button>` : ''}<p class="dir">${T(o.single ? 'dirMCQ1' : 'dirMCQ')}</p><div class="opts">${order.map(i => `<button class="opt" data-i="${i}">${a.opts[i].icon ? icon(a.opts[i].icon, 56) : ''}<span>${esc(a.opts[i].t)}</span></button>`).join('')}</div><div class="f"></div>`;
  cb({ pts: 0, max: 3, done: false });
  const readOut = () => a.nar || (a.q + ' ' + order.map((i, n) => (n + 1) + '. ' + a.opts[i].t + '.').join(' '));
  // o.clip: the recording that introduces this question, if it has one. Without a recording the device voice reads the same words.
  const hear = () => { stopClip(); if (o.quiet) o.quiet(); if (!o.clip) { say(readOut()); return; } hush(); const c = new Audio(o.clip); c.playbackRate = Math.min(1.5, Math.max(0.5, +SET('rate') || 1)); QCLIP = c; c.play().catch(() => { if (QCLIP === c) { QCLIP = null; say(readOut()); } }); };
  if ($('.spk', box)) $('.spk', box).onclick = hear;
  if (o.intro) o.intro(() => { if (!done && box.isConnected) hear(); });
  $$('.opt', box).forEach(b => b.onclick = () => {
    if (done || b.classList.contains('no')) return; const op = a.opts[+b.dataset.i]; if (o.chw) stopClip();
    if (op.ok) { done = true; const p = o.single ? 3 : 3 - tries; b.classList.add('ok'); $('.f', box).innerHTML = fb('ok', T('correct', p), a.why); cb({ pts: p, max: 3, done: true }); if (o.chw) say(a.why || ''); }
    else { tries++; b.classList.add('no'); if (tries >= maxTry) { done = true; $$('.opt', box).forEach(x => { if (a.opts[+x.dataset.i].ok) x.classList.add('fail'); }); $('.f', box).innerHTML = fb('fail', T('noPoints'), a.why); cb({ pts: 0, max: 3, done: true }); if (o.chw) say(a.why || ''); } else $('.f', box).innerHTML = fb('no', T('notRight', maxTry - tries), ''); }
  });
  return box;
};
ACT.order = (a, cb, o = {}) => {
  const box = el('div', 'act'), PTS = o.single ? [4] : [4, 3, 2, 1]; let pass = 0, done = false, sel = null;
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirOrder')}</p><ol class="seq"></ol><div class="row" style="margin-top:12px"><button class="btn chk">${T('check')}</button><span class="score"></span></div><div class="f"></div>`;
  const ol = $('.seq', box); let ord = shuffle(a.steps.map((s, i) => i)); if (ord.every((v, i) => v === i)) ord.reverse();
  const draw = () => { ol.innerHTML = ''; ord.forEach((si, pos) => { const li = el('li', '', `<span>${esc(a.steps[si])}</span><button class="mv" data-d="-1" aria-label="${T('up')}">&#9650;</button><button class="mv" data-d="1" aria-label="${T('down')}">&#9660;</button>`); li.dataset.i = si; ol.appendChild(li); $$('.mv', li).forEach(b => b.onclick = () => { if (done) return; const j = pos + (+b.dataset.d); if (j < 0 || j >= ord.length) return;[ord[pos], ord[j]] = [ord[j], ord[pos]]; draw(); }); makeDraggable(li, t => { if (done) return; const tl = t && t.closest('.seq li'); if (!tl || tl.parentNode !== ol) return; const to = [...ol.children].indexOf(tl); ord.splice(to, 0, ord.splice(pos, 1)[0]); draw(); }); }); };
  draw(); cb({ pts: 0, max: 4, done: false });
  $('.chk', box).onclick = () => {
    if (done) return; const lis = [...ol.children]; let ok = 0; lis.forEach((l, i) => { const r = +l.dataset.i === i; ok += r; l.classList.toggle('right', r); l.classList.toggle('wrong', !r); });
    if (ok === a.steps.length) { done = true; $('.f', box).innerHTML = fb('ok', T('orderRight', PTS[pass]), a.why); cb({ pts: PTS[pass], max: 4, done: true }); }
    else { pass++; if (pass >= PTS.length) { done = true; ord = a.steps.map((s, i) => i); draw(); $$('li', ol).forEach(l => l.classList.add('fail')); $('.f', box).innerHTML = fb('fail', T('noPoints'), a.why); cb({ pts: 0, max: 4, done: true }); } else $('.f', box).innerHTML = fb('no', T('inPlace', ok, a.steps.length, PTS.length - pass), ''); }
  };
  return box;
};
ACT.match = (a, cb) => {
  const box = el('div', 'act'), n = a.pairs.length; let pick = null, doneN = 0, score = 0; const miss = {};
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirMatch')}</p><div class="pairs"><div class="L"></div><div class="R"></div></div><div class="score"></div><div class="f"></div>`;
  $('.L', box).innerHTML = shuffle(a.pairs.map((p, i) => i)).map(i => `<button class="card2" data-i="${i}" data-s="l">${esc(a.pairs[i][0])}</button>`).join('');
  $('.R', box).innerHTML = shuffle(a.pairs.map((p, i) => i)).map(i => `<button class="card2" data-i="${i}" data-s="r">${esc(a.pairs[i][1])}</button>`).join('');
  const show = () => { $('.score', box).textContent = T('scoreOf', score, n * 3); cb({ pts: score, max: n * 3, done: doneN === n }); if (doneN === n) $('.f', box).innerHTML = fb('ok', T('allMatched'), a.why); };
  const finish = (i, tag, fail) => $$(`.card2[data-i="${i}"]`, box).forEach(x => { x.classList.remove('sel'); x.classList.add('done'); if (fail) x.classList.add('fail'); x.dataset.tag = tag; });
  $$('.card2', box).forEach(c => c.onclick = () => {
    if (c.classList.contains('done')) return;
    if (!pick || pick.dataset.s === c.dataset.s) { if (pick) pick.classList.remove('sel'); pick = c; c.classList.add('sel'); return; }
    const l = pick.dataset.s === 'l' ? pick : c, k = l.dataset.i;
    if (pick.dataset.i === c.dataset.i) { doneN++; score += Math.max(3 - (miss[k] || 0), 0); finish(k, doneN); pick = null; }
    else { miss[k] = (miss[k] || 0) + 1; c.classList.add('shake'); setTimeout(() => c.classList.remove('shake'), 400); if (miss[k] >= 3) { doneN++; finish(k, doneN, true); pick = null; } }
    show();
  });
  show(); return box;
};
ACT.sort = (a, cb, o = {}) => {
  const box = el('div', 'act'), n = a.items.length, maxPass = o.single ? 1 : 3; let pass = 0, done = false, sel = null; const first = {};
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirSort')}</p><div class="pool"></div><div class="zones">${a.cats.map((c, i) => `<div class="zone" data-z="${i}" tabindex="0"><h4>${esc(c)}</h4><div class="in"></div></div>`).join('')}</div><div class="row" style="margin-top:12px"><button class="btn chk">${T('check')}</button><span class="score"></span></div><div class="f"></div>`;
  const pool = $('.pool', box), place = (chip, z) => { if (done) return; (z === null ? pool : $(`.zone[data-z="${z}"] .in`, box)).appendChild(chip); chip.classList.remove('sel', 'right', 'wrong'); sel = null; };
  shuffle(a.items.map((x, i) => i)).forEach(i => { const ch = el('button', 'chip', esc(a.items[i][0])); ch.dataset.i = i; pool.appendChild(ch); makeDraggable(ch, t => { const z = t && t.closest('.zone'); if (z && box.contains(z)) place(ch, +z.dataset.z); else if (t && t.closest('.pool') === pool) place(ch, null); }, () => { if (done) return; $$('.chip', box).forEach(x => x.classList.remove('sel')); if (sel === ch) { sel = null; return; } sel = ch; ch.classList.add('sel'); }); });
  $$('.zone', box).forEach(z => { const go = () => { if (sel) place(sel, +z.dataset.z); }; z.addEventListener('click', e => { if (!e.target.closest('.chip')) go(); }); z.addEventListener('keydown', e => { if (e.key === 'Enter') go(); }); });
  cb({ pts: 0, max: n * 3, done: false });
  $('.chk', box).onclick = () => {
    if (done) return; if (pool.children.length) { $('.f', box).innerHTML = fb('no', T('placeAll'), ''); return; }
    let ok = 0; $$('.chip', box).forEach(ch => { const i = +ch.dataset.i, z = +ch.closest('.zone').dataset.z, r = z === a.items[i][1]; ok += r; ch.classList.toggle('right', r); ch.classList.toggle('wrong', !r); if (r && first[i] == null) first[i] = pass; if (!r) delete first[i]; });
    pass++; const pts = () => Object.values(first).reduce((s, p) => s + Math.max(3 - p, 1), 0);
    if (ok === n) { done = true; $('.f', box).innerHTML = fb('ok', T('sortRes', ok, n), a.why); cb({ pts: pts(), max: n * 3, done: true }); }
    else if (pass >= maxPass) { done = true; $$('.chip', box).forEach(ch => { const i = +ch.dataset.i; if (ch.classList.contains('wrong')) { ch.classList.remove('wrong'); ch.classList.add('fail'); $(`.zone[data-z="${a.items[i][1]}"] .in`, box).appendChild(ch); } }); $('.f', box).innerHTML = fb('fail', T('sortFinal'), a.why); cb({ pts: pts(), max: n * 3, done: true }); }
    else $('.f', box).innerHTML = fb('no', T('sortRes', ok, n), '');
    $('.score', box).textContent = T('scoreOf', pts(), n * 3);
  };
  return box;
};
ACT.calc = (a, cb, o = {}) => {
  const box = el('div', 'act calc'), n = a.fields.length, tries = a.fields.map(() => 0), fin = a.fields.map(() => 0), maxTry = o.single ? 1 : 3; let score = 0;
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirCalc')}</p>${a.fields.map((f, i) => `<label for="c${i}">${esc(f.label)}</label><input id="c${i}" inputmode="decimal" autocomplete="off" data-i="${i}"> ${esc(f.unit)} <span class="small t${i}"></span>`).join('')}<div class="row" style="margin-top:12px"><button class="btn chk">${T('check')}</button><span class="score"></span></div><div class="f"></div>`;
  cb({ pts: 0, max: n * 3, done: false });
  $('.chk', box).onclick = () => {
    a.fields.forEach((f, i) => {
      if (fin[i]) return; const inp = $(`input[data-i="${i}"]`, box), raw = inp.value.replace(/,/g, '').replace(/[^\d.\-]/g, ''); if (raw === '') return; const v = parseFloat(raw);
      if (Math.abs(v - f.ans) <= f.tol + 1e-9) { const p = 3 - tries[i]; score += p; fin[i] = 1; inp.className = 'ok'; inp.readOnly = true; $('.t' + i, box).textContent = T('correct', p); }
      else { tries[i]++; if (tries[i] >= maxTry) { fin[i] = 2; inp.value = f.ans; inp.className = 'fail'; inp.readOnly = true; $('.t' + i, box).textContent = T('noPoints'); } else { inp.className = 'no'; $('.t' + i, box).textContent = T('notRight', maxTry - tries[i]); } }
    });
    const d = fin.every(Boolean); $('.score', box).textContent = T('scoreOf', score, n * 3); if (d) $('.f', box).innerHTML = fb(score === n * 3 ? 'ok' : 'no', T('scoreOf', score, n * 3), a.why); cb({ pts: score, max: n * 3, done: d });
  };
  return box;
};
ACT.scen = (a, cb) => {
  const box = el('div', 'act'); let trail = [], wrong = 0, done = false;
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirScen')}</p><div class="story"></div><div class="score"></div><div class="f"></div>`;
  const show = k => {
    const nd = a.nodes[k]; trail.push(k); const pts = Math.max(4 - wrong, 0);
    if (nd.end) {
      if (nd.end === 'good') done = true; else wrong++;
      $('.f', box).innerHTML = fb(nd.end === 'good' ? 'ok' : 'no', nd.title, nd.text) + `<div class="row" style="margin-top:10px">${nd.end === 'good' ? '' : `<button class="btn bk">${T('goBack')}</button>`}<button class="ghost rs">${T('startAgain')}</button></div>`;
      if (nd.end !== 'good') $('.bk', box).onclick = () => { trail.pop(); show(trail.pop()); };
      $('.rs', box).onclick = () => { trail = []; wrong = 0; done = false; show('start'); };
    } else {
      $('.f', box).innerHTML = '';
      $('.story', box).innerHTML = `<p style="margin:0">${esc(nd.ctx)}</p>${nd.say ? `<div><div class="who">${esc(nd.who)}</div><div class="quote">${esc(nd.say)}</div></div>` : ''}<div style="font-weight:700">${T('whatDo')}</div><div class="opts">${shuffle(nd.ch).map(c => `<button class="opt" data-g="${c[1]}">${esc(c[0])}</button>`).join('')}</div>`;
      $$('.story .opt', box).forEach(b => b.onclick = () => show(b.dataset.g));
    }
    const p2 = Math.max(4 - wrong, 0); $('.score', box).textContent = done ? T('scoreOf', p2, 4) : T('pointsWorth', p2); cb({ pts: done ? p2 : 0, max: 4, done });
  };
  show('start'); return box;
};
ACT.assign = (a, cb, o = {}) => {
  const box = el('div', 'act'), key = 'as_' + (o.key || ''), n = a.rubric.length;
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirAssign')}</p><textarea aria-label="${esc(a.q)}"></textarea><div class="row" style="margin-top:10px"><button class="btn cmp">${T('compare')}</button><span class="small muted msg"></span></div><div class="model" hidden><div class="fb ok"><strong>${T('modelAnswer')}</strong>${esc(a.model)}</div><div class="rub"><p><b>${T('rubricTitle')}</b></p>${a.rubric.map((r, i) => `<label><input type="checkbox" data-i="${i}"> <span>${esc(r)}</span></label>`).join('')}</div><div class="score"></div></div>`;
  const ta = $('textarea', box); try { ta.value = localStorage.getItem(KEY + key) || ''; } catch (e) { }
  ta.oninput = () => { try { localStorage.setItem(KEY + key, ta.value); } catch (e) { } };
  cb({ pts: 0, max: n, done: false });
  $('.cmp', box).onclick = () => { const w = (ta.value.match(/\S+/g) || []).length; if (w < a.min) { $('.msg', box).textContent = T('writeMore', a.min); return; } $('.msg', box).textContent = ''; $('.model', box).hidden = false; upd(); };
  const upd = () => { const p = $$('.rub input:checked', box).length; $('.score', box).textContent = T('scoreOf', p, n); cb({ pts: p, max: n, done: true }); };
  $$('.rub input', box).forEach(c => c.onchange = upd);
  return box;
};
ACT.flip = (a, cb) => {
  const box = el('div', 'act'), res = a.cards.map(() => null);
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirFlip')}</p><div class="flips">${a.cards.map((c, i) => `<div class="flipc" role="button" tabindex="0" data-i="${i}"><div class="fq">${esc(c[0])}</div><div class="fa" hidden><b>${esc(c[1])}</b><div class="small">${esc(c[2])}</div><div class="row" style="margin-top:8px"><button class="btn y" data-v="1">${T('iGot')}</button><button class="ghost y" data-v="0">${T('iMissed')}</button></div></div></div>`).join('')}</div><div class="score"></div>`;
  const upd = () => { const p = res.filter(x => x === 1).length; $('.score', box).textContent = T('scoreOf', p, a.cards.length); cb({ pts: p, max: a.cards.length, done: res.every(x => x !== null) }); };
  $$('.flipc', box).forEach(c => { const open = () => { c.classList.add('on'); $('.fa', c).hidden = false; }; c.onclick = e => { if (!e.target.closest('.y')) open(); }; c.onkeydown = e => { if (e.key === 'Enter' && e.target === c) open(); }; $$('.y', c).forEach(b => b.onclick = () => { const i = +c.dataset.i; if (res[i] !== null) return; res[i] = +b.dataset.v; $('.row', c).remove(); upd(); }); });
  upd(); return box;
};
ACT.poll = (a, cb) => {
  const box = el('div', 'act');
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirPoll')}</p><div class="scale">${a.levels.map((l, i) => `<button data-i="${i}"><b>${i + 1}</b><br>${esc(l)}</button>`).join('')}</div><div class="f"></div>`;
  cb({ pts: 0, max: 2, done: false });
  $$('.scale button', box).forEach(b => b.onclick = () => { $$('.scale button', box).forEach(x => x.classList.remove('sel')); b.classList.add('sel'); $('.f', box).innerHTML = fb('ok', T('yourNext'), a.tips[+b.dataset.i] || ''); cb({ pts: 2, max: 2, done: true }); });
  return box;
};
/* fill in the blank: the learner types a word or a number from memory */
const NUMW = { zero: 0, one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8, nine: 9, ten: 10, eleven: 11, twelve: 12, thirteen: 13, fourteen: 14, fifteen: 15, sixteen: 16, seventeen: 17, eighteen: 18, nineteen: 19, twenty: 20, thirty: 30, forty: 40, fifty: 50, sixty: 60, seventy: 70, eighty: 80, ninety: 90 };
const normAns = s => String(s).toLowerCase().replace(/(\d),(?=\d{3})/g, '$1').replace(/%/g, ' percent').replace(/[^a-z0-9.+ ]+/g, ' ').replace(/\.(?!\d)/g, ' ').split(/\s+/).filter(Boolean).map(w => w in NUMW ? String(NUMW[w]) : w).join(' ').replace(/^(the|a|an) /, '').replace(/ (one )?hundred$/, '00').trim();
function editDist(a, b) { const d = []; for (let i = 0; i <= a.length; i++) { d[i] = [i]; for (let j = 1; j <= b.length; j++) d[i][j] = i === 0 ? j : Math.min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); } return d[a.length][b.length]; }
/* a typed answer matches if it is the same after tidying, or (for words of five letters or more, never for numbers) within one or two letters */
const blankOK = (typed, answers) => { const t = normAns(typed); if (!t) return false; return answers.some(x => { const k = normAns(x); if (t === k) return true; if (/^\d+(\.\d+)?$/.test(k)) { const nums = t.match(/\d+(\.\d+)?/g); return !!nums && nums.length === 1 && +nums[0] === +k; } if (/\d/.test(k) || k.length < 5) return false; return editDist(t, k) <= (k.length >= 10 ? 2 : 1); }); };
ACT.blank = (a, cb, o = {}) => {
  const box = el('div', 'act blank'), n = a.fields.length, tries = a.fields.map(() => 0), fin = a.fields.map(() => 0), maxTry = o.single ? 1 : 3; let score = 0;
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T(o.single ? 'dirBlank1' : 'dirBlank')}</p><ol class="blanks">${a.fields.map((f, i) => `<li><label for="b${i}">${esc(f.pre)}</label> <input id="b${i}" data-i="${i}" autocomplete="off" autocapitalize="off" spellcheck="false" size="${Math.max(8, Math.min(24, f.ans[0].length + 4))}" aria-label="${T('blankLabel')}"> <span>${esc(f.post)}</span><div class="small t${i}" role="status"></div></li>`).join('')}</ol><div class="row" style="margin-top:12px"><button class="btn chk">${T('check')}</button><span class="score"></span></div><div class="f"></div>`;
  cb({ pts: 0, max: n * 3, done: false });
  const check = () => {
    a.fields.forEach((f, i) => {
      if (fin[i]) return; const inp = $(`input[data-i="${i}"]`, box), t = $('.t' + i, box); if (!inp.value.trim()) return;
      if (blankOK(inp.value, f.ans)) { const p = 3 - tries[i]; score += p; fin[i] = 1; inp.value = f.ans[0]; inp.className = 'ok'; inp.readOnly = true; t.textContent = T('correct', p) + ' ' + f.why; }
      else { tries[i]++; if (tries[i] >= maxTry) { fin[i] = 2; inp.value = f.ans[0]; inp.className = 'fail'; inp.readOnly = true; t.textContent = T('noPoints') + ' ' + f.why; } else { inp.className = 'no'; t.textContent = T('notRight', maxTry - tries[i]) + (tries[i] === 2 ? ' ' + T('blankHint', f.ans[0].charAt(0).toUpperCase()) : ''); } }
    });
    const d = fin.every(Boolean); $('.score', box).textContent = T('scoreOf', score, n * 3); if (d) $('.f', box).innerHTML = fb(score === n * 3 ? 'ok' : 'no', T('scoreOf', score, n * 3), a.why); cb({ pts: score, max: n * 3, done: d });
  };
  $('.chk', box).onclick = check; $$('input', box).forEach(inp => inp.onkeydown = e => { if (e.key === 'Enter') check(); });
  return box;
};
/* budget sliders: change the structure of a project until its cost meets a target, inside the quality limits.
   No money is shown. The cost of the plan is a number where the example project is 100 (see budget.js). */
ACT.budget = (a, cb, o = {}) => {
  const box = el('div', 'act budget'), M = window.CBIOBudget, PTS = o.single ? [4] : [4, 3, 2, 1], set = Object.assign({}, a.start); let pass = 0, done = false;
  const nf = (x, d) => (+x).toLocaleString('en-US', { maximumFractionDigits: d || 0 }), base = M.model({}).total;
  // a.unit 'year' or 'total': the cost is shown in US dollars at the calculator's example prices, for one year or for the whole project. No unit: a number where the example project is 100.
  const unit = a.unit || '', val = m => unit === 'year' ? m.total / m.years : unit === 'total' ? m.total : m.total / base * 100, fmt = x => unit ? '$' + nf(Math.round(x / 100) * 100) : nf(x, 0), baseV = val(M.model({}));
  a.controls.forEach(c => { if (set[c.k] == null) set[c.k] = M.DEFAULTS['m_' + c.k]; });
  const CATS = ['staff', 'run', 'equip', 'setup', 'me', 'ta', 'cbc'];
  box.innerHTML = `<h3>${esc(a.q)}</h3><p class="dir">${T('dirBudget')}</p><div class="budsum"><span class="idx"></span> <span class="small">${T(unit === 'year' ? 'budYearNote' : unit === 'total' ? 'budTotalNote' : 'budIndexNote')}</span><div class="small alt"></div><div class="small tgt"></div></div><div class="bud"><div class="budc">${a.controls.map((c, i) => c.toggle ? `<label class="tog"><input type="checkbox" data-k="${c.k}" ${set[c.k] ? 'checked' : ''}> <span>${T('bud_' + c.k)}</span></label>` : `<div class="sl"><label for="s${i}${c.k}">${T('bud_' + c.k)}</label><output data-o="${c.k}"></output><input type="range" id="s${i}${c.k}" data-k="${c.k}" min="${c.min}" max="${c.max}" step="${c.step}" value="${set[c.k]}"></div>`).join('')}</div><div class="budr"><div class="bbar" aria-hidden="true"><div class="bsegs"></div><i class="mark"></i></div><div class="leg small"></div><table class="staff"></table><ul class="lims"></ul></div></div><div class="row" style="margin-top:12px"><button class="btn chk">${T('budCheck')}</button><span class="score"></span></div><div class="f"></div><p class="small muted">${T(unit ? 'budNoteMoney' : 'budNote')}</p>`;
  const state = () => { const m = M.model(set), idx = val(m), broken = (a.limits || []).map(l => !({ '<=': m[l.k] <= l.v + 1e-9, '>=': m[l.k] >= l.v - 1e-9, '=': Math.abs(m[l.k] - l.v) < 1e-9 })[l.op]); return { m, idx, broken, hit: Math.abs(idx - a.target) <= a.tol + 1e-9 }; };
  const draw = () => {
    const s = state(), m = s.m, scale = Math.max(baseV * 1.3, s.idx * 1.08, a.target * 1.15), gap = s.idx - a.target, gtxt = g => unit ? fmt(Math.max(100, g)) : (nf(g, 0) === '0' ? '1' : nf(g, 0));
    a.controls.forEach(c => { if (!c.toggle) { const out = $(`output[data-o="${c.k}"]`, box); out.textContent = nf(set[c.k]); $(`input[data-k="${c.k}"]`, box).setAttribute('aria-valuetext', nf(set[c.k])); } });
    $('.idx', box).textContent = fmt(s.idx); $('.alt', box).textContent = unit === 'year' ? T('budAltTotal', fmt(m.total), nf(m.years)) : unit === 'total' ? T('budAltYear', fmt(m.total / m.years), nf(m.years)) : ''; $('.idx', box).className = 'idx ' + (s.hit ? 'hit' : '');
    $('.tgt', box).textContent = T(unit === 'year' ? 'budTargetYear' : unit === 'total' ? 'budTargetTotal' : 'budTarget', fmt(a.target), fmt(a.tol)) + ' ' + (s.hit ? T('budOn') : gap > 0 ? T('budOver', gtxt(gap)) : T('budUnder', gtxt(-gap)));
    $('.bsegs', box).innerHTML = CATS.filter(k => m.cats[k] > 0).map(k => `<i class="c-${k}" style="width:${(m.cats[k] / m.sub * s.idx / scale * 100).toFixed(2)}%"></i>`).join('');
    const mk = $('.mark', box); mk.style.left = (a.target / scale * 100).toFixed(2) + '%';
    $('.leg', box).innerHTML = CATS.filter(k => m.cats[k] > 0).map(k => `<span><i class="c-${k}"></i>${T('budCat_' + k)} ${Math.round(m.cats[k] / m.sub * 100)}%</span>`).join('');
    const rows = [['budPeople', nf(m.pop)], ['budHH', nf(m.HH)], ['budComm', nf(m.communities)], ['budCHW', nf(m.CHV)], ['budSup', nf(m.coordinators)], ['budWomen', nf(m.womenEnrolled)]].concat(m.careGroupsOn ? [['budCGV', nf(m.CGV)], ['budGroups', nf(m.careGroups)], ['budProm', nf(m.promoters)]] : []).concat([['budYears', nf(m.years)], ['budVisits', nf(m.visits, 0)], ['budPerSup', nf(m.chwPerSup, 1)]]);
    $('.staff', box).innerHTML = rows.map(r => `<tr><th>${T(r[0])}</th><td>${r[1]}</td></tr>`).join('');
    $('.lims', box).innerHTML = (a.limits || []).map((l, i) => `<li class="${s.broken[i] ? 'bad' : 'good'}">${s.broken[i] ? '&#9888;' : '&#10003;'} ${esc(l.t)}</li>`).join('');
    return s;
  };
  $$('input', box).forEach(inp => inp.oninput = () => { if (done) return; set[inp.dataset.k] = inp.type === 'checkbox' ? (inp.checked ? 1 : 0) : +inp.value; draw(); $('.f', box).innerHTML = ''; });
  draw(); cb({ pts: 0, max: 4, done: false }); $('.score', box).textContent = T('pointsWorth', PTS[0]);
  const lock = () => $$('input', box).forEach(inp => inp.disabled = true);
  $('.chk', box).onclick = () => {
    if (done) return; const s = state(), nb = s.broken.filter(Boolean).length;
    if (s.hit && !nb) { done = true; lock(); $('.f', box).innerHTML = fb('ok', T('budRight', PTS[pass]), a.why); $('.score', box).textContent = T('scoreOf', PTS[pass], 4); cb({ pts: PTS[pass], max: 4, done: true }); return; }
    pass++;
    if (pass >= PTS.length) { done = true; Object.assign(set, a.model); $$('input', box).forEach(inp => { if (inp.type === 'checkbox') inp.checked = !!set[inp.dataset.k]; else inp.value = set[inp.dataset.k]; }); draw(); lock(); $('.f', box).innerHTML = fb('fail', T('budShown'), a.why); $('.score', box).textContent = T('scoreOf', 0, 4); cb({ pts: 0, max: 4, done: true }); }
    else { $('.f', box).innerHTML = fb('no', nb ? T('budBroken', nb) : s.idx > a.target ? T('budTooHigh') : T('budTooLow'), T('notRight', PTS.length - pass)); $('.score', box).textContent = T('pointsWorth', PTS[pass]); }
  };
  return box;
};
const renderAct = (a, cb, o) => (ACT[a.type] || ACT.mcq)(a, cb, o);
window.__cbioTest = { blankOK, normAns };   // read by qa/check_blanks.mjs; changes nothing in the course

/* ---------- drawing items from a bank ---------- */
function drawItems(items, n, avoid) {
  const idx = items.map((x, i) => i), byC = {}; idx.forEach(i => (items[i].comp || ['-']).forEach(c => (byC[c] = byC[c] || []).push(i)));
  const pickFrom = arr => { const fresh = arr.filter(i => !avoid.includes(i) && !out.includes(i)), pool = fresh.length ? fresh : arr.filter(i => !out.includes(i)); return pool.length ? pool[Math.floor(Math.random() * pool.length)] : null; };
  const out = []; shuffle(Object.keys(byC)).forEach(c => { if (out.length < n) { const p = pickFrom(byC[c]); if (p !== null) out.push(p); } });
  while (out.length < Math.min(n, items.length)) { const p = pickFrom(idx); if (p === null) break; out.push(p); }
  return shuffle(out);
}
function runQuiz(host, items, o, onEnd) {
  const res = items.map(() => null), wrap = el('div');
  items.forEach((a, i) => { const h = el('div', 'small muted', `${i + 1} / ${items.length}`); wrap.appendChild(h); wrap.appendChild(renderAct(a, r => { res[i] = r; if (res.every(x => x && x.done)) finish(); }, o)); });
  const out = el('div'); wrap.appendChild(out); host.appendChild(wrap);
  let ended = false;
  function finish() { if (ended) return; ended = true; const pts = res.reduce((s, r) => s + r.pts, 0), max = res.reduce((s, r) => s + r.max, 0), pct = max ? Math.round(pts / max * 100) : 0; onEnd(pts, max, pct, out); }
}

/* ---------- settings: voice speed, voice start, words, light or dark, text size, language. Kept in this browser only. ---------- */
const SETDEF = { rate: 1, auto: true, theme: 'light', size: 1, subs: true, lang: 'en', build: true, reg: true };
// the voice starts by itself only in CHW lessons, which are led by the voice, unless the learner chooses otherwise
const SET = k => (ST.set == null || ST.set[k] == null) ? (k === 'auto' ? ST.role === 'C' : SETDEF[k]) : ST.set[k];
const darkMQ = window.matchMedia ? window.matchMedia('(prefers-color-scheme: dark)') : null;
let CUR = null, SETHOOK = null;   // the narration that is loaded now, and what the open page must redraw when a setting changes
function applyRate() { const r = Math.min(1.5, Math.max(0.5, +SET('rate') || 1)); try { if (CUR) { CUR.defaultPlaybackRate = r; CUR.playbackRate = r; } } catch (e) { } $$('video').forEach(v => { try { v.defaultPlaybackRate = r; v.playbackRate = r; } catch (e) { } }); }
function applySettings() {
  const th = SET('theme'), dark = th === 'dark' || (th === 'auto' && !!darkMQ && darkMQ.matches), root = document.documentElement;
  root.dataset.theme = dark ? 'dark' : 'light'; root.style.setProperty('--fs', String(+SET('size') || 1)); root.lang = SET('lang');
  applyRate(); if (SETHOOK) { try { SETHOOK(); } catch (e) { } }
}
if (darkMQ && darkMQ.addEventListener) darkMQ.addEventListener('change', () => applySettings());
const rateText = r => (+r).toFixed(2).replace(/0$/, '') + 'x';
function settingsPanel() {
  const d = el('div', 'settings'), pick = (name, opts, cur) => `<div class="seg" role="radiogroup" aria-label="${T(name)}">${opts.map(o => `<label><input type="radio" name="${name}" value="${o[0]}" ${String(cur) === String(o[0]) ? 'checked' : ''}><span>${T(o[1])}</span></label>`).join('')}</div>`;
  d.innerHTML = `<h2>${T('settings')}</h2>
<div class="card"><h3>${T('setVoice')}</h3>
<div class="sl"><label for="srate"><b>${T('setRate')}</b></label><output id="srateo"></output><input type="range" id="srate" min="0.5" max="1.5" step="0.05" value="${+SET('rate')}"></div>
<div class="row small muted" style="justify-content:space-between"><span>${T('setSlower')}</span><span>${T('setNormal')}</span><span>${T('setFaster')}</span></div>
<div class="row" style="margin:10px 0 14px"><button class="ghost" id="ssample">${T('setSample')}</button><button class="ghost" id="srate1">${T('setRateReset')}</button></div>
<label class="tog"><input type="checkbox" id="sauto" ${SET('auto') ? 'checked' : ''}> <span>${T('setAuto')}</span></label><p class="small muted" style="margin:-6px 0 12px 32px">${T('setAutoNote')}</p>
<label class="tog"><input type="checkbox" id="ssubs" ${SET('subs') ? 'checked' : ''}> <span>${T('setSubs')}</span></label>
<label class="tog"><input type="checkbox" id="sbuild" ${SET('build') ? 'checked' : ''}> <span>${T('setBuild')}</span></label></div>
<div class="card"><h3>${T('regQ')}</h3><p class="small muted" style="margin:0 0 8px">${T('regQNote')}</p>${pick('setReg', [[true, 'regYes'], [false, 'regNo']], SET('reg') !== false)}</div>
<div class="card"><h3>${T('setLook')}</h3><p style="margin:0 0 4px"><b>${T('setTheme')}</b></p>${pick('setTheme', [['light', 'setLight'], ['dark', 'setDark'], ['auto', 'setAutoTheme']], SET('theme'))}
<p style="margin:14px 0 4px"><b>${T('setSize')}</b></p>${pick('setSize', [[1, 'setSize1'], [1.15, 'setSize2'], [1.3, 'setSize3']], SET('size'))}</div>
<div class="card"><h3><label for="slang">${T('setLang')}</label></h3><select id="slang"><option value="en" selected>English</option></select><p class="small muted">${T('setLangNote')}</p></div>
<p class="small muted">${T('setSaved')}</p>`;
  const put = (k, v) => { ST.set[k] = v; save(); applySettings(); }, ro = $('#srateo', d), rs = $('#srate', d); let smp = null;
  const showRate = () => { ro.textContent = rateText(rs.value); rs.setAttribute('aria-valuetext', rateText(rs.value)); };
  const stopSmp = () => { if (smp) { smp.pause(); smp = null; $('#ssample', d).textContent = T('setSample'); } };
  rs.oninput = () => { showRate(); put('rate', +rs.value); if (smp) smp.playbackRate = +rs.value; }; showRate();
  $('#srate1', d).onclick = () => { rs.value = 1; rs.oninput(); };
  $('#ssample', d).onclick = () => { if (smp) { stopSmp(); return; } if (CUR) { try { CUR.pause(); } catch (e) { } } smp = new Audio('audio/' + LANG + '/m01-l1/s01.mp3'); smp.playbackRate = +SET('rate'); smp.onended = stopSmp; smp.play().then(() => { $('#ssample', d).textContent = T('setSampleStop'); }).catch(() => { smp = null; }); };
  $('#sauto', d).onchange = e => put('auto', e.target.checked);
  $('#ssubs', d).onchange = e => put('subs', e.target.checked);
  $('#sbuild', d).onchange = e => put('build', e.target.checked);
  $$('input[name="setReg"]', d).forEach(x => x.onchange = () => put('reg', x.value === 'true'));
  $$('input[name="setTheme"]', d).forEach(x => x.onchange = () => put('theme', x.value));
  $$('input[name="setSize"]', d).forEach(x => x.onchange = () => put('size', +x.value));
  $('#slang', d).onchange = e => put('lang', e.target.value);
  d.stop = stopSmp; return d;
}
let PREV = '#/';   // the page the learner was on before opening Settings
function viewSettings() { shell(''); const p = settingsPanel(); $('#view').appendChild(p); const bk = el('p', ''); bk.innerHTML = `<a class="btn" style="display:inline-block;text-decoration:none" href="${PREV}">${T('setBack')}</a>`; $('#view').appendChild(bk); const stop = () => { p.stop(); window.removeEventListener('hashchange', stop); }; window.addEventListener('hashchange', stop); }
function openSettings() {
  if ($('dialog.setdlg')) return; const dlg = el('dialog', 'setdlg'), p = settingsPanel(), row = el('div', 'row', `<button class="btn">${T('setDone')}</button>`);
  dlg.appendChild(p); dlg.appendChild(row); document.body.appendChild(dlg); $('button', row).onclick = () => dlg.close();
  dlg.addEventListener('close', () => { p.stop(); dlg.remove(); }); dlg.addEventListener('click', e => { if (e.target === dlg) dlg.close(); });
  if (dlg.showModal) dlg.showModal(); else dlg.setAttribute('open', '');
}
/* ---------- shell ---------- */
const app = () => $('#app');
/* the two logos: shown in the top bar of every page, in the lesson bar, on printed pages and on the certificate */
const LOGOS = [{ f: 'img/logo-cbioigh', w: 184, h: 96, k: 'logo1' }, { f: 'img/logo-igha', w: 307, h: 96, k: 'logo2' }];
/* how far the learner is: lessons passed, as a percent of the lessons in her path. Shown at the top right of every page. */
const progBox = cls => { if (!ST.role || !C) return ''; const all = allMyLessons().filter(l => l.built), n = all.filter(l => passed(l.id)).length, pc = all.length ? Math.round(100 * n / all.length) : 0; return `<a class="prog ${cls || ''}" href="#/" title="${T('progTitle', n, all.length)}" aria-label="${T('progTitle', n, all.length)}">${pc}%</a>`; };
const logoImg = (n, cls) => `<span class="logo ${cls || ''}"><img src="${LOGOS[n].f}.png" width="${LOGOS[n].w}" height="${LOGOS[n].h}" alt="${T(LOGOS[n].k)}"></span>`;
function shell(inner, o = {}) {
  hush(); stopClip(); CUR = null; SETHOOK = null; document.body.classList.toggle('chw', ST.role === 'C');
  app().innerHTML = `${progBox('fix')}<div class="draft"><div class="wrap">${T('draftBanner')}</div></div><header class="top"><div class="wrap">${logoImg(0)}<h1>${T('appTitle')}</h1>${logoImg(1)}</div>${ST.role && !o.bare ? `<div class="wrap small" style="margin-top:8px"><a href="#/">${T('home')}</a><a href="#/materials">${T('materials')}</a><a href="#/glossary">${T('glossary')}</a><a href="#/clips">${T('clipsNav')}</a>${C.register ? `<a href="#/register">${T('regNav')}</a>` : ''}<a href="#/practice">${T('practiceNav')}</a><a href="#/cert">${T('certificate')}</a><a href="#/setup">${T('changeRole')}</a><a href="#/settings">${T('settings')}</a></div>` : `<div class="wrap small" style="margin-top:8px"><a href="#/setup">${T('startNav')}</a><a href="#/settings">${T('settings')}</a></div>`}</header><main><div class="wrap" id="view">${inner}</div></main>`;
  window.scrollTo(0, 0);
}

/* ---------- start screen: role and optional modules ---------- */
function viewSetup() {
  let role = ST.role, opts = Object.assign({}, ST.opts);
  shell(`<h2>${T('setupTitle')}</h2><p>${T('setupIntro')}</p><div class="roles grid three">${['M', 'N', 'C'].map(r => `<button data-r="${r}">${icon({ M: 'clipboard', N: 'nurse', C: 'chw' }[r], 90)}<b>${T('role' + r)}</b>${T('role' + r + 'd')}</button>`).join('')}</div><div id="optbox" class="panel" style="margin-top:16px" hidden><h3>${T('optTitle')}</h3><p class="small muted">${T('optIntro')}</p><div id="opts"></div></div><div id="regbox" class="panel" style="margin-top:16px" hidden><h3>${T('regQ')}</h3><p class="small muted">${T('regQNote')}</p><div class="seg" role="radiogroup" aria-label="${T('regQ')}"><label><input type="radio" name="regq" value="1" ${SET('reg') !== false ? 'checked' : ''}><span>${T('regYes')}</span></label><label><input type="radio" name="regq" value="0" ${SET('reg') === false ? 'checked' : ''}><span>${T('regNo')}</span></label></div></div><p><label class="small" for="nm">${T('nameLabel')}</label><br><input id="nm" style="font:17px system-ui;padding:8px;border:1.5px solid var(--line);border-radius:8px;width:min(100%,24em)" value="${esc(ST.name)}"></p><p class="small muted">${T('privacy')}</p><button class="btn" id="go" disabled>${T('start')}</button>`, { bare: !ST.role });
  const drawOpts = () => { $('#optbox').hidden = !role; $('#regbox').hidden = !role; if (!role) return; const keys = role === 'C' ? ['cg', 'cbc'] : role === 'N' ? ['ba', 'cg', 'cbc'] : ['ba', 'pdi', 'cg', 'cbc']; $('#opts').innerHTML = keys.map(k => `<label class="opt"><input type="checkbox" data-k="${k}" ${opts[k] ? 'checked' : ''}><span>${T('opt_' + k)}</span></label>`).join(''); $$('#opts input').forEach(c => c.onchange = () => { opts[c.dataset.k] = c.checked; }); };
  const pick = () => { $$('.roles button').forEach(b => b.classList.toggle('sel', b.dataset.r === role)); $('#go').disabled = !role; drawOpts(); };
  $$('.roles button').forEach(b => b.onclick = () => { role = b.dataset.r; pick(); });
  $('#go').onclick = () => { ST.role = role; ST.opts = opts; ST.set = Object.assign({}, ST.set, { reg: !$('input[name="regq"][value="0"]').checked }); ST.name = $('#nm').value.trim(); save(); location.hash = '#/'; route(); };
  pick();
}

/* ---------- home ---------- */
function viewHome() {
  const mods = myModules(), all = allMyLessons(), nPass = all.filter(l => passed(l.id)).length, nxt = all.find(l => l.built && !passed(l.id));
  let h = `<div class="panel"><div class="row"><span class="pill">${T('role' + ST.role)}</span><span>${T('lessonsDone', nPass, all.length)}</span></div><div class="bar" style="margin:10px 0"><i style="width:${all.length ? nPass / all.length * 100 : 0}%"></i></div>${nxt ? `<a class="btn" style="display:inline-block;text-decoration:none;padding:12px 18px;border-radius:10px;color:#fff" href="#/lesson/${nxt.id}">${T('continue')}: ${esc(nxt.title)}</a>` : ''}</div>`;
  [1, 2, 3].forEach(lv => {
    const ms = mods.filter(m => m.level === lv); if (!ms.length) return;
    h += `<h2>${T('level', lv)}: ${esc(C.levels[lv])}</h2>`;
    ms.forEach(m => {
      const ls = lessonsOf(m), np = ls.filter(l => passed(l.id)).length;
      h += `<details class="mod" ${np < ls.length ? 'open' : ''}><summary><span class="num">${m.n}</span><span class="mt">${esc(m.title)}${m.opt ? ` <span class="pill warn">${T('optional')}</span>` : ''}</span><span class="pill ${np === ls.length ? 'ok' : ''}">${np}/${ls.length}</span></summary><ul>` +
        ls.map(l => `<li>${l.built ? `<a href="#/lesson/${l.id}">${esc(l.title)}</a>` : `<span style="flex:1" class="muted">${esc(l.title)} (${T('notBuilt')})</span>`}${passed(l.id) ? `<span class="pill ok">${T('passed')}</span>` : ST.lessons[l.id] ? `<span class="pill">${T('started')}</span>` : ''}</li>`).join('') +
        (m.test && myTests().includes(m.test) ? `<li><a href="#/test/${m.test}"><b>${T('unitTest')}:</b> ${esc(C.tests[m.test].title)}${C.tests[m.test].built ? '' : ` (${T('notBuilt')})`}</a>${ST.tests[m.test] && ST.tests[m.test].passed ? `<span class="pill ok">${T('passed')}</span>` : ''}</li>` : '') +
        `<li class="small"><a href="print/jobaid-m${String(m.n).padStart(2, '0')}.html">${T('jobaidOpen')}</a><a href="print/study-m${String(m.n).padStart(2, '0')}.html">${T('studyOpen')}</a></li></ul></details>`;
    });
  });
  if (C.values && ST.role !== 'C') h += `<div class="card"><a href="#/lesson/values"><b>${T('valuesTitle')}</b></a><div class="small muted">${T('valuesNote')}</div></div>`;
  h += `<div class="panel"><div class="row"><button class="ghost" id="off">${T('offlineBtn')}</button><span id="offmsg" class="small"></span></div><p class="small muted">${T('privacy')}</p><button class="ghost" id="rst">${T('reset')}</button></div>`;
  shell(h);
  $('#rst').onclick = () => { if (confirm(T('resetAsk'))) { localStorage.removeItem(KEY); ST = load(); location.hash = '#/setup'; route(); } };
  $('#off').onclick = offline;
}
async function offline() {
  const msg = $('#offmsg');
  try {
    const list = await (await fetch('offline-chw.json', { cache: 'no-store' })).json(); let files = list.files.slice();
    if (ST.role !== 'C') { for (const l of allMyLessons()) if (l.built) { files.push(BASE + 'lessons/' + l.id + '.json'); (l.audio || []).forEach(s => files.push('audio/' + LANG + '/' + l.id + '/' + s + '.mp3')); (l.pics || []).forEach(f => files.push(f)); } }
    files = [...new Set(files)]; const c = await caches.open('cbio-course'); let n = 0;
    for (const f of files) { try { await c.add(f); } catch (e) { } n++; if (n % 5 === 0 || n === files.length) msg.textContent = T('offlineBusy', n, files.length); }
    msg.textContent = T('offlineDone');
  } catch (e) { msg.textContent = T('offlineFail'); }
}

/* ---------- lesson ---------- */
async function viewLesson(id, at) {
  let L; try { L = await getJSON('lessons/' + id + '.json'); } catch (e) { shell(`<p>${T('loadFail')}</p><a href="#/">${T('backHome')}</a>`); return; }
  const meta = id === 'values' ? C.values : C.modules.flatMap(m => m.lessons).find(l => l.id === id) || {}, hasAud = sid => (meta.audio || []).includes(sid);
  // The line above the lesson title: which module this is, and which of the learner's lessons in that module.
  const inMod = C.modules.find(m => m.lessons.some(l => l.id === id)), mine = inMod ? lessonsOf(inMod) : [], nth = mine.findIndex(l => l.id === id);
  const where = inMod ? (inMod.n ? T('module', inMod.n) + ': ' : '') + (inMod.short || inMod.title) + (nth >= 0 ? ' \u00b7 ' + T('lessonOf', nth + 1, mine.length) : '') : '';
  const main = L.slides.filter(s => s.sec !== 'faith' && forMode(s)), faith = L.slides.filter(s => s.sec === 'faith'), st = LS(id), chw = L.kind === 'chw';
  let i = Math.min(at != null ? at : (st.slide || 0), main.length - 1), audio = null;
  document.body.classList.toggle('chw', chw);
  const stopAudio = () => { if (audio) { audio.pause(); audio = null; } hush(); stopClip(); };
  function draw() {
    stopAudio(); const s = main[i]; st.slide = i; save(); history.replaceState(null, '', '#/lesson/' + id + '/' + i);
    const hasVis = !!(s.visual) && !chw;
    app().innerHTML = `<div class="ltop"><div class="wrap"><a href="#/" aria-label="${T('close')}" class="ghost" style="padding:6px 12px;text-decoration:none;border-radius:10px">&#10005;</a><div class="lt">${where ? `<span class="lw">${esc(where)}</span>` : ''}<span class="ln">${esc(L.title)}</span></div><span class="small muted">${T('slideOf', i + 1, main.length)}</span>${progBox()}<button class="ghost gear" id="gear" aria-label="${T('settings')}" title="${T('settings')}">&#9881;</button>${logoImg(0, 'sm')}${logoImg(1, 'sm')}</div><div class="wrap"><div class="segs">${main.map((x, j) => `<i class="${j < i ? 'past' : j === i ? 'on' : ''}"></i>`).join('')}</div></div></div><main><div class="wrap"><span class="sec">${T('sec_' + s.sec)}</span><h2>${esc(s.title)}</h2><div class="slide ${hasVis ? 'hasvis' : ''}"><div class="colA"></div>${hasVis ? `<div class="colB">${visual(s.visual)}</div>` : ''}</div><div id="acts"></div><div class="nav"><button class="ghost" id="bk" ${i === 0 ? 'disabled' : ''}>${T('back')}</button><button class="btn" id="nx">${i === main.length - 1 ? T('finish') : T('next')}</button></div><details class="small" style="margin-top:26px"><summary>${T('sourcesTitle')}</summary><p><b>${T('sources')}</b></p><ul>${(L.sources || []).map(x => `<li>${esc(x)}</li>`).join('')}</ul>${(L.unverified || []).length ? `<p><b>${T('unverified')}</b></p><ul>${L.unverified.map(x => `<li>[UNVERIFIED] ${esc(x)}</li>`).join('')}</ul>` : ''}</details></div></main>`;
    const A = $('.colA'); let h = '';
    if (chw) h += (s.visual ? visual(s.visual) : '') + `<div class="cap">${esc(s.cap || s.title)}</div>`;
    if (s.points) h += `<ul class="points">${s.points.map(p => `<li>${esc(p)}</li>`).join('')}</ul>`;
    h += table(s.table);
    const ha = hasAud(s.id);
    h += `<div class="audio">${ha ? `<button class="btn ${chw ? 'bigplay' : ''}" id="pl" aria-label="${T('play')}">${chw ? '&#9654;' : T('play')}</button><button class="ghost" id="rp">${T('replay')}</button>` : (s.nar ? `<span class="noaud">${T('noAudio')}</span>${synth ? `<button class="ghost" id="tts">${T('listenDevice')}</button>` : ''}` : '')}${s.nar && ha ? `<button class="ghost" id="sb">${T(SET('subs') ? 'subsOff' : 'subsOn')}</button>` : ''}${ha ? `<button class="ghost" id="spd" aria-label="${T('setRate')}">${T('speedBtn', rateText(SET('rate')))}</button>` : ''}</div>`;
    if (s.nar) h += `<div class="subs" id="subs" ${ha && !SET('subs') ? 'hidden' : ''}>${esc(s.nar)}</div>`;
    A.innerHTML = h;
    CUR = null; SETHOOK = () => { if ($('#subs') && ha) $('#subs').hidden = !SET('subs'); if ($('#sb')) $('#sb').textContent = T(SET('subs') ? 'subsOff' : 'subsOn'); if ($('#spd')) $('#spd').textContent = T('speedBtn', rateText(SET('rate'))); };
    if ($('#gear')) $('#gear').onclick = openSettings;
    if (ha) {
      audio = new Audio('audio/' + LANG + '/' + id + '/' + s.id + '.mp3'); const pl = $('#pl'), lab = p => { pl.innerHTML = chw ? (p ? '&#10074;&#10074;' : '&#9654;') : T(p ? 'pause' : 'play'); };
      pl.onclick = () => { if (audio.paused) audio.play().catch(() => { }); else audio.pause(); }; audio.onplay = () => { stopClip(); lab(true); }; audio.onpause = () => lab(false); audio.onended = () => lab(false);
      $('#rp').onclick = () => { audio.currentTime = 0; audio.play().catch(() => { }); };
      CUR = audio; applyRate(); buildUp(audio, $('.vis', app()), s.nar);
      if (ST.set.played && SET('auto')) audio.play().catch(() => { });
      pl.addEventListener('click', () => { ST.set.played = true; }, { once: true });
      if ($('#sb')) $('#sb').onclick = () => { ST.set.subs = !SET('subs'); save(); SETHOOK(); };
      if ($('#spd')) $('#spd').onclick = openSettings;
    } else if ($('#tts')) $('#tts').onclick = () => say(s.nar);
    const host = $('#acts');
    if (s.whatif) { host.appendChild(el('div', 'whatif', s.whatif.map(w => `<details><summary>${esc(w.q)}</summary><p>${esc(w.a)}</p></details>`).join(''))); if (chw) $$('.whatif details', host).forEach((d, k) => d.addEventListener('toggle', () => { if (d.open) say(s.whatif[k].q + ' ' + s.whatif[k].a); })); }
    if (s.links) host.appendChild(el('div', 'row', s.links.map(l => `<a class="btn" style="text-decoration:none;color:#fff;padding:12px 18px;border-radius:10px" target="_blank" rel="noopener" href="${esc(l.u)}">${esc(l.t)}</a>`).join('')));
    if (s.sec === 'check' && s.acts) drawCheck(host, s);
    else {
      // A question with its own narration (a.nar) is introduced by its recording as soon as the question before it is finished.
      const intro = [];
      (s.acts || []).filter(forRole).forEach((a, k) => {
        const o = { chw, key: id + s.id + k };
        if (chw && a.nar) { const f = s.id + '-q' + (s.acts.indexOf(a) + 1); o.clip = hasAud(f) ? 'audio/' + LANG + '/' + id + '/' + f + '.mp3' : ''; o.quiet = () => { if (audio) audio.pause(); }; o.intro = fn => { intro[k] = fn; }; }
        host.appendChild(renderAct(a, r => { if (r.done) { st.pts[s.id + '_' + k] = [r.pts, r.max]; save(); if (intro[k + 1] && SET('auto')) afterSpeech(intro[k + 1]); } }, o));
      });
    }
    if (i === main.length - 1) { const rp = regPanel(id); if (rp) host.appendChild(rp); }
    if (s.sec === 'jobaid' && L.module) host.appendChild(el('div', 'row', `<a class="btn" style="text-decoration:none;color:#fff;padding:12px 18px;border-radius:10px" href="print/jobaid-m${String(L.module).padStart(2, '0')}.html">${T('jobaidOpen')}</a><a class="ghost" style="text-decoration:none;padding:11px 16px;border-radius:10px" href="print/study-m${String(L.module).padStart(2, '0')}.html">${T('studyOpen')}</a>`));
    if (i === main.length - 1 && faith.length) { const f = el('div', 'faith', `<button class="ghost" id="fbtn">${T('seeFaith')}</button> <span class="small muted">${T('faithNote')}</span><div id="fbody" hidden></div>`); host.appendChild(f); $('#fbtn').onclick = () => { $('#fbody').hidden = false; $('#fbody').innerHTML = faith.map(x => `<h3>${esc(x.title)}</h3><div class="subs">${esc(x.nar)}</div>`).join(''); }; }
    $('#bk').onclick = () => { if (i > 0) { i--; draw(); window.scrollTo(0, 0); } };
    $('#nx').onclick = () => { if (i < main.length - 1) { i++; draw(); window.scrollTo(0, 0); } else end(); };
  }
  function drawCheck(host, s) {
    const n = s.draw || (chw ? Math.min(4, s.acts.length) : Math.min(5, s.acts.length));
    const go = () => {
      host.innerHTML = ''; host.appendChild(el('p', 'panel', T('checkIntro', PASS))); const bank = s.acts.filter(forRole), pick = drawItems(bank, Math.min(n, bank.length), st.last || []); st.last = pick; save();
      runQuiz(host, pick.map(k => bank[k]), { chw }, (pts, max, pct, out) => {
        st.tries = (st.tries || 0) + 1; st.best = Math.max(st.best || 0, pct); if (pct >= PASS) st.passed = true; save();
        out.innerHTML = fb(pct >= PASS ? 'ok' : 'no', T('checkResult', pts, max, pct), T(pct >= PASS ? 'checkPass' : 'checkFail')) + `<div class="row" style="margin-top:10px"><button class="ghost" id="again">${T('tryAgain')}</button></div>`;
        $('#again').onclick = go; out.scrollIntoView({ block: 'nearest' });
      });
    };
    go();
  }
  function end() {
    stopAudio(); const hasCheck = main.some(s => s.sec === 'check' && s.acts); if (!hasCheck && !/^m20-/.test(id)) { st.passed = true; } st.done = true; st.slide = 0; save();
    if (/^m20-/.test(id)) { location.hash = '#/final'; return; }
    const nx = nextLesson(id);
    shell(`<div class="card" style="text-align:center">${icon(st.passed ? 'check' : 'warning', 110)}<h2>${T('lessonDone')}</h2><p>${st.passed ? T('checkPass') : T('checkFail')} ${T('lessonDoneTxt')}</p><div class="row" style="justify-content:center">${!st.passed ? `<a class="btn" style="text-decoration:none;color:#fff;padding:12px 18px;border-radius:10px" href="#/lesson/${id}/${Math.max(0, main.findIndex(s => s.sec === 'check'))}">${T('tryAgain')}</a>` : ''}${nx && nx.built ? `<a class="btn" style="text-decoration:none;color:#fff;padding:12px 18px;border-radius:10px" href="#/lesson/${nx.id}/0">${T('nextLesson')}: ${esc(nx.title)}</a>` : ''}<a class="ghost" style="text-decoration:none;padding:11px 16px;border-radius:10px" href="#/">${T('backHome')}</a></div></div>`);
  }
  draw();
}

/* ---------- unit tests and final assessment ---------- */
// How the learner's project keeps its records: in the CBIO-MCH-Register (the default) or on paper. A slide or an exercise
// marked only:'register' or only:'paper' is shown to learners of that kind only.
const MODE = () => SET('reg') === false ? 'paper' : 'register', forMode = x => !x.only || x.only === MODE();
const forRole = a => (!a.paths || a.paths.includes(ST.role)) && forMode(a);
async function viewTest(tid) {
  let Tst; try { Tst = await getJSON('tests/' + tid + '.json'); } catch (e) { shell(`<h2>${esc((C.tests[tid] || {}).title || tid)}</h2><p>${T('notBuilt')}</p><a href="#/">${T('backHome')}</a>`); return; }
  const items = Tst.items.filter(forRole), rec = (ST.tests[tid] = ST.tests[tid] || {});
  const go = () => {
    shell(`<h2>${esc(Tst.title)}</h2><p class="panel">${T('testIntro', PASS)}</p><div id="q"></div><p><a href="#/">${T('backHome')}</a></p>`);
    const pick = drawItems(items, Math.min(Tst.draw, items.length), rec.last || []); rec.last = pick; save();
    runQuiz($('#q'), pick.map(k => items[k]), { single: true }, (pts, max, pct, out) => { rec.tries = (rec.tries || 0) + 1; rec.best = Math.max(rec.best || 0, pct); if (pct >= PASS) rec.passed = true; save(); out.innerHTML = fb(pct >= PASS ? 'ok' : 'no', T('testResult', pts, max, pct), T(pct >= PASS ? 'testPass' : 'testFail')) + `<div class="row" style="margin-top:10px"><button class="ghost" id="again">${T('tryAgain')}</button><a href="#/">${T('backHome')}</a></div>`; $('#again').onclick = go; });
  };
  go();
}
async function viewFinal() {
  const rec = (ST.tests.final = ST.tests.final || {}), chw = ST.role === 'C'; let K = [], D = [];
  for (const m of myModules()) { try { (await getJSON('bank/m' + String(m.n).padStart(2, '0') + '.json')).forEach(a => { if (a.paths.includes(ST.role) && ['mcq', 'order', 'sort', 'calc'].includes(a.type)) K.push(a); }); } catch (e) { } }
  if (!chw) for (const t of myTests()) { try { (await getJSON('tests/' + t + '.json')).items.filter(forRole).forEach(a => D.push(a)); } catch (e) { } }
  const go = () => {
    shell(`<h2>${T('finalTitle')}</h2><p class="panel">${T('finalIntro', PASS)}</p><div id="q"></div><p><a href="#/">${T('backHome')}</a></p>`);
    const nK = chw ? 10 : (D.length ? 10 : 20), items = shuffle(drawItems(K, Math.min(nK, K.length), []).map(i => K[i]).concat(drawItems(D, Math.min(10, D.length), []).map(i => D[i])));
    runQuiz($('#q'), items, { single: true, chw }, (pts, max, pct, out) => { rec.tries = (rec.tries || 0) + 1; rec.best = Math.max(rec.best || 0, pct); if (pct >= PASS) { rec.passed = true; LS(chw ? 'm20-c1' : 'm20-l1').passed = true; } save(); out.innerHTML = fb(pct >= PASS ? 'ok' : 'no', T('testResult', pts, max, pct), T(pct >= PASS ? 'testPass' : 'testFail')) + `<div class="row" style="margin-top:10px"><button class="ghost" id="again">${T('tryAgain')}</button><a href="#/cert">${T('certificate')}</a></div>`; $('#again').onclick = go; });
  };
  go();
}

/* ---------- certificate: a small PDF written in the browser, marked DRAFT ---------- */
function certStatus() {
  const mods = myModules(), done = lv => mods.filter(m => m.level === lv && !m.opt && m.n !== 20).every(m => lessonsOf(m).every(l => passed(l.id))), tests = myTests().filter(t => !C.modules.find(m => m.test === t).opt);
  const l1 = done(1) && (ST.role === 'C' || !!(ST.tests.ut1 && ST.tests.ut1.passed));
  const p1 = l1 && done(2) && tests.every(t => ST.tests[t] && ST.tests[t].passed) && !!(ST.tests.final && ST.tests.final.passed);
  const need = (C.checklists || []).filter(c => c.roles.includes(ST.role) && (!c.opt || (ST.opts || {})[c.opt])), p2 = p1 && need.length > 0 && need.every(c => ST.sup[c.id] && +ST.sup[c.id].score >= PASS);
  const add = mods.filter(m => m.opt && lessonsOf(m).every(l => passed(l.id)) && (!m.test || ST.role === 'C' || (ST.tests[m.test] && ST.tests[m.test].passed))).map(m => m.short);
  return { l1, p1, p2, add };
}
function pdf(lines, mark, imgs) {
  // lines: [x, y, size, text, bold]; page 842 x 595 (A4 landscape); standard Helvetica, no embedding
  // imgs: [{bin, w, h, x, y, bw, bh}] JPEG logos, each drawn to fit inside the box bw x bh at x, y
  const A = s => String(s).replace(/[^\x20-\x7e]/g, '?').replace(/([\\()])/g, '\\$1');
  imgs = imgs || [];
  let c = 'q 0.92 0.92 0.92 rg BT /F2 150 Tf 0.8660 0.5 -0.5 0.8660 190 110 Tm (' + A(mark) + ') Tj ET Q\n0.12 0.23 0.58 RG 3 w 30 30 782 535 re S\n';
  imgs.forEach((m, i) => { const k = Math.min(m.bw / m.w, m.bh / m.h), W = m.w * k, H = m.h * k; c += `q ${W.toFixed(2)} 0 0 ${H.toFixed(2)} ${(m.x + (m.bw - W) / 2).toFixed(2)} ${(m.y + (m.bh - H) / 2).toFixed(2)} cm /Im${i} Do Q\n`; });
  lines.forEach(l => { c += `BT /${l[4] ? 'F2' : 'F1'} ${l[2]} Tf ${l[0]} ${l[1]} Td (${A(l[3])}) Tj ET\n`; });
  const xo = imgs.map((m, i) => `/Im${i} ${7 + i} 0 R`).join(' ');
  const objs = ['<< /Type /Catalog /Pages 2 0 R >>', '<< /Type /Pages /Kids [3 0 R] /Count 1 >>', `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 842 595] /Contents 6 0 R /Resources << /Font << /F1 4 0 R /F2 5 0 R >>${xo ? ` /XObject << ${xo} >>` : ''} >> >>`, '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>', '<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica-Bold >>', `<< /Length ${c.length} >>\nstream\n${c}endstream`]
    .concat(imgs.map(m => `<< /Type /XObject /Subtype /Image /Width ${m.w} /Height ${m.h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${m.bin.length} >>\nstream\n${m.bin}\nendstream`));
  let out = '%PDF-1.4\n'; const off = []; objs.forEach((o, i) => { off.push(out.length); out += `${i + 1} 0 obj\n${o}\nendobj\n`; });
  const x = out.length; out += `xref\n0 ${objs.length + 1}\n0000000000 65535 f \n` + off.map(o => String(o).padStart(10, '0') + ' 00000 n \n').join('') + `trailer\n<< /Size ${objs.length + 1} /Root 1 0 R >>\nstartxref\n${x}\n%%EOF`;
  // every character is one byte (text is ASCII, image data is kept as one character for each byte)
  const bytes = new Uint8Array(out.length); for (let i = 0; i < out.length; i++) bytes[i] = out.charCodeAt(i) & 255;
  return new Blob([bytes], { type: 'application/pdf' });
}
let LOGOBIN = null;
async function loadLogos() {
  if (LOGOBIN) return LOGOBIN;
  const got = await Promise.all(LOGOS.map(async l => { try { const r = await fetch(l.f + '.jpg'); if (!r.ok) return null; const u = new Uint8Array(await r.arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 8192) s += String.fromCharCode.apply(null, u.subarray(i, i + 8192)); return s; } catch (e) { return null; } }));
  LOGOBIN = got; return got;
}
function viewCert() {
  const s = certStatus(), row = (ok, t, need) => `<div class="card"><div class="row"><b style="flex:1">${T(t)}</b>${ok ? `<button class="btn dl" data-t="${t}">${T('certGet')}</button>` : ''}</div>${ok ? '' : `<div class="small muted">${T(need)}</div>`}</div>`;
  shell(`<h2>${T('certTitle')}</h2><p>${T('certIntro')}</p><p><label for="cn">${T('certName')}</label><br><input id="cn" style="font:17px system-ui;padding:8px;border:1.5px solid var(--line);border-radius:8px;width:min(100%,24em)" value="${esc(ST.name)}"></p>${row(s.l1, 'cert1', 'certNeed1')}${row(s.p1, 'cert2', 'certNeed2')}${row(s.p2, 'cert3', 'certNeed3')}<p class="small muted">${T('certAdd', s.add.join(', ') || T('certNoAdd'))}</p><p class="small muted">${T('privacy')}</p>`);
  $('#cn').oninput = () => { ST.name = $('#cn').value.trim(); save(); };
  $$('.dl').forEach(b => b.onclick = async () => { const d = new Date().toISOString().slice(0, 10), blob = makeCert(b.dataset.t, d, await loadLogos()), a = el('a'); a.href = URL.createObjectURL(blob); a.download = 'CBIO-plus-certificate-DRAFT-' + d + '.pdf'; document.body.appendChild(a); a.click(); a.remove(); });
}
function makeCert(t, d, bins) {
  const s = certStatus(), imgs = LOGOS.map((l, i) => bins && bins[i] ? { bin: bins[i], w: l.w, h: l.h, x: i ? 632 : 60, y: 480, bw: 150, bh: 60 } : null).filter(Boolean);
  return pdf([[236, 462, 12, T('certOrg')], [300, 418, 30, T('appTitle'), 1], [120, 370, 16, T('certName') + ':'], [120, 335, 28, ST.name || '________________', 1], [120, 295, 16, T('certLine')], [120, 262, 22, T(t), 1], [120, 222, 14, T('certPath', T('role' + ST.role))], [120, 200, 14, T('certAdd', s.add.join(', ') || T('certNoAdd'))], [120, 178, 14, T('certDate', d)], [120, 70, 10, T('certFoot')], [640, 70, 14, T('certDraft'), 1]], T('certDraft'), imgs);
}
window.__cbio = { makeCert, certStatus, state: () => ST, setState: s => { ST = Object.assign(load(), s); save(); } };

/* ---------- glossary, materials, supervised practice, clips ---------- */
async function viewGlossary() {
  const G = await getJSON('glossary.json');
  shell(`<h2>${T('glossary')}</h2><p>${T('glossaryIntro')}</p><p><input id="gs" placeholder="${T('search')}" aria-label="${T('search')}" style="font:17px system-ui;padding:8px;border:1.5px solid var(--line);border-radius:8px;width:min(100%,24em)"></p><dl id="gl"></dl>`);
  const draw = q => { $('#gl').innerHTML = G.filter(g => !q || (g.term + ' ' + g.def).toLowerCase().includes(q)).map(g => `<dt><b>${esc(g.term)}</b></dt><dd style="margin:0 0 12px">${esc(g.def)}</dd>`).join(''); };
  $('#gs').oninput = e => draw(e.target.value.toLowerCase()); draw('');
}
function viewMaterials() {
  const kinds = {}; (C.print || []).forEach(p => (kinds[p.kind] = kinds[p.kind] || []).push(p));
  shell(`<h2>${T('materials')}</h2><p>${T('materialsIntro')}</p>` + Object.keys(kinds).map(k => `<h3>${T(UI['kind_' + k] ? 'kind_' + k : 'kind_other')}</h3><ul>${kinds[k].map(p => `<li><a href="print/${p.file}">${esc(p.title)}</a></li>`).join('')}</ul>`).join(''));
}
function viewPractice() {
  const list = (C.checklists || []).filter(c => c.roles.includes(ST.role) && (!c.opt || (ST.opts || {})[c.opt]));
  shell(`<h2>${T('practiceNav')}</h2><p>${T('practiceIntro')}</p><p><a href="print/checklists.html">${T('kind_checklists')}</a></p>` + list.map(c => { const r = ST.sup[c.id] || {}; return `<div class="card" data-c="${c.id}"><h3>${esc(c.title)}</h3><div class="row"><label>${T('practiceScore')} <input type="number" min="0" max="100" class="sc" value="${esc(r.score || '')}" style="width:5em;font:17px system-ui;padding:6px"></label><label>${T('practiceBy')} <input class="by" value="${esc(r.by || '')}" style="font:17px system-ui;padding:6px"></label><label>${T('practiceDate')} <input type="date" class="dt" value="${esc(r.date || '')}" style="font:17px system-ui;padding:6px"></label><button class="btn sv">${T('save')}</button><span class="small ok"></span></div></div>`; }).join(''));
  $$('.card[data-c]').forEach(c => $('.sv', c).onclick = () => { ST.sup[c.dataset.c] = { score: $('.sc', c).value, by: $('.by', c).value, date: $('.dt', c).value }; save(); $('.ok', c).textContent = T('saved'); });
}
function viewClips(id) {
  const clips = C.clips || [];
  if (!id) { shell(`<h2>${T('clipsNav')}</h2><p>${T('clipsIntro')}</p>` + clips.map(c => `<div class="card"><a href="#/clips/${c.id}"><b>${esc(c.title)}</b></a> <span class="pill">${T('illustration')}</span>${c.built ? '' : ` <span class="pill warn">${T('notBuilt')}</span>`}<div class="small muted">${esc(c.about || '')}</div></div>`).join('')); return; }
  const c = clips.find(x => x.id === id); if (!c) { location.hash = '#/clips'; return; }
  if (!c.built) { shell(`<h2>${esc(c.title)}</h2><p>${T('clipNotBuilt')}</p><a href="#/clips">${T('back')}</a>`); return; }
  shell(`<h2>${esc(c.title)}</h2><div class="clipscreen"><video id="cv" src="clips/${c.id}.mp4" playsinline controls style="width:100%;height:100%"></video><span class="tag">${T('illustration')}</span></div><div class="subs" id="csub" style="margin-top:10px;min-height:3.2em"></div><div id="cq"></div><p><a href="#/clips">${T('back')}</a></p>`);
  applyRate(); $('#cv').onloadedmetadata = applyRate;
  const v = $('#cv'), stops = (c.stops || []).map(s => Object.assign({ done: false }, s));
  v.ontimeupdate = () => { const t = v.currentTime, cue = (c.subs || []).find(s => t >= s[0] && t < s[1]); $('#csub').textContent = cue ? cue[2] : ''; const st = stops.find(s => !s.done && t >= s.t); if (st) { st.done = true; v.pause(); v.controls = false; const q = $('#cq'); q.innerHTML = `<p class="pill warn">${T('answerToGoOn')}</p>`; q.appendChild(renderAct(st.q, r => { if (r.done) { v.controls = true; setTimeout(() => v.play().catch(() => { }), 900); } }, {})); } };
  v.onended = () => { $('#csub').textContent = T('clipEnd'); };
}

/* ---------- the CBIO-MCH-Register and its training manual (a separate site; this course links to it and reads its record of finished lessons) ---------- */
function regDone() { try { const j = JSON.parse(localStorage.getItem((C.register || {}).key) || 'null'); return (j && j.done) || {}; } catch (e) { return {}; } }
const regRow = (R, id, done, extra) => { const l = R.lessons.find(x => x.id === id) || { title: '', mins: 0 }; return `<li><span class="no">${esc(id)}</span><span class="t">${esc(l.title)}${extra || ''}</span><span class="small muted">${T('minutes', l.mins)}</span>${done[id] ? `<span class="pill ok">&#10003; ${T('regDone')}</span>` : ''}</li>`; };
const regVideo = R => !R.video ? '' : `<div class="card"><h3>${esc(R.video.title || T('regVideoTitle'))}</h3>${R.video.drive ? `<div class="clipscreen"><iframe src="https://drive.google.com/file/d/${encodeURIComponent(R.video.drive)}/preview" title="${esc(R.video.title || T('regVideoTitle'))}" allow="autoplay; fullscreen" allowfullscreen style="width:100%;height:100%;border:0"></iframe></div><p class="small muted">${T('regVideoNote')} <a href="https://drive.google.com/file/d/${encodeURIComponent(R.video.drive)}/view" target="_blank" rel="noopener">${T('regVideoOpen')}</a></p>` : R.video.youtube ? `<div class="clipscreen"><iframe src="https://www.youtube-nocookie.com/embed/${encodeURIComponent(R.video.youtube)}" title="${esc(R.video.title || T('regVideoTitle'))}" allowfullscreen style="width:100%;height:100%;border:0"></iframe></div>` : `<div class="clipscreen"><video src="${esc(R.video.src)}" controls playsinline style="width:100%;height:100%"></video></div>`}</div>`;
function regPanel(lid) {
  const R = C.register, ids = R && R.map && R.map[lid]; if (!ids || MODE() !== 'register') return null; const done = regDone(), box = el('div', 'panel reg');
  box.innerHTML = `<h3>${T('regPanelTitle')}</h3><p class="small">${T('regPanelText')}</p><ul class="regl">${ids.map(id => regRow(R, id, done)).join('')}</ul><div class="row"><a class="btn linkbtn" href="${R.training}" target="_blank" rel="noopener">${T('regOpenTraining')}</a><a href="#/register">${T(R.video ? 'regWatch' : 'regNav')}</a></div>`;
  return box;
}
function viewRegister() {
  const R = C.register; if (!R) { location.hash = '#/'; return; } const done = regDone(), parts = R.roles[ST.role] || Object.keys(R.parts), all = allMyLessons(), goes = {};
  Object.keys(R.map).forEach(lid => { const l = all.find(x => x.id === lid); if (l) R.map[lid].forEach(id => (goes[id] = goes[id] || []).push(l)); });
  shell(`<h2>${T('regTitle')}</h2><p>${T('regIntro')}</p><p class="small muted">${T('regPilot')}</p>${regVideo(R)}<div class="row" style="margin:12px 0"><a class="btn linkbtn" href="${R.training}" target="_blank" rel="noopener">${T('regOpenTraining')}</a><a class="ghost linkbtn" href="${R.register}" target="_blank" rel="noopener">${T('regOpenRegister')}</a><a class="ghost linkbtn" href="${R.manual}" target="_blank" rel="noopener">${T('regOpenManual')}</a></div><p class="small muted">${T('regNote')}</p>` +
    parts.map(p => { const ls = R.lessons.filter(l => l.part === p), ids = [...new Set(ls.map(l => l.id))], n = ids.filter(id => done[id]).length; return `<details class="mod" open><summary><span class="num">${esc(p)}</span><span class="mt">${esc(R.parts[p][0])} <span class="small muted">(${esc(R.parts[p][1])})</span></span><span class="pill ${n === ids.length ? 'ok' : ''}">${n}/${ids.length}</span></summary><ul class="regl">${ls.map(l => regRow(R, l.id, done, goes[l.id] ? `<div class="small muted">${T('regGoesWith', goes[l.id].map(x => `<a href="#/lesson/${x.id}">${esc(x.title)}</a>`).join(', '))}</div>` : '')).join('')}</ul></details>`; }).join(''));
}
/* ---------- router ---------- */
async function route() {
  const h = location.hash.replace(/^#\/?/, '').split('/');
  if (!C) { try { C = await getJSON('course.json'); UI = C.ui || {}; C.ui = C.ui || {}; document.title = T('appTitle'); } catch (e) { app().textContent = 'The course could not be loaded.'; return; } }
  applySettings();
  if (h[0] !== 'settings') PREV = location.hash || '#/';
  if (h[0] === 'settings') return viewSettings();
  if (!ST.role || h[0] === 'setup') return viewSetup();
  if (h[0] === 'lesson' && h[1]) return viewLesson(h[1], h[2] != null ? +h[2] : null);
  if (h[0] === 'test' && h[1]) return viewTest(h[1]);
  if (h[0] === 'final') return viewFinal();
  if (h[0] === 'cert') return viewCert();
  if (h[0] === 'glossary') return viewGlossary();
  if (h[0] === 'materials') return viewMaterials();
  if (h[0] === 'practice') return viewPractice();
  if (h[0] === 'clips') return viewClips(h[1]);
  if (h[0] === 'register') return viewRegister();
  return viewHome();
}
window.addEventListener('hashchange', route);
if ('serviceWorker' in navigator && location.protocol.startsWith('http')) navigator.serviceWorker.register('sw.js').catch(() => { });
route();
})();
