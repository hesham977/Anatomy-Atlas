/* Real sections: photographs of the Visible Human Male and Female (courtesy of the U.S. National Library of Medicine) in three planes,
   with the CT of the same body and a map that knows the structure under every point.
   Data (built by tools/sections/): data-sec/{m,f}/index.json; {a,c,s}/<n>.webp photograph; {a,c,s}t/<n>.webp CT; {a,c,s}l/<k>.bin.gz label maps, 16 pictures in a file. */
import { json, bytes } from './net.js?v=ui119';
import { t, dn } from './i18n.js?v=ui119';

let body = 'm', DIR = 'data-sec/m/'; const VER = 's5', PACK = 16, NS = 'http://www.w3.org/2000/svg';
const PLANES = { a: 'sec_ax', c: 'sec_cor', s: 'sec_sag' };
const ICON = { x: 'M6 6l12 12M18 6 6 18', plus: 'M12 5v14M5 12h14', minus: 'M5 12h14', fit: 'M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5', up: 'm6 15 6-6 6 6', down: 'm6 9 6 6 6-6' };
const IDX = {}, CRED = { m: 'Visible Human Male. Leg muscles', f: 'Visible Human Female. Leg muscles' };
let C, X = null, el = null, U = {}, cv, g;
let P = 'a', at = { a: 0, c: 0, s: 0 }, mode = 'p', mix = 50, win = 'soft', names = false, lines = false, test = false, quiz = null, hot = 0, pick = 0, open = false, job = 0;
let zoom = 1, level = 420, px = 0, py = 0, cur = null, seen = new Set(), queued = false;
const imgs = new Map(), packs = new Map();
const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const k in a) if (k === 'cls') e.className = a[k]; else if (k.startsWith('on')) e[k] = a[k]; else e.setAttribute(k, a[k]); e.append(...kids); return e; };
const svg = (d) => { const s = document.createElementNS(NS, 'svg'), p = document.createElementNS(NS, 'path'); s.setAttribute('viewBox', '0 0 24 24'); p.setAttribute('d', d); s.append(p); return s; };
const L = () => X.labels, nameOf = (k) => dn(L()[k].n), pl = () => X.planes[P], n = () => pl().n.length;
const store = (k, v) => { try { if (v === undefined) return localStorage.getItem('sec.' + k); localStorage.setItem('sec.' + k, v); } catch { return null; } };

