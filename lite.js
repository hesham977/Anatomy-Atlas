/* Light version of the atlas: lecture notes, questions without pictures and clinical cases, kept in the browser by sw.js.
   Texts: data-les/lite.json, built by tools/build_lite.py. The review list is shared with the atlas. (c) Prof. Hesham N. Mustafa */
import { graded, due } from './shared/review.js';
const SHOP = 'https://heshamfire6.gumroad.com/l/lutry';
const $ = (s) => document.querySelector(s), main = $('#main');
const store = (k, v) => { try { return v === undefined ? localStorage.getItem(k) : localStorage.setItem(k, v); } catch { return null; } };
let ar = (store('atlas.lang') || navigator.language || 'en').slice(0, 2).toLowerCase() === 'ar', D = null, install = null;
const L = (e, a) => (ar ? a : e);
const AR = { ul: 'الطرف العلوي', ll: 'الطرف السفلي', bk: 'الظهر والعمود الفقري', cvs: 'الجهاز القلبي الوعائي', thx: 'الصدر', abd: 'البطن', pel: 'الحوض والعجان', gen: 'التشريح العام', hn: 'الرأس والعنق', neu: 'التشريح العصبي' };
const SET = { upper_limb: ['Upper limb', 'الطرف العلوي'], lower_limb: ['Lower limb', 'الطرف السفلي'], thorax: ['Thorax', 'الصدر'], abdomen: ['Abdomen', 'البطن'], pelvis: ['Pelvis and perineum', 'الحوض والعجان'], back: ['Back', 'الظهر'], head: ['Head', 'الرأس'], neck: ['Neck', 'العنق'], neuro: ['Neuroanatomy', 'التشريح العصبي'], cardio: ['Cardiovascular system', 'الجهاز القلبي الوعائي'], resp: ['Respiratory system', 'الجهاز التنفسي'], digestive: ['Digestive system', 'الجهاز الهضمي'], urogenital: ['Urogenital system', 'الجهاز البولي التناسلي'], joints: ['Joints', 'المفاصل'] };
const setName = (s) => SET[s]?.[ar ? 1 : 0] || s;
function h(tag, p = {}, ...kids) {
  const e = document.createElement(tag);
  for (const [k, v] of Object.entries(p)) if (v != null && v !== false) { if (k.startsWith('on')) e.addEventListener(k.slice(2), v); else if (k === 'value' || k === 'checked') e[k] = v; else e.setAttribute(k, v === true ? '' : v); }
  e.append(...kids.flat().filter((x) => x != null && x !== false)); return e;
}
const rich = (s) => String(s).split(/\*\*(.+?)\*\*/).map((x, i) => (i % 2 ? h('b', {}, x) : x));
const plain = (s) => String(s).replace(/\*\*/g, '');
const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
const EN = { dir: 'ltr', lang: 'en' };      // the texts are in English, also when the buttons are Arabic
const show = (...x) => { main.replaceChildren(...x.flat().filter(Boolean)); scrollTo(0, 0); };

