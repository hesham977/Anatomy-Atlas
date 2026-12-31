// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Crowded groups of buttons folded into one raised button that shows the present choice, and the directions of the body beside the picture. */
import { t } from './i18n.js?v=ui136';
const q = (s) => document.querySelector(s), CV = '<svg viewBox="0 0 24 24"><path d="m6 9 6 6 6-6"/></svg>', folds = [];
function fold(sel, idle, gold) {
  const L = q(sel); if (!L) return; const b = document.createElement('button'); b.type = 'button'; b.className = 'dd' + (gold ? '' : ' q'); b.innerHTML = `<span></span>${CV}`; b.setAttribute('aria-expanded', 'false'); L.classList.add('ddl'); L.before(b); let last = null;
  const open = (v) => { L.classList.toggle('open', v); b.setAttribute('aria-expanded', String(v)); }, name = () => { const on = [...L.children].find((e) => e.classList.contains('on')) || (last && L.contains(last) ? last : null), x = (on || q(idle) || b).textContent.trim(); if (x && x !== b.firstChild.textContent) b.firstChild.textContent = x; };
  b.onclick = () => { for (const f of folds) if (f.L !== L) f.open(false); open(!L.classList.contains('open')); }; L.addEventListener('click', (e) => { const x = e.target.closest('button'); if (x) { last = x; open(false); setTimeout(name, 0); } });
  new MutationObserver(name).observe(L, { childList: true, subtree: true, characterData: true, attributes: true, attributeFilter: ['class'] }); folds.push({ L, open }); name();
}
fold('#presets', '#presets', true); fold('#regions', '#regions [data-r=whole]'); fold('#dirs', '#dirs [data-d=front]'); fold('#cutAxis', '#cutAxis [data-a=off]'); fold('#bbModes', '#bbModes button', true);
export function pad({ dir, turn, reset }) {
  const P = document.createElement('div'); P.id = 'dirPad'; const ar = { u: 'm6 15 6-6 6 6', d: 'm6 9 6 6 6-6', l: 'm15 6-6 6 6 6', r: 'm9 6 6 6-6 6' }, mv = { u: [0, -1], d: [0, 1], l: [1, 0], r: [-1, 0] };
  P.innerHTML = `<div class="px4">${Object.keys(ar).map((k) => `<button type="button" class="${k}" data-m="${k}" aria-label="${{ u: 'Turn up', d: 'Turn down', l: 'Turn left', r: 'Turn right' }[k]}"><svg viewBox="0 0 24 24"><path d="${ar[k]}"/></svg></button>`).join('')}<button type="button" class="c" data-c="1"><svg viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 2.400-5.700M4 4v4.500h4.500"/></svg></button><button type="button" data-d="q34"></button></div>${['front', 'back', 'right', 'left', 'top', 'bottom'].map((d) => `<button type="button" data-d="${d}"></button>`).join('')}`;
  let h = null, left = 0, held = false; const halt = () => { clearInterval(h); h = null; held = false; }, stop = () => { held = false; if (left <= 0) halt(); }, words = () => { for (const b of P.querySelectorAll('[data-d]')) b.title = b.textContent = b.dataset.d === 'q34' ? '3/4' : t('d_' + b.dataset.d); P.querySelector('.c').title = t('reset_view'); };
  P.addEventListener('pointerdown', (e) => { const b = e.target.closest('[data-m]'); if (!b) return; e.preventDefault(); halt(); held = true; left = 8; const go = () => { turn(...mv[b.dataset.m]); if (--left <= 0 && !held) halt(); }; go(); h = setInterval(go, 30); mark(null); });
  for (const n of ['pointerup', 'pointerleave', 'pointercancel']) P.addEventListener(n, stop); addEventListener('blur', halt);   // a short press turns the body a clear step, a long press goes on turning
  const mark = (d) => { for (const b of P.querySelectorAll('[data-d]')) b.classList.toggle('on', b.dataset.d === d); };
  P.addEventListener('click', (e) => { const m = e.target.closest('[data-m]'); if (m && !e.detail) for (let i = 0; i < 8; i++) turn(...mv[m.dataset.m]); const d = e.target.closest('[data-d]'); if (d) { dir(d.dataset.d); mark(d.dataset.d); } if (e.target.closest('[data-c]')) { reset(); mark('front'); } });
  q('#sceneBar').prepend(P); words(); new MutationObserver(words).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
}
