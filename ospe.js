// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* OSPE: timed stations as in a practical examination. A station shows a dissection photograph with its numbered drawing, or an enlarged model with one part in orange, and asks one or two questions.
   No answer is shown before the end; then every station is explained. Data: data-qbank/ospe.json (tools/qbank). Results stay in this browser. */
import { json } from './net.js?v=ui112';
import { t } from './i18n.js?v=ui112';
const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const q in a) if (q === 'cls') e.className = a[q]; else if (q.startsWith('on')) e[q] = a[q]; else if (a[q] != null && a[q] !== false) e.setAttribute(q, a[q]); e.append(...kids.filter((k) => k != null)); return e; };
let ALL = null, el = null, U = {}, R = null, tick = 0; const F = { n: 10, s: 60, reg: '' };
const mix = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
export const notice = () => null;
const rv = () => [notice()].filter(Boolean);
// the same study in the Radiology atlas
export const radLink = (u) => h('a', { cls: 'link', href: `https://hesham977.github.io/Virtual-Radiology-Atlas/#scene=${u}` }, t('rad_nav') + ' ↗');
// the picture of a question: also used by the question bank
export function figure(img) {
  if (img.m) return h('figure', { cls: 'qfig' }, h('img', { src: `data-qbank/img/${img.m}-${img.k}.webp`, alt: t('os_alt') }));
  const dir = 'data-gal/img/', box = h('div', { cls: 'qkey' }, h('img', { src: `${dir}${img.q || img.b}k.webp`, alt: t('os_alt') })); if (img.p) box.append(h('i', { cls: 'qring', style: `left:${img.p[0] * 100}%;top:${img.p[1] * 100}%` }));
  return h('figure', { cls: 'qfig two' }, h('img', { src: `${dir}${img.f || img.b}.webp`, alt: t('os_alt') }), box);
}
export async function open() { ALL ||= (await json('data-qbank/ospe.json?v=q6')).stations; if (!el) build(); el.hidden = false; document.body.classList.add('lib'); history.replaceState(null, '', '#ospe'); setup(); }
export function close() { if (!el) return; clearInterval(tick); el.hidden = true; document.body.classList.remove('lib'); if (/^#ospe/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); }
export function langChanged() { if (!el) return; const was = !el.hidden; clearInterval(tick); el.remove(); el = null; if (was) open(); }
function build() {
  U.main = h('main', { cls: 'osM' }); U.clock = h('span', { cls: 'osC', role: 'timer' });
  el = h('section', { id: 'osView', hidden: '', role: 'dialog', 'aria-label': t('os_title') }, h('header', {}, h('h2', {}, t('os_title')), h('span', { cls: 'sgap' }), U.clock, h('button', { type: 'button', cls: 'libX', 'aria-label': t('close'), onclick: close }, '×')), U.main);
  document.body.append(el); addEventListener('keydown', (e) => { if (el && !el.hidden && e.key === 'Escape') { e.stopImmediatePropagation(); close(); } }, true);
}
const chips = (label, key, L) => h('div', { cls: 'osF', role: 'group', 'aria-label': label }, h('b', {}, label), ...L.map(([v, n]) => h('button', { type: 'button', cls: F[key] === v ? 'on' : '', 'aria-pressed': String(F[key] === v), onclick: () => { F[key] = v; setup(); } }, n)));
function setup() {
  clearInterval(tick); U.clock.textContent = ''; R = null; const regs = [...new Set(ALL.map((s) => s.reg))], pool = ALL.filter((s) => !F.reg || s.reg === F.reg); let best = null; try { best = JSON.parse(localStorage.getItem('atlas.ospe')); } catch { /* storage closed */ }
  U.main.replaceChildren(h('p', { cls: 'libN' }, t('os_note')), ...rv(), chips(t('os_reg'), 'reg', [['', `${t('gal_all')} (${ALL.length})`], ...regs.map((r) => [r, `${t('qs_' + r)} (${ALL.filter((s) => s.reg === r).length})`])]), chips(t('os_num'), 'n', [[5, '5'], [10, '10'], [20, '20'], [30, '30']]), chips(t('os_time'), 's', [[45, '45 s'], [60, '60 s'], [90, '90 s'], [0, t('os_free')]]),
    h('button', { type: 'button', cls: 'gold osGo', onclick: () => begin(mix(pool.slice()).slice(0, F.n)) }, t('os_start')), ...(best ? [h('p', { cls: 'libN' }, `${t('pa_best')}: ${best.ok} / ${best.all}`)] : [])); U.main.scrollTop = 0;
}
function begin(L) { R = { L, i: 0, ans: L.map((s) => s.q.map(() => -1)) }; station(); }
function station() {
  clearInterval(tick); const s = R.L[R.i], last = R.i === R.L.length - 1; let left = F.s;
  const clock = () => { U.clock.textContent = F.s ? `${Math.floor(left / 60)}:${String(left % 60).padStart(2, '0')}` : ''; U.clock.classList.toggle('low', !!F.s && left <= 10); };
  clock(); if (F.s) tick = setInterval(() => { left--; clock(); if (left <= 0) next(); }, 1000);
  U.main.replaceChildren(h('div', { cls: 'osT' }, h('b', {}, `${t('os_st')} ${R.i + 1} / ${R.L.length}`), h('i', { cls: 'paBar' }, h('u', { style: `width:${(R.i + 1) / R.L.length * 100}%` }))),
    h('div', { cls: 'osS' }, figure(s.img), h('div', { cls: 'osQ', dir: 'ltr' }, ...s.q.map((q, k) => h('fieldset', {}, h('legend', {}, `${String.fromCharCode(97 + k)}) ${q.stem}`), ...q.options.map((o, j) => h('label', {}, h('input', { type: 'radio', name: 'os' + k, onchange: () => { R.ans[R.i][k] = j; } }), h('span', {}, o))))), h('button', { type: 'button', cls: 'gold', onclick: next }, last ? t('finish') : t('os_next')))));
  U.main.scrollTop = 0; U.main.querySelector('input')?.focus({ preventScroll: true });
}
function next() { if (R.i + 1 < R.L.length) { R.i++; station(); } else result(); }
function result() {
  clearInterval(tick); U.clock.textContent = ''; let ok = 0, all = 0; R.L.forEach((s, i) => s.q.forEach((q, k) => { all++; if (R.ans[i][k] === q.answer) ok++; }));
  try { const b = JSON.parse(localStorage.getItem('atlas.ospe')); if (!b || ok / all > b.ok / b.all) localStorage.setItem('atlas.ospe', JSON.stringify({ ok, all })); } catch { /* storage closed */ }
  U.main.replaceChildren(h('div', { cls: 'osT' }, h('b', { cls: 'osR' }, t('score', `${ok} / ${all}`)), h('button', { type: 'button', cls: 'gold', onclick: setup }, t('os_again'))), ...rv(),
    ...R.L.map((s, i) => h('article', { cls: 'osA' }, h('h3', {}, `${i + 1}. ${s.name}`), figure(s.img), h('div', { dir: 'ltr' }, ...s.q.map((q, k) => { const a = R.ans[i][k]; return h('div', {}, h('p', {}, q.stem), h('ul', {}, ...q.options.map((o, j) => h('li', { cls: j === q.answer ? 'ok' : j === a ? 'bad' : '' }, h('b', {}, `${j === q.answer ? '✓' : j === a ? '✗' : '–'} ${o}`), ' ', h('small', {}, q.why[j]))))); })),
      s.rad ? radLink(s.rad) : s.img.m && !s.model ? null : s.model ? h('button', { type: 'button', cls: 'link', onclick: () => { close(); location.hash = 'model=' + s.model; } }, t('os_model')) : h('button', { type: 'button', cls: 'link', onclick: () => { close(); location.hash = 'photo=' + s.img.b; } }, t('os_photo')))));
  U.main.scrollTop = 0;
}