/* ---------- lectures */
let find = '';
function lectures() {
  const list = h('div'), go = (x, i) => h('a', { href: `#l=${x.id}${i == null ? '' : '.' + (i + 1)}` }, i == null ? x.t : [plain(x.T[i].t), h('small', {}, x.t)]);
  const fill = () => {
    const w = find.trim().toLowerCase().split(/\s+/).filter(Boolean);
    if (w.length) {
      const hit = []; for (const x of D.L) x.T.forEach((q, i) => { const a = `${x.t} ${q.t}`.toLowerCase(), b = `${a} ${JSON.stringify([q.n, q.tb, q.cl])}`.toLowerCase(); if (w.every((k) => b.includes(k))) hit.push([w.every((k) => a.includes(k)) ? 0 : 1, x, i]); });
      hit.sort((a, b) => a[0] - b[0]);
      list.replaceChildren(h('p', { class: 'sub' }, L(`${hit.length} topics found`, `عدد الموضوعات: ${hit.length}`)), h('ul', { class: 'ls', ...EN }, hit.slice(0, 80).map(([, x, i]) => h('li', {}, go(x, i))))); return;
    }
    const G = new Map(); for (const x of D.L) (G.get(x.m) || G.set(x.m, []).get(x.m)).push(x);
    list.replaceChildren(...[...G].map(([m, X]) => h('details', { ontoggle: (e) => store('atlas.lite.' + m, e.target.open ? '1' : ''), open: store('atlas.lite.' + m) === '1' }, h('summary', {}, L(X[0].g, AR[m]), ' ', h('span', {}, `(${X.length})`)), h('ol', { class: 'ls', ...EN }, X.map((x) => h('li', {}, go(x)))))));
  };
  const box = h('input', { type: 'search', value: find, placeholder: L('Search all lectures', 'ابحث بالإنجليزية في كل المحاضرات'), 'aria-label': L('Search all lectures', 'ابحث في كل المحاضرات'), oninput: (e) => { find = e.target.value; fill(); } });
  fill(); show(h('h1', {}, L('Lectures', 'المحاضرات')), h('p', { class: 'sub' }, L(`${D.L.length} lectures, ${D.L.reduce((n, x) => n + x.T.length, 0)} topics`, `${D.L.length} محاضرة، ${D.L.reduce((n, x) => n + x.T.length, 0)} موضوعًا (النص بالإنجليزية)`)), box, list);
}
const table = (t) => h('div', { class: 'tw' }, h('table', {}, h('thead', {}, h('tr', {}, t[0].map((c) => h('th', {}, rich(c))))), h('tbody', {}, t.slice(1).map((r) => h('tr', {}, r.map((c) => h('td', {}, rich(c))))))));
function lecture(id, n) {
  const i = D.L.findIndex((x) => x.id === id), x = D.L[i]; if (!x) return lectures();
  const near = (k, a) => (D.L[k] ? h('a', { class: 'line', href: '#l=' + D.L[k].id }, a[0], D.L[k].t, a[1]) : h('span'));
  show(h('article', EN, h('h1', {}, x.t), h('p', { class: 'sub' }, `${x.g} · ${x.T.length} topics`),
    h('ol', { class: 'toc' }, x.T.map((q, k) => h('li', {}, h('a', { href: `#l=${id}.${k + 1}` }, plain(q.t))))),
    x.T.map((q, k) => h('section', { id: 't' + (k + 1) }, h('h2', {}, rich(q.t)), q.n && h('ul', {}, q.n.map((s) => h('li', {}, rich(s)))), q.tb && (Array.isArray(q.tb[0][0]) ? q.tb : [q.tb]).map(table),
      q.cl && h('div', { class: 'cl' }, h('b', {}, 'Clinical'), h('ul', {}, q.cl.map((s) => h('li', {}, rich(s))))), h('a', { class: 'web', href: `./#lecture=${id}.${k + 1}`, hidden: !navigator.onLine }, 'Open in 3D'))),
    h('div', { class: 'row' }, near(i - 1, ['‹ ', '']), near(i + 1, ['', ' ›']))));
  if (n) $('#t' + n)?.scrollIntoView();
}

