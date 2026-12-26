/* Sign-in, registration and public visit counters (Firebase Auth + Firestore, free Spark plan).
   Loaded after the atlas so it never delays the 3D model. */
import { firebaseConfig } from './firebase-config.js?v=ui81';
import { t } from './i18n.js?v=ui81';
const V = '11.0.2', CDN = `https://www.gstatic.com/firebasejs/${V}`;
const $ = (s) => document.querySelector(s);
let A, F, auth, db;

// App Check is initialized before Firebase services; enforcement is not enabled here.
async function setupAppCheck(fb) {
  try {
    const { initializeAppCheck, ReCaptchaEnterpriseProvider } = await import(`${CDN}/firebase-app-check.js`);
    initializeAppCheck(fb, {
      provider: new ReCaptchaEnterpriseProvider('6LdXdVEuAAAAAADlDiCP3gQQD7WsZhkt9vnAIm2a'),
      isTokenAutoRefreshEnabled: true
    });
  } catch {
    // Keep the atlas available if the attestation library cannot load.
    console.warn('App Check initialization unavailable.');
  }
}

async function boot() {
  const [app, au, fs] = await Promise.all([import(`${CDN}/firebase-app.js`), import(`${CDN}/firebase-auth.js`), import(`${CDN}/firebase-firestore.js`)]);
  A = au; F = fs;
  const fb = app.initializeApp(firebaseConfig);
  await setupAppCheck(fb);
  auth = A.getAuth(fb); db = F.getFirestore(fb);
  A.onAuthStateChanged(auth, showUser);
  await countVisit();
}

/* ---------------- counters */
function storeGet(k) { try { return localStorage.getItem(k); } catch { return null; } }
function storeSet(k, v) { try { localStorage.setItem(k, v); } catch { /* storage blocked */ } }
async function countVisit() {
  const ref = F.doc(db, 'stats', 'site');
  const firstTime = !storeGet('atlas.visitor');
  try {
    await F.runTransaction(db, async (tx) => {
      const s = await tx.get(ref);
      if (!s.exists()) tx.set(ref, { views: 1, visitors: 1, users: 0 });
      else tx.update(ref, { views: F.increment(1), ...(firstTime ? { visitors: F.increment(1) } : {}) });
    });
    if (firstTime) storeSet('atlas.visitor', '1');
  } catch (e) { console.warn('stats', e.message); }
  try { const s = await F.getDoc(ref); if (s.exists()) renderStats(s.data()); } catch { /* offline */ }
}
function renderStats(d) {
  const n = (x) => (x || 0).toLocaleString(document.documentElement.lang || 'en');
  $('#stats').innerHTML = `<span title="${t('st_views')}"><svg viewBox="0 0 24 24"><path d="M2 12s3.5-7 10-7 10 7 10 7-3.5 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/></svg>${n(d.views)}</span>
    <span title="${t('st_visitors')}"><svg viewBox="0 0 24 24"><circle cx="9" cy="8" r="3.5"/><path d="M2.5 20a6.5 6.5 0 0 1 13 0M16 4.5a3.5 3.5 0 0 1 0 7M18 14a6 6 0 0 1 4 6"/></svg>${n(d.visitors)}</span>
    <span title="${t('st_users')}"><svg viewBox="0 0 24 24"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>${n(d.users)}</span>`;
  $('#stats').hidden = false;
}

