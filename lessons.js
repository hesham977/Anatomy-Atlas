/* Lectures: every lecture of the course is a list of topics, and every topic is a ready 3D picture.
   The structures of the topic are solid and coloured, the parts around them are glass, the names (and the named points of the bones)
   stand beside the picture, and the card on the left holds the facts. The texts are in data-les/*.json. */
import { notice } from './ospe.js?v=ui136';
import { t } from './i18n.js?v=ui136';
import * as nm from './namemode.js?v=ui136';
import * as ext from './ext.js?v=ui136d3';
const NEAR = { value: null };                                            // the glass body fades away from the part that is studied
let C, IDX = null, cur = null, map = new Map(), marks = [], box = null, dirK = 'ant', tr = 0, side = 'r', cardOn = true, MUS = null;
const MOD = new Map(), LMK = {}, mats = new Map(), $ = (s) => document.querySelector(s);
let early = null, OBJ = null;
export const active = () => !!cur;
export function resume() { if (!early) return false; const e = early; early = null; go(...e); return true; }
export const level = (id) => map.get(id)?.k || 0;                       // 3 named, 2 solid without a name, 1 glass, 0 not in the picture
const GREAT = /(?:aorta|pulmonary trunk|pulmonary artery|brachiocephalic trunk)$/i;   // the great arteries of the female body are kept with her heart
const S2 = { B: ['skeletal', 'skeletal_h', 'skeletal_d'], M: ['muscular', 'muscular_h', 'muscular_z'], A: ['arterial', 'arterial_h', 'arterial_z', 'arterial_d'], V: ['venous', 'venous_h', 'venous_z', 'venous_d'], N: ['nerves_z'], J: ['joints_z', 'joints_d'], K: ['connective', 'connective_h'], L: ['nodes_z', 'lymphatic'], F: ['fascia_z', 'fascia_d'], T: ['attach_z'],
  H: ['cardiac'], R: ['respiratory'], D: ['digestive'], U: ['urinary'], G: ['reproductive'], E: ['endocrine', 'endocrine_z'], O: ['organs_z'], C: ['cord'], X: ['sensory'], S: ['integumentary'], W: ['nervous'], Q: ['brain_hra'], P: ['repro_s', 'prostate_hra'], Z: ['neuro'], Y: ['variants_z'] };
const BONE = ['#7db7ea', '#8ed49b', '#f3c553', '#ee8d7c', '#b99fe6', '#5fcfc6', '#f4a55f', '#e085a8', '#a9cb5f', '#7297e0', '#d9b38c', '#76c7a0'];
const FLESH = ['#dd5349', '#ee9a3d', '#4aa3e2', '#58bb77', '#a877d8', '#e6bf3a', '#df6fa4', '#3cb7ae', '#a98060', '#7f8fe8', '#b9cf4c', '#c24a63', '#5fb0c4', '#d98a6a'];
const flesh = (i) => { const P = [...map.values()].some(v => v.y === 'A' && v.k > 1) ? FLESH.filter(c => !/dd5349|c24a63/.test(c)) : FLESH; return P[i % P.length]; };   // no red muscles beside red arteries
const DIR = { ant: ['Anterior', [0, 0.03, 1]], post: ['Posterior', [0, 0.03, -1]], lat: ['Lateral', [-1, 0.03, 0.02]], med: ['Medial', [1, 0.03, 0.02]], sup: ['Superior', [0, 1, 0.03]], inf: ['Inferior', [0, -1, 0.03]], al: ['Anterolateral', [-0.72, 0.1, 0.72]], am: ['Anteromedial', [0.72, 0.1, 0.72]], pl: ['Posterolateral', [-0.72, 0.1, -0.72]], pm: ['Posteromedial', [0.72, 0.1, -0.72]], as: ['Anterosuperior', [0, 0.75, 0.75]], ai: ['Anteroinferior', [0, -0.7, 0.7]], psu: ['Posterosuperior', [0, 0.75, -0.75]], pi: ['Posteroinferior', [0, -0.7, -0.7]], right: ['Right', [-1, 0.03, 0]], left: ['Left', [1, 0.03, 0]], sole: ['Plantar', [0, -1, 0.05]], dors: ['Dorsal', [0, 0.95, 0.35]] };
const bare = (n) => n.toLowerCase().replace(/ \((left|right)\)/, '').replace(/\b(left|right)\b\s*/g, '').replace(/\s+/g, ' ').trim();
const sideOf = (n) => /\bleft\b/i.test(n) ? 'l' : /\bright\b/i.test(n) ? 'r' : '';
// the bones of the female model carry other names: read them like those of the male model
const ORD = ['', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth'];
const FBAD = /\((sup|inf|frontal|trabecular bone)\)|enthesis|perichondrial|nucleus pulposus|articular cartilage|^(patellar surface|intercondylar fossa)|ligament|menisci/;
const FKNEE = /^((medial|lateral) condyle|intercondylar fossa|patellar surface|articular cartilage of distal epiphysis) of (left |right )?femur/i;   // the lower end of the female femur is modelled in pieces
function boneName(n) { let b = bare(n); if (C.sex() !== 'female') return b; if (FKNEE.test(b)) return 'femur'; if (FBAD.test(b)) return ''; b = b.replace(/^(ilium|ischium|pubis) \(compact bone\)$/, 'hip bone ($1)').replace(/^(cervical|thoracic|lumbar) vertebra c?(\d+)$/, (m, a, k) => `${ORD[k]} ${a} vertebra`).replace(/ \(c[12]\)$/, ''); if (/^intervertebral dis[ck] between the extra/.test(b)) b = 'intervertebral disc of fifth lumbar vertebra (extra)'; if (/^extra lumbar-type vertebra/.test(b)) b = 'fifth lumbar vertebra (extra)'; return b === 'sternum' ? 'body of sternum and xiphoid process' : b; }
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const rich = (x) => esc(x).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\*([^\s*][^*]*)\*/g, '<i>$1</i>');