/* ---------- questions */
let R = null, picked = null;      // the running round; the chosen regions
function setup() {
  R = null; const ids = [...new Set(D.Q.map((q) => q.s))]; picked ||= new Set([ids[0]]);
  const len = h('select', { id: 'len' }, [10, 20, 50].map((n) => h('option', { value: n }, n))), byId = new Map(D.Q.map((q) => [q.id, q])), back = due().map((k) => byId.get(k)).filter(Boolean);
  const all = h('button', { type: 'button', class: 'line', onclick: () => { const on = picked.size < ids.length; picked = new Set(on ? ids : []); setup(); } }, picked.size < ids.length ? L('Choose all', 'اختيار الكل') : L('Clear', 'إلغاء الكل'));
  const go = h('button', { type: 'button', class: 'go', disabled: !picked.size, onclick: () => start(shuffle(D.Q.filter((q) => picked.has(q.s))).slice(0, +len.value)) }, L('Start', 'ابدأ'));
  show(h('h1', {}, L('Questions', 'الأسئلة')), h('p', { class: 'sub' }, L(`${D.Q.length} questions with explanations; those with pictures are in the full atlas`, `${D.Q.length} سؤالًا مع الشرح؛ أسئلة الصور موجودة في الأطلس الكامل`)),
    back.length > 0 && h('button', { type: 'button', class: 'go', onclick: () => start(back.slice(0, 30)) }, L(`Review due today (${back.length})`, `مراجعة اليوم (${back.length})`)),
    h('fieldset', { class: 'sets' }, ids.map((s) => h('label', {}, h('input', { type: 'checkbox', checked: picked.has(s), onchange: (e) => { e.target.checked ? picked.add(s) : picked.delete(s); go.disabled = !picked.size; } }), `${setName(s)} (${D.Q.filter((q) => q.s === s).length})`))),
    h('div', { class: 'row' }, all, h('label', {}, L('Number: ', 'العدد: '), len), go));
}
function start(list, kase = null) { R = { list, kase, i: 0, ok: 0, miss: [], order: null, pick: null }; ask(); }
function ask() {
  const q = R.list[R.i]; if (!q) return end();
  R.order ||= shuffle(q.o.map((_, k) => k)); const done = R.pick != null, ok = R.pick === q.a;
  show(h('div', { class: 'card' }, h('p', { class: 'sub' }, L(`Question ${R.i + 1} of ${R.list.length} · right: ${R.ok}`, `سؤال ${R.i + 1} من ${R.list.length} · الصحيح: ${R.ok}`)),
    R.kase && h('div', { class: 'case', ...EN }, h('b', {}, R.kase.t), h('br'), R.kase.x), h('p', { class: 'stem', id: 'stem', ...EN }, q.q),
    h('div', { ...EN, role: 'group', 'aria-labelledby': 'stem' }, R.order.map((k) => h('button', { type: 'button', class: 'op' + (done && k === q.a ? ' ok' : done && k === R.pick ? ' bad' : ''), disabled: done, onclick: () => { R.pick = k; const good = k === q.a; graded(R.kase ? null : q.id, R.kase?.r || q.s, good); if (good) R.ok++; else R.miss.push(q); const y = scrollY; ask(); scrollTo(0, y); $('#fb').scrollIntoView({ block: 'nearest' }); $('#nx').focus({ preventScroll: true }); } }, done && k === q.a ? '✓ ' : done && k === R.pick ? '✗ ' : '', q.o[k]))),
    done && h('div', { id: 'fb', role: 'status' }, h('b', { class: ok ? 'ok' : 'bad' }, ok ? L('Correct', 'إجابة صحيحة') : L('Not correct', 'إجابة غير صحيحة')), h('p', EN, q.e),
      q.w && h('details', {}, h('summary', {}, L('Why not the others?', 'لماذا ليست الخيارات الأخرى؟')), h('ul', EN, R.order.filter((k) => k !== q.a).map((k) => h('li', {}, h('b', {}, q.o[k]), ' ', q.w[k]))))),
    h('div', { class: 'row' }, h('button', { type: 'button', class: 'line', onclick: end }, L('End', 'إنهاء')), done && h('button', { type: 'button', class: 'go', id: 'nx', onclick: () => { R.i++; R.order = R.pick = null; ask(); } }, R.i + 1 < R.list.length ? L('Next', 'التالي') : L('Result', 'النتيجة')))));
}
function end() {
  const { kase: c, miss, ok } = R, n = R.i + (R.pick != null ? 1 : 0);
  show(h('div', { class: 'card' }, h('h1', {}, L(`${ok} right of ${Math.min(n, R.list.length)}`, `${ok} إجابة صحيحة من ${Math.min(n, R.list.length)}`)), c && h('div', { class: 'cl', ...EN }, h('b', {}, 'Key points'), h('p', {}, c.k)),
    miss.length > 0 && [h('h2', {}, L('To review', 'للمراجعة')), h('ul', EN, miss.map((q) => h('li', {}, q.q, h('br'), h('b', { class: 'ok' }, q.o[q.a]))))],
    h('div', { class: 'row' }, h('button', { type: 'button', class: 'line', onclick: () => { if (c) location.hash = 'c'; else setup(); } }, c ? L('All cases', 'كل الحالات') : L('New round', 'جولة جديدة')), miss.length > 0 && !c && h('button', { type: 'button', class: 'go', onclick: () => start(shuffle(miss.slice())) }, L('Repeat the missed', 'أعد ما أخطأت فيه')))));
}

/* ---------- cases */
function cases() {
  const G = new Map(); for (const c of D.C) (G.get(c.r) || G.set(c.r, []).get(c.r)).push(c);
  show(h('h1', {}, L('Clinical cases', 'الحالات السريرية')), h('p', { class: 'sub' }, L(`${D.C.length} cases`, `${D.C.length} حالة (النص بالإنجليزية)`)), [...G].map(([r, X]) => h('details', {}, h('summary', {}, setName(r), ' ', h('span', {}, `(${X.length})`)), h('ul', { class: 'ls', ...EN }, X.map((c) => h('li', {}, h('a', { href: '#c=' + c.id }, c.t)))))));
}