export const isOpen = () => open;
export function init(api) { C = api; addEventListener('hashchange', fromHash); fromHash(); }
function fromHash() { const m = /^#section=(?:([fm])\.)?([acs])\.(\d+)$/.exec(location.hash); if (m) show(m[2], +m[3], m[1] || 'm'); }
export function langChanged() { if (!el) return; const was = open; el.remove(); el = null; if (was) { build(); el.hidden = false; go(at[P]); } }

export async function show(p, mm, who) {
  open = true; document.body.classList.add('sec'); who ||= X ? body : C.sex() === 'female' ? 'f' : 'm';
  if (!X || who !== body) { const x = IDX[who] ||= await json(`data-sec/${who}/index.json?v=${VER}`); const had = !!X; body = who; DIR = `data-sec/${who}/`; X = x; cur = null; hot = pick = 0; seen.clear(); quiz = null; if (had && el) { el.remove(); el = null; } at = { a: near('a', 1450), c: near('c', 0, true), s: near('s', 0, true) }; level = X.level || 420; }
  if (!el) build(); el.hidden = false; if (p) { P = p; if (mm != null) at[P] = near(P, mm); }
  sync(); fit(); go(at[P]);
}
export function close() { open = false; quiz = null; document.body.classList.remove('sec'); if (el) el.hidden = true; if (/^#section=/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); }
const near = (p, mm, mid) => { const a = X.planes[p].n; if (mid) return a.length >> 1; let b = 0; a.forEach((v, i) => { if (Math.abs(v - mm) < Math.abs(a[b] - mm)) b = i; }); return b; };

/* ------------------------------------------------------------------ the frame */
function build() {
  const b = (txt, on, a = {}) => h('button', { type: 'button', onclick: on, ...a }, txt), ib = (i, key, on) => h('button', { type: 'button', cls: 'icon tiny', title: t(key), 'aria-label': t(key), onclick: on }, svg(ICON[i]));
  U = {}; cv = h('canvas', { tabindex: 0, 'aria-label': t('sec') }); g = cv.getContext('2d');
  const seg = (list, get, set) => { const box = h('div', { cls: 'sseg', role: 'group' }); for (const [v, key] of list) box.append(b(t(key), () => { set(v); sync(); }, { 'data-v': v })); (U.segs ||= []).push([box, get]); return box; };
  U.body = seg([['m', 'male'], ['f', 'female']], () => body, (v) => { if (v !== body) { const reg = P === 'a' ? place() : null; show(null, null, v).then(() => { if (reg) go(near('a', reg())); }).catch(C.error); } });
  U.planes = seg(Object.entries(PLANES), () => P, (v) => { P = v; hot = pick = 0; seen.clear(); fit(); go(at[P]); });
  U.modes = seg([['p', 'sec_photo'], ['t', 'sec_ct'], ['b', 'sec_blend']], () => mode, (v) => { mode = v; go(at[P]); });
  U.wins = seg([['soft', 'sec_w_soft'], ['lung', 'sec_w_lung'], ['bone', 'sec_w_bone']], () => win, (v) => { win = v; if (cur) cur.ctv = null; draw(); });
  U.mix = h('input', { type: 'range', min: 0, max: 100, value: mix, 'aria-label': t('sec_blend'), oninput: (e) => { mix = +e.target.value; draw(); } });
  U.bN = b(t('sec_names'), () => { names = !names; test = false; store('names', names ? 1 : ''); sync(); }); U.bL = b(t('sec_lines'), () => { lines = !lines; sync(); });
  U.bT = b(t('sec_test'), () => { test = !test; names = test; seen.clear(); quiz = null; sync(); }); U.bQ = b(t('sec_quiz'), () => { quiz ? stopQuiz() : startQuiz(); });
  U.reg = h('select', { 'aria-label': t('sec_go'), onchange: (e) => { if (e.target.value === '') return; fit(); if (P === 'a') go(near('a', +e.target.value)); else { level = Math.max(330, Math.min(X.planes[P].h - 330, +e.target.value - X.planes.a.from)); draw(); } e.target.selectedIndex = 0; } }, h('option', { value: '' }, t('sec_go')), ...X.regions.map(([k, v]) => h('option', { value: v }, t('sr_' + k))));
  U.sl = h('input', { type: 'range', min: 0, max: 1, value: 0, 'aria-label': t('sec_level'), oninput: (e) => go(+e.target.value) }); U.pos = h('b', {}, '');
  U.loc = h('div', { cls: 'sloc' }); U.tip = h('div', { cls: 'stip', hidden: '' }); U.card = h('div', { cls: 'scard', hidden: '' }); U.ask = h('div', { cls: 'sask', hidden: '' });
  U.stage = h('div', { cls: 'sstage' }, cv, U.tip, U.card, U.ask, U.loc);
  U.wait = h('i', { cls: 'swait', hidden: '' }); U.stage.append(U.wait);
  el = h('section', { id: 'secView', hidden: '' },
    h('header', {}, h('h2', {}, t('sec')), U.body, U.planes, U.reg, U.modes, U.mix, U.wins, h('span', { cls: 'sgap' }), U.bN, U.bL, U.bT, U.bQ, ib('minus', 'sec_zout', () => zoomBy(1 / 1.4)), ib('plus', 'sec_zin', () => zoomBy(1.4)), ib('fit', 'sec_fit', () => { fit(); draw(); }), ib('x', 'close', close)),
    h('div', { cls: 'sbody' }, U.stage, h('div', { cls: 'sslide' }, ib('up', 'prev_s', () => go(at[P] - 1)), U.sl, ib('down', 'next_s', () => go(at[P] + 1)), U.pos)),
    h('footer', { dir: 'ltr' }, `${CRED[body]} and bones: Andreassen et al. 2023, Univ. of Denver, CC BY 4.0; other bones: BoneHub, CC BY 4.0. Photographs and CT: courtesy of the U.S. National Library of Medicine. ${body === 'm' ? 'Organs and abdominal wall: Höhne et al., VOXEL-MAN, CC BY 4.0, changed. ' : ''}${body === 'm' ? 'Arm and shoulder muscles' : 'Arm, shoulder and abdominal wall muscles'}: outlined by hand for this atlas. The rest: automatic outlines (TotalSegmentator, SynthSeg) drawn to the borders seen on the photographs and checked by eye.`));
  document.body.append(el); names = names || !!store('names'); events(); sync();
}
function sync() {
  for (const [box, get] of U.segs) for (const b of box.children) b.classList.toggle('on', b.dataset.v === get());
  U.bN.classList.toggle('on', names && !test); U.bL.classList.toggle('on', lines); U.bT.classList.toggle('on', test); U.bQ.classList.toggle('on', !!quiz);
  U.mix.hidden = mode !== 'b'; U.wins.hidden = mode === 'p'; U.sl.max = n() - 1; draw();
}

/* ------------------------------------------------------------------ loading */
const img = (dir, k) => { const u = `${DIR}${dir}/${k}.webp?v=${VER}`; let p = imgs.get(u); if (p) { imgs.delete(u); imgs.set(u, p); return p; }
  p = new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => { imgs.delete(u); no(Object.assign(new Error(u), { net: true })); }; i.src = u; }); imgs.set(u, p); if (imgs.size > 90) imgs.delete(imgs.keys().next().value); return p; };
async function inflate(b) { return new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()); }
const pack = (p, k) => { const u = `${DIR}${p}l/${k}.bin.gz?v=${VER}`; let q = packs.get(u); if (!q) { q = bytes(u).then(inflate); q.catch(() => packs.delete(u)); packs.set(u, q); if (packs.size > 24) packs.delete(packs.keys().next().value); } return q; };
// names are stored in one byte, or (X.b = 2) as all low bytes of the file followed by all high bytes
function slice(u, o, s) { if (X.b !== 2) return u.subarray(o, o + s); const q = u.length / 2, a = new Uint16Array(s); for (let i = 0; i < s; i++) a[i] = u[o + i] | (u[q + o + i] << 8); return a; }
// the same level in the other body: between the two nearest landmarks
function place() { const R = X.regions.map((r) => r[1]), v = pl().n[at.a]; let i = R.findIndex((r) => r > v); i = i < 0 ? R.length - 1 : Math.max(1, i); const f = (v - R[i - 1]) / (R[i] - R[i - 1]); return () => { const Q = X.regions.map((r) => r[1]); return Q[i - 1] + f * (Q[i] - Q[i - 1]); }; }
async function go(i) {
  i = Math.max(0, Math.min(n() - 1, i)); at[P] = i; const my = ++job, p = P, D = pl(), k = D.n[i]; U.sl.max = n() - 1; U.sl.value = i;
  U.pos.textContent = `${i + 1} / ${n()}`; locate(); const late = setTimeout(() => { if (my === job) U.wait.hidden = false; }, 180);
  try {
    const needP = mode !== 't', needT = mode !== 'p';
    const [ph, ct, pk] = await Promise.all([needP ? img(p, k) : null, needT ? img(p + 't', k) : null, pack(p, Math.floor(i / PACK))]); if (my !== job || !open) return;
    const s = D.lw * D.lh, o = (i % PACK) * s, same = cur && cur.p === p && cur.i === i, was = seen; cur = { p, i, k, ph, ct, lab: slice(pk, o, s), w: D.lw, h: D.lh, ctv: null, sh: null }; if (!same) { seen = new Set(); if (quiz) nextQ(); } else seen = was;
    if (hot && !has(hot)) hot = 0; cur.sh = shapes(cur); card(); draw();
    history.replaceState(null, '', `#section=${body === 'f' ? 'f.' : ''}${p}.${k}`);
    for (const d of [1, -1, 2, -2, 3]) if (D.n[i + d] !== undefined) { if (needP) img(p, D.n[i + d]).catch(() => {}); if (needT) img(p + 't', D.n[i + d]).catch(() => {}); }
  } catch (e) { if (my === job) C.error(e); } finally { clearTimeout(late); if (my === job) U.wait.hidden = true; }
}
const has = (k) => cur && cur.lab.includes(k);

