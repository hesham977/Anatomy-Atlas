/* Dissection gallery: photographs from the Bassett Collection (Stanford, CC BY-SA 4.0), each with its original numbered key drawing and legend.
   Data: data-gal/index.json + data-gal/img/<n>.webp (photo) and <n>k.webp (key), packaged by tools/build_gallery.py. */
import { t } from './i18n.js?v=ui47';
const $ = (s) => document.querySelector(s), DIR = 'data-gal/', VER = 'g1', PAGE = 48;
const TOPICS = ['bone', 'muscle', 'vessel', 'nerve', 'brain'];
let ALL = null, list = [], shown = 0, cur = -1, hide = false;
const F = { r: '', s: '', q: '' };
const img = (x, k = '') => `${DIR}img/${(k ? x.q : x.p) || x.b}${k}.webp?v=${VER}`;   // p / q: clearer copy of the same photo / drawing
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
const norm = (x) => x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

export async function openGal() {
  if (!ALL) {
    const r = await fetch(`${DIR}index.json?v=${VER}`); if (!r.ok) throw new Error('gallery: ' + r.status);
    ALL = await r.json(); for (const x of ALL) { x.x = norm([x.b, x.m || '', x.t, x.u, x.d, ...x.g, ...x.l].join(' ')); if (x.x.includes('lateral cutaneous nerve of the thigh')) x.x += ' lateral femoral cutaneous nerve'; }
    bind(); $('#galCount').textContent = ALL.length;
  }
  filters(); apply();
}
export function galLang() { if (!ALL) return; filters(); apply(); if (cur >= 0) show(cur); }
export function galClose() { cur = -1; $('#galOne').hidden = true; }

function filters() {
  const mk = (box, key, opts) => {
    box.innerHTML = '';
    for (const [v, name] of [['', t('gal_all')], ...opts]) {
      const n = ALL.filter(x => hit(x, { ...F, [key]: v })).length;
      const b = el('button', F[key] === v ? 'on' : '', name); b.append(el('small', '', n)); b.disabled = !n && F[key] !== v;
      b.onclick = () => { F[key] = v; filters(); apply(); }; box.append(b);
    }
  };
  const R = [...new Set(ALL.flatMap(x => x.r))].sort();
  mk($('#galR'), 'r', R.map(r => [r, t('gr_' + r.toLowerCase().replace(/ /g, '_'))]));
  mk($('#galS'), 's', TOPICS.map(s => [s, t('gs_' + s)]));
}
const hit = (x, f) => (!f.r || x.r.includes(f.r)) && (!f.s || x.s.includes(f.s)) && (!f.q || f.q.split(/\s+/).every(w => x.x.includes(w)));
function apply() {
  list = ALL.filter(x => hit(x, F)); shown = 0; galClose();
  $('#galGrid').innerHTML = ''; $('#galN').textContent = t('gal_n', list.length); $('#galScroll').scrollTop = 0; more();
}
function more() {
  const g = $('#galGrid');
  for (const x of list.slice(shown, shown + PAGE)) {
    const i = list.indexOf(x), b = el('button', 'gcard'), im = el('img'); im.loading = 'lazy'; im.src = img(x); im.alt = `${x.t}. ${x.u}`;
    b.append(im, el('b', '', x.u || x.t), el('small', '', x.u ? x.t : '')); b.onclick = () => show(i); g.append(b);
  }
  shown = Math.min(list.length, shown + PAGE); $('#galMore').hidden = shown >= list.length;
}
function show(i) {
  if (i < 0 || i >= list.length) return; cur = i; const x = list[i], o = $('#galOne'); o.hidden = false;
  $('#goPos').textContent = `${i + 1} / ${list.length}`; $('#goPrev').disabled = !i; $('#goNext').disabled = i === list.length - 1;
  $('#goT').textContent = x.t; $('#goU').textContent = x.u; $('#goD').textContent = x.d;
  $('#goP').src = img(x); $('#goP').alt = `${x.t}. ${x.u}`; $('#goK').src = img(x, 'k'); $('#goK').alt = t('gal_key');
  const ol = $('#goL'); ol.innerHTML = '';
  x.l.forEach((n, k) => { const li = el('li'), s = el('span', hide ? 'cov' : '', n); li.value = k + 1; li.append(s); li.onclick = () => s.classList.toggle('cov', false); ol.append(li); });
  // Current names for older terms used by the author (the author's text itself is left unchanged). Hidden during self-test.
  const nt = $('#goN'); nt.innerHTML = ''; nt.hidden = hide || !(x.n && x.n.length);
  nt.hidden = hide || !((x.n && x.n.length) || x.k);
  if (!nt.hidden && x.k) nt.append(el('p', '', t('gal_latin')));
  if (!nt.hidden && x.n && x.n.length) { nt.append(el('b', '', t('gal_terms'))); const ul = el('ul'); for (const [o, n] of x.n) { const li = el('li'); li.append(el('i', '', o), ' → ', el('span', '', n)); ul.append(li); } nt.append(ul); }
  $('#goHide').textContent = t(hide ? 'gal_show' : 'gal_hide'); $('#goHide').classList.toggle('on', hide);
  $('#goSrc').textContent = `Bassett Collection, ${x.b}${x.m ? ` (= ${x.m})` : ''}`; $('#goSrc').href = `https://lane.stanford.edu/biomed-resources/bassett/bassettView.html?bn=${x.b}`;
  o.scrollTop = 0; for (const n of [i + 1, i - 1]) if (list[n]) new Image().src = img(list[n]);
}
function bind() {
  let tm; $('#galQ').oninput = (e) => { clearTimeout(tm); tm = setTimeout(() => { F.q = norm(e.target.value.trim()); filters(); apply(); }, 200); };
  $('#galMore').onclick = more; $('#goBack').onclick = galClose; $('#goPrev').onclick = () => show(cur - 1); $('#goNext').onclick = () => show(cur + 1);
  $('#goHide').onclick = () => { hide = !hide; show(cur); };
  const z = $('#galZoom'); for (const id of ['#goP', '#goK']) $(id).onclick = (e) => { z.firstElementChild.src = e.target.src; z.classList.toggle('key', id === '#goK'); z.hidden = false; };
  z.onclick = () => { z.hidden = true; };
  addEventListener('keydown', (e) => {
    if (!document.body.classList.contains('gal') || e.target.closest('input')) return;
    if (e.key === 'Escape') { if (!z.hidden) z.hidden = true; else galClose(); return; }
    if (cur < 0) return; const d = document.documentElement.dir === 'rtl' ? -1 : 1;
    if (e.key === 'ArrowRight') show(cur + d); else if (e.key === 'ArrowLeft') show(cur - d);
  });
}
