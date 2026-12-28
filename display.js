// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Display: light, contrast and shine of the 3D picture, size of the names, and two ways of working: "simple" hides the tools a beginner does not need, "teaching" leaves the body, large names and a pointer for the screen of a lecture room. Kept in this browser. */
import { t } from './i18n.js?v=ui111';
const DEF = { light: 100, contrast: 100, shine: 50, label: 100, fine: 100, mode: '' }, KEY = 'atlas.display', $ = (s) => document.querySelector(s);
let C, S = { ...DEF }, box = null, dot = null;
let first = false;
try { const v = localStorage.getItem(KEY); S = { ...DEF, ...JSON.parse(v || '{}') }; first = !v && !Object.keys(localStorage).some((k) => /^atlas\.(?!visitor|lang|theme)/.test(k)); if (first) S.mode = 'simple'; } catch { /* storage closed */ }   // a first visit starts with fewer tools
export function init(ctx) { C = ctx; apply(); way(); if (first) { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { /* storage closed */ } tip(); } $('#dispBtn').onclick = (e) => { e.stopPropagation(); toggle(); }; addEventListener('pointerdown', (e) => { if (box && !box.hidden && !box.contains(e.target) && !e.target.closest('#dispBtn')) toggle(false); }); addEventListener('keydown', (e) => { if (e.key === 'Escape' && box && !box.hidden) { toggle(false); $('#dispBtn').focus(); } }); }
function apply() {
  const b = document.documentElement, was = b.dataset.way || ''; wayPaint(); C.fine?.(S.fine / 100); C.light(S.light / 100); C.shine(S.shine / 50); $('#gl').style.filter = S.contrast === 100 ? '' : `contrast(${S.contrast / 100})`; document.documentElement.style.setProperty('--lbl', S.label / 100 * (S.mode === 'teach' ? 1.3 : 1));
  if (S.mode) b.dataset.way = S.mode; else delete b.dataset.way; if (was !== S.mode) dispatchEvent(new Event('resize')); pointer(S.mode === 'teach'); C.redraw();
}
// the choice between the student view and the full view stands at the top of the panel
function way() { for (const b of $('#waySeg').children) b.onclick = () => { S.mode = b.dataset.m; save(); if (box) paint(); }; wayPaint(); }
function wayPaint() { for (const b of $('#waySeg').children) { const on = S.mode === b.dataset.m; b.classList.toggle('on', on); b.setAttribute('aria-pressed', String(on)); } }
function tip() { const e = document.createElement('div'); e.id = 'wayTip'; e.setAttribute('role', 'status'); const s = document.createElement('span'), a = document.createElement('button'), x = document.createElement('button'); s.textContent = t('dp_tip'); a.type = x.type = 'button'; a.textContent = t('dp_full'); a.className = 'go'; x.textContent = '×'; x.setAttribute('aria-label', t('close')); a.onclick = () => { S.mode = ''; save(); if (box) paint(); e.remove(); }; x.onclick = () => e.remove(); e.append(s, a, x); document.body.append(e); setTimeout(() => e.remove(), 20000); }
function pointer(on) { if (on && !dot) { dot = document.createElement('i'); dot.id = 'laser'; dot.setAttribute('aria-hidden', 'true'); document.body.append(dot); addEventListener('pointermove', (e) => { if (S.mode === 'teach') dot.style.transform = `translate(${e.clientX}px,${e.clientY}px)`; }, { passive: true }); } if (dot) dot.hidden = !on; }
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch { /* storage closed */ } apply(); }
function toggle(v) { if (!box) make(); box.hidden = v === undefined ? !box.hidden : !v; $('#dispBtn').setAttribute('aria-expanded', String(!box.hidden)); if (!box.hidden) box.querySelector('button,input').focus(); }
function make() {
  box = document.createElement('div'); box.id = 'dispBox'; box.hidden = true; box.setAttribute('role', 'dialog'); box.setAttribute('aria-label', t('dp_title')); const H = document.createElement('b'); H.textContent = t('dp_title'); box.append(H);
  const seg = document.createElement('div'); seg.className = 'dpM'; for (const [m, k] of [['', 'dp_full'], ['simple', 'dp_simple'], ['teach', 'dp_teach']]) { const b = document.createElement('button'); b.type = 'button'; b.textContent = t(k); b.dataset.m = m; b.onclick = () => { S.mode = m; save(); paint(); }; seg.append(b); } box.append(seg);
  for (const [k, a, z] of [['light', 40, 180], ['contrast', 70, 160], ['shine', 0, 100], ['label', 80, 170], ['fine', 0, 300]]) { const l = document.createElement('label'), i = document.createElement('input'), s = document.createElement('span'); s.textContent = t('dp_' + k); i.type = 'range'; i.min = a; i.max = z; i.step = 5; i.dataset.k = k; i.oninput = () => { S[k] = +i.value; save(); }; l.append(s, i); box.append(l); }
  const r = document.createElement('button'); r.type = 'button'; r.className = 'link'; r.textContent = t('dp_reset'); r.onclick = () => { S = { ...DEF }; save(); paint(); }; box.append(r); document.body.append(box); paint();
}
function paint() { for (const i of box.querySelectorAll('input')) i.value = S[i.dataset.k]; for (const b of box.querySelectorAll('.dpM button')) { b.classList.toggle('on', b.dataset.m === S.mode); b.setAttribute('aria-pressed', String(b.dataset.m === S.mode)); } }
export function langChanged() { wayPaint(); $('#wayTip')?.remove(); if (box) { const o = !box.hidden; box.remove(); box = null; if (o) toggle(true); } }