/* ------------------------------------------------------------------ outlines and label places */
function shapes(c) {
  const { lab, w, h: H } = c, E = new Map(), best = new Map(); const at2 = (x, y) => x < 0 || y < 0 || x >= w || y >= H ? 0 : lab[y * w + x];
  const add = (k, x0, y0, x1, y1) => { let m = E.get(k); if (!m) E.set(k, m = new Map()); const a = y0 * (w + 1) + x0, b = y1 * (w + 1) + x1; const q = m.get(a); if (q === undefined) m.set(a, b); else if (Array.isArray(q)) q.push(b); else m.set(a, [q, b]); };
  for (let y = 0; y < H; y++) { let run = 0, k0 = 0; for (let x = 0; x <= w; x++) {
    const k = at2(x, y); if (k !== k0 || x === w) { if (k0) { let r = best.get(k0); if (!r) best.set(k0, r = { a: 0, rows: [] }); r.a += run; r.rows.push([run, x - run / 2, y]); } k0 = k; run = 0; } run++;
    if (!k || x === w) continue;
    if (at2(x, y - 1) !== k) add(k, x, y, x + 1, y); if (at2(x + 1, y) !== k) add(k, x + 1, y, x + 1, y + 1); if (at2(x, y + 1) !== k) add(k, x + 1, y + 1, x, y + 1); if (at2(x - 1, y) !== k) add(k, x, y + 1, x, y);
  } }
  const out = new Map();
  for (const [k, m] of E) {
    const path = new Path2D();
    while (m.size) {
      const a0 = m.keys().next().value; let a = a0; const pts = [];
      do { let b = m.get(a); if (b === undefined) break; if (Array.isArray(b)) { const q = b.pop(); if (b.length === 1) m.set(a, b[0]); b = q; } else m.delete(a); pts.push([a % (w + 1), Math.floor(a / (w + 1))]); a = b; } while (a !== a0);
      let q = pts; const s = q.length; if (s < 3) continue;
      for (let r = 0; r < 3; r++) q = q.map((p, i) => { const u = q[(i + s - 1) % s], v = q[(i + 1) % s]; return [(u[0] + 2 * p[0] + v[0]) / 4, (u[1] + 2 * p[1] + v[1]) / 4]; });
      q.forEach((p, i) => i ? path.lineTo(p[0], p[1]) : path.moveTo(p[0], p[1])); path.closePath();
    }
    const r = best.get(k); // the widest place that is not on the edge: middle rows weigh more
    const ys = r.rows.map(z => z[2]), y0 = Math.min(...ys), y1 = Math.max(...ys), mid = (y0 + y1) / 2, span = (y1 - y0) / 2 + 1; let b = r.rows[0], bs = -1;
    for (const z of r.rows) { const v = z[0] * (1 - 0.6 * Math.abs(z[2] - mid) / span); if (v > bs) { bs = v; b = z; } }
    out.set(k, { path, a: r.a, x: b[1], y: b[2] + 0.5 });
  }
  return out;
}

