// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* The start page: eight regions, each with its bones, muscles, organs, enlarged models, lectures and questions in one place (#home, #home=<region>). */
import { t, dn, tb } from './i18n.js?v=ui133';
import { json } from './net.js?v=ui133';
import { PLATES } from './attach.js?v=ui133';
// region: name, lectures, bones, groups of muscles (bodymap.js), organs (bodymap.js), enlarged models of muscles, other models, sets of questions, regions of cases, pictures in 3D [scene, region, direction]
const V = (r, d, ...k) => k.map((x) => [x, r, d]);
const R = {
  upper_limb: { les: ['ul'], bone: ['upper_extremity'], mus: 'delt cuff pec lat bic tri ffl fex', mm: 'palm', mod: 'shoulder elbow wrist finger carpm carpl scj axilla brplex armreg cubital forant forpost palm', qb: ['upper_limb', 'joints'], v: V('rarm', 'front', 'skeleton', 'muscles', 'attach', 'joints', 'vessels', 'nerves') },
  lower_limb: { les: ['ll'], bone: ['lower_extremity'], mus: 'hfl qua add ham glu shi cal', mm: 'sole', mod: 'hip knee ankle tarsm tarsl femtri thighpost poplit gluteal legant legpost sole lsplex', qb: ['lower_limb', 'joints'], v: V('rleg', 'front', 'skeleton', 'muscles', 'attach', 'joints', 'vessels', 'nerves') },
  thorax: { les: ['thx', 'cvs'], bone: ['thorax'], mus: 'pec', mm: 'chestwall diaph', org: 'heart lung aorta diaph oeso', mod: 'heart lung brtree mediast breast milk', qb: ['thorax', 'cardio', 'resp'], cs: ['thorax', 'cardio'], v: V('thorax', 'front', 'skeleton', 'muscles', 'inside', 'vessels', 'resp', 'nerves') },
  abdomen: { les: ['abd'], bone: [], more: ['l3', 't12', 'rib6', 'hip'], mus: 'abd', mm: 'abdwall diaph lumbar', org: 'stomach liver gall panc spleen kidney adrenal small colon appx', mod: 'inguinal coeliac liver livseg biliary pancr gut colon kidney nephron retrop', qb: ['abdomen', 'digestive'], v: V('abdomen', 'front', 'inside', 'dig', 'uro', 'vessels', 'muscles', 'endo') },
  pelvis: { les: ['pel'], bone: [], more: ['hip', 'sacrum', 'l3', 'femur'], mus: 'glu', mm: 'pelfloor gluteal', org: 'bladder uterus testis', mod: 'fpelv vsec mpelvis pelvlig testis femorg femhd vulhd clit uano gano vano placent', qb: ['pelvis', 'urogenital'], v: [...V('pelvis', 'front', 'skeleton', 'joints', 'uro'), ['repro', '', ''], ...V('pelvis', 'front', 'vessels', 'nerves')] },
  head: { les: ['hn'], bone: ['head'], more: ['atlas', 'axis', 'c4', 'c7'], mus: 'neck', mm: 'face mastic tongue pharynx', org: 'eye tonsil saliv larynx thyroid', mod: 'skfor dursin mouth tooth nose orbit eye earreal ear snail cochlea larynx thyroid necktri tmj cnbase iamf cavsin cvj lymph', qb: ['head', 'neck'], v: [...V('head', 'right', 'skeleton', 'muscles'), ...V('head', 'front', 'vessels', 'nerves', 'resp', 'lymph')] },
  back: { les: ['bk'], bone: ['back'], mus: 'trap lat ere', mm: 'backm subocc lumbar', mod: 'disc vlig vtype cvj lumbar backm subocc', qb: ['back'], v: V('thorax', 'back', 'skeleton', 'muscles', 'attach', 'joints', 'nerves') },
  neuro: { les: ['neu'], bone: [], more: ['occipital', 'sphenoid', 'temporal'], org: 'brain cord', mod: 'cbreal stnew dursin skfor cbsec sthd basal willis cavsin cnbase brplex lsplex', qb: ['neuro'], pic: 1, v: [['brain', '', ''], ...V('whole', 'back', 'nerves')] },
};
const KEY = 'atlas.start', ORDER = ['upper_limb', 'lower_limb', 'thorax', 'abdomen', 'pelvis', 'head', 'back', 'neuro'];
const GN = { delt: 'Deltoid', cuff: 'Rotator cuff', pec: 'Chest', lat: 'Latissimus dorsi and teres major', bic: 'Front of the arm', tri: 'Back of the arm', ffl: 'Front of the forearm', fex: 'Back of the forearm', hfl: 'Flexors of the hip', qua: 'Front of the thigh', add: 'Inner thigh', ham: 'Back of the thigh', glu: 'Buttock', shi: 'Front and side of the leg', cal: 'Calf', abd: 'Abdominal wall', neck: 'Neck, front and side', trap: 'Upper back', ere: 'Deep muscles of the back', heart: 'Heart', lung: 'Lungs', aorta: 'Aorta and its branches', diaph: 'Diaphragm', oeso: 'Oesophagus', stomach: 'Stomach', liver: 'Liver', gall: 'Gallbladder and bile ducts', panc: 'Pancreas', spleen: 'Spleen', kidney: 'Kidneys and ureters', adrenal: 'Suprarenal glands', small: 'Small intestine', colon: 'Large intestine', appx: 'Appendix', bladder: 'Urinary bladder', uterus: 'Uterus and ovaries', testis: 'Testis and prostate', eye: 'Eye', tonsil: 'Tonsils and pharynx', saliv: 'Salivary glands', larynx: 'Larynx and trachea', thyroid: 'Thyroid gland', brain: 'Brain', cord: 'Spinal cord and roots' };
const name = (k) => t(k === 'head' ? 'r_head' : 'qs_' + k);
let C = null, el = null, at = '', D = null;
export const init = (c) => { C = c; };
export const isOpen = () => !!el && !el.hidden;
export const wanted = () => { try { return localStorage.getItem(KEY) === '1'; } catch { return false; } };
const h = (tag, p, ...k) => { const e = document.createElement(tag); for (const [a, v] of Object.entries(p || {})) if (a === 'cls') e.className = v; else if (a.startsWith('on')) e[a] = v; else if (v != null) e.setAttribute(a, v); e.append(...k.flat().filter((x) => x != null)); return e; };
const svg = (d) => { const s = h('span', { cls: 'ic', 'aria-hidden': 'true' }); s.innerHTML = `<svg viewBox="0 0 24 24">${d}</svg>`; return s; };
const IC = { bone: '<path d="M7.500 4.500a2.300 2.300 0 0 0-3 3 2.300 2.300 0 0 0 2.500 2.300l7.200 7.200a2.300 2.300 0 0 0 2.300 2.500 2.300 2.300 0 0 0 3-3 2.300 2.300 0 0 0-2.500-2.300L9.800 7a2.300 2.300 0 0 0-2.300-2.500z"/>', mus: '<path d="M4 20C5 12 8 5 14 4c4 0 6 3 6 6-1 5-8 9-16 10zM8 16c2-4 5-7 9-8M11 16.500c3-2 5-4 6.500-6.500"/>', org: '<path d="M12 20s-7-4.300-7-9.600A3.900 3.900 0 0 1 12 8a3.900 3.900 0 0 1 7 2.400C19 15.700 12 20 12 20z"/>', mod: '<circle cx="10.500" cy="10.500" r="6.500"/><path d="m15.500 15.500 5 5M10.500 7.500v6M7.500 10.500h6"/>', les: '<path d="M4 5.500c3-1.300 5.500-1 8 .7 2.500-1.700 5-2 8-.7V18c-3-1.200-5.500-1-8 .7-2.500-1.700-5-1.900-8-.7zM12 6.200v12.500"/>', q: '<circle cx="12" cy="12" r="9"/><path d="M9.200 9.300a2.900 2.900 0 1 1 4.200 2.600c-.9.5-1.400 1-1.400 2M12 17.200v.1"/>', cube: '<path d="M12 3 20.500 7.500v9L12 21l-8.500-4.500v-9zM12 12v9M3.500 7.500 12 12l8.500-4.500"/>', brain: '<path d="M12 5.500C10.500 3 6.500 3.500 6 6.500 3.500 7 3 10 4.500 11.500 3 13.500 4 16.500 6.500 17c.8 2.700 4.300 3 5.500.8 1.200 2.200 4.700 1.900 5.500-.8 2.500-.5 3.500-3.500 2-5.500C21 10 20.500 7 18 6.500 17.500 3.500 13.500 3 12 5.500zM12 5.500v12.300"/>' };
const short = (n) => { const s = dn(n).replace(/\s*[(（][^()（）]*[)）]$/, '').replace(/^Right (.)/, (m, a) => a.toUpperCase()).replace(/ of right /, ' of '); return s; };
const run = (f) => Promise.resolve().then(f).catch(C.error);
const hash = (x) => { if (location.hash) location.hash = ''; location.hash = x; };
const away = (f) => () => { close(); run(f); };         // leaves the page for the 3D stage; pages that open above it (bones, models) lead back to it
const place = () => { if (el) el.style.setProperty('--hmT', document.querySelector('#top').offsetHeight + 'px'); };
const data = () => (D ??= json('data-les/regions.json?v=' + C.ver).catch((e) => { D = null; throw e; }));   // titles, counts and links in one small file (tools/regions.py)
function build() {
  el = h('section', { id: 'homeView', 'aria-label': t('hm_title') }); document.body.append(el); place(); addEventListener('resize', place);
  // the top bar stays in reach: whatever is opened from it replaces this page
  document.addEventListener('click', (e) => { if (!isOpen()) return; const b = e.target.closest?.('.top3d button, #topMenu button, #results li, #results button, #brandHome'); if (b && !b.classList.contains('mn') && b.id !== 'homeBtn') close(); }, true);
  addEventListener('hashchange', () => { if (isOpen() && /^#(lecture|guide|move|library|path|cubes|ospe|photo|section|tract|fig)\b/.test(location.hash)) close(); });
}
function front() {
  const sw = h('input', { type: 'checkbox', cls: 'sw', onchange: () => { try { localStorage.setItem(KEY, sw.checked ? '1' : '0'); } catch { /* storage closed */ } } }); sw.checked = wanted();
  el.replaceChildren(h('header', {}, h('div', {}, h('h2', {}, t('hm_title')), h('p', {}, t('hm_sub'))), h('label', { cls: 'tog' }, sw, h('span', {}, t('hm_show'))), h('button', { type: 'button', cls: 'gold', onclick: away(() => C.whole()) }, t('hm_all'))),
    h('div', { cls: 'hmG' }, ORDER.map((k) => h('button', { type: 'button', cls: 'hmC', 'data-r': k, onclick: () => open(k) }, h('img', { src: `data-les/img/rg_${k}.webp?v=${C.ver}`, alt: '', width: 600, height: 400 }), h('b', {}, name(k))))));
}
const sect = (ic, title, kids, cls = '') => h('section', { cls: 'hmS ' + cls }, h('h3', {}, svg(IC[ic]), title), kids);
const chip = (text, f, cls = '') => h('button', { type: 'button', cls: 'hmB ' + cls, onclick: f }, text);
async function region(k) {
  const r = R[k]; el.replaceChildren(h('header', {}, h('button', { type: 'button', cls: 'hmK', onclick: () => open('') }, h('i', {}, '‹'), t('hm_all_r')), h('h2', {}, name(k)), h('nav', {}, ORDER.filter((x) => x !== k).map((x) => chip(name(x), () => open(x))))), h('p', { cls: 'hmW' }, t('loading')));
  const { L, Q, C: CS, A } = await data(); if (at !== k || !isOpen()) return;
  const bones = PLATES.filter((p) => r.bone.includes(p[1]) || r.more?.includes(p[0])), B = bones.map(([id, , n]) => { const a = A[id]; return h('div', { cls: 'hmR' }, h('b', {}, short(n)), h('button', { type: 'button', title: t('bn_feat'), onclick: () => hash('plate=' + id) }, t('hm_f')), a ? h('button', { type: 'button', cls: 'm', title: t('bn_mus'), onclick: () => hash('attach=' + a) }, h('i', { cls: 'o' }), h('i', { cls: 'i' }), t('L_muscular')) : null); });
  const mods = (r.mod || '').split(' ').filter(Boolean), set = (s) => (s || '').split(' ').filter(Boolean), cs = CS.filter((c) => (r.cs || (k === 'head' ? ['head', 'neck'] : [k])).includes(c[1]));
  const mus = [...set(r.mus).map((g) => chip(tb(GN[g]), away(() => hash('guide=mus.' + g)))), ...set(r.mm).map((m) => chip(t('m_' + m), () => hash('model=' + m)))];
  const pics = r.pic ? [['p_brain', 'brain'], ['br_cbl', 'cbl'], ['br_stem', 'stem'], ['m_dursin', 'sinus'], ['m_skfor', 'foram'], ['br_tract', 'tract'], ['br_fig', 'figs']].map(([w, x]) => chip(t(w), /cbl|stem|sinus|foram/.test(x) ? () => C.more(x) : away(() => C.more(x)))) : null;
  el.querySelector('.hmW').replaceWith(h('div', { cls: 'hmP' },
    h('div', { cls: 'hmH' }, h('img', { src: `data-les/img/rg_${k}.webp?v=${C.ver}`, alt: '', width: 600, height: 400 }), h('h3', {}, svg(IC.cube), t('hm_3d')), h('div', { cls: 'hmV' }, r.v.map(([p, reg, d]) => chip(t('p_' + p), away(() => C.scene(p, reg, d)))))),
    pics ? sect('brain', t('p_brain'), h('div', { cls: 'hmL' }, pics)) : null,
    B.length ? sect('bone', t('L_skeletal'), h('div', { cls: 'hmT' }, B)) : null,
    mus.length ? sect('mus', t('L_muscular'), h('div', { cls: 'hmL' }, mus)) : null,
    r.org ? sect('org', t('p_organs'), h('div', { cls: 'hmL' }, set(r.org).map((g) => chip(tb(GN[g]), away(() => hash('guide=org.' + g)))))) : null,
    mods.length ? sect('mod', t('models'), h('div', { cls: 'hmL' }, mods.map((m) => chip(t('m_' + m), () => hash('model=' + m))))) : null,
    sect('les', t('lectures'), h('div', { cls: 'hmN' }, r.les.flatMap((m) => L[m].map((x, i) => h('button', { type: 'button', onclick: away(() => hash(`lecture=${m}.${i + 1}.1`)) }, h('i', {}, String(i + 1)), x))))),
    sect('q', t('mode_mcq'), h('div', { cls: 'hmL' }, r.qb.map((s) => chip(`${t('qs_' + s)} (${Q[s]})`, away(() => C.quiz(s)), 'gold')), chip(t('os_title'), away(() => hash('ospe'))))),
    cs.length ? sect('q', `${t('mode_case')} (${cs.length})`, h('div', { cls: 'hmN' }, cs.map((c, i) => h('button', { type: 'button', onclick: away(() => C.kase(c[0])) }, h('i', {}, String(i + 1)), c[2])))) : null));
}
export function open(k = '') {
  if (!el) build(); at = R[k] ? k : ''; el.hidden = false; document.body.classList.add('home'); place(); el.scrollTop = 0; if (at) run(() => region(at)); else front();
}
export const again = () => open(at);
export function close() { if (!el) return; el.hidden = true; document.body.classList.remove('home'); if (/^#home/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); }
export function langChanged() { if (isOpen()) open(at); }
