/* The study card and the names under the pointer.
   Bones: the named bony points light up on the bone under the pointer and give their names; the card lists them.
   Muscles: origin, insertion, nerve and action, and the places of origin and insertion marked on the bones. */
import { t, dn, tb, lang } from './i18n.js?v=ui133';
import * as nm from './namemode.js?v=ui133';
let C, svg, MUS = null, LMK = {}, loading = null, bone = null, pts = [], due = 0, queue = null, hot = null, pin = null, lmOn = null, ov = null, card = 0;
const $ = (s) => document.querySelector(s), esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const bare = (n) => n.toLowerCase().replace(/ \((left|right|half)\)/g, '').replace(/\b(left|right)\b\s*/g, '').replace(/\s+/g, ' ').trim();
const sideOf = (n) => /\bleft\b/i.test(n) ? 'l' : /\bright\b/i.test(n) ? 'r' : '';
export function init(ctx) {
  C = ctx; svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.id = 'lmDots'; document.body.appendChild(svg);
  const el = document.createElement('div'); el.id = 'study'; $('#infoMeta').after(el); el.onclick = click;
  C.controls.addEventListener('change', () => { due = performance.now() + 160; });
}
async function load() {
  const sx = C.sex(); if (MUS && LMK[sx]) return true;
  loading ||= Promise.all([C.net.json(`data-les/muscles.json?v=${C.ver}`), C.net.json(`data-les/marks-${sx}.json?v=${C.ver}`)]).then(([m, l]) => { MUS = m; LMK[sx] = l; }).finally(() => { loading = null; });
  await loading; return !!LMK[C.sex()] || load();
}
/* ---------------------------------------------------------------- bony points */
// the hip bone and the femur of the female body are modelled in pieces
const FAM = [/\b(ilium|ischium|pubis)\b/i, /\bfemur\b/i];
export const kin = (a, b) => { if (!a || !b) return false; if (a.id === b.id) return true; const s = sideOf(a.n); return C.sex() === 'female' && /^skeletal/.test(a.s) && /^skeletal/.test(b.s) && s === sideOf(b.n) && FAM.some(r => r.test(a.n) && r.test(b.n)); };
const cache = new Map();
export function clearBody() { cache.clear(); bone = null; pts = []; hot = pin = null; lmOn = null; ov = null; queue = null; draw(); }
// the bones whose points have been placed and checked one by one on the surface of the model (26 and 27 December 2026)
const MORE = /^(left|right) (maxilla|zygomatic bone|palatine bone|nasal bone|lacrimal bone|inferior nasal concha|lower first permanent molar tooth|arytenoid cartilage|\w+ rib|patella|scaphoid|lunate|triquetral|triquetrum|pisiform|trapezium|trapezoid|capitate|hamate|\w+ metacarpal bone|cuboid bone|navicular bone|(medial|intermediate|lateral) cuneiform bone|\w+ metatarsal bone)$|^navicular bone of (left|right) foot$|^(proximal|middle|distal) phalanx of (left|right) .+$|^(ethmoid bone|vomer|thyroid cartilage|cricoid cartilage|sternum|body of sternum|manubrium of sternum|coccyx|\w+ (cervical|thoracic|lumbar) vertebra.*|(cervical|thoracic|lumbar) vertebra [ctl]?\d+)$/i;
const CHECKED = /^(left|right) (humerus|femur|tibia|fibula|radius|ulna|scapula|clavicle|hip bone|talus|calcaneus|sixth rib|temporal bone|parietal bone)$|(ilium|ischium|pubis) \((compact|trabecular) bone\)$|\bof (left|right) femur\b|^(sphenoid bone|occipital bone|frontal bone|mandible|hyoid bone|atlas|axis|sacrum|sacrum and coccyx|(fourth cervical|eighth thoracic|third lumbar) vertebra|cervical vertebra c?4|thoracic vertebra t?8|lumbar vertebra l?3)( \(c[12]\))?$/i;
const DOUBT = [];
const fine = (n, x) => !DOUBT.some(([b, r]) => b.test(n) && r.test(x.t));
// vessels, nerves and muscles carry a few points too (roots, segments, divisions): stored for each side by itself
const soft = (p) => !!p && !/^skeletal|^repro/.test(p.s);
export function marksOf(p) {
  const L = LMK[C.sex()]; if (soft(p) && L) { if (!cache.has(p.id)) cache.set(p.id, L.filter((x) => x.b === p.id).map((x) => ({ t: x.t, p: new C.THREE.Vector3(...x.p), n: new C.THREE.Vector3(...x.n), b: p.id }))); return cache.get(p.id); }
  if (!p || !L || !/^skeletal/.test(p.s) || !(CHECKED.test(p.n) || MORE.test(p.n))) return [];
  if (cache.has(p.id)) return cache.get(p.id);
  const V = C.THREE.Vector3, out = [];
  for (const x of L) { const q = C.part(x.b); if (q && kin(q, p) && fine(p.n, x)) out.push({ t: x.t, p: new V(...x.p), n: x.n ? new V(...x.n) : null, b: p.id }); }
  if (!out.length && sideOf(p.n) === 'l') {                              // the points are stored for the right bone: carry them over to the left one
    const lb = new C.THREE.Box3(), rb = new C.THREE.Box3(), mine = [], pairs = [];
    for (const q of C.parts()) if (/^skeletal/.test(q.s)) { if (kin(q, p)) { lb.union(C.partBox(q)); mine.push(q); } else if (sideOf(q.n) === 'r') { const m = { ...q, n: q.n.replace(/\bright\b/i, 'Left') }; if (m.n.toLowerCase() === p.n.toLowerCase() || (C.sex() === 'female' && FAM.some(r => r.test(q.n) && r.test(p.n)))) { rb.union(C.partBox(q)); pairs.push(q.id); } } }
    if (pairs.length) for (const x of L) {
      if (!pairs.includes(x.b) || !fine(p.n, x)) continue; const a = rb.min, b = rb.max, c = lb.min, d = lb.max, k = (v, i, f) => { const u = (v - a.getComponent(i)) / (b.getComponent(i) - a.getComponent(i)); return c.getComponent(i) + (f ? 1 - u : u) * (d.getComponent(i) - c.getComponent(i)); };
      const at = new V(k(x.p[0], 0, 1), k(x.p[1], 1), k(x.p[2], 2)); let best = 0.007 ** 2, hit = null;
      for (const q of mine) { const P = C.mesh(q.id)?.geometry.attributes.position; if (!P) continue; for (let i = 0; i < P.count; i++) { const e = (P.getX(i) - at.x) ** 2 + (P.getY(i) - at.y) ** 2 + (P.getZ(i) - at.z) ** 2; if (e < best) { best = e; hit = new V(P.getX(i), P.getY(i), P.getZ(i)); } } }
      const big = mine.reduce((s, q) => s + (C.mesh(q.id)?.geometry.attributes.position.count || 0), 0) < 4000;   // coarse bones: their corners stand further apart than the point is off
      if (hit || big) out.push({ t: x.t, p: big ? at : hit, n: x.n ? new V(-x.n[0], x.n[1], x.n[2]) : null, b: p.id });
    }
  }
  out.sort((a, b) => a.t.localeCompare(b.t)); if (C.mesh(p.id)) cache.set(p.id, out); return out;
}
// the points that can be seen now (measured in small steps, so the picture never stops)
function scan() {
  const L = C.lesson() ? C.lessonMarks().map(m => ({ t: m.t, p: m.p, n: m.n, b: m.b })) : bone ? marksOf(bone) : []; if (!L.length) { if (pts.length) { pts = []; draw(); } queue = null; return; }
  if (!C.lesson() && !lmOn) { const b = C.partBox(bone), a = C.toScreen(b.min.clone()), c = C.toScreen(b.max.clone()); if (Math.hypot(a.x - c.x, a.y - c.y) < 230) { pts = []; queue = null; draw(); return; } }
  queue = { L, i: 0, out: [] };
}
function work() {
  const q = queue, t0 = performance.now(), cam = C.camera.position, d = new C.THREE.Vector3();
  while (q.i < q.L.length && performance.now() - t0 < 9) { const m = q.L[q.i++], s = C.toScreen(m.p.clone()); if (s.z > 1 || s.x < 0 || s.y < 0 || s.x > innerWidth || s.y > innerHeight) continue; d.copy(m.p).sub(cam); const len = d.length(); d.normalize(); if (m.n && m.n.dot(d) > 0.25) continue; const h = C.firstHit(cam, d); if (h !== null && h < len - 0.008) continue; q.out.push(m); }
  if (q.i >= q.L.length) { queue = null; pts = q.out; draw(); }
}
export function tick(now, still) {
  if (!C) return; if (C.busy()) { if (pts.length || svg.childNodes.length) { pts = []; pin = null; bone = null; draw(); } return; }
  if (due && now > due && still) { due = 0; scan(); } if (queue) work();
}
export function over(id) {                                              // the structure under the pointer
  const p = id && C.part(id), sp = C.selected() && C.part(C.selected()), b = p && /^skeletal/.test(p.s) ? p : lmOn || (sp && (/^skeletal/.test(sp.s) || marksOf(sp).length) ? sp : null);
  if (!C.lesson() && b !== bone) { bone = b; pts = []; queue = null; draw(); if (b) { if (LMK[C.sex()]) due = 1; else load().then(() => { due = 1; }).catch(() => {}); } } else if (C.lesson() && !pts.length && !queue) due ||= 1;
}
export function near(x, y, r = 13) { let b = null, e = r; if (!nm.test() && !C.busy()) for (const m of pts) { const s = C.toScreen(m.p.clone()), d = Math.hypot(s.x - x, s.y - y); if (d < e) { e = d; b = m; } } if (b !== hot) { hot = b; draw(); } return b; }
export function draw() {
  if (!svg) return; const show = nm.hover() && !lmOn ? pts : hot && !nm.test() ? [hot] : [];
  let h = ''; for (const m of show) { const s = C.toScreen(m.p.clone()); if (s.z > 1) continue; h += `<circle cx="${s.x.toFixed(1)}" cy="${s.y.toFixed(1)}" r="${m === hot ? 6 : 3.2}"${m === hot ? ' class="hot"' : ''}/>`; }
  if (pin) { const s = C.toScreen(pin.p.clone()); if (s.z < 1) { const dx = s.x > innerWidth * 0.62 ? -1 : 1; h += `<circle class="hot" cx="${s.x.toFixed(1)}" cy="${s.y.toFixed(1)}" r="7"/><path d="M${s.x.toFixed(1)} ${s.y.toFixed(1)}l${46 * dx} -34"/><text x="${(s.x + 52 * dx).toFixed(1)}" y="${(s.y - 33).toFixed(1)}" text-anchor="${dx > 0 ? 'start' : 'end'}">${esc(dn(pin.t))}</text>`; } }
  if (svg.innerHTML !== h) svg.innerHTML = h;
}
// one named point of the selected bone, opened from the library
export async function point(t) { await load(); const p = C.part(C.selected()), m = p && marksOf(p).find((q) => q.t === t); if (!m) return false; ov = null; lmOn = p; pin = m; C.refresh(); fill(p.id); C.lookAt(m.p, m.n, p); draw(); C.names(); return true; }
export const namedMarks = () => lmOn && !pin ? marksOf(lmOn) : [];
export const only = () => lmOn;
export const isolates = (p) => !!lmOn && !kin(lmOn, p);
/* ---------------------------------------------------------------- muscles */
const root = (n) => n.replace(/^.*? (?:head|part|belly) of (?!lumbrical)/, '');
const facts = (p) => factsOf(bare(p.n).replace(/ muscles?$/, ''));
function factsOf(n) { for (const k of [n, root(n), n.replace(/^(?:first|second|third|fourth) /, '')]) if (MUS[k]) return MUS[k]; return null; }
const norm = (n) => { n = bare(n).replace(/\bhead\b/g, 'part').replace(/^(.*), (.*)$/, '$2 of $1').replace(/^(upper|middle|lower) fibres of trapezius$/, (a, b) => ({ upper: 'descending', middle: 'transverse', lower: 'ascending' })[b] + ' part of trapezius').replace(/^(inferior|superior) gemellus$/, 'gemellus $1').replace(/^occipitalis$/, 'occipital belly of occipitofrontalis').replace(/^plantar interossei$/, 'plantar interosseous of foot').replace(/^(first|second|third) (plantar interosseous of foot)$/, '$2').replace(/ muscles?$/, ''); return n; };
const JOINT = [[/^iliopsoas/, /^(iliacus|psoas major)$/], [/^triceps surae/, /(gastrocnemius|^soleus)$/], [/^quadriceps femoris/, /^(rectus femoris|vastus (lateralis|medialis|intermedius))$/],
  [/^common flexor origin/, /^(humeral part of (flexor carpi ulnaris|pronator teres)|flexor carpi radialis|palmaris longus|(humero-ulnar part of )?flexor digitorum superficialis)$/], [/^common extensor origin/, /^(extensor carpi radialis brevis|extensor digitorum|extensor digiti minimi|(humeral part of )?extensor carpi ulnaris)$/],
  [/^erector spinae/, /^(iliocostalis lumborum|longissimus thoracis)$/], [/^levator ani/, /^(pubococcygeus|puborectalis|iliococcygeus)$/], [/^levatores costarum/, /^levatores costarum/]];