/* ------------------------------------------------------------------ drawing */
const size = () => { const r = U.stage.getBoundingClientRect(); return [r.width, r.height]; };
function base() { const [W, H] = size(), D = pl(), m = names && W > 700 ? 220 : 10; const q = D.box?.[at[P]] || [0, level - 330, D.w, level + 330], s = Math.min((W - 2 * m) / (q[2] - q[0]), (H - 34) / (q[3] - q[1])); return { W, H, s, x: W / 2 - (q[0] + q[2]) / 2 * s, y: H / 2 - (q[1] + q[3]) / 2 * s }; }   // box: the smallest frame around the body, smoothed from picture to picture
function view() { const b = base(), z = zoom; return { W: b.W, H: b.H, s: b.s * z, x: b.W / 2 + (b.x - b.W / 2) * z + px, y: b.H / 2 + (b.y - b.H / 2) * z + py }; }
function fit() { zoom = 1; px = py = 0; }
function zoomBy(f, x, y) { const v = view(), z = Math.max(1, Math.min(9, zoom * f)); if (x === undefined) { x = v.W / 2; y = v.H / 2; } const k = z / zoom; px = (x - v.W / 2) - (x - v.W / 2 - px) * k; py = (y - v.H / 2) - (y - v.H / 2 - py) * k; zoom = z; if (z === 1) px = py = 0; draw(); }
function draw() { if (queued || !open) return; queued = true; requestAnimationFrame(() => { queued = false; paint(); }); }
const WIN = { soft: [-160, 240], lung: [-1000, 200], bone: [-200, 1300] };
function ctView(c) {   // stored grey: 0-60 = -1000..-200 HU, 60-200 = -200..300 HU, 200-255 = 300..1500 HU
  if (c.ctv) return c.ctv; const o = document.createElement('canvas'); o.width = c.ct.naturalWidth; o.height = c.ct.naturalHeight; const q = o.getContext('2d', { willReadFrequently: true }); q.drawImage(c.ct, 0, 0);
  const [lo, hi] = WIN[win], T = new Uint8ClampedArray(256); for (let v = 0; v < 256; v++) { const hu = v < 60 ? -1000 + v * 800 / 60 : v < 200 ? -200 + (v - 60) * 500 / 140 : 300 + (v - 200) * 1200 / 55; T[v] = (hu - lo) / (hi - lo) * 255; } T[0] = 0;
  const d = q.getImageData(0, 0, o.width, o.height), a = d.data; for (let i = 0; i < a.length; i += 4) a[i] = a[i + 1] = a[i + 2] = T[a[i]]; q.putImageData(d, 0, 0); return (c.ctv = o);
}
function paint() {
  if (!cur || cur.p !== P) return; const r = Math.min(devicePixelRatio || 1, 2), v = view(), D = pl(), w = D.w * v.s, H = D.h * v.s;
  if (cv.width !== Math.round(v.W * r) || cv.height !== Math.round(v.H * r)) { cv.width = Math.round(v.W * r); cv.height = Math.round(v.H * r); }
  g.setTransform(r, 0, 0, r, 0, 0); g.fillStyle = '#000'; g.fillRect(0, 0, v.W, v.H); g.imageSmoothingQuality = 'high'; const rnd = 8 * zoom;
  if (cur.ph && mode !== 't') g.drawImage(cur.ph, v.x, v.y, w, H); if (cur.ct && mode !== 'p') { g.globalAlpha = mode === 'b' ? mix / 100 : 1; g.drawImage(ctView(cur), v.x, v.y, w, H); g.globalAlpha = 1; }
  const S = cur.sh, k = w / cur.w; g.save(); g.translate(v.x, v.y); g.scale(k, k); g.lineJoin = 'round';
  if (lines) for (const [id, o] of S) { g.strokeStyle = L()[id].c; g.lineWidth = 1.3 / k; g.globalAlpha = .9; g.stroke(o.path); }
  for (const id of new Set([pick, quiz ? 0 : hot])) if (id && S.has(id)) { const o = S.get(id); g.globalAlpha = .26; g.fillStyle = L()[id].c; g.fill(o.path, 'evenodd'); g.globalAlpha = 1; g.strokeStyle = '#ffe9a8'; g.lineWidth = 2 / k; g.stroke(o.path); }
  g.restore(); g.globalAlpha = 1; side(v, D); if (names) tags(v, S, k); else hits = [];
}
function side(v, D) { g.font = '700 14px system-ui,sans-serif'; g.fillStyle = 'rgba(255,255,255,.72)'; g.textAlign = 'center'; g.textBaseline = 'middle'; const m = names && v.W > 700 ? 226 : 16, [l, r, u, d] = { a: ['R', 'L', 'A', 'P'], c: ['R', 'L', 'S', 'I'], s: ['A', 'P', 'S', 'I'] }[P]; g.fillText(l, m, v.H / 2); g.fillText(r, v.W - m, v.H / 2); g.fillText(u, v.W / 2, 13); g.fillText(d, v.W / 2, v.H - 12); }
let hits = [];
// when there is no room for every name, organs and vessels keep theirs before muscles and bones: a small organ (the ovary) must not lose its name to a large muscle
const ORG = /ovary|uter|vagina|urethra|test[ei]s|seminal|prostate|penis|bladder|kidney|suprarenal|adrenal|liver|stomach|pancreas|spleen|duoden|intestine|colon|flexure|caecum|append|rectum|anal canal|esophagus|trachea|larynx|thyroid|gland|thymus|lung|bronch|heart|atrium|ventricle|aort|vena cava|vein|arter|pulmonary|spinal cord|cauda|tongue|eye|nerve|midbrain|pons|medulla|callosum|thalam|caudate|putamen|pallid|hippocamp|amygdal|accumbens|cerebell/i, organ = (id) => ORG.test(L()[id].n) ? 1 : 0;
function tags(v, S, k) {
  hits = []; const A = [[], []], small = v.W < 700, fs = small ? 11 : 12.5; g.font = `600 ${fs}px system-ui,"Segoe UI","Noto Sans Arabic",sans-serif`; g.textBaseline = 'middle'; g.direction = document.documentElement.dir || 'ltr';
  for (const [id, o] of S) { const x = v.x + o.x * k, y = v.y + o.y * k; if (o.a * k * k < (organ(id) ? 9 : 30) || x < 0 || y < 0 || x > v.W || y > v.H) continue; A[x < v.W / 2 ? 0 : 1].push({ id, x, y, a: o.a }); }
  A.forEach((q, r) => {
    const lh = fs + 5, room = Math.floor((v.H - 40 - (r ? 0 : U.loc.offsetHeight + 10)) / lh); if (q.length > room) { q.sort((a, b) => organ(b.id) - organ(a.id) || b.a - a.a); q.length = room; } q.sort((a, b) => a.y - b.y);
    if (small && P === 'a' && zoom === 1) {   // phone: the names stand above and below the section, not on it
      const bx = pl().box?.[at[P]], y0 = bx ? v.y + bx[1] * v.s : v.H * .35, y1 = bx ? v.y + bx[3] * v.s : v.H * .65, up = Math.max(0, Math.floor((y0 - 30) / lh)), dw = Math.max(0, Math.floor((v.H - 14 - y1 - (r ? 0 : U.loc.offsetHeight + 10)) / lh));
      if (up + dw >= 4) { if (q.length > up + dw) { q.sort((a, b) => organ(b.id) - organ(a.id) || b.a - a.a); q.length = up + dw; q.sort((a, b) => a.y - b.y); } const c = Math.min(up, Math.max(q.length - dw, q.filter(z => z.y < (y0 + y1) / 2).length)); q.forEach((z, i) => { z.t = i < c ? y0 - 8 - (c - i - .5) * lh : y1 + 8 + (i - c + .5) * lh; }); q.set = true; }
    }
    let y = 20; if (!q.set) for (const z of q) { z.t = Math.max(y, z.y); y = z.t + lh; } let lim = r ? v.H - 16 : v.H - U.loc.offsetHeight - 26; if (!q.set) for (const z of [...q].reverse()) { z.t = Math.min(z.t, lim); lim = z.t - lh; }
    for (const z of q) {
      const cov = test && !seen.has(z.id), txt = cov ? '?' : nameOf(z.id), on = z.id === hot || z.id === pick, x = r ? v.W - 8 : 8, max = small ? v.W * .4 : Math.max(212, Math.min(330, v.W * .23)); let s = txt; if (g.measureText(s).width > max) { const e2 = /\s*[(（][^()（）]{1,16}[)）]$/.exec(txt)?.[0] || '', m2 = max - g.measureText('…' + e2).width; s = txt.slice(0, txt.length - e2.length); while (g.measureText(s).width > m2 && s.length > 5) s = s.slice(0, -1); s += '…' + e2; } const w = g.measureText(s).width;
      const e = r ? x - w - 6 : x + w + 6; g.strokeStyle = on ? '#ffe9a8' : 'rgba(255,255,255,.5)'; g.lineWidth = on ? 1.6 : .9; g.beginPath(); g.moveTo(e, z.t); g.lineTo(e + (r ? -12 : 12), z.t); g.lineTo(z.x, z.y); g.stroke(); g.fillStyle = L()[z.id].c; g.beginPath(); g.arc(z.x, z.y, on ? 4 : 2.8, 0, 7); g.fill(); g.strokeStyle = '#000'; g.lineWidth = .8; g.stroke();
      g.textAlign = r ? 'right' : 'left'; g.lineWidth = 3.5; g.strokeStyle = 'rgba(0,0,0,.85)'; g.strokeText(s, x, z.t); g.fillStyle = cov ? '#e4c07e' : on ? '#ffe9a8' : '#fff'; g.fillText(s, x, z.t); hits.push({ id: z.id, x0: Math.min(x, e), x1: Math.max(x, e), y0: z.t - lh / 2, y1: z.t + lh / 2 });
    }
  });
}

