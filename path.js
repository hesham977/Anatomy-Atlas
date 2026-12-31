// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Learning path: units and short lessons on the 3D body, a quiz of the day and a one-minute round. Progress is kept in this browser only. */
import { t, dn } from './i18n.js?v=ui128';
const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const q in a) if (q === 'cls') e.className = a[q]; else if (q.startsWith('on')) e[q] = a[q]; else if (a[q] != null) e.setAttribute(q, a[q]); e.append(...kids.filter((k) => k != null)); return e; };
let C, el = null, U = {}, MARKS = null, UN = null, S = null;
export function init(ctx) { C = ctx; }
const cy = (p) => (p.b[1] + p.b[4]) / 2, cx = (p) => Math.abs(p.b[0] + p.b[3]) / 2;
const HAND = 'scaphoid|lunate|triquetr|pisiform|trapezi|trapezoid|capitate|hamate|metacarpal|phalanx.*(finger|thumb)', FOOT = 'talus|calcaneus|navicular|cuboid|cuneiform|metatarsal|phalanx.*toe', M = ['muscular', 'muscular_z'];
const arm = (p) => cx(p) > 0.13 && cy(p) > 0.7, thigh = (p) => cy(p) > 0.42 && cy(p) < 1.0 && cx(p) > 0.02, shin = (p) => cy(p) < 0.45, trunk = (p) => cy(p) > 0.85 && cy(p) < 1.45 && cx(p) < 0.14, headN = (p) => cy(p) > 1.4;
// s: section, a / b: the two halves of the title, y: layers, x: names wanted, w: place, no: names left out; bones: units on named points of these bones
const DEF = [
  { s: 1, a: 'L_skeletal', b: 'pa_major', y: ['skeletal'], x: '^(right )?(femur|tibia|fibula|humerus|radius|ulna|scapula|clavicle|hip bone|patella)$|^mandible|^body of sternum|^sacrum|^right first rib$|^atlas' },
  { s: 1, a: 'L_skeletal', b: 'gr_upper_extremity', y: ['skeletal'], x: '^right (clavicle|scapula|humerus|radius|ulna|' + HAND + ')|(finger|thumb|metacarpal|hamate|capitate|triquetr|pisiform).*right|right (thumb|\\w+ finger)' },
  { s: 1, a: 'L_skeletal', b: 'gr_lower_extremity', y: ['skeletal'], x: '^right (femur|tibia|fibula|patella|hip bone|' + FOOT + ')|(toe|metatarsal|navicular|cuboid|cuneiform).*right|right \\w+ toe' },
  { s: 1, a: 'L_skeletal', b: 'gr_thorax', y: ['skeletal'], x: 'right .* rib$|sternum|xiphoid|costal cartilage of right|thoracic vertebra' },
  { s: 1, a: 'L_skeletal', b: 'gr_back', y: ['skeletal'], x: 'vertebra$|^atlas|^axis|sacrum' },
  { s: 1, a: 'L_skeletal', b: 'gr_head', y: ['skeletal'], x: 'frontal bone|right (parietal|temporal|zygomatic|lacrimal|nasal|palatine) bone|occipital|sphenoid|ethmoid|right maxilla|mandible|vomer|right inferior nasal|hyoid' },
  { s: 2, a: 'L_muscular', b: 'gr_upper_extremity', y: M, w: arm }, { s: 2, a: 'L_muscular', b: 'pa_thigh', y: M, w: thigh, no: 'pubo|cavernos|perine|sphincter|abdom|oblique|coccyg|spong' }, { s: 2, a: 'L_muscular', b: 'pa_legfoot', y: M, w: shin },
  { s: 2, a: 'L_muscular', b: 'gr_thorax', y: M, w: trunk, no: 'papillary|gemell|obturator|gluteus min' }, { s: 2, a: 'L_muscular', b: 'gr_head', y: M, w: headN, no: 'trapezius|rotator' },
  { s: 3, a: 'pa_marks', b: 'mo_shoulder', bones: '^right (scapula|clavicle|humerus)$' }, { s: 3, a: 'pa_marks', b: 'mo_elbow', bones: '^right (ulna|radius|scaphoid|hamate|capitate|trapezium|trapezoid|lunate|triquetral|pisiform|.*metacarpal.*)$|phalanx of right .*finger' }, { s: 3, a: 'pa_marks', b: 'gr_pelvis', bones: '^right (hip bone|femur)$|^sacrum' }, { s: 3, a: 'pa_marks', b: 'pa_legfoot', bones: '^right (tibia|fibula|patella|talus|calcaneus|cuboid|.*cuneiform|.*metatarsal)|navicular bone of right|phalanx of right .*toe' }, { s: 3, a: 'pa_marks', b: 'gr_back', bones: 'vertebra|^atlas|^axis|sternum|rib$' }, { s: 3, a: 'pa_marks', b: 'gr_head', bones: 'frontal|parietal|temporal|occipital|sphenoid|ethmoid|maxilla|mandible|zygomatic|palatine|nasal|lacrimal|vomer|hyoid|molar' },
  { s: 3, a: 'p_joints', b: 'gr_upper_extremity', y: ['joints_z'], w: arm }, { s: 3, a: 'p_joints', b: 'gr_lower_extremity', y: ['joints_z', 'connective'], w: (p) => cy(p) < 0.95 && cx(p) > 0.02 },
  { s: 4, a: 'L_cardiac', b: 'gr_thorax', y: ['cardiac'], ghost: 0 }, { s: 4, a: 'L_arterial', b: 'gr_thorax', y: ['arterial'], w: (p) => cy(p) > 0.9 && cy(p) < 1.42 && cx(p) < 0.12 }, { s: 4, a: 'L_arterial', b: 'gr_upper_extremity', y: ['arterial'], w: arm }, { s: 4, a: 'L_arterial', b: 'gr_lower_extremity', y: ['arterial'], w: (p) => cy(p) < 0.9 && cx(p) > 0.03 }, { s: 4, a: 'L_arterial', b: 'gr_head', y: ['arterial'], w: headN },
  { s: 4, a: 'L_venous', b: 'p_overview', y: ['venous'], w: (p) => cy(p) < 1.6 }, { s: 4, a: 'L_nervous', b: 'gr_upper_extremity', y: ['nerves_z'], w: arm }, { s: 4, a: 'L_nervous', b: 'gr_lower_extremity', y: ['nerves_z'], w: (p) => cy(p) < 0.95 && cx(p) > 0.02 },
  { s: 5, a: 'L_brain_hra', b: 'gr_head', y: ['brain_hra'], ghost: 0 }, { s: 5, a: 'L_sensory', b: 'gr_head', y: ['sensory'], no: 'lash' }, { s: 5, a: 'p_organs', b: 'gr_abdomen', y: ['digestive', 'respiratory', 'urinary', 'endocrine', 'endocrine_z', 'organs_z'], w: (p) => cy(p) < 1.52 }, { s: 5, a: 'p_lymph', b: 'p_overview', y: ['nodes_z', 'lymphatic'] },
];
// names that cover other named points: no question about them, because two answers would be right
const WIDE = /^(Site of .*|Nutrient foramen of .*|Inion|Ilium|Ischium|Pubis|Tibial plateau|Condyle of humerus|Body of maxilla|Anterior surface of maxilla|Trochlea of phalanx of (hand|foot)|Costal notches|Maxillary hiatus|Articular surface of patella|Retromolar triangle|Linea terminalis|Crown of tooth|Superior facet of talus|Grooves for extensor tendons|Vertebral arch|Mandibular dental arch|Maxillary dental arch|Nuchal plane|Waist of scaphoid bone)$/;
const BAD = /\((a|b|c|d|e|f|g|h|i|j|k|sup|inf|frontal|upper lobe|lower lobe|middle lobe)\)$|ventricular wall|tributary|→|bursa|sheath/i, LEN = 6;
const mix = (seed) => () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let z = Math.imul(seed ^ seed >>> 15, 1 | seed); z = z + Math.imul(z ^ z >>> 7, 61 | z) ^ z; return ((z ^ z >>> 14) >>> 0) / 4294967296; };
const deal = (L, r = Math.random) => { L = L.slice(); for (let i = L.length - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [L[i], L[j]] = [L[j], L[i]]; } return L; };
async function units() {
  await C.male(); if (UN) return UN; MARKS ||= await C.net.json(`data-les/marks-male.json?v=${C.ver}`); const P = C.parts(), size = (p) => Math.hypot(p.b[3] - p.b[0], p.b[4] - p.b[1], p.b[5] - p.b[2]), by = new Map(P.map((p) => [p.id, p]));
  UN = DEF.map((d, i) => {
    let items;
    if (d.bones) { const re = new RegExp(d.bones, 'i'), seen = new Set(); items = MARKS.filter((m) => { if (m.j === 1) return false; const b = by.get(m.b), k = b && m.t + b.n; if (!b || !re.test(b.n) || seen.has(k) || m.t.length > 60 || WIDE.test(m.t)) return false; seen.add(k); return true; }).map((m) => ({ mark: m, p: by.get(m.b), n: m.t })); }
    else { const x = d.x && new RegExp(d.x, 'i'), no = d.no && new RegExp(d.no, 'i'), seen = new Set(); items = P.filter((p) => { if (!d.y.includes(p.s) || /\bleft\b/i.test(p.n) || BAD.test(p.n) || p.n.length > 60 || size(p) < 0.012 || (x && !x.test(p.n)) || (no && no.test(p.n)) || (d.w && !d.w(p)) || seen.has(p.n.toLowerCase())) return false; seen.add(p.n.toLowerCase()); return true; }).sort((a, b) => size(b) - size(a)).map((p) => ({ p, n: p.n })); }
    const les = []; for (let k = 0; k < items.length; k += LEN) les.push(items.slice(k, k + LEN)); if (les.length > 1 && les.at(-1).length < 3) les.at(-2).push(...les.pop()); return { ...d, id: 'u' + i, i, items, les };
  }).filter((u) => u.items.length >= 4); return UN;
}
const title = (u) => `${t(u.a)} · ${t(u.b)}`, today = () => { const d = new Date(); return `${d.getFullYear()}-${d.getMonth() + 1}-${d.getDate()}`; };
function load() { if (S) return S; try { S = JSON.parse(localStorage.getItem('atlas.path')); } catch { /* storage closed */ } return S = { xp: 0, done: {}, day: '', dayXp: 0, streak: 0, daily: '', best: 0, ...(S || {}) }; }
function save() { try { localStorage.setItem('atlas.path', JSON.stringify(S)); } catch { /* storage closed */ } }
function gain(x) { load(); const d = today(); if (S.day !== d) { const y = new Date(Date.now() - 864e5); S.streak = S.day === `${y.getFullYear()}-${y.getMonth() + 1}-${y.getDate()}` ? S.streak + 1 : 1; S.day = d; S.dayXp = 0; } S.xp += x; S.dayXp += x; save(); }
const level = () => 1 + Math.floor(Math.sqrt(load().xp / 60)), need = (l) => 60 * (l - 1) ** 2;

