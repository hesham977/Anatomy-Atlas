/* Page of the teacher: classes, links for the students and their results. (c) Prof. Hesham N. Mustafa
   Who may open classes: accounts with a document teachers/{uid}, made by hand in the Firebase console. */
import { firebaseConfig } from './firebase-config.js?v=ui136';
import { appCheck } from './shared/appcheck.js';
const CDN = 'https://www.gstatic.com/firebasejs/11.0.2', $ = (s) => document.querySelector(s), HOST = location.origin + '/';
const AT = [['site', 'Anatomy-Atlas', 'Anatomy', 'التشريح'], ['histology', 'Virtual-Histology-Atlas', 'Histology', 'الهستولوجي'], ['embryology', 'Virtual-Embryology-Atlas', 'Embryology', 'الأجنة'], ['radiology', 'Virtual-Radiology-Atlas', 'Radiology', 'الأشعة']];
let ar = (localStorage.getItem('atlas.lang') || navigator.language).startsWith('ar'), A, F, auth, db, view = () => {}, turn = 0;
const L = (e, a) => (ar ? a : e);
const el = (tag, o = {}, ...kids) => { const e = Object.assign(document.createElement(tag), o); e.append(...kids); return e; };
const show = (...kids) => $('#main').replaceChildren(...kids);
const fail = (e) => { console.warn(e); show(el('p', { textContent: L('This did not work. Check the connection and reload the page.', 'لم تنجح العملية. تحقق من الاتصال وأعد تحميل الصفحة.') })); };
const words = () => { document.documentElement.lang = ar ? 'ar' : 'en'; document.documentElement.dir = ar ? 'rtl' : 'ltr'; $('#lang').textContent = ar ? 'English' : 'العربية'; $('#out').textContent = L('Sign out', 'خروج'); };
$('#lang').onclick = () => { ar = !ar; words(); view(); };
const pct = (x) => (x?.n ? `${Math.round(100 * (x.r || 0) / x.n)}%` : '–');

function signIn() {
  show(el('h1', { textContent: L('Teacher page', 'صفحة المدرّس') }), el('p', { textContent: L('Sign in with your atlas account. With an e-mail and password: sign in inside the atlas, then open this page again.', 'ادخل بحسابك في الأطلس. إن كنت تستخدم البريد وكلمة المرور فسجّل الدخول داخل الأطلس ثم افتح هذه الصفحة مرة أخرى.') }),
    el('div', { className: 'row' }, el('button', { className: 'gold', textContent: L('Continue with Google', 'المتابعة بحساب Google'), onclick: () => A.signInWithPopup(auth, new A.GoogleAuthProvider()).catch(fail) }), el('a', { href: './', textContent: L('Open the atlas', 'افتح الأطلس') })));
}
const newCode = () => { const c = 'ABCDEFGHJKMNPQRSTUVWXYZabcdefghjkmnpqrstuvwxyz23456789', out = []; while (out.length < 12) { const [v] = crypto.getRandomValues(new Uint8Array(1)); if (v < 216) out.push(c[v % 54]); } return out.join(''); };

async function home() {
  const my = ++turn, u = auth.currentUser; view = () => home().catch(fail);
  const ok = (await F.getDoc(F.doc(db, 'teachers', u.uid))).exists();
  const list = (await F.getDocs(F.query(F.collection(db, 'classes'), F.where('owner', '==', u.uid)))).docs.map((d) => ({ id: d.id, ...d.data() })); if (my !== turn) return;
  const box = [el('h1', { textContent: L('My classes', 'صفوفي') })];
  if (!ok) box.push(el('p', {}, L('This account cannot open classes yet. Its ID: ', 'هذا الحساب غير مفعّل لفتح الصفوف بعد. معرّفه: '), el('code', { textContent: u.uid })));
  else {
    const i = el('input', { maxLength: 80, required: true, placeholder: L('Name of the new class', 'اسم الصف الجديد') }); i.setAttribute('aria-label', i.placeholder);
    box.push(el('form', { onsubmit: async (e) => { e.preventDefault(); const name = i.value.trim(); if (!name) return; try { const id = newCode(); await F.setDoc(F.doc(db, 'classes', id), { owner: u.uid, name, created: F.serverTimestamp() }); await one({ id, name }); } catch (x) { fail(x); } } }, i, el('button', { className: 'gold', textContent: L('Open a class', 'إنشاء صف') })));
  }
  if (list.length) box.push(el('div', { className: 'row' }, ...list.map((c) => el('button', { textContent: c.name, onclick: () => one(c).catch(fail) })))); else if (ok) box.push(el('p', { className: 'sub', textContent: L('No classes yet.', 'لا توجد صفوف بعد.') }));
  show(...box);
}