/* ------------------------------------------------------------------ where the section lies in the body */
function locate() {
  const q = P === 'c' ? 's' : 'c', D = X.planes[q], file = D.n[D.n.length >> 1]; if (U.loc.dataset.q !== q) { U.loc.dataset.q = q; U.loc.replaceChildren(h('img', { src: `${DIR}${q}/${file}.webp?v=${VER}`, alt: '', draggable: 'false' }), h('i')); }
  const f = pos(P, at[P]), i = U.loc.lastChild; i.className = P === 'a' ? 'hz' : 'vt'; i.style.cssText = P === 'a' ? `top:${f * 100}%` : `left:${f * 100}%`;
}
const pos = (p, i) => { const D = X.planes[p]; return (D.n[i] - D.from) / (D.to - D.from); };
function locGo(e) { const r = U.loc.getBoundingClientRect(), f = P === 'a' ? (e.clientY - r.top) / r.height : (e.clientX - r.left) / r.width, D = pl(); go(near(P, D.from + f * (D.to - D.from))); }

/* ------------------------------------------------------------------ pointer, card, quiz */
function under(e) { const r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top, q = hits.find(z => x >= z.x0 && x <= z.x1 && y >= z.y0 && y <= z.y1); if (q) return { id: q.id, tag: true, x, y }; if (!cur) return { id: 0, x, y }; const v = view(), k = pl().w * v.s / cur.w, a = Math.floor((x - v.x) / k), b = Math.floor((y - v.y) / k); return { id: a >= 0 && b >= 0 && a < cur.w && b < cur.h ? cur.lab[b * cur.w + a] : 0, x, y }; }
function tip(u) { const hide = !u.id || quiz || (test && !seen.has(u.id)); U.tip.hidden = !!hide; if (hide) return; U.tip.textContent = nameOf(u.id); const [W] = size(); U.tip.style.transform = `translate(${Math.min(u.x + 14, W - U.tip.offsetWidth - 8)}px,${Math.max(4, u.y - 34)}px)`; }
function card() {
  const c = U.card; c.hidden = !pick || !!quiz; if (c.hidden) return; const l = L()[pick], here = has(pick), D = pl(), rg = l.r[P]; const step = (d) => { const i = d < 0 ? rg[0] : rg[1]; go(i); };
  c.replaceChildren(h('b', {}, nameOf(pick)), h('span', {}, here ? '' : t('sec_absent')));
  const row = h('div', {}); if (rg) row.append(h('button', { type: 'button', onclick: () => step(-1) }, t('sec_first')), h('button', { type: 'button', onclick: () => go(Math.round((rg[0] + rg[1]) / 2)) }, t('sec_mid')), h('button', { type: 'button', onclick: () => step(1) }, t('sec_last')));
  c.append(row); if (l.p?.length) c.append(h('button', { type: 'button', cls: 'gold', onclick: () => { close(); C.showIn(body === 'f' ? 'female' : 'male', l.p); } }, t('sec_3d')));
}
function click(u) {
  if (quiz) return answer(u.id); if (test && u.id) { seen.has(u.id) ? seen.delete(u.id) : seen.add(u.id); hot = u.id; tip(u); return draw(); }
  pick = u.id && u.id !== pick ? u.id : 0; card(); draw();
}
function startQuiz() { quiz = { ok: 0, all: 0, id: 0 }; names = test = false; pick = 0; card(); nextQ(); sync(); }
function stopQuiz() { quiz = null; U.ask.hidden = true; pick = 0; sync(); }
function nextQ() { const S = cur.sh || shapes(cur), c = [...S].filter(([, o]) => o.a > 40).map(([k]) => k); if (!c.length) return; let id; do id = c[Math.floor(Math.random() * c.length)]; while (c.length > 1 && id === quiz.id); quiz.id = id; quiz.done = false; pick = 0; ask(); draw(); }
function ask(msg, cls = '') { U.ask.hidden = false; U.ask.className = 'sask ' + cls; const nx = h('button', { type: 'button', cls: 'gold', onclick: nextQ }, t('sec_next')); nx.hidden = !quiz.done; U.ask.replaceChildren(h('span', {}, t('sec_find')), h('b', {}, nameOf(quiz.id)), h('span', {}, msg || ''), h('small', {}, `${quiz.ok} / ${quiz.all}`), nx); }
function answer(id) { if (quiz.done || !id) return; quiz.done = true; quiz.all++; const ok = id === quiz.id; if (ok) quiz.ok++; pick = quiz.id; ask(ok ? t('sec_right') : t('sec_wrong', nameOf(id)), ok ? 'ok' : 'no'); draw(); }