export async function open() { if (!el) build(); el.hidden = false; document.body.classList.add('lib'); history.replaceState(null, '', '#path'); U.main.replaceChildren(h('p', { cls: 'libN' }, t('loading'))); await units(); paint(); }
export function close() { if (!el) return; el.hidden = true; document.body.classList.remove('lib'); if (/^#path/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); }
export function langChanged() { if (!el) return; const was = !el.hidden; el.remove(); el = null; if (was) open().catch(C.error); }
function build() { U.main = h('main', { cls: 'paM' }); el = h('section', { id: 'pathView', hidden: '' }, h('header', {}, h('h2', {}, t('pa_title')), h('span', { cls: 'sgap' }), h('button', { type: 'button', cls: 'libX', 'aria-label': t('close'), onclick: close }, '×')), U.main); document.body.append(el); addEventListener('keydown', (e) => { if (el && !el.hidden && e.key === 'Escape') { e.stopImmediatePropagation(); close(); } }, true); }
function paint() {
  load(); const lv = level(), a = need(lv), b = need(lv + 1), goal = 100, dayXp = S.day === today() ? S.dayXp : 0, tot = UN.reduce((s, u) => s + u.les.length, 0), got = Object.values(S.done).reduce((s, d) => s + Object.keys(d).length, 0);
  const next = UN.find((u) => u.les.some((_, i) => !S.done[u.id]?.[i])) || UN[0], ni = Math.max(0, next.les.findIndex((_, i) => !S.done[next.id]?.[i])), d = daily();
  const bar = (v) => h('i', { cls: 'paBar' }, h('u', { style: `width:${Math.min(100, Math.round(v * 100))}%` }));
  U.main.replaceChildren(h('div', { cls: 'paTop' },
    h('div', { cls: 'paBox' }, h('small', {}, t('pa_level', lv)), h('b', {}, `${S.xp} XP`), bar((S.xp - a) / (b - a)), h('small', {}, t('pa_streak', S.day === today() || S.streak ? S.streak : 0))),
    h('div', { cls: 'paBox' }, h('small', {}, t('pa_goal')), h('b', {}, `${dayXp} / ${goal} XP`), bar(dayXp / goal), h('small', {}, `${got} / ${tot} ${t('pa_lessons')}`)),
    h('button', { type: 'button', cls: 'paBox go', onclick: () => run(next, ni) }, h('small', {}, t('pa_next')), h('b', {}, title(next)), h('small', {}, `${t('pa_lesson')} ${ni + 1} / ${next.les.length}`)),
    h('button', { type: 'button', cls: 'paBox', onclick: () => play(d.items, d.u, (sc, n) => { if (S.daily !== today()) { S.daily = today(); gain(sc * 10 + 20); } else gain(sc * 2); }) }, h('small', {}, t('pa_daily')), h('b', {}, title(d.u)), h('small', {}, S.daily === today() ? '✓ ' + t('pa_done') : `${d.items.length} ${t('pa_items')}`)),
    h('button', { type: 'button', cls: 'paBox', onclick: () => { const u = UN[Math.floor(Math.random() * 11)]; play(deal(u.items).slice(0, 40), u, (sc) => { S.best = Math.max(S.best, sc); gain(sc * 8); }, 60); } }, h('small', {}, t('pa_timed')), h('b', {}, '60 s'), h('small', {}, `${t('pa_best')}: ${S.best}`))),
    ...[1, 2, 3, 4, 5].map((s) => h('section', { cls: 'paS' }, h('h3', {}, h('i', {}, s), t('pa_s' + s)), h('div', { cls: 'paU' }, ...UN.filter((u) => u.s === s).map((u) => h('article', {}, h('h4', {}, title(u)), h('small', {}, `${u.items.length} ${t('pa_items')}`), h('div', { cls: 'paL' }, ...u.les.map((L, i) => { const v = S.done[u.id]?.[i]; return h('button', { type: 'button', cls: v === undefined ? '' : v >= 1 ? 'full' : 'part', title: L.map((x) => dn(x.n)).join(', '), onclick: () => run(u, i) }, v >= 1 ? '★' : String(i + 1)); }))))))), h('p', { cls: 'libN' }, t('pa_note')));
}
function daily() { const d = new Date(), r = mix(d.getFullYear() * 400 + d.getMonth() * 32 + d.getDate()), P = UN.filter((u) => u.items.length >= 8), u = P[Math.floor(r() * P.length)]; return { u, items: deal(u.items.slice(0, 60), r).slice(0, 8) }; }
function run(u, i) { return play(u.les[i], u, (sc, n) => { const D = (S.done[u.id] ||= {}), old = D[i] || 0, v = sc / n; gain((v > old ? sc * 10 : sc * 2) + (v === 1 && old < 1 ? 20 : 0)); if (v >= 0.6) D[i] = Math.max(old, v); save(); }, 0, i); }
function play(items, u, after, seconds = 0, i = -1) {
  close(); C.run({ title: title(u) + (i >= 0 ? ` · ${i + 1}` : ''), items: seconds ? items : deal(items), pool: u.items, layers: u.bones ? ['skeletal'] : u.y, ghost: u.ghost ?? 1, seconds, end: (sc, n) => { load(); after(sc, n); }, back: () => open(), next: i >= 0 && u.les[i + 1] ? () => run(u, i + 1) : null, again: () => play(items, u, after, seconds, i) }).catch(C.error);
}
