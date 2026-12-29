/* Dissection gallery: photographs from the Bassett Collection (Stanford, CC BY-SA 4.0), each with its original numbered key drawing and legend, and labelled photographs by Anatomist90 (Wikimedia Commons, CC BY-SA 3.0; tools/commons), and specimens and bones by other authors on Wikimedia Commons (x.a author, x.lic and x.lu licence).
   Data: data-gal/index.json + data-gal/img/<n>.webp (photo) and <n>k.webp (key), packaged by tools/build_gallery.py.
   data-gal/keys.json: where every number stands on each key drawing [W, H, then number, x, y, half width, side (0 left, 1 right, 2 top, 3 bottom)], so the names can be written beside the numbers. The drawing itself is unchanged. */
import { json } from './net.js?v=ui121';
import { t } from './i18n.js?v=ui121';
import * as nm from './namemode.js?v=ui121';
const $ = (s) => document.querySelector(s), DIR = 'data-gal/', VER = 'g6', PAGE = 48;
const TOPICS = ['bone', 'muscle', 'vessel', 'nerve', 'brain'];
let ALL = null, KEYS = null, list = [], shown = 0, cur = -1, hide = false;
const F = { r: '', s: '', q: '', c: '' }, SRC = { b: 'Bassett Collection', w: 'Anatomist90', o: 'Wikimedia Commons' };   // c: collection. Photographs of the second one (x.w = file name) carry their names in the picture and have no numbered drawing
const img = (x, k = '') => `${DIR}img/${(k ? x.q : x.p) || x.b}${k}.webp?v=${VER}`;   // p / q: clearer copy of the same photo / drawing
const el = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
const norm = (x) => x.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();