function events() {
  const T = new Map(); let mv = null, two = null;
  cv.onwheel = (e) => { e.preventDefault(); const r = cv.getBoundingClientRect(); if (e.ctrlKey || e.metaKey) return zoomBy(Math.exp(-e.deltaY * .004), e.clientX - r.left, e.clientY - r.top); wheel += e.deltaY; const s = Math.trunc(wheel / 40); if (s) { wheel -= s * 40; go(at[P] + Math.max(-4, Math.min(4, s))); } };
  let wheel = 0;
  cv.onpointerdown = (e) => { cv.setPointerCapture(e.pointerId); T.set(e.pointerId, e); if (T.size === 2) { const [a, b] = [...T.values()]; two = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY); mv = null; } else mv = { x: e.clientX, y: e.clientY, px, py, far: false, i: at[P], touch: e.pointerType === 'touch' }; };
  cv.onpointermove = (e) => {
    if (T.has(e.pointerId)) T.set(e.pointerId, e);
    if (T.size === 2) { const [a, b] = [...T.values()], d = Math.hypot(a.clientX - b.clientX, a.clientY - b.clientY), r = cv.getBoundingClientRect(); zoomBy(d / two, (a.clientX + b.clientX) / 2 - r.left, (a.clientY + b.clientY) / 2 - r.top); two = d; return; }
    if (mv && T.size) { const dx = e.clientX - mv.x, dy = e.clientY - mv.y; if (Math.abs(dx) + Math.abs(dy) > 5) mv.far = true; if (mv.far) { if (zoom > 1 || P !== 'a') { px = mv.px + dx; py = mv.py + dy; draw(); } else go(mv.i + Math.round(dy / 5)); U.tip.hidden = true; } return; }
    const u = under(e); if (u.id !== hot) { hot = u.id; draw(); } tip(u); cv.style.cursor = u.id ? 'pointer' : 'default';
  };
  cv.onpointerup = cv.onpointercancel = (e) => { T.delete(e.pointerId); if (mv && !mv.far && e.type === 'pointerup') { const u = under(e); if (mv.touch) { hot = u.id; tip(u); } click(u); } if (!T.size) mv = null; };
  cv.onpointerleave = () => { hot = 0; U.tip.hidden = true; draw(); }; cv.ondblclick = (e) => { const r = cv.getBoundingClientRect(); zoom > 1 ? (fit(), draw()) : zoomBy(2.5, e.clientX - r.left, e.clientY - r.top); };
  let dn2 = false; U.loc.onpointerdown = (e) => { dn2 = true; U.loc.setPointerCapture(e.pointerId); locGo(e); }; U.loc.onpointermove = (e) => { if (dn2) locGo(e); }; U.loc.onpointerup = () => { dn2 = false; };
  if (!events.on) { events.on = true; addEventListener('resize', draw);
    addEventListener('keydown', (e) => { if (!open || /SELECT|TEXTAREA/.test(e.target.tagName)) return; const k = e.key, d = { ArrowUp: -1, ArrowLeft: -1, ArrowDown: 1, ArrowRight: 1, PageUp: -10, PageDown: 10 }[k];
      if (d) go(at[P] + d); else if (k === 'Home') go(0); else if (k === 'End') go(n() - 1); else if (k === 'Escape') { if (quiz) stopQuiz(); else if (pick) { pick = 0; card(); draw(); } else close(); } else if (k === 'n' || k === 'N') U.bN.click(); else return; e.preventDefault(); e.stopImmediatePropagation(); }, true); }
}