/* ---------------- sign-in dialog */
let mode = 'in';
function openDlg(m = 'in') { mode = m; $('#authDlg').hidden = false; $('#auMsg').textContent = ''; setMode(); setTimeout(() => $('#auEmail').focus(), 50); }
function setMode() {
  const reg = mode === 'up';
  $('#auTitle').textContent = t(reg ? 'au_register' : 'au_signin');
  $('#auName').hidden = !reg; $('#auGo').textContent = t(reg ? 'au_create' : 'au_signin');
  $('#auSwitch').textContent = t(reg ? 'au_have' : 'au_new'); $('#auForgot').hidden = reg;
}
function err(e) {
  const c = (e && e.code) || '';
  const k = /invalid-credential|wrong-password|user-not-found/.test(c) ? 'au_bad' : /email-already/.test(c) ? 'au_exists' : /weak-password/.test(c) ? 'au_weak' : /invalid-email/.test(c) ? 'au_bademail' : /popup/.test(c) ? 'au_popup' : 'au_fail';
  $('#auMsg').textContent = t(k); $('#auMsg').className = 'bad';
}
async function afterSignUp(user) {
  try {
    await F.setDoc(F.doc(db, 'users', user.uid), { name: user.displayName || '', created: F.serverTimestamp(), lang: document.documentElement.lang }, { merge: true });
    await F.updateDoc(F.doc(db, 'stats', 'site'), { users: F.increment(1), views: F.increment(1) });
  } catch (e) { console.warn('profile', e.message); }
}
function wire() {
  $('#signBtn').onclick = () => (auth && auth.currentUser ? $('#userMenu').hidden = !$('#userMenu').hidden : openDlg('in'));
  $('#auClose').onclick = () => ($('#authDlg').hidden = true);
  $('#authDlg').onclick = (e) => { if (e.target.id === 'authDlg') $('#authDlg').hidden = true; };
  $('#auSwitch').onclick = () => { mode = mode === 'in' ? 'up' : 'in'; setMode(); };
  $('#auGoogle').onclick = async () => {
    if (!auth) return;
    try { const r = await A.signInWithPopup(auth, new A.GoogleAuthProvider()); if (A.getAdditionalUserInfo(r)?.isNewUser) await afterSignUp(r.user); $('#authDlg').hidden = true; } catch (e) { err(e); }
  };
  $('#auForm').onsubmit = async (e) => {
    e.preventDefault(); if (!auth) return;
    const em = $('#auEmail').value.trim(), pw = $('#auPass').value;
    try {
      if (mode === 'up') { const r = await A.createUserWithEmailAndPassword(auth, em, pw); const nm = $('#auName').value.trim(); if (nm) await A.updateProfile(r.user, { displayName: nm }); await A.sendEmailVerification(r.user).catch(() => {}); await afterSignUp(r.user); }
      else await A.signInWithEmailAndPassword(auth, em, pw);
      $('#authDlg').hidden = true; $('#auPass').value = '';
    } catch (e2) { err(e2); }
  };
  $('#auForgot').onclick = async () => {
    const em = $('#auEmail').value.trim(); if (!em) { $('#auMsg').textContent = t('au_need_email'); $('#auMsg').className = ''; return; }
    try { await A.sendPasswordResetEmail(auth, em); $('#auMsg').textContent = t('au_reset_sent'); $('#auMsg').className = 'ok'; } catch (e) { err(e); }
  };
  $('#signOut').onclick = async () => { $('#userMenu').hidden = true; await A.signOut(auth); };
  addEventListener('click', (e) => { if (!e.target.closest('.acct')) $('#userMenu').hidden = true; });
}
function showUser(u) {
  const b = $('#signBtn');
  if (u) { const nm = u.displayName || u.email || ''; b.classList.add('in'); b.innerHTML = `<span class="av">${(nm[0] || '?').toUpperCase()}</span>`; b.title = nm; $('#umName').textContent = nm; $('#umMail').textContent = u.email || ''; }
  else { b.classList.remove('in'); b.innerHTML = `<span data-i18n="au_signin">${t('au_signin')}</span>`; b.title = ''; }
}
export function relabel() { setMode(); if (auth) showUser(auth.currentUser); }
// The desktop (offline) app has no account features: hide them and do nothing.
if (location.protocol === 'app:') { const b = $('.acct'); if (b) b.hidden = true; const o = $('#offBtn'); if (o) o.hidden = true; }
else { wire(); boot().catch((e) => console.warn('account', e.message)); }
