/* Labelled cross-sections of the spinal cord at four levels. Original drawings for this atlas: outlines, grey matter and tract areas are defined below in millimetres
   (x to the side, y towards the back). Left half of the picture: tracts. Right half: grey matter. Posterior is up. */
export const LV = {
  C5: { t: 'Cervical (C5)', W: 6.9, D: 4.6, g: [[0, .4], [.7, .5], [1.45, 1.2], [2.05, 2.2], [2.45, 3.0], [2.85, 3.3], [3.15, 3.0], [2.75, 1.9], [2.35, .9], [2.8, .25], [3.9, -.35], [4.4, -1.2], [4.05, -2.2], [3.1, -2.7], [2.1, -2.55], [1.5, -1.9], [1.05, -1], [.6, -.45], [0, -.4]] },
  T4: { t: 'Thoracic (T4)', W: 4.8, D: 3.9, g: [[0, .3], [.5, .4], [.9, 1.2], [1.2, 2.1], [1.5, 2.7], [1.8, 2.75], [1.85, 2.2], [1.6, 1.3], [1.5, .55], [2.1, .1], [1.6, -.35], [1.65, -1], [1.6, -1.75], [1.25, -2.15], [.9, -1.85], [.7, -1.1], [.45, -.4], [0, -.3]] },
  L4: { t: 'Lumbar (L4)', W: 5.8, D: 4.7, g: [[0, .5], [.8, .7], [1.3, 1.6], [1.6, 2.6], [2.2, 3.35], [3.1, 3.35], [3.55, 2.7], [3.2, 1.6], [2.95, .75], [3.7, .1], [4.2, -.9], [4, -2.2], [3.1, -3], [2, -2.9], [1.4, -2.1], [1, -1.05], [.65, -.5], [0, -.5]] },
  S3: { t: 'Sacral (S3)', W: 3.5, D: 3.1, g: [[0, .5], [.6, .65], [.8, 1.2], [1.15, 1.9], [1.7, 2.15], [2.2, 1.8], [2.15, 1], [2.2, .3], [2.45, -.5], [2.2, -1.4], [1.45, -1.85], [.85, -1.5], [.6, -.8], [.4, -.5], [0, -.5]] },
};
const BLUE = '#5b9be0', RED = '#e0574c';
// ellipses in fractions of the half width and half depth: [level list, name, colour, u, v, ru, rv, turn, label point?]
const TR = [
  [['C5'], 'Lateral corticospinal tract', RED, .62, .20, .17, .24, 0], [['T4'], 'Lateral corticospinal tract', RED, .62, .22, .17, .25, 0], [['L4'], 'Lateral corticospinal tract', RED, .82, .28, .11, .20, 12], [['S3'], 'Lateral corticospinal tract', RED, .83, .20, .08, .16, 10],
  [['C5', 'T4'], 'Anterior corticospinal tract', RED, .075, -.60, .055, .22, 0],
  [['C5'], 'Rubrospinal tract', '#ee8a5a', .70, -.09, .10, .07, 0],
  [['C5', 'T4', 'L4', 'S3'], 'Spinothalamic tract (anterolateral system)', BLUE, .76, -.40, .09, .19, -22],
  [['C5', 'T4', 'L4'], 'Vestibulospinal tract', '#f0a05a', .40, -.79, .13, .07, -14], [['C5'], 'Tectospinal tract', '#d9748c', .18, -.80, .055, .07, 0], [['C5', 'T4', 'L4'], 'Reticulospinal tract (medial)', '#c98a4a', .20, -.52, .05, .13, 0],
];
const pt = (l, u, v) => [u * l.W, v * l.D];
const smooth = (P, close = true) => { let d = ''; const n = P.length, q = (i) => P[(i + n) % n]; for (let i = 0; i < n; i++) { const a = q(i - 1), b = q(i), c = q(i + 1), e = q(i + 2); if (!i) d += `M${b[0].toFixed(2)} ${b[1].toFixed(2)}`; if (!close && i === n - 1) break; d += `C${(b[0] + (c[0] - a[0]) / 6).toFixed(2)} ${(b[1] + (c[1] - a[1]) / 6).toFixed(2)} ${(c[0] - (e[0] - b[0]) / 6).toFixed(2)} ${(c[1] - (e[1] - b[1]) / 6).toFixed(2)} ${c[0].toFixed(2)} ${c[1].toFixed(2)}`; } return d + (close ? 'Z' : ''); };
const flip = (P) => P.map(([x, y]) => [x, -y]);
function outline(l) { const P = []; for (let i = 0; i < 90; i++) { const a = i / 90 * 2 * Math.PI, c = Math.cos(a), s = Math.sin(a), k = 1 - .05 * Math.exp(-(((a - Math.PI / 2) / .09) ** 2)); P.push([c * l.W * k * (1 + .02 * Math.cos(2 * a)), s * l.D * k]); } return P; }
function rim(l, a0, a1, k) { const P = [], R = Math.PI / 180; for (let i = 0; i <= 14; i++) { const a = (a0 + (a1 - a0) * i / 14) * R; P.push([Math.cos(a) * l.W * .985, Math.sin(a) * l.D * .985]); } for (let i = 14; i >= 0; i--) { const a = (a0 + (a1 - a0) * i / 14) * R; P.push([Math.cos(a) * l.W * k, Math.sin(a) * l.D * k]); } return P; }
let el = null, cur = 'C5';
// every section with the names on it, for the library
export const names = () => Object.keys(LV).map((k) => ({ id: k, title: LV[k].t, n: figure(k, false).list.map((q) => q.t) }));
export const isOpen = () => !!el && !el.hidden;
export function close() { if (el) el.hidden = true; document.body.classList.remove('xsecOn'); }
export function open(k) {
  if (!el) { el = document.createElement('div'); el.id = 'cordSec'; el.dir = 'ltr'; document.body.appendChild(el); addEventListener('resize', () => isOpen() && render()); addEventListener('keydown', (e) => { if (e.key === 'Escape' && isOpen()) close(); }); }
  if (k) cur = k; el.hidden = false; document.body.classList.add('xsecOn'); render();
}
export function figure(key, phone) {
  const l = LV[key], g = l.g, id = 'cs' + key, lab = [], out = outline(l), cerv = key === 'C5', up = cerv || key === 'T4';
  const add = (t, x, y, c) => lab.push({ t, x, y: -y, c, s: Math.sign(x) || 1 });
  const at = (f, i) => f[Math.min(i, f.length - 1)], ghost = g[5], tip = g.reduce((a, b) => b[1] > a[1] ? b : a), low = g.reduce((a, b) => b[1] < a[1] ? b : a), wide = g.reduce((a, b) => b[0] > a[0] ? b : a), neck = g[Math.round(g.length * .42)];
  let s = `<defs><clipPath id="${id}o"><path d="${smooth(flip(out))}"/></clipPath></defs><path d="${smooth(flip(out))}" fill="#fbf3e2" stroke="#6b5340" stroke-width=".07"/><g clip-path="url(#${id}o)">`;
  const L = (P) => P.map(([x, y]) => [-x, y]), poly = (P, c, o = .85) => { s += `<path d="${smooth(flip(P))}" fill="${c}" fill-opacity="${o}" stroke="#fff" stroke-width=".05"/>`; };
  // posterior columns on the left side
  const inn = g.slice(1, g.indexOf(tip) + 1), top = [[tip[0] * .92, l.D * 1.05], [0, l.D * 1.05]];
  if (up) { const m = cerv ? .30 : .52; poly(L([[0.03, .5], [.35, .75], [tip[0] * m * .8, tip[1] * .7], [tip[0] * m, l.D * 1.05], [0.03, l.D * 1.05]]), '#2f6fc4'); poly(L([[.5, .75], ...inn.slice(1).map(([x, y]) => [x - .13, y]), [tip[0] * .92, l.D * 1.05], [tip[0] * m + .08, l.D * 1.05], [tip[0] * m * .8 + .1, tip[1] * .7]]), '#79b4ee');
    add('Gracile fasciculus', -tip[0] * m * .5, l.D * .74, '#2f6fc4'); add('Cuneate fasciculus', -tip[0] * (m + 1) * .47, l.D * .68, '#79b4ee'); }
  else { poly(L([[0.03, .6], ...inn.map(([x, y]) => [x - .13, y]), ...top.map(([x, y]) => [Math.max(.03, x), y])]), '#2f6fc4'); add('Gracile fasciculus', -tip[0] * .32, l.D * .66, '#2f6fc4'); }
  // rims
  if (up) { poly(L(rim(l, 6, 38, .84)), '#b8a23a'); { const [x, y] = pt(l, Math.cos(.40) * .91, Math.sin(.40) * .91); add('Posterior spinocerebellar tract', -x, y, '#b8a23a'); } }
  if (key !== 'S3') { poly(L(rim(l, -34, 3, .86)), '#d6c462'); const [x, y] = pt(l, Math.cos(-.2) * .925, Math.sin(-.2) * .925); add('Anterior spinocerebellar tract', -x, y, '#d6c462'); }
  for (const [lv, n, c, u, v, a, b, r] of TR) { if (!lv.includes(key)) continue; const [x, y] = pt(l, u, v); s += `<ellipse cx="${-x}" cy="${-y}" rx="${a * l.W}" ry="${b * l.D}" fill="${c}" fill-opacity=".85" stroke="#fff" stroke-width=".05" transform="rotate(${-r} ${-x} ${-y})"/>`; add(n, -x, y, c); }
  { const x = tip[0] * 1.05, y = (tip[1] + l.D * .86) / 2; s += `<ellipse cx="${-x}" cy="${-y}" rx=".34" ry=".26" fill="#9ad0f5" stroke="#fff" stroke-width=".04"/>`; add('Posterolateral tract (Lissauer)', -x, y, '#9ad0f5'); }
  // grey matter with the proper fasciculi around it
  const G = [...g, ...L(g).reverse()].filter((p, i, a) => !i || p[0] !== a[i - 1][0] || p[1] !== a[i - 1][1]);
  s += `<path d="${smooth(flip(G))}" fill="none" stroke="#e9d3a8" stroke-width=".62" stroke-linejoin="round"/><path d="${smooth(flip(G))}" fill="#c9a08c" stroke="#7a5545" stroke-width=".06"/>`;
  add('Fasciculi proprii (ground bundles)', -(neck[0] + .2), neck[1] * .6 + .1, '#e9d3a8');
  // cell groups on the right side
  const el2 = (n, x, y, a, b, c, r = 0) => { s += `<ellipse cx="${x}" cy="${-y}" rx="${a}" ry="${b}" fill="${c}" stroke="#fff" stroke-width=".04" transform="rotate(${-r} ${x} ${-y})"/>`; add(n, x, y, c); };
  const hw = key === 'T4' ? .22 : key === 'S3' ? .5 : .38, tx = (g[g.indexOf(tip) - 1][0] + g[g.indexOf(tip) + 1][0]) / 2, sg = tip[1] - (key === 'T4' ? .42 : .55);
  el2('Substantia gelatinosa (lamina II)', tx, sg, hw * .95, .24, '#8d6fc0', 0); el2('Nucleus proprius (laminae III–IV)', tx - (key === 'S3' ? .15 : .32) * (key === 'T4' ? .45 : 1), sg - (key === 'T4' ? .62 : key === 'S3' ? .55 : .8), hw * .85, .30, '#6fa3cf', 0);
  if (key === 'T4') { el2('Nucleus dorsalis (Clarke, C8–L3)', .78, .42, .26, .24, '#3fae8f'); el2('Lateral horn: intermediolateral nucleus (T1–L2)', 1.72, .10, .24, .20, '#9a62d0'); el2('Anterior horn: medial motor nuclei', 1.22, -1.55, .24, .34, '#d8574a'); }
  if (key === 'T4') { el2('Intermediomedial nucleus', .60, -.04, .22, .14, '#3f8fae'); el2('Lateral intermediate substance (lamina VII)', 1.16, .0, .22, .15, '#c3a0d8'); }
  // strands of grey matter among the white fibres beside the neck of the posterior horn, clearest in the neck
  if (cerv) { const x = neck[0] + .22, y = neck[1] + .1; for (const [u, v, r] of [[-.12, .3, 28], [.02, .02, 14], [-.02, -.28, -12]]) s += `<ellipse cx="${x + u}" cy="${-(y + v)}" rx=".36" ry=".055" fill="#c9a08c" stroke="#7a5545" stroke-width=".02" transform="rotate(${-r} ${x + u} ${-(y + v)})"/>`; add('Reticular process', x + .1, y, '#c9a08c'); }
  if (cerv) { el2('Lateral motor nuclei (upper limb)', 3.6, -1.25, .5, .5, '#e0483e'); el2('Medial motor nuclei (trunk and neck)', 1.85, -1.9, .27, .36, '#ee8a5a'); el2('Phrenic nucleus (C3–C5)', 2.62, -2.05, .28, .28, '#d9a53a'); }
  if (key === 'L4') { el2('Lateral motor nuclei (lower limb)', 3.3, -1.4, .55, .62, '#e0483e'); el2('Medial motor nuclei (trunk)', 1.85, -2.1, .27, .42, '#ee8a5a'); }
  if (key === 'S3') { el2('Sacral parasympathetic nucleus (S2–S4)', 1.75, .05, .30, .22, '#9a62d0'); el2("Motor nuclei (Onuf's nucleus: sphincters, S2–S3)", 1.75, -1.25, .30, .28, '#e0483e'); }
  s += `<path d="M${-.55} ${-g.at(-1)[1] + .16}Q0 ${-g.at(-1)[1] + .34} .55 ${-g.at(-1)[1] + .16}" stroke="#f3e2bd" stroke-width=".22" fill="none"/>`; add('Anterior white commissure', .28, g.at(-1)[1] - .25, '#f3e2bd');
  s += `<circle r=".13" fill="#3d3038" stroke="#fff" stroke-width=".03"/>`; add('Central canal (in grey commissure)', .06, 0, '#3d3038'); s += '</g>';
  // fissure, sulci, roots
  const fd = g.at(-1)[1] - .55; s += `<path d="M-.16 ${l.D * 1.03}Q-.02 ${l.D * .6} 0 ${-fd}Q.02 ${l.D * .6} .16 ${l.D * 1.03}Z" fill="var(--csbg)" stroke="#6b5340" stroke-width=".05"/><path d="M0 ${-l.D * .965}L0 ${-g[0][1] - .1}" stroke="#8a7460" stroke-width=".05"/>`;
  add('Anterior median fissure', .05, -l.D * .8, '#6b5340'); add('Posterior median sulcus and septum', .03, l.D * .9, '#8a7460');
  if (up) { const m = cerv ? .30 : .52; s += `<path d="M${-tip[0] * m - .03} ${-l.D * .97}l.03 .75M${tip[0] * m + .03} ${-l.D * .97}l-.03 .75" stroke="#8a7460" stroke-width=".05"/>`; }
  for (const q of [1, -1]) { const x = tip[0] * 1.12, y = Math.sqrt(Math.max(0, 1 - (x / l.W) ** 2)) * l.D, vx = low[0] * 1.05, vy = -Math.sqrt(Math.max(0, 1 - (vx / l.W) ** 2)) * l.D, X = l.W * 1.24;
    s += `<path d="M${q * x} ${-y + .12}C${q * (x + 1)} ${-y - .75} ${q * (X - .6)} ${-y * .75 - .4} ${q * X} ${-y * .55}" stroke="${BLUE}" stroke-width=".34" fill="none" stroke-linecap="round"/><path d="M${q * vx} ${-vy - .1}C${q * (vx + .9)} ${-vy + .6} ${q * (X - .5)} ${-vy * .8 + .3} ${q * X} ${-vy * .55}" stroke="${RED}" stroke-width=".3" fill="none" stroke-linecap="round"/>`;
    if (q > 0) { add('Dorsal (posterior) root: sensory', X - .3, y * .66 + .1, BLUE); add('Ventral (anterior) root: motor', X - .3, vy * .66 - .05, RED); } }
  // labels
  if (phone) { let h = ''; lab.sort((a, b) => a.y - b.y); const D = l.W / 6.9; lab.forEach((q, i) => { h += `<circle cx="${q.x}" cy="${q.y}" r="${.30 * D}" fill="#1b1408" stroke="#f0cd8f" stroke-width="${.05 * D}"/><text x="${q.x}" y="${q.y + .13 * D}" font-size="${.36 * D}" text-anchor="middle" fill="#fff" font-weight="700">${i + 1}</text>`; }); return { svg: `<svg viewBox="${-l.W * 1.3} ${-l.D * 1.2} ${l.W * 2.6} ${l.D * 2.4}">${s}${h}</svg>`, list: lab }; }
  const k = l.D / 4.6, fs = .46 * k, rh = .66 * k, X = l.W * 1.36, H = l.D * 1.13; let h = '';
  for (const q of [-1, 1]) { const A = lab.filter(e => e.s === q).sort((a, b) => a.y - b.y); const y = A.map(e => e.y); for (let it = 0; it < 200; it++) { for (let i = 1; i < y.length; i++) { const o = rh - (y[i] - y[i - 1]); if (o > 0) { y[i - 1] -= o / 2; y[i] += o / 2; } } if (y[0] < -H) y[0] = -H; if (y.at(-1) > H) y[y.length - 1] = H; }
    const cr = (i, j) => { const x = q > 0 ? Math.max(A[i].x, A[j].x) : Math.min(A[i].x, A[j].x), f = (e, yy) => e.y + (yy - e.y) * (x - e.x) / (q * X - e.x); return (f(A[i], y[i]) - f(A[j], y[j])) * (y[i] - y[j]) < 0; }; for (let it = 0; it < 30; it++) for (let i = 0; i < A.length; i++) for (let j = i + 1; j < A.length; j++) if (cr(i, j)) [A[i], A[j]] = [A[j], A[i]];
    A.forEach((e, i) => { h += `<path d="M${e.x} ${e.y}L${q * X} ${y[i]}" class="o"/><path d="M${e.x} ${e.y}L${q * X} ${y[i]}" class="l"/><circle cx="${e.x}" cy="${e.y}" r="${.07 * k}" fill="#fff" stroke="#000" stroke-width="${.03 * k}"/><rect x="${q > 0 ? X + .05 * k : -X - .27 * k}" y="${y[i] - .13 * k}" width="${.22 * k}" height="${.26 * k}" rx="${.06 * k}" fill="${e.c}"/><text x="${q * (X + .38 * k)}" y="${y[i] + fs * .35}" font-size="${fs}" text-anchor="${q > 0 ? 'start' : 'end'}">${e.t}</text>`; }); }
  const VX = X + 10.6 * k; return { svg: `<svg viewBox="${-VX} ${-H - .3 * k} ${2 * VX} ${2 * H + .6 * k}" style="--w:${.028 * k};overflow:visible">${s}${h}</svg>`, list: lab };
}
function render() {
  const ph = innerWidth <= 760, f = figure(cur, ph);
  el.innerHTML = `<div class="ct"><b>Cross-section of the spinal cord</b>${Object.keys(LV).map(k => `<button data-k="${k}" class="${k === cur ? 'on' : ''}">${LV[k].t}</button>`).join('')}<button class="x" aria-label="Close">&times;</button></div><div class="cf2">${f.svg}</div>${ph ? `<ol>${f.list.map(q => `<li>${q.t}</li>`).join('')}</ol>` : ''}<small>Posterior is up. Left half: tracts (blue ascending, red descending). Right half: grey matter. Tract areas are schematic; in life they overlap.</small>`;
  el.onclick = (e) => { const b = e.target.closest('button'); if (!b) return; if (b.classList.contains('x')) { close(); return; } cur = b.dataset.k; render(); };
}