export function patches(p) {
  const full = norm(p.n), rt = root(full), s = sideOf(p.n), out = { o: [], i: [] };
  for (const q of C.parts()) if (q.s === 'attach_z') {
    if (s && sideOf(q.n) !== s) continue; const m = /^(.*?): (origin|insertion)/.exec(q.n), nn = norm(m ? m[1] : q.n), r = root(nn), jt = JOINT.find(([a]) => a.test(nn));
    if (!(jt ? jt[1].test(full) : nn === full || (nn === r && r === rt) || (full === rt && r === rt))) continue; out[m ? m[2][0] : 'o'].push(q.id);
  }
  return out;
}
// the direction from which most of the marked places can be seen
function bestSide(ids) {
  const V = C.THREE.Vector3, P = [], now = C.camera.position.clone().sub(C.controls.target).setY(0).normalize(); let best = null, top = -1;
  for (const id of ids) { const a = C.mesh(id)?.geometry.attributes.position; if (a) for (let k = 0; k < 7; k++) { const i = Math.floor((k + 0.5) / 7 * a.count); P.push(new V(a.getX(i), a.getY(i), a.getZ(i))); } }
  for (let k = 0; k < 8; k++) { const d = new V(Math.sin(k * Math.PI / 4), 0.06, Math.cos(k * Math.PI / 4)).normalize(), back = d.clone().negate(); let n = d.dot(now) * 0.4; for (const q of P) { const h = C.firstHit(q.clone().addScaledVector(d, 1.5), back); if (h !== null && h > 1.5 - 0.004) n++; } if (n > top) { top = n; best = d; } }
  return best;
}
export const view = () => ov;                                           // origin and insertion are on show: { ids, muscle }
export function off(quiet) { const was = ov || lmOn; ov = null; lmOn = null; pin = null; pts = []; if (was) { draw(); C.layout(); if (!quiet) { C.refresh(); fill(C.selected()); } } return !!was; }
/* ---------------------------------------------------------------- the card */
export async function fill(id) {
  const el = $('#study'), my = ++card, p = id && C.part(id); if (!p) { off(true); el.innerHTML = ''; return; }
  if (ov && ov.muscle !== id && !ov.ids.has(id)) off(true); if (lmOn && !kin(lmOn, p)) off(true); if (pin && !lmOn) pin = null;
  const isB = /^skeletal/.test(p.s), isP = p.s === 'attach_z', isM = isP || /^muscular/.test(p.s); el.innerHTML = '';
  try { await load(); } catch { return; } if (my !== card) return;
  const plain = !C.lesson() && !C.brain(); let h = '';
  if (isM) { const f = isP ? factsOf(norm(p.n.replace(/: (origin|insertion).*/, ''))) : facts(p), a = isP ? { o: [], i: [] } : patches(p), n = a.o.length + a.i.length;
    if (f) h += `<dl>${['origin', 'insertion', 'nerve', 'action'].map((k, i) => `<dt>${esc(t('m_' + k))}</dt><dd dir="${lang() === 'ar' ? 'rtl' : 'ltr'}">${esc(tb(f[i]))}</dd>`).join('')}</dl>`;
    if (n && plain) h += `<button data-k="oi" class="wide${ov ? ' on' : ''}">${a.o.length ? '<i style="background:#e0483e"></i>' : ''}${a.i.length ? '<i style="background:#3b78e0"></i>' : ''}${esc(t(ov ? 'st_oi_off' : a.o.length && a.i.length ? 'st_oi' : a.o.length ? 'st_o' : 'st_i'))}</button>`; }
  if (plain && (isB || marksOf(p).length)) { const L = marksOf(p); bone = p; due = 1;
    if (L.length) h += `<button data-k="lm" class="wide${lmOn ? ' on' : ''}">${esc(t((lmOn ? 'st_lm_off' : 'st_lm') + (isB ? '' : '2')))} <small>${L.length}</small></button><details${lmOn ? ' open' : ''}><summary>${esc(t('st_list'))}</summary><div class="lml" dir="auto">${L.map((m, i) => `<button data-m="${i}">${esc(dn(m.t))}</button>`).join('')}</div></details>`;
    if (isB) h += `<button data-k="att" class="wide">${esc(t('p_attach'))}</button>`; }
  const T = await C.topics(p).catch(() => []); if (my !== card) return;
  if (T.length && !C.lesson()) h += `<div class="lec"><b>${esc(t('st_lec'))}</b>${T.map(x => `<button data-go="${x.m}.${x.l}.${x.i}" dir="ltr">${esc(x.t)}</button>`).join('')}</div>`;
  el.innerHTML = h; C.resized();
}
async function click(e) {
  const b = e.target.closest('button'); if (!b) return; const id = C.selected(), p = id && C.part(id); if (!p) return;
  if (b.dataset.go) return C.lecture(...b.dataset.go.split('.'));
  if (b.dataset.k === 'lm') { if (lmOn) return off(); ov = null; lmOn = p; pin = null; C.zoomTo(marksOf(p).map(m => m.p), p); C.refresh(); return fill(id); }
  if (b.dataset.k === 'att') { off(true); return C.preset('attach'); }
  if (b.dataset.k === 'oi') { if (ov) return off(); b.classList.add('busy'); const ids = await C.need(['skeletal', 'skeletal_h', 'attach_z']); if (!ids || C.selected() !== id) return; const a = patches(p); ov = { muscle: id, ids: new Set([...a.o, ...a.i]) }; C.refresh(); C.zoomTo(null, p, [...ov.ids], bestSide([...ov.ids])); return fill(id); }
  if (b.dataset.m) { const m = marksOf(p)[+b.dataset.m]; const same = pin === m; pin = same ? null : m; for (const q of b.parentNode.children) q.classList.toggle('on', q === b && !same); if (pin) C.lookAt(m.p, m.n, p); draw(); C.names(); }
}