/* The numbers come from the browser of the student: anything that is not a number of answers is left out, so that one broken
   document cannot close the page of the whole class. */
const num = (x) => (Number.isFinite(x) && x >= 0 ? Math.min(Math.floor(x), 1e6) : 0), isMap = (x) => x && typeof x === 'object' && !Array.isArray(x);
const cell = (v) => { const n = num(v?.n); return { n, r: Math.min(num(v?.r), n) }; };
function clean(id, d) {
  const m = { id, name: String(d.name ?? '').slice(0, 120) || '?', updated: typeof d.updated?.toDate === 'function' ? d.updated : null };
  for (const [k] of AT) if (isMap(d[k])) m[k] = { ...cell(d[k]), s: Object.fromEntries(Object.entries(isMap(d[k].s) ? d[k].s : {}).slice(0, 200).map(([s, v]) => [s.slice(0, 60), cell(v)]).filter(([, v]) => v.n)) };
  return m;
}
const weak = (m) => AT.flatMap(([k, , e, a]) => Object.entries(m[k]?.s || {}).filter(([, v]) => v.n >= 5).map(([s, v]) => [`${L(e, a)}: ${s.replace(/_/g, ' ')}`, v.r / v.n])).filter((x) => x[1] < .6).sort((x, y) => x[1] - y[1]).slice(0, 3).map(([s, v]) => `${s} ${Math.round(v * 100)}%`);
function csv(c, M) {
  const q = (x) => { let s = String(x ?? ''); if (/^[=+\-@\t\r]/.test(s)) s = "'" + s; return `"${s.replace(/"/g, '""')}"`; };   // a name must not run as a formula
  const rows = [['Name', 'Atlas', 'Topic', 'Answers', 'Right', 'Percent', 'Last answer']];
  for (const m of M) for (const [k, , e] of AT) for (const [s, v] of Object.entries(m[k]?.s || {})) rows.push([m.name, e, s, v.n, v.r, Math.round(100 * v.r / v.n), m.updated?.toDate().toISOString().slice(0, 10)]);
  const a = el('a', { href: URL.createObjectURL(new Blob(['\ufeff' + rows.map((r) => r.map(q).join(',')).join('\r\n')], { type: 'text/csv' })), download: `${c.name.replace(/[^\p{L}\p{N} -]/gu, '')}.csv` }); a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 5000);
}
async function one(c) {
  const my = ++turn; view = () => one(c).catch(fail);
  const M = (await F.getDocs(F.collection(db, 'classes', c.id, 'members'))).docs.map((d) => clean(d.id, d.data())).sort((x, y) => x.name.localeCompare(y.name)); if (my !== turn) return;
  const links = AT.map(([, p, e, a]) => { const url = `${HOST}${p}/?class=${c.id}`; return el('button', { textContent: L(`Copy link: ${e}`, `نسخ رابط ${a}`), onclick: async (ev) => { const b = ev.target, t = b.textContent; try { await navigator.clipboard.writeText(url); b.textContent = L('Copied', 'تم النسخ'); } catch { prompt(L('Copy this link', 'انسخ هذا الرابط'), url); } setTimeout(() => (b.textContent = t), 1500); } }); });
  const th = (...x) => el('tr', {}, ...x.map((s) => el('th', { textContent: s, scope: 'col' })));
  const table = el('table', {}, el('thead', {}, th(L('Student', 'الطالب'), ...AT.map((x) => L(x[2], x[3])), L('Weak topics (below 60%)', 'مواضيع ضعيفة (أقل من 60%)'), L('Last activity', 'آخر نشاط'), '')),
    el('tbody', {}, ...M.map((m) => el('tr', {}, el('td', { textContent: m.name }), ...AT.map(([k]) => el('td', { className: 'n', textContent: m[k]?.n ? `${pct(m[k])} (${m[k].n})` : '–' })), el('td', { textContent: weak(m).join(L(', ', '، ')) || '–' }), el('td', { className: 'n', textContent: m.updated ? m.updated.toDate().toLocaleDateString(ar ? 'ar-u-ca-gregory' : 'en-GB') : '–' }),
      el('td', {}, el('button', { className: 'red', textContent: L('Remove', 'إزالة'), onclick: async () => { if (confirm(L(`Remove ${m.name} and the results?`, `إزالة ${m.name} مع النتائج؟`))) try { await F.deleteDoc(F.doc(db, 'classes', c.id, 'members', m.id)); await one(c); } catch (x) { fail(x); } } }))))));
  show(el('p', {}, el('button', { textContent: L('All classes', 'كل الصفوف'), onclick: () => home().catch(fail) })), el('h1', { textContent: c.name }),
    el('p', { className: 'sub', textContent: L('Send students one link. After joining, their answers in all four atlases are counted.', 'أرسل للطلاب رابطًا واحدًا. بعد الانضمام تُحسب إجاباتهم في الأطالس الأربعة كلها.') }), el('div', { className: 'row' }, ...links),
    el('h2', { textContent: L(`Students: ${M.length}`, `الطلاب: ${M.length}`) }), el('p', { className: 'sub', textContent: L('Share of right answers, with the number of answers. For following progress, not for grades: the numbers come from the browser of the student.', 'نسبة الإجابات الصحيحة، وبين القوسين عدد الإجابات. للمتابعة لا لرصد الدرجات، لأن الأرقام تأتي من متصفح الطالب.') }),
    M.length ? el('div', { className: 'tw' }, table) : el('p', { textContent: L('Nobody has joined yet.', 'لم ينضم أحد بعد.') }),
    el('div', { className: 'row' }, el('button', { textContent: L('Refresh', 'تحديث'), onclick: () => one(c).catch(fail) }), el('button', { textContent: L('Save as CSV', 'حفظ CSV'), disabled: !M.length, onclick: () => csv(c, M) }),
      el('button', { className: 'red', textContent: L('Delete the class', 'حذف الصف'), onclick: async () => { if (!confirm(L('Delete this class and all its results?', 'حذف هذا الصف وكل نتائجه؟'))) return; try { for (const d of (await F.getDocs(F.collection(db, 'classes', c.id, 'members'))).docs) await F.deleteDoc(d.ref); await F.deleteDoc(F.doc(db, 'classes', c.id)); await home(); } catch (x) { fail(x); } } })));
}

words(); show(el('p', { textContent: L('Loading…', 'جارٍ التحميل…') }));
$('#out').onclick = () => A.signOut(auth);
Promise.all([...['app', 'auth', 'firestore'].map((m) => import(`${CDN}/firebase-${m}.js`)), appCheck(CDN)]).then(([app, au, fs, check]) => {
  A = au; F = fs; const fb = app.initializeApp(firebaseConfig); check(fb); auth = A.getAuth(fb); db = F.getFirestore(fb);
  A.onAuthStateChanged(auth, (u) => { $('#out').hidden = !u; if (u) { view = () => home().catch(fail); view(); } else { turn++; view = signIn; signIn(); } });
}).catch(fail);
