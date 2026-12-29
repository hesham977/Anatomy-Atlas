/* How the names are shown on every 3D picture, lecture and brain view.
   hover: the picture is clean, a name appears only under the pointer (or the finger)
   all:   every name stands beside the picture
   test:  the names are covered; the reader uncovers them one by one */
import { t } from './i18n.js?v=ui122';
const KEY = 'atlas.names', subs = [];
let mode = 'all', back = 'all', bar = null, total = 0;
const seen = new Set();
try { const m = localStorage.getItem(KEY); if (m === 'all' || m === 'hover') mode = back = m; } catch { /* storage blocked */ }
export const get = () => mode;
export const hover = () => mode === 'hover';
export const tip = (l) => { const a = Math.atan2(l.y - l.Y, l.x - l.X), q = (d, r) => `${(l.x - Math.cos(a + d) * r).toFixed(1)} ${(l.y - Math.sin(a + d) * r).toFixed(1)}`; return `<path class="tip" d="M${l.x.toFixed(1)} ${l.y.toFixed(1)}L${q(.42, 9)}L${q(-.42, 9)}Z"/>`; };   // the head of the arrow, on the structure
export function head(g, x, y, X, Y, r = 9) { const a = Math.atan2(y - Y, x - X); g.beginPath(); g.moveTo(x, y); for (const d of [.42, -.42]) g.lineTo(x - Math.cos(a + d) * r, y - Math.sin(a + d) * r); g.closePath(); g.fill(); }
export const all = () => mode === 'all';
export const test = () => mode === 'test';
export const on = () => mode !== 'hover';                               // names are drawn beside the picture
export const onChange = (f) => subs.push(f);
const tell = () => { paint(); for (const f of subs) f(mode); };
export function set(m) { if (m === mode) return; mode = m; seen.clear(); if (m !== 'test') { back = m; try { localStorage.setItem(KEY, m); } catch { /* storage blocked */ } } tell(); }
export const toggle = () => set(mode === 'all' ? 'hover' : 'all');
export const toggleTest = () => set(mode === 'test' ? back : 'test');
/* ---------------------------------------------------------------- self-test */
export const covered = (s) => mode === 'test' && !seen.has(s);
export function reveal(s) { if (seen.has(s)) return; seen.add(s); tell(); }
export function revealAll(list) { for (const s of list) seen.add(s); tell(); }
let names = () => [], area = null;
const next = () => { const s = names().find(x => !seen.has(x)); if (s) reveal(s); };
export function init(o) {
  names = o.names; area = o.area; bar = document.createElement('div'); bar.id = 'nmBar'; bar.hidden = true; document.body.appendChild(bar);
  bar.onclick = (e) => { const k = e.target.closest('button')?.dataset.k; if (k === 'n') next(); else if (k === 'a') revealAll(names()); else if (k === 'h') { seen.clear(); tell(); } else if (k === 'x') set(back); e.target.closest('button')?.blur(); };
  addEventListener('click', (e) => { const g = e.target.closest?.('.tq'); if (g && mode === 'test') { e.stopPropagation(); reveal(g.dataset.q); } }, true);
  addEventListener('click', (e) => { if (mode === 'test' && e.detail) e.target.closest?.('button')?.blur(); });   // after a mouse click the space bar belongs to the test
  addEventListener('keydown', (e) => {
    if (e.ctrlKey || e.metaKey || e.altKey || /^(INPUT|SELECT|TEXTAREA)$/.test(document.activeElement?.tagName) || o.busy()) return;
    if (e.code === 'Space' && mode === 'test' && document.activeElement?.tagName !== 'BUTTON') { e.preventDefault(); next(); } else if (e.code === 'KeyN') toggle();
  });
  paint();
}
export function paint() {
  document.body.dataset.names = mode; if (!bar) return; bar.hidden = mode !== 'test'; if (bar.hidden) return;
  bar.innerHTML = `<b></b><button data-k="n" class="gold"></button><button data-k="a"></button><button data-k="h"></button><button data-k="x" aria-label="Close">×</button>`;
  const [n, a, h] = bar.querySelectorAll('button'); n.textContent = t('nm_next'); const k = document.createElement('kbd'); k.textContent = t('nm_space'); n.append(k); a.textContent = t('nm_all'); h.textContent = t('nm_hide'); count(total);
}
export function count(list) { if (Array.isArray(list)) list = `${list.filter(x => seen.has(x)).length} / ${list.length}`; total = list; const b = bar?.querySelector('b'); if (b && b.textContent !== String(list)) b.textContent = list || ''; if (bar && !bar.hidden && area) { const a = area(), w = bar.offsetWidth / 2 + 6; bar.style.left = Math.max(w, Math.min(innerWidth - w, (a.l + a.r) / 2)) + 'px'; } }   // in the middle of the free part of the screen
/* the cover that stands in the place of a name */
export function cover(l, esc) {
  const w = 34, x = l.s > 0 ? l.X + 12 : l.X - 12 - w;
  return `<g class="tq" data-q="${esc(l.t0 || l.t).replace(/"/g, '&quot;')}"><rect class="hit" x="${(x - 4).toFixed(1)}" y="${(l.Y - 9).toFixed(1)}" width="${w + 8}" height="18"/><rect class="pill" x="${x.toFixed(1)}" y="${(l.Y - 7.5).toFixed(1)}" width="${w}" height="15" rx="7.5"/><text x="${(x + w / 2).toFixed(1)}" y="${(l.Y + 4).toFixed(1)}" font-size="11" text-anchor="middle">?</text></g>`;
}