export function init(ctx) {
  C = ctx;
  $('#lesOpen').onclick = menu; $('#lesPick').onclick = menu; $('#lesX').onclick = close;
  $('#lesPrev').onclick = () => step(-1); $('#lesNext').onclick = () => step(1);
  $('#lesTopic').onchange = (e) => go(cur.m, cur.l, +e.target.value);
  $('#lesDirs').onclick = (e) => { const d = e.target.dataset?.d; if (d) look(d); };
  $('#lesNames').onclick = nm.toggle; $('#lesTest').onclick = nm.toggleTest;
  $('#lesPic').addEventListener('pointermove', (e) => picName(e.clientX, e.clientY)); $('#lesPic').addEventListener('pointerdown', (e) => picName(e.clientX, e.clientY)); $('#lesPic').addEventListener('pointerleave', () => { C.tip(null); });
  $('#lesFacts').onclick = () => { cardOn = !cardOn; paintCard(); setTimeout(() => look(dirK), 30); };
  $('#lesMenu').onclick = (e) => { const b = e.target.closest('button'); if (e.target.id === 'lesMenu' || b?.id === 'lesMenuX') return hideMenu(); if (!b) return; if (b.dataset.mod) return menu(b.dataset.mod); if (b.dataset.go) { const [m, l, i] = b.dataset.go.split('|'); hideMenu(); go(m, +l, +i); } };
  $('#lesCard').onclick = (e) => { const r = e.target.closest('[data-tok]'); if (r) { const id = [...map].find(([, v]) => v.k === 3 && v.key === r.dataset.tok)?.[0]; if (id) C.select(C.selected() === id ? null : id); return; } const g = e.target.closest('[data-link]'); if (g) { const [k, v] = g.dataset.link.split('|'); C.link(k, v); } };
  addEventListener('hashchange', fromHash); fromHash();
}
async function index() { return IDX ||= await C.net.json(`data-les/index.json?v=${C.ver}`); }
async function mod(m) { if (!MOD.has(m)) MOD.set(m, await C.net.json(`data-les/${m}.json?v=ui136`)); return MOD.get(m); }
async function fromHash() { const h = /^#lecture=([a-z]+)\.(\d+)\.(\d+)$/.exec(location.hash); if (h && !(cur && cur.m === h[1] && cur.l === h[2] - 1 && cur.i === h[3] - 1)) go(h[1], h[2] - 1, h[3] - 1); }

/* ---------------------------------------------------------------- the list of lectures */
function hideMenu() { $('#lesMenu').hidden = true; }
async function menu(m) {
  try { const x = await index(); m = typeof m === 'string' ? m : cur?.m || x[0].id; const d = await mod(m); OBJ ||= await C.net.json(`data-les/objectives.json?v=${C.ver}`).catch(() => ({}));
    // Build the menu as DOM nodes: lesson data must never be interpreted as HTML.
    const el = (tag, cls, label) => {
      const node = document.createElement(tag);
      if (cls) node.className = cls;
      if (label !== undefined) node.textContent = String(label);
      return node;
    };
    const panel = el('div', 'lm'), title = el('div', 'lt'), tabs = el('div', 'lk'), list = el('div', 'll');
    title.append(el('b', '', t('lectures')), tabs);
    for (const q of x) {
      const button = el('button', q.id === m ? 'on' : '', q.t);
      button.dataset.mod = String(q.id);
      tabs.append(button);
    }
    const close = el('button', 'x', '×');
    close.id = 'lesMenuX'; close.setAttribute('aria-label', 'Close'); title.append(close);
    d.lectures.forEach((l, a) => {
      const section = el('section'), heading = el('h3'), topics = el('div');
      heading.append(el('i', '', a + 1), document.createTextNode(String(l.t)));
      l.topics.forEach((q, b) => {
        const button = el('button', cur && cur.m === m && cur.l === a && cur.i === b ? 'on' : '', q.t);
        button.dataset.go = `${m}|${a}|${b}`; const out = ext.topic(m, a, b); if (out) { button.classList.add('out'); button.title = t(ext.mark(out)); button.append(el('small', '', ` ${t(ext.mark(out))} ↗`)); }
        topics.append(button);
      });
      const ob = OBJ?.[m]?.[a], lg = document.documentElement.lang === 'ar' ? 'ar' : 'en';
      if (ob) { const box = el('details', 'obj'), ul = el('ul'); ul.dir = lg === 'ar' ? 'rtl' : 'ltr'; ul.lang = lg; for (const x of ob[lg]) ul.append(el('li', '', x)); box.append(el('summary', '', t('ob_title')), ul, ...[notice()].filter(Boolean)); section.append(heading, box, topics); } else section.append(heading, topics); list.append(section);
    });
    panel.append(title, list); $('#lesMenu').replaceChildren(panel);
    $('#lesMenu').hidden = false; $('#lesMenu .ll button.on')?.scrollIntoView({ block: 'center' });
  } catch (e) { C.error(e); }
}
function step(d) { const L = MOD.get(cur.m).lectures; let { l, i } = cur; i += d; if (i < 0) { l--; if (l < 0) return menu(); i = L[l].topics.length - 1; } else if (i >= L[l].topics.length) { l++; i = 0; if (l >= L.length) return menu(); } while (ext.topic(cur.m, l, i)) { i += d; if (i < 0) { l--; if (l < 0) return menu(); i = L[l].topics.length - 1; } else if (i >= L[l].topics.length) { l++; i = 0; if (l >= L.length) return menu(); } } go(cur.m, l, i); }   // topics of the other atlases are passed over

/* ---------------------------------------------------------------- one topic */
function rx(tok) { if (tok[0] === '%') return new RegExp('^(?:' + tok.slice(1) + ')'); if (tok[0] === '@') tok = tok.slice(1); return new RegExp(tok.startsWith('=') ? `^(?:${tok.slice(1)})$` : tok === '*' ? '' : `\\b(?:${tok})`, 'i'); }
function resolve(q) {
  map = new Map(); side = q.side || 'r'; const P = C.manifest().parts, bones = new Set();
  const by = {}; for (const p of P) if (!/^NV_y_/.test(p.id)) (by[p.s] ||= []).push(p);
  for (const g of q.s) {                                                 // g: { y: 'B', k: 3|2|1, x: [tokens], c: colour }
    let i = -1;
    for (const raw of g.x) {
      i++; const [tok, col] = raw.split('#');
      const r = rx(tok), sd = g.side || side, knee = g.y === 'J' && C.sex() === 'female';   // the female knee has its own menisci and ligaments among the bones
      for (const s of knee ? [...S2.J, 'skeletal'] : g.y === 'A' ? [...S2.A, 'cardiac'] : S2[g.y]) for (const p of by[s] || []) { if (s === 'cardiac' && g.y === 'A' && !GREAT.test(p.n)) continue; const z = sideOf(p.n) || (/[AVN]/.test(g.y) && Math.abs(p.b[0] + p.b[3]) > 0.12 && p.b[0] * p.b[3] > 0 ? (p.b[0] > 0 ? 'l' : 'r') : ''); if (z && sd !== 'b' && z !== sd) continue; const nm = g.y === 'B' ? boneName(p.n) : knee && s === 'skeletal' ? (/menisci/i.test(p.n) ? 'medial meniscus, lateral meniscus' : /ligament/i.test(p.n) ? bare(p.n) : '') : bare(p.n); if (!nm || !r.test(tok[0] === '%' ? p.id : tok[0] === '@' ? p.n : nm) || (g.no && g.no.some(n => rx(n).test(n[0] === '%' ? p.id : n[0] === '@' ? p.n : nm)))) continue;
        const o = map.get(p.id); if (o && o.k >= g.k) continue; map.set(p.id, { k: g.k, y: g.y, key: g.y + i, tok, c: col ? '#' + col : knee && s === 'skeletal' ? (/menisci/i.test(p.n) ? '#5fb3d9' : /anterior cruciate/i.test(p.n) ? '#9fd8d0' : /posterior cruciate/i.test(p.n) ? '#a6d69a' : '#d8cfa4') : null, i }); if ((g.y === 'B' && g.k > 1) || g.y === 'P') bones.add(p.id); }
    }
  }
  box = new C.THREE.Box3(); const fb = q.fit ? q.fit.map(x => [rx(x), x[0]]) : null; let any = false;
  for (const [id, v] of map) { const p = C.part(id); if (v.y === 'S') continue; if (fb ? fb.some(([r, raw]) => r.test(raw === '%' ? p.id : raw === '@' ? p.n : v.y === 'B' ? boneName(p.n) : bare(p.n))) && v.k > 0 : v.k === 3) { box.union(C.partBox(p)); any = true; } }
  if (!any) for (const [id, v] of map) if (v.k > 1) box.union(C.partBox(C.part(id)));
  if (q.crop) { const s = box.getSize(new C.THREE.Vector3()), [a, b] = q.crop, y = box.min.y; box.min.y = y + s.y * a; box.max.y = y + s.y * b; }
  const bc = box.getCenter(new C.THREE.Vector3()); NEAR.value = new C.THREE.Vector4(bc.x, bc.y, bc.z, box.getSize(new C.THREE.Vector3()).length() / 2);
  return bones;
}
export function material(id, base) {                                     // the colour of one structure in the picture
  const v = map.get(id); if (!v) return base; const q = cur.q, p = C.part(id);
  let c = v.c; if (!c && v.k === 3) { if (v.y === 'B' && q.c) c = BONE[v.i % BONE.length]; else if (v.y === 'M' && !q.plain) c = flesh(v.i); }
  if (v.y === 'S') { if (!mats.has('skin')) mats.set('skin', C.mkMat('#5f7894', { roughness: 0.35, metalness: 0.1, transparent: true, opacity: 1, depthWrite: false, side: C.THREE.BackSide }, { glass: true, near: NEAR })); return mats.get('skin'); }   // only the far wall of the body: it never lies in front of the structures
  const key = [v.k === 1 ? 'g' : 's' + v.y, c || base.color.getHexString(), v.k === 1 ? '' : p.n, v.y === 'B' ? 1 : 0, p.co ? 1 : 0].join('|'); if (mats.has(key)) return mats.get(key);
  const m = v.k === 1 ? C.mkMat(c || '#' + base.color.getHexString(), { transparent: true, opacity: v.y === 'B' ? 0.17 : 0.13, depthWrite: false, roughness: 0.4 })
    : C.mkMat(c ? C.jitter(c, v.y === 'B' || q.flat ? '' : bare(p.n)) : base.color.clone(), { roughness: c ? 0.3 : 0.42, metalness: 0.02 }, { fat: v.y === 'N' || v.y === 'L' ? 1 : v.y === 'A' || v.y === 'V' ? 0.45 : 0, bias: v.y === 'J' ? 0.006 : v.y === 'T' ? 0.0008 : v.y === 'F' && p.s !== 'fascia_d' && /sheath|bursa/.test(p.n) ? 0.0015 : 0, cav: !!p.co, surf: v.y === 'B' && !c && !/cartilage|disc|tooth/.test(p.n) ? 'bone' : v.y === 'M' && /^muscular/.test(p.s) ? 'muscle' : /[AVNY]/.test(v.y) ? 'gloss' : null });
  mats.set(key, m); return m;
}
export async function go(m, l, i, keep, stay) {                       // stay: the reader chose this body himself
  if (ext.go(ext.topic(m, l, i))) return;
  if (!C.manifest()) { early = [m, l, i]; return; }                      // a link to a topic was opened before the model arrived
  const my = ++tr;
  try {
    await index(); const d = await mod(m); if (my !== tr) return; const L = d.lectures[l], q = L?.topics[i]; if (!q) return menu();
    if (q.go) { const was = !!cur; if (was) close(); return C.link(...q.go); }
    if (q.b && !stay && C.sex() !== q.b) { early = [m, l, i]; return C.body(q.b); }   // this topic is shown on the body that has the parts
    MUS ||= await C.net.json(`data-les/muscles.json?v=${C.ver}`); const lk = C.sex(); LMK[lk] ||= await C.net.json(`data-les/marks-${lk}.json?v=${C.ver}`); if (my !== tr) return;
    if (!C.manifest()) { early = [m, l, i]; return; }                    // the other body is on its way: the topic opens when it is there
    const first = !cur; C.clear(); cur = { m, l, i, q, L, d }; const bones = resolve(q);
    marks = !q.lm ? [] : LMK[lk].filter(x => !x.j && (x.s === '' || side !== 'l') && bones.has(x.b) && (q.lm.includes('*') || q.lm.some(r => rx(r).test(x.t)))).map(x => ({ t: x.t, p: new C.THREE.Vector3(...x.p), n: x.n && new C.THREE.Vector3(...x.n), b: x.b, o: x.o }));
    document.body.classList.add('lesson'); $('#lesBar').hidden = false; if (first) C.enter(); C.select(null);
    try { history.replaceState(null, '', `#lecture=${m}.${l + 1}.${i + 1}`); } catch { /* framed page */ }
    bar(); paintCard(); pic(-1);
    const ids = [...new Set([...map.keys()].map(id => C.part(id).s))]; C.refresh(); if (!keep) look(q.px ? 'x0' : q.d?.[0] || 'ant', first);
    await C.setLayers(ids); if (my !== tr) return; C.refresh();
  } catch (e) { C.error(e); }
}
export function again() { mats.clear(); if (!resume() && cur) go(cur.m, cur.l, cur.i, false, true); }   // the other body was opened
export function dropMats() { for (const m of mats.values()) C.drop(m); mats.clear(); }
export function close() { if (!cur) return; tr++; cur = null; map = new Map(); marks = []; document.body.classList.remove('lesson'); $('#lesBar').hidden = $('#lesCard').hidden = true; pic(-1); hideMenu(); try { history.replaceState(null, '', location.pathname + location.search); } catch { /* framed page */ } dropMats(); C.leave(); }
export function look(k) { dirK = k; if (/^x\d/.test(k)) { pic(+k.slice(1)); for (const b of $('#lesDirs').children) b.classList.toggle('on', b.dataset.d === k); return; } pic(-1); for (const b of $('#lesDirs').children) b.classList.toggle('on', b.dataset.d === k); const v = DIR[k][1], s = side === 'l' ? -1 : 1; if (box && !box.isEmpty()) C.fitBox(cur?.q.z ? box.clone().expandByVector(box.getSize(new C.THREE.Vector3()).multiplyScalar((1 / cur.q.z - 1) / 2)) : box, new C.THREE.Vector3(v[0] * s, v[1], v[2])); }
export const getMarks = () => cur ? marks : [];
export const unnamed = (id) => cur && level(id) === 2;

/* ---------------------------------------------------------------- X-ray pictures with names (percent of the picture) */
let picK = -1;
function pic(k) {
  const el = $('#lesPic'), x = k >= 0 ? cur?.q.px?.[k] : null; picK = x ? k : -1; el.hidden = !x; document.body.classList.toggle('xray', !!x); if (!x) { el.innerHTML = ''; return; }
  const A = C.area(), W = innerWidth, H = innerHeight, phone = W <= 760, card = cardOn && !phone ? $('#lesCard').getBoundingClientRect().right + 8 : 8, top = $('#lesBar').getBoundingClientRect().bottom + 8, bot = phone && cardOn ? $('#lesCard').getBoundingClientRect().top - 6 : H - 8;
  const sw = W - card - (phone ? 8 : 64), sh = bot - top - 20, show = true, clean = nm.hover(), fs = phone ? 9.5 : 13, col = clean ? 0 : phone ? 92 : 190, k1 = Math.min(sh / x.h, (sw - 2 * col) / x.w), w = x.w * k1, h = x.h * k1, l = (sw - w) / 2, L = [[], []];
  if (show) for (const [n, a, b] of x.l) L[a < 50 ? 0 : 1].push({ n, x: l + w * a / 100, y: h * b / 100 });
  spots = [...L[0], ...L[1]].map(q => ({ n: q.n, x: q.x + card, y: q.y + top })); picNames = [];
  const out = []; if (clean) for (const q of spots) out.push(`<circle class="sp" cx="${(q.x - card).toFixed(1)}" cy="${(q.y - top).toFixed(1)}" r="${phone ? 3 : 4}"/>`);
  else if (Math.abs(L[0].length - L[1].length) > 3) { const [a, b] = L[0].length > L[1].length ? [0, 1] : [1, 0]; L[a].sort((p, q) => a ? p.x - q.x : q.x - p.x); while (L[a].length > L[b].length + 1) L[b].push(L[a].shift()); }
  if (!clean) L.forEach((g, s) => { g.sort((a, b) => a.y - b.y); const st = Math.min(fs * 1.75, h / Math.max(1, g.length)); let y = 0; g.forEach((q, i) => { q.t = Math.max(q.y, i ? y + st : fs); y = q.t; }); const over = y - (h - 3); if (over > 0) for (let i = g.length - 1, m = h - 3; i >= 0; i--) { g[i].t = Math.min(g[i].t, m); m = g[i].t - st; }
    const e = s ? l + w + 14 : l - 14; for (const q of g) { const f = Math.min(fs, (col - 16) / (q.n.length * 0.55)); picNames.push(q.n); const cv = nm.covered(q.n); out.push(`<path d="M${e.toFixed(1)} ${(q.t - 4).toFixed(1)}L${q.x.toFixed(1)} ${q.y.toFixed(1)}"/>${nm.tip({ x: q.x, y: q.y, X: e, Y: q.t - 4 })}<text x="${(s ? e + 5 : e - 5).toFixed(1)}" y="${q.t.toFixed(1)}" font-size="${f.toFixed(1)}" text-anchor="${s ? 'start' : 'end'}"${cv ? ` class="tq" data-q="${esc(q.n)}"` : ''}>${cv ? '? ? ?' : esc(q.n)}</text>`); } }); if (nm.test()) nm.count(picNames);
  el.style.cssText = `left:${card}px;top:${top}px;width:${sw}px;height:${bot - top}px`;
  el.innerHTML = `<img src="${x.f}?v=${C.ver}" alt="${esc(x.t)}" style="left:${l}px;width:${w}px;height:${h}px"><svg style="width:${sw}px;height:${h}px" viewBox="0 0 ${sw} ${h}">${out.join('')}</svg><p>${esc(x.t)} · <a href="${esc(x.u)}" target="_blank" rel="noopener">${esc(x.c)}</a></p>`;
}
addEventListener('resize', () => { if (picK >= 0) pic(picK); });
let spots = [], picNames = [];                                          // the clean picture: a point gives its name under the pointer
export const names = () => picK >= 0 ? picNames : null;
function picName(x, y) { if (!nm.hover()) return C.tip(null); let b = null, e = 20; for (const q of spots) { const d = Math.hypot(q.x - x, q.y - y); if (d < e) { e = d; b = q; } } C.tip(b && b.n, x, y); }
export function renames() { $('#lesNames').classList.toggle('on', nm.all()); $('#lesTest').classList.toggle('on', nm.test()); if (picK >= 0) pic(picK); }
/* the topics in which a structure is one of the main parts: the most special ones first */
let ALL = null;
export async function topicsFor(p) {
  ALL ||= (async () => { const out = []; for (const x of await index()) { const d = await mod(x.id); d.lectures.forEach((L, l) => L.topics.forEach((q, i) => { if (!q.s) return; const T = []; for (const g of q.s) if (g.k === 3) for (const raw of g.x) { const tok = raw.split('#')[0]; if (tok !== '*') T.push([g.y, tok, rx(tok), g.no]); } if (T.length) out.push({ m: x.id, l, i, t: q.t, T }); })); } return out; })();
  const n = /^skeletal/.test(p.s) ? boneName(p.n) : bare(p.n), hit = (y, tok, r, no) => S2[y]?.includes(p.s) && n && r.test(tok[0] === '%' ? p.id : tok[0] === '@' ? p.n : n) && !(no || []).some(z => rx(z).test(z[0] === '%' ? p.id : z[0] === '@' ? p.n : n));
  return (await ALL).filter(x => x.T.some(a => hit(...a))).sort((a, b) => a.T.length - b.T.length).filter((x, i, L) => L.findIndex(y => y.t === x.t) === i).slice(0, 4);
}

/* ---------------------------------------------------------------- bar and card */
function bar() {
  const { L, q, i, l, d } = cur; $('#lesPick').innerHTML = `<small>${esc(d.t)} · ${l + 1}</small><b>${esc(L.t)}</b>`;
  $('#lesTopic').innerHTML = L.topics.map((x, k) => `<option value="${k}" ${k === i ? 'selected' : ''}>${k + 1}. ${esc(x.t)}</option>`).join('');
  const D = [...new Set([...(q.d || ['ant']), ...(q.dx || ['ant', 'post', 'lat', 'med'])])]; $('#lesDirs').innerHTML = (q.px || []).map((x, k) => `<button data-d="x${k}">${esc(x.b)}</button>`).join('') + (q.px ? D.slice(0, 2) : D).map(k => `<button data-d="${k}">${DIR[k][0]}</button>`).join('');
  renames();
}
function musOf(p) { let n = bare(p.n).replace(/ muscles?$/, ''); for (const k of [n, n.replace(/^.*? (?:head|part|belly) of /, ''), n.replace(/^(?:first|second|third|fourth) /, '')]) if (MUS[k]) return [k, MUS[k]]; return null; }
function paintCard() {
  const q = cur?.q, el = $('#lesCard'); $('#lesFacts').classList.toggle('on', cardOn); if (!q) return; el.hidden = !cardOn; if (!cardOn) return;
  const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1), seen = new Set(), ms = [];
  if (!q.nomus) for (const [id, v] of [...map].sort((a, b) => a[1].i - b[1].i)) if (v.y === 'M' && v.k === 3) { const e = musOf(C.part(id)); if (e && !seen.has(e[0])) { seen.add(e[0]); ms.push(`<details class="mu" ${q.open ? 'open' : ''}><summary><i style="background:${q.plain ? '#c0504d' : v.c || flesh(v.i)}"></i>${esc(cap(e[0]))}</summary><dl><dt>Origin</dt><dd>${esc(e[1][0])}</dd><dt>Insertion</dt><dd>${esc(e[1][1])}</dd><dt>Nerve</dt><dd>${esc(e[1][2])}</dd><dt>Action</dt><dd>${esc(e[1][3])}</dd></dl></details>`); } }
  const tb = (q.tb || []).map(x => `<table><thead><tr>${x[0].map(c => `<th>${rich(c)}</th>`).join('')}</tr></thead><tbody>${x.slice(1).map(r => `<tr>${r.map(c => `<td>${rich(c)}</td>`).join('')}</tr>`).join('')}</tbody></table>`).join('');
  const lk = (f) => (q.lk || []).filter(f).map(x => `<button data-link="${esc(x[1])}|${esc(x[2])}">${esc(x[0])}</button>`).join('');
  el.innerHTML = `<h2>${esc(q.t)}</h2>${lk(x => x[1] === 'model') ? `<div class="lk">${lk(x => x[1] === 'model')}</div>` : ''}${(q.n || []).length ? `<ul>${q.n.map(x => `<li>${rich(x)}</li>`).join('')}</ul>` : ''}${tb}${ms.join('')}${(q.cl || []).length ? `<div class="cl"><b>Clinical</b><ul>${q.cl.map(x => `<li>${rich(x)}</li>`).join('')}</ul></div>` : ''}${q.T ? '<p class="oi"><i style="background:#e0483e"></i>Origin <i style="background:#3b78e0"></i>Insertion</p>' : ''}<div class="lk">${lk(x => x[1] !== 'model')}</div>`;
  el.scrollTop = 0;
}