export async function openGal() {
  if (!ALL) {
    [ALL, KEYS] = await Promise.all([json(`${DIR}index.json?v=${VER}`), json(`${DIR}keys.json?v=${VER}`).catch(() => ({}))]); for (const x of ALL) { x.x = norm([x.b, x.m || '', x.a || '', x.t, x.u, x.d, ...x.g, ...x.l].join(' ')); if (x.x.includes('lateral cutaneous nerve of the thigh')) x.x += ' lateral femoral cutaneous nerve'; }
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
  mk($('#galS'), 's', TOPICS.map(s => [s, t('gs_' + s)])); if (ALL.some((x) => x.w)) mk($('#galC'), 'c', Object.entries(SRC));
}
const hit = (x, f) => (!f.r || x.r.includes(f.r)) && (!f.s || x.s.includes(f.s)) && (!f.c || f.c === (x.a ? 'o' : x.w ? 'w' : 'b')) && (!f.q || f.q.split(/\s+/).every(w => x.x.includes(w)));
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
  $('#goP').src = img(x); $('#goP').alt = `${x.t}. ${x.u}`; $('#goK').hidden = $('#goNames').hidden = $('#goHide').hidden = !!x.w; $('#goK').replaceChildren(...(x.w ? [] : [keySvg(x)])); $('#goK').scrollLeft = 0; $('#goK').parentElement.classList.toggle('one', !!x.w); $('#goL').classList.toggle('plain', !!x.w);
  const ol = $('#goL'); ol.innerHTML = '';
  x.l.forEach((n, k) => { const li = el('li'), s = el('span', hide && !x.w ? 'cov' : '', n); li.value = k + 1; li.append(s); li.onclick = () => s.classList.toggle('cov', false); ol.append(li); });
  // Current names for older terms used by the author (the author's text itself is left unchanged). Hidden during self-test.
  const nt = $('#goN'); nt.innerHTML = ''; nt.hidden = hide || !(x.n && x.n.length);
  nt.hidden = hide || !((x.n && x.n.length) || x.k);
  if (!nt.hidden && x.k) nt.append(el('p', '', t('gal_latin')));
  if (!nt.hidden && x.n && x.n.length) { nt.append(el('b', '', t('gal_terms'))); const ul = el('ul'); for (const [o, n] of x.n) { const li = el('li'); li.append(el('i', '', o), ' → ', el('span', '', n)); ul.append(li); } nt.append(ul); }
  $('#goNames').classList.toggle('on', nm.all() && !hide); $('#goHide').textContent = t(hide ? 'gal_show' : 'gal_hide'); $('#goHide').classList.toggle('on', hide);
  $('#goSrc').textContent = x.w ? `${x.a || 'Anatomist90'}, Wikimedia Commons: ${x.w}` : `Bassett Collection, ${x.b}${x.m ? ` (= ${x.m})` : ''}`; $('#goSrc').href = x.w ? `https://commons.wikimedia.org/wiki/File:${encodeURIComponent(x.w.replace(/ /g, '_'))}` : `https://lane.stanford.edu/biomed-resources/bassett/bassettView.html?bn=${x.b}`;
  $('#goLic').textContent = x.lic || (x.w ? 'CC BY-SA 3.0' : 'CC BY-SA 4.0'); $('#goLic').href = x.lu || (x.a ? $('#goSrc').href : `https://creativecommons.org/licenses/by-sa/${x.w ? '3.0' : '4.0'}/`);
  o.scrollTop = 0; for (const n of [i + 1, i - 1]) if (list[n]) new Image().src = img(list[n]);
}
// ---- key drawing with the names written beside its numbers
const NS = 'http://www.w3.org/2000/svg', INK = ['#0b4f9e', '#a3150f', '#0a6b38', '#7a2e8e', '#8a4b00', '#00626e'];
const sv = (tag, a, txt) => { const e = document.createElementNS(NS, tag); for (const k in a) e.setAttribute(k, a[k]); if (txt != null) e.textContent = txt; return e; };
const FS = 11, LH = 11.6, CW = 6.15;   // letter size, line height, mean letter width (drawing units)
function brief(n) {   // long remarks in brackets stay in the list below the drawing
  let s = n.replace(/\s*\([^()]*(\bcut\b|\bits number\b|section|reflected|removed|retracted|probe)[^()]*\)/gi, ''); if (s.length > 44) s = s.replace(/\s*\([^()]*\)/g, '');
  return s.trim().replace(/[.,;:]$/, '') || n;
}
function wrap(s, max, lines) {
  const o = ['']; for (const w of s.split(/\s+/)) { const c = o[o.length - 1]; if (c && (c + ' ' + w).length > max) o.push(w); else o[o.length - 1] = c ? c + ' ' + w : w; }
  if (o.length > lines) { o.length = lines; o[lines - 1] = o[lines - 1].replace(/[\s,;:(]+$/, '') + ' …'; } return o;
}
function keySvg(x) {
  const K = KEYS[x.q || x.b], [W, H] = K || [500, 500], g = sv('g', { 'font-family': 'system-ui,Segoe UI,Roboto,Arial,sans-serif', 'font-size': FS });
  let x0 = 0, x1 = W, y0 = 0, y1 = H;
  // names hidden: the number tells its name under the pointer or the finger
  if (K && (hide || !nm.all())) for (let i = 2; i < K.length; i += 5) { const [v, cx, cy, hw] = K.slice(i, i + 5); if (x.l[v - 1]) g.append(sv('rect', { x: cx - hw - 4, y: cy - 9, width: hw * 2 + 8, height: 18, rx: 6, class: 'gkh', 'data-n': `${v} ${x.l[v - 1]}` })); }
  if (K && !hide && nm.all()) {
    const S = [[], [], [], []];
    for (let i = 2; i < K.length; i += 5) {
      const [v, cx, cy, hw, d] = K.slice(i, i + 5); if (!x.l[v - 1]) continue;
      const n = brief(x.l[v - 1]), L = wrap(`${v} ${n}`, d < 2 ? 32 : 44, /pointer/i.test(n) ? 7 : 4); S[d].push({ v, cx, cy, hw, L, w: Math.max(...L.map(q => q.length)) * CW, h: L.length * LH });
    }
    const put = (q, tx, top, anchor, pts) => {
      const c = INK[q.v % INK.length]; g.append(sv('polyline', { points: pts.map(p => p.map(n => +n.toFixed(1)).join()).join(' '), fill: 'none', stroke: c, 'stroke-width': 1, 'stroke-opacity': .75 }));
      const tt = sv('text', { 'text-anchor': anchor }); Object.assign(tt.style, { fill: c, stroke: 'none', fontSize: FS + 'px', fontWeight: 500 });
      q.L.forEach((line, k) => { const ts = sv('tspan', { x: tx, y: +(top + LH * k + FS * .82).toFixed(1) }); if (!k) { const n = String(q.v), b = sv('tspan', {}, n); b.style.fontWeight = 800; ts.append(b, line.slice(n.length)); } else ts.textContent = line; tt.append(ts); });
      g.append(tt); y0 = Math.min(y0, top - 3); y1 = Math.max(y1, top + q.h + 3);
    };
    for (const d of [0, 1]) {   // left and right columns: labels keep the height of their number, moved apart where they would touch
      const A = S[d].sort((a, b) => a.cy - b.cy || a.cx - b.cx); let y = 0; for (const q of A) { q.t = Math.max(y, q.cy - q.h / 2); y = q.t + q.h + 1.5; }
      let lim = Math.max(H, A.reduce((n, q) => n + q.h + 1.5, 0)); for (const q of [...A].reverse()) { q.t = Math.min(q.t, lim - q.h); lim = q.t - 1.5; }
      for (const q of A) {
        const m = q.t + q.h / 2;
        if (d) { const e = Math.max(W - 2, q.cx + q.hw + 2); put(q, W + 18, q.t, 'start', [[q.cx + q.hw + 2, q.cy], [e, q.cy], [W + 15, m]]); x1 = Math.max(x1, W + 20 + q.w); }
        else { const e = Math.min(2, q.cx - q.hw - 2); put(q, -18, q.t, 'end', [[q.cx - q.hw - 2, q.cy], [e, q.cy], [-15, m]]); x0 = Math.min(x0, -20 - q.w); }
      }
    }
    const lo = y1; y0 = 0;
    for (const d of [2, 3]) for (const half of [0, 1]) {   // above and below: outer numbers nearest to the drawing, inner ones further out
      const A = S[d].filter(q => (q.cx >= W / 2) === !!half).sort((a, b) => half ? b.cx - a.cx : a.cx - b.cx); let y = d === 2 ? -4 : lo + 4;
      for (const q of A) {
        const top = d === 2 ? y - q.h : y, m = top + LH / 2, s = half ? 1 : -1; y = d === 2 ? top - 1.5 : top + q.h + 1.5;
        put(q, q.cx + 7 * s, top, half ? 'start' : 'end', [[q.cx, q.cy + (d === 2 ? -6 : 6)], [q.cx, m], [q.cx + 5 * s, m]]);
        if (half) x1 = Math.max(x1, q.cx + 9 + q.w); else x0 = Math.min(x0, q.cx - 9 - q.w);
      }
    }
  }
  const s = sv('svg', { viewBox: [x0, y0, x1 - x0, y1 - y0].map(n => Math.round(n)).join(' '), role: 'img', 'aria-label': t('gal_key'), direction: 'ltr' });
  s.append(sv('image', { href: img(x, 'k'), x: 0, y: 0, width: W, height: H }), g); return s;
}
function bind() {
  let tm; $('#galQ').oninput = (e) => { clearTimeout(tm); tm = setTimeout(() => { F.q = norm(e.target.value.trim()); filters(); apply(); }, 200); };
  $('#galMore').onclick = more; $('#goBack').onclick = galClose; $('#goPrev').onclick = () => show(cur - 1); $('#goNext').onclick = () => show(cur + 1);
  $('#goNames').onclick = () => { nm.set(nm.all() && !hide ? 'hover' : 'all'); hide = false; show(cur); };
  const tip = el('div', 'gkt'); tip.hidden = true; document.body.append(tip); const say = (e) => { const q = e.target.closest?.('.gkh'); tip.hidden = !q; if (!q) return false; tip.textContent = q.dataset.n; const r = q.getBoundingClientRect(); tip.style.left = Math.max(6, Math.min(innerWidth - tip.offsetWidth - 6, r.x + r.width / 2 - tip.offsetWidth / 2)) + 'px'; tip.style.top = (r.y > tip.offsetHeight + 12 ? r.y - tip.offsetHeight - 6 : r.bottom + 6) + 'px'; return true; };
  addEventListener('pointerover', say); addEventListener('scroll', () => { tip.hidden = true; }, true); addEventListener('click', (e) => { if (e.target.closest?.('.gkh')) { say(e); e.stopPropagation(); } else tip.hidden = true; }, true);
  $('#goHide').onclick = () => { hide = !hide; show(cur); };
  const z = $('#galZoom'); document.body.append(z); $('#goP').onclick = (e) => { const im = el('img'); im.alt = ''; im.src = e.target.src; z.replaceChildren(im); z.classList.remove('key'); z.hidden = false; };
  $('#goK').onclick = () => { z.replaceChildren($('#goK').firstElementChild.cloneNode(true)); z.classList.add('key'); z.hidden = false; };
  z.onclick = () => { z.hidden = true; };
  addEventListener('keydown', (e) => {
    if (!document.body.classList.contains('gal') || e.target.closest('input')) return;
    if (e.key === 'Escape') { if (!z.hidden) z.hidden = true; else galClose(); return; }
    if (cur < 0) return; const d = document.documentElement.dir === 'rtl' ? -1 : 1;
    if (e.key === 'ArrowRight') show(cur + d); else if (e.key === 'ArrowLeft') show(cur - d);
  });
}
// opens one photograph by its number (used by the library)
export async function openPhoto(b) { await openGal(); F.r = F.s = F.q = F.c = ''; $('#galQ').value = ''; filters(); apply(); const i = list.findIndex((x) => x.b === b); if (i >= 0) show(i); }