/* ---------- frame */
async function state() {
  const p = $('#state'), off = !navigator.onLine; let kept = false; try { kept = !!(await caches.match('data-les/lite.json')); } catch { /* not available */ }
  for (const a of document.querySelectorAll('.web')) a.hidden = off;
  p.hidden = !off && !kept; p.classList.toggle('off', off);
  const win = h('a', { href: SHOP, target: '_blank', rel: 'noopener' }, L('3D models without internet are available in the Windows version.', 'النماذج ثلاثية الأبعاد دون إنترنت متاحة في نسخة Windows.'));
  const app = matchMedia('(display-mode: standalone)').matches || navigator.standalone;
  p.replaceChildren(...(off ? [L('No internet connection. ', 'لا يوجد اتصال بالإنترنت. '), win] : [L('Saved on this device: opens without internet. ', 'محفوظة على هذا الجهاز وتفتح دون إنترنت. '),
    ...(app ? [] : install ? [h('button', { type: 'button', class: 'line', onclick: async () => { const i = install; install = null; await i.prompt(); state(); } }, L('Add to the home screen', 'أضفها إلى الشاشة الرئيسية'))] : /iPhone|iPad/.test(navigator.userAgent) ? [L('In Safari: Share, then Add to Home Screen.', 'في Safari: مشاركة، ثم إضافة إلى الشاشة الرئيسية.')] : [])]));
}
function route() {
  const k = location.hash.slice(1) || 'lec', l = /^l=([a-z]+\.\d+)(?:\.(\d+))?$/.exec(k), c = /^c=(\w+)$/.exec(k), tab = l ? 'lec' : c ? 'c' : ['lec', 'q', 'c'].includes(k) ? k : 'lec';
  for (const a of document.querySelectorAll('#tabs a')) { const on = a.dataset.t === tab; a.classList.toggle('on', on); if (on) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); }
  if (!D) return; if (l) return lecture(l[1], l[2]);
  const x = c && D.C.find((q) => q.id === c[1]); if (x) return start(x.Q, x);
  if (tab === 'q') setup(); else if (tab === 'c') cases(); else lectures();
}
function words() {
  const d = document.documentElement; d.lang = ar ? 'ar' : 'en'; d.dir = ar ? 'rtl' : 'ltr';
  $('#ttl').textContent = L('Anatomy Notes', 'ملخصات التشريح'); $('#lang').textContent = L('العربية', 'English'); $('#lang').lang = ar ? 'en' : 'ar';
  const T = { lec: L('Lectures', 'المحاضرات'), q: L('Questions', 'الأسئلة'), c: L('Cases', 'الحالات') }; for (const a of document.querySelectorAll('#tabs a')) a.textContent = T[a.dataset.t];
  $('#more').replaceChildren(h('a', { href: './' }, L('Full 3D atlas (needs internet)', 'الأطلس الكامل ثلاثي الأبعاد (يحتاج إنترنت)')), ' · ', h('a', { href: SHOP, target: '_blank', rel: 'noopener' }, L('3D without internet: Windows version', 'ثلاثي الأبعاد دون إنترنت: نسخة Windows')));
}
$('#lang').onclick = () => { ar = !ar; store('atlas.lang', ar ? 'ar' : 'en'); words(); state(); if (R) ask(); else route(); };
addEventListener('hashchange', () => { R = null; route(); }); for (const e of ['online', 'offline']) addEventListener(e, state);
document.querySelector('#tabs').addEventListener('click', (e) => { if (R && e.target.hash === location.hash) { R = null; route(); } });
addEventListener('beforeinstallprompt', (e) => { e.preventDefault(); install = e; state(); }); addEventListener('appinstalled', () => { install = null; state(); });
words(); route();
if ('serviceWorker' in navigator) navigator.serviceWorker.register('sw.js').then(() => navigator.serviceWorker.ready).then(() => { navigator.storage?.persist?.().catch(() => {}); state(); }).catch((e) => console.warn('offline', e.message));
fetch('data-les/lite.json').then((r) => { if (!r.ok) throw new Error(r.status); return r.json(); }).then((d) => { D = d; route(); state(); }).catch(() => show(h('p', {}, L('The texts did not load. Check the connection.', 'لم تُحمَّل النصوص. تحقق من الاتصال.')), h('button', { type: 'button', class: 'go', onclick: () => location.reload() }, L('Try again', 'حاول مرة أخرى'))));
