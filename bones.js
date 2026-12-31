// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* A bone touched on the skeleton opens with two choices: its features (the page with every landmark) or the muscles on it (origin red, insertion blue). */
import { t, dn } from './i18n.js?v=ui132';
const bare = (n) => n.toLowerCase().replace(/\s*\(.*\)$/, '').replace(/\b(right|left)\b ?/g, '').replace(/ bone$/, '').trim();
const ONE = 'atlas axis occipital sphenoid temporal frontal parietal ethmoid maxilla zygomatic palatine nasal lacrimal vomer mandible hyoid clavicle scapula humerus radius ulna scaphoid lunate trapezium trapezoid capitate hamate hip femur patella tibia fibula talus calcaneus cuboid'.split(' ');
const SPEC = { 'inferior nasal concha': 'concha', 'thyroid cartilage': 'thyroid', 'cricoid cartilage': 'cricoid', 'arytenoid cartilage': 'arytenoid', triquetral: 'triquetrum', 'medial cuneiform': 'cunmed', 'intermediate cuneiform': 'cunint', 'lateral cuneiform': 'cunlat', 'navicular bone of foot': 'navicular', 'sacrum and coccyx': 'sacrum', 'manubrium of sternum': 'sternum', 'body of sternum': 'sternum', 'xiphoid process': 'sternum' };
// the page of the features; bones that look alike share the page of a typical one (its own name stands on it)
export function plate(n) {
  const b = bare(n); if (ONE.includes(b)) return b; if (SPEC[b]) return SPEC[b]; let m;
  if (/tooth$/.test(b)) return /molar/.test(b) && !/premolar/.test(b) ? 'molar' : null;
  if (/^intervertebral|costal cartilage|sesamoid|pisiform|alar|corniculate|cuneiform cartilage/.test(b)) return null;
  if ((m = /^(\w+) (cervical|thoracic|lumbar) vertebra/.exec(b))) return m[2] === 'cervical' ? (m[1] === 'seventh' ? 'c7' : 'c4') : m[2] === 'lumbar' ? 'l3' : m[1] === 'first' ? 't1' : /eleventh|twelfth/.test(m[1]) ? 't12' : 't8';
  if ((m = /^(\w+) rib$/.exec(b))) return m[1] === 'first' ? 'rib1' : m[1] === 'second' ? 'rib2' : 'rib6';
  if (/metacarpal/.test(b)) return 'mc3'; if ((m = /^(\w+) metatarsal/.exec(b))) return m[1] === 'first' ? 'mt1' : m[1] === 'fifth' ? 'mt5' : 'mt3';
  if (/phalanx/.test(b)) { const d = /^distal/.test(b) ? 'dp' : 'pp'; return (/toe/.test(b) ? 'foot' : 'hand') + d; } return null;
}
const WHOLE = 'mandible hyoid atlas axis sacrum sternum clavicle scapula humerus hip femur'.split(' ');
export const attach = (n, single) => { const p = plate(n); if (WHOLE.includes(p)) return p; const b = bare(n); return single?.find((e) => bare(e.n) === b)?.id || null; };
export const isBone = (p) => p && /^skeletal(_h)?$/.test(p.s) && !!(plate(p.n) || attach(p.n));
const REA = '<svg viewBox="0 0 24 24"><path d="M4 8V4h4M16 4h4v4M20 16v4h-4M8 20H4v-4"/><path d="M9 7.500a1.700 1.700 0 0 1 3-1 1.700 1.700 0 0 1 3 1c0 1.300-1.500 1.700-1.500 3v3c0 1.300 1.500 1.700 1.500 3a1.700 1.700 0 0 1-3 1 1.700 1.700 0 0 1-3-1c0-1.300 1.500-1.700 1.500-3v-3c0-1.300-1.500-1.700-1.500-3z"/></svg>';
let el = null, single = null, at = { x: 0, y: 0 }; const go = (h) => { hide(); location.hash = h; };
export const hide = () => { if (el) el.hidden = true; };
addEventListener('pointerup', (e) => { if (e.target.tagName === 'CANVAS') at = { x: e.clientX, y: e.clientY }; }, true);
export const list = async () => single ||= await fetch('data-les/attach/single.json?v=ui132').then((r) => r.json()).catch(() => []);
const MUS = '<svg viewBox="0 0 24 24"><path d="M7.500 4.500a2.300 2.300 0 0 0-3 3 2.300 2.300 0 0 0 2.500 2.300l7.200 7.200a2.300 2.300 0 0 0 2.300 2.500 2.300 2.300 0 0 0 3-3 2.300 2.300 0 0 0-2.500-2.300L9.800 7a2.300 2.300 0 0 0-2.300-2.500z"/><circle cx="17.500" cy="6" r="3" fill="#ff4038" stroke="none"/><circle cx="6" cy="18" r="3" fill="#3f83ff" stroke="none"/></svg>', FEA = '<svg viewBox="0 0 24 24"><path d="M7.500 4.500a2.300 2.300 0 0 0-3 3 2.300 2.300 0 0 0 2.500 2.300l7.200 7.200a2.300 2.300 0 0 0 2.300 2.500 2.300 2.300 0 0 0 3-3 2.300 2.300 0 0 0-2.500-2.300L9.800 7a2.300 2.300 0 0 0-2.300-2.500zM13 4h7M16.500 8H20M4 16.500h4M4 20h7"/></svg>';
export async function ask(p) {
  if (!isBone(p)) return hide(); const S = await list(), f = plate(p.n), a = attach(p.n, S);
  if (!el) { el = document.createElement('div'); el.id = 'boneAsk'; el.setAttribute('role', 'dialog'); document.body.append(el); }
  el.innerHTML = `<header><b></b><button type="button" class="x" aria-label="Close">&times;</button></header><button type="button" class="bq fe">${FEA}<span></span></button><button type="button" class="bq rl" hidden>${REA}<span></span></button><button type="button" class="bq mu">${MUS}<span></span></button>`;
  el.querySelector('header b').textContent = dn(p.n); el.querySelector('.x').onclick = hide;
  const F = el.querySelector('.fe'), M = el.querySelector('.mu'); F.querySelector('span').textContent = t('bn_feat'); M.querySelector('span').innerHTML = `${t('bn_mus')}<small>${a ? `<i class="o"></i>${t('at_o')} <i class="i"></i>${t('at_i')}` : t('bn_none')}</small>`;
  { const r = el.querySelector('.rl'); import('./attach.js?v=ui132').then((m) => { const q = f && m.realOf(f); r.hidden = !q; r.querySelector('span').textContent = t('bn_real'); r.onclick = () => go('plate=' + q); }); }
  F.disabled = !f; F.onclick = () => go('plate=' + f); M.disabled = !a; M.onclick = () => go('attach=' + a);
  el.hidden = false; if (innerWidth > 760) { const w = el.offsetWidth, h = el.offsetHeight; el.style.left = Math.max(8, Math.min(innerWidth - w - 180, at.x + 26)) + 'px'; el.style.top = Math.max(100, Math.min(innerHeight - h - 10, at.y - h / 2)) + 'px'; } else el.style.left = el.style.top = '';
}
// inside a bone page: from its features to its muscles and back
export function other(key, id, plates, S) {
  if (key === 'plate') { const n = plates.find((q) => q[0] === id)?.[2]; return n && attach(n, S || single); }
  if (WHOLE.includes(id)) return id; const e = (S || single)?.find((q) => q.id === id); return e ? plate(e.n) : null;
}
