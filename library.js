// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Library: every named structure of the atlas in one list, with every place where it can be seen: 3D bodies, named points of the bones,
   real sections, dissection photographs, enlarged models and lectures. The list is put together here from the data of those parts. */
import { t, dn, tx, latinOf, lang } from './i18n.js?v=ui100';
import { MODELS } from './models3d.js?v=ui100';
import { FILMS } from './xray.js?v=ui100';
import { BONES } from './attach.js?v=ui100';
import { here, model, WEB } from './ext.js?v=ui100';
const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const q in a) if (q === 'cls') e.className = a[q]; else if (q.startsWith('on')) e[q] = a[q]; else if (a[q] != null) e.setAttribute(q, a[q]); e.append(...kids.filter((k) => k != null)); return e; };
let C, el = null, U = {}, L = null, wait = null, cur = null, list = [], shown = 0, F = { q: '', g: '', v: '' }, GAL = [], MUS = {}, back = [];
export function init(ctx) { C = ctx; }
const SIDE = /\s*\((left|right|half)\)|\b(left|right)\b\s*/gi;
export const bare = (n) => n.replace(/["“”]/g, '').replace(/ \([a-k]\)$/i, '').replace(SIDE, ' ').replace(/\s+/g, ' ').replace(/^ | $/g, '');
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
// one key for the same structure under slightly different names
const keyOf = (n) => bare(n).toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/\(.*?\)/g, ' ').replace(/oesoph/g, 'esoph').replace(/coeliac/g, 'celiac').replace(/caec/g, 'cec').replace(/haem/g, 'hem').replace(/peroneal/g, 'fibular').replace(/\bmuscles?\b|\bthe\b|\bbones?\b/g, ' ').replace(/\b(1st|2nd|3rd|4th|5th)\b/g, (x) => ({ '1st': 'first', '2nd': 'second', '3rd': 'third', '4th': 'fourth', '5th': 'fifth' }[x])).replace(/[^a-z0-9]+/g, ' ').replace(/\b(\w{4,})s\b/g, '$1').trim();
const GROUP = { skeletal: 'bones', connective: 'joints', joints_z: 'joints', muscular: 'muscles', muscular_z: 'muscles', attach_z: '', fascia_z: 'fascia', arterial: 'arteries', arterial_z: 'arteries', venous: 'veins', venous_z: 'veins', nervous: 'nerves', nerves_z: 'nerves', cord: 'brain', brain_hra: 'brain', neuro: 'brain', cardiac: 'heart', respiratory: 'resp', digestive: 'dig', urinary: 'uro', reproductive: 'uro', repro_s: 'uro', prostate_hra: 'uro', endocrine: 'endo', endocrine_z: 'endo', lymphatic: 'lymph', nodes_z: 'lymph', sensory: 'sense', organs_z: 'organs', integumentary: 'skin', variants_z: 'variants' };
// the page with the muscle attachments of a bone
const BN = [[/^(occipital|frontal|sphenoid|parietal|temporal|zygomatic|nasal) bone$|^(maxilla|skull)$/, 'skull'], [/^mandible$/, 'mandible'], [/^hyoid bone$/, 'hyoid'], [/^atlas$/, 'atlas'], [/^axis$/, 'axis'], [/(third|fourth|fifth|sixth|seventh) cervical vertebra/, 'cerv'], [/^\w+ thoracic vertebra$/, 'thor'], [/^\w+ lumbar vertebra$/, 'lumb'], [/^sacrum/, 'sacrum'], [/^(body of sternum|manubrium of sternum|xiphoid process|sternum)$/, 'sternum'], [/^\w+ rib$/, 'ribs'], [/^clavicle$/, 'clavicle'], [/^scapula$/, 'scapula'], [/^humerus$/, 'humerus'], [/^(radius|ulna)$/, 'forearm'], [/^(scaphoid|lunate|triquetral|pisiform|trapezium|trapezoid|capitate|hamate|\w+ metacarpal bone)$|phalanx.*(finger|thumb)/, 'hand'], [/^hip bone$/, 'hip'], [/^femur$/, 'femur'], [/^(tibia|fibula|patella)$/, 'leg'], [/^(calcaneus|talus|cuboid bone|navicular bone.*|\w+ cuneiform bone|\w+ metatarsal bone)$|phalanx.*toe/, 'foot']];
const boneOf = (n) => BN.find(([r]) => r.test(n.toLowerCase()))?.[1];
const groups = ['bones', 'marks', 'joints', 'muscles', 'fascia', 'arteries', 'veins', 'nerves', 'brain', 'heart', 'resp', 'dig', 'uro', 'endo', 'lymph', 'sense', 'organs', 'skin', 'micro', 'variants', 'photo'];
const colour = { bones: '#e6dcc6', marks: '#c9b27a', joints: '#bccfdc', muscles: '#c0504d', fascia: '#cfc4b2', arteries: '#e0463e', veins: '#4a6cc0', nerves: '#f2cf4a', brain: '#e8b3a8', heart: '#d9534f', resp: '#7fc4d8', dig: '#d99a5b', uro: '#c78fd0', endo: '#8d5fd0', lymph: '#58bb77', sense: '#4aa3e2', organs: '#d7a58c', skin: '#e3b9a6', micro: '#f0803c', variants: '#a9cb5f', photo: '#9aa3b2' };

async function data() {
  const V = (u) => C.net.json(`${u}?v=${C.ver}`), opt = (p) => p.catch(() => null);
  const [M, Fm, lm, lf, mus, gal, sm, sf] = await Promise.all([V('data/manifest.json'), V('data-female/manifest.json'), V('data-les/marks-male.json'), V('data-les/marks-female.json'), V('data-les/muscles.json'), opt(C.net.json('data-gal/index.json?v=g3')), opt(C.net.json('data-sec/m/index.json?v=s5')), opt(C.net.json('data-sec/f/index.json?v=s5'))]);
  MUS = mus; GAL = gal || []; const E = new Map();
  const put = (n, g) => { const k = keyOf(n); if (!k || k.length < 2) return null; let e = E.get(k); if (!e) E.set(k, e = { k, n: cap(bare(n)), g, m: [], f: [], marks: [], sec: {}, ph: [], mod: [] }); else if (e.g === 'photo' && g !== 'photo') { e.g = g; e.n = cap(bare(n)); } else if (e.g === 'micro' && g !== 'photo' && g !== 'micro') e.g = g; return e; };
  const skip = /^NV_y_|^NV_b|ghost|_mk|^NV_s/, body = (P, q) => { for (const p of P) { const g = GROUP[p.s]; if (!g || skip.test(p.id) || p.n.length > 90 || /→/.test(p.n)) continue; const e = put(p.n, g); if (e) e[q].push(p); } };
  body(M.parts, 'm'); body(Fm.parts, 'f');
  const pn = new Map([...M.parts, ...Fm.parts].map((p) => [p.id, p])), seen = new Set();
  for (const [A, s] of [[lm, 'm'], [lf, 'f']]) for (const x of A) { const b = pn.get(x.b); if (!b) continue; if (!/^skeletal/.test(b.s)) { const e = put(x.t, GROUP[b.s] || 'organs'); if (e) e.marks.push({ s, b, t: x.t }); continue; } const own = keyOf(b.n), on = cap(bare(b.n)), k = `${keyOf(x.t)}@${own}`; let e = E.get(k); if (!e) { E.set(k, e = { k, n: x.t, g: 'marks', of: on, ofk: own, m: [], f: [], marks: [], sec: {}, ph: [], mod: [] }); } e.marks.push({ s, b, t: x.t }); if (!seen.has(k)) { seen.add(k); const o = E.get(own); if (o) (o.pts ||= []).push(k); } }
  for (const [I, s] of [[sm, 'm'], [sf, 'f']]) if (I) for (const x of I.labels) if (x) { const e = put(x.n, 'organs'); if (e) (e.sec[s] ||= []).push({ n: x.n, r: x.r, P: I.planes }); }
  for (const id in MODELS) if (here(id) || model(id)) for (const p in MODELS[id].parts) { const q = MODELS[id].parts[p], e = put(q[0], 'micro'); if (e) { e.mod.push({ id, part: p }); e.d ||= q[2]; } }
  for (const id in FILMS) for (const p in FILMS[id].parts) { const q = FILMS[id].parts[p], k = keyOf(q[0]), e = E.get(k) || put(q[0], 'organs'); if (e) (e.xr ||= []).push(id); }
  const marksBy = new Map(); for (const e of E.values()) if (e.g === 'marks') { const k = keyOf(e.n); (marksBy.get(k) || marksBy.set(k, []).get(k)).push(e); }
  GAL.forEach((x, i) => { for (const l of x.l) { const n = l.replace(/\s*\([^)]*(?:cut|reflected|section|divid|open|contin|elevat|pointer|indicat|approx|remov|displac|retract|expos|seen|view)[^)]*\)/gi, '').replace(/^\((\w+)\)\s*/, '$1 '); if (n.length > 80 || !/[a-z]{3}/i.test(n)) continue; const k = keyOf(n), mk = marksBy.get(k), hits = E.has(k) ? [E.get(k)] : mk && mk.length < 4 ? mk : [put(n, 'photo')]; for (const e of hits) if (e && e.ph.at(-1) !== i) { e.ph.push(i); e.rg ||= x.r[0]; } } });
  L = [...E.values()]; for (const e of L) { e.s = [e.n, e.of || '', dn(e.n), e.m[0]?.a || '', latinOf(e.m[0]?.n || e.n) || ''].join(' ').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); e.c = (e.m.length ? 1 : 0) + (e.f.length ? 1 : 0) + e.marks.length + (e.sec.m ? 1 : 0) + (e.sec.f ? 1 : 0) + e.ph.length + e.mod.length + (e.xr?.length || 0); }
  L.byKey = new Map(L.map((e) => [e.k, e])); L.sort((a, b) => /^[a-z]/i.test(b.n) - /^[a-z]/i.test(a.n) || a.n.localeCompare(b.n, 'en', { numeric: true }));
}
const VIEWS = { d3: (e) => e.m.length || e.f.length || e.marks.length, sec: (e) => e.sec.m || e.sec.f, ph: (e) => e.ph.length, mod: (e) => e.mod.length, xr: (e) => e.xr };
const words = (s) => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').trim().split(/\s+/).filter(Boolean);
function filter() { const W = words(F.q); list = L.filter((e) => (!F.g || e.g === F.g) && (!F.v || VIEWS[F.v](e)) && W.every((w) => e.s.includes(w))); if (W.length) { const q = W.join(' '); list.sort((a, b) => (a.s.startsWith(q) ? 0 : 1) - (b.s.startsWith(q) ? 0 : 1) || b.c - a.c); } shown = 0; U.list.replaceChildren(); U.list.scrollTop = 0; U.n.textContent = t('lib_n', list.length.toLocaleString('en')); more(); }
function more() { for (const e of list.slice(shown, shown + 80)) U.list.append(h('button', { type: 'button', cls: e === cur ? 'on' : '', 'data-k': e.k, onclick: () => pick(e) }, h('i', { style: `background:${colour[e.g]}` }), h('span', {}, h('b', { dir: 'auto' }, dn(e.n)), h('small', { dir: 'auto' }, e.of ? dn(e.of) : t('lg_' + e.g))), h('em', {}, String(e.c)))); shown = Math.min(list.length, shown + 80); }
export async function open(q = '') {
  if (!el) build(); el.hidden = false; document.body.classList.add('lib'); history.replaceState(null, '', '#library' + (q ? '=' + encodeURIComponent(q) : ''));
  if (!L) { U.n.textContent = t('loading'); wait ||= data().catch((e) => { wait = null; throw e; }); await wait; }
  if (q) { const e = L.byKey.get(q) || L.byKey.get(keyOf(q)); F.q = ''; U.q.value = ''; filter(); if (e) return pick(e); U.q.value = F.q = q; el.classList.remove('one'); }
  filter(); if (!cur && list.length && innerWidth > 760) pick(L.byKey.get('scapula') || list[0], true); else U.q.focus({ preventScroll: true });
}
export function close() { if (!el) return; el.hidden = true; document.body.classList.remove('lib'); if (/^#library/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); }
export function langChanged() { if (!el) return; const was = !el.hidden; el.remove(); el = null; L = wait = null; if (was) open(cur?.k).catch(C.error); }
function build() {
  U.q = h('input', { type: 'search', placeholder: t('lib_search'), 'aria-label': t('lib_search'), autocomplete: 'off', spellcheck: 'false', oninput: () => { F.q = U.q.value; if (L) filter(); } });
  const sel = (key, opts, all) => h('select', { 'aria-label': all, onchange: (e) => { F[key] = e.target.value; if (L) filter(); } }, h('option', { value: '' }, all), ...opts.map(([v, n]) => h('option', { value: v }, n)));
  U.n = h('p', { cls: 'libN' }); U.list = h('div', { cls: 'libL', onscroll: () => { if (U.list.scrollTop + U.list.clientHeight > U.list.scrollHeight - 300 && shown < list.length) more(); } }); U.one = h('main', { cls: 'libO' });
  el = h('section', { id: 'libView', hidden: '' }, h('header', {}, h('h2', {}, t('lib_title')), h('span', { cls: 'sgap' }), h('button', { type: 'button', cls: 'libX', 'aria-label': t('close'), onclick: close }, '×')), h('div', { cls: 'libB' }, h('aside', {}, U.q, h('div', { cls: 'libF' }, sel('g', groups.map((g) => [g, t('lg_' + g)]), t('lib_allg')), sel('v', [['d3', '3D'], ['sec', t('sec')], ['ph', t('gal')], ['mod', t('models')], ['xr', t('xr_title')]], t('lib_allv'))), U.n, U.list), U.one)); document.body.append(el);
  addEventListener('keydown', (e) => { if (el && !el.hidden && e.key === 'Escape') { e.stopImmediatePropagation(); if (el.classList.contains('one')) el.classList.remove('one'); else close(); } }, true);
}
const chip = (txt, fn, sub) => h('button', { type: 'button', cls: 'libC', onclick: () => { close(); Promise.resolve(fn()).catch(C.error); } }, txt, sub ? h('small', {}, sub) : null);
const link = (e) => h('button', { type: 'button', cls: 'libR', onclick: () => pick(e) }, h('i', { style: `background:${colour[e.g]}` }), h('span', { dir: 'auto' }, dn(e.n)));
const planeKey = (I, x, pl) => { const r = x.r[pl]; if (!r) return null; const n = I[pl].n; return n[Math.round((r[0] + r[1]) / 2)]; };
function musFacts(e) { const n = e.n.toLowerCase(); for (const k of [n, n.replace(/^.*? (?:head|part|belly) of /, ''), n.replace(/^(first|second|third|fourth) /, '')]) if (MUS[k]) return MUS[k]; return null; }
function pick(e, quiet) {
  cur = e; el.classList.toggle('one', !quiet); for (const b of U.list.children) b.classList.toggle('on', b.dataset.k === e.k); if (!quiet) history.replaceState(null, '', '#library=' + encodeURIComponent(e.k));
  const sides = (P) => { const s = {}; for (const p of P) s[/\bleft\b/i.test(p.n) ? 'l' : /\bright\b/i.test(p.n) ? 'r' : 'x'] ||= p; return s; }, acts = [], sx = C.sex();
  for (const [q, s] of [['m', 'male'], ['f', 'female']]) { const S = sides(e[q]); for (const k of ['r', 'l', 'x']) if (S[k]) acts.push(chip(`3D · ${t(s)}`, () => s === sx ? C.show(C.parts().find((p) => p.id === S[k].id) || S[k]) : C.showBody(s, S[k].n), k === 'x' ? '' : t(k === 'r' ? 'right_side' : 'left_side'))); }
  { const did = new Set(); for (const m of e.marks) { const k = m.s + m.b.n; if (did.has(k)) continue; did.add(k); acts.push(chip(`3D · ${t(m.s === 'm' ? 'male' : 'female')}`, () => C.showBody(m.s === 'm' ? 'male' : 'female', m.b.n), dn(m.b.n))); } }
  for (const s of ['m', 'f']) if (e.sec[s]) for (const x of e.sec[s].slice(0, 2)) { const n = planeKey(x.P, x, 'a'); if (n) acts.push(chip(`${t('sec')} · ${t(s === 'm' ? 'male' : 'female')}`, () => C.section(`#section=${s}.a.${n}`), /\b(left|right)\b/i.test(x.n) ? t(/\bleft\b/i.test(x.n) ? 'left_side' : 'right_side') : '')); }
  for (const id of new Set(e.mod.map((m) => m.id))) acts.push(chip(`${model(id) ? t('histo') + ' ↗' : t('models')}`, () => C.stage('#model=' + id), t(MODELS[id].key)));
  const bone = boneOf(e.n); if (bone) acts.push(chip(t('at_title'), () => C.stage('#attach=' + bone), t(BONES[bone])));
  for (const id of new Set(e.xr || [])) acts.push(chip(WEB ? t('rad_nav') + ' ↗' : t('xr_title'), () => C.stage('#xray=' + id), t(FILMS[id].key)));
  const la = latinOf(e.m[0]?.n || e.n), fa = e.g === 'muscles' && musFacts(e), box = [], sec = (ti, n, ...k) => box.push(h('section', {}, h('h4', {}, ti, n ? h('small', {}, String(n)) : null), ...k));
  if (e.d) box.push(h('p', { cls: 'libD', dir: 'auto' }, tx(e.d)));
  if (fa) box.push(h('dl', {}, ...['m_origin', 'm_insertion', 'm_nerve', 'm_action'].flatMap((k, i) => [h('dt', {}, t(k)), h('dd', { dir: 'auto' }, fa[i])])));
  if (e.pts) sec(t('lg_marks'), e.pts.length, h('div', { cls: 'libW' }, ...e.pts.map((k) => L.byKey.get(k)).filter(Boolean).map(link)));
  if (e.ofk && L.byKey.get(e.ofk)) sec(t('lib_on'), 0, h('div', { cls: 'libW' }, link(L.byKey.get(e.ofk))));
  const les = h('div', { cls: 'libW' }), lesBox = h('section', { hidden: '' }, h('h4', {}, t('lectures')), les); box.push(lesBox); const p0 = e.m[0] || e.f[0] || e.marks[0]?.b;
  if (p0) C.topics(p0).then((T) => { if (cur !== e || !T.length) return; lesBox.hidden = false; les.replaceChildren(...T.map((x) => h('button', { type: 'button', cls: 'libR', onclick: () => { close(); C.lecture(x.m, x.l, x.i); } }, h('span', { dir: 'auto' }, x.t)))); }).catch(() => {});
  if (e.ph.length) { const grid = h('div', { cls: 'libP' }); let k = 0; const add = () => { for (const i of e.ph.slice(k, k + 12)) { const x = GAL[i], im = h('img', { loading: 'lazy', alt: '', src: `data-gal/img/${x.p || x.b}.webp?v=g3` }); grid.append(h('button', { type: 'button', onclick: () => { close(); C.photo(x.b).catch(C.error); } }, im, h('span', {}, x.u || x.t))); } k += 12; m.hidden = k >= e.ph.length; }, m = h('button', { type: 'button', cls: 'libM', onclick: () => add() }, t('lib_more')); sec(t('gal'), e.ph.length, grid, m); add(); }
  const root = e.n.toLowerCase().split(/\s+/).filter((w) => w.length > 4 && !/^(right|left|anterior|posterior|superior|inferior|medial|lateral|artery|branch|branches|nerve|muscle|ligament|articular|surface|first|second|third|fourth|fifth|middle|region|deep|superficial|common|external|internal|part|parts)$/.test(w)), rel = root.length ? L.filter((q) => q !== e && q.g !== 'photo' && q.g !== 'marks' && root.some((w) => q.n.toLowerCase().includes(w))).sort((a, b) => (b.g === e.g) - (a.g === e.g) || b.c - a.c).slice(0, 24) : [];
  if (rel.length) sec(t('lib_rel'), 0, h('div', { cls: 'libW' }, ...rel.map(link)));
  U.one.replaceChildren(...[h('button', { type: 'button', cls: 'libK', onclick: () => el.classList.remove('one') }, '‹ ' + t('lib_title')), h('p', { cls: 'libG' }, e.of ? `${t('lg_marks')} · ${dn(e.of)}` : t('lg_' + e.g)), h('h3', { dir: 'auto' }, dn(e.n)), dn(e.n) !== e.n ? h('p', { cls: 'libE', dir: 'ltr' }, e.n) : null, la && lang() !== 'la' ? h('p', { cls: 'libA', dir: 'ltr' }, la.replace(/ \((dextra?|sinistra?|dexter|sinister|dextrum|sinistrum)\)/, '')) : null, h('div', { cls: 'libS' }, ...acts), ...box].filter(Boolean)); U.one.scrollTop = 0;
}
