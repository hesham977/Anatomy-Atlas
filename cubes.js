// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Body in cubes: the photographs of the real sections put together again as blocks that can be dug, cut and peeled. Data: data-sec/cubes (tools/cubes). */
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { t, dn } from './i18n.js?v=ui106';
const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const q in a) if (q === 'cls') e.className = a[q]; else if (q.startsWith('on')) e[q] = a[q]; else if (a[q] != null) e.setAttribute(q, a[q]); e.append(...kids.filter((k) => k != null)); return e; };
const REG = [['whole', 'r_whole'], ['head', 'gr_head'], ['thorax', 'gr_thorax'], ['abdomen', 'gr_abdomen'], ['pelvis', 'gr_pelvis'], ['knees', 'cu_knees']], GR = ['skin', 'other', 'muscles', 'bones', 'organs', 'vessels', 'nerves'], CH = 24, VER = 'c2';
let C, el = null, U = {}, R, scene, cam, ctl, V = null, reg = 'whole', sex = 'm', raf = 0, dirty = true, tool = 'look', step = 1, layer = new Set(GR), solo = 0, cut = [0, 1, 0, 1, 0, 1], job = 0, tour = 0, hot = 0, down = null, last = 0, undo = [];
export function init(ctx) { C = ctx; }
async function load(s, k) {
  const raw = await C.net.bytes(`data-sec/cubes/${s}-${k}.bin.gz?v=${VER}`, { keep: true }), u = raw[0] === 0x1f && raw[1] === 0x8b ? new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()) : raw;
  const hl = u[0] | u[1] << 8 | u[2] << 16 | u[3] << 24, H = JSON.parse(new TextDecoder().decode(u.subarray(4, 4 + hl))), [nz, ny, nx] = H.n, N = nz * ny * nx, o = 4 + hl, lab = new Uint16Array(N), lo = u.subarray(o + N, o + 2 * N), hi = u.subarray(o + 2 * N, o + 3 * N);
  for (let r = 0; r < N; r += nx) { let v = 0; for (let i = r; i < r + nx; i++) lab[i] = v = (v + (lo[i] | hi[i] << 8)) & 65535; }
  const pal = new Float32Array(768); H.pal.forEach((c, i) => { for (let d = 0; d < 3; d++) pal[(i + 1) * 3 + d] = (c[d] / 255) ** 2.2; });
  return { nz, ny, nx, N, mm: H.mm, pal, col: u.subarray(o, o + N), lab, names: H.lab, gone: new Uint8Array(N), on: new Uint8Array(N), grp: Uint8Array.from([0, ...H.lab.map((l) => GR.indexOf(l[1]))]) };
}
/* voxel (x to the left side of the body, y from front to back, z from head to foot) -> scene (x, up, front) */
const S = { b: 1, nx: 0, ny: 0, nz: 0 };                                   // block size in voxels and the size of the coarse grid
let B = null, chunks = new Map(), group = null;
function coarse() {                                                        // blocks of the chosen size, each with the colour and name of its middle voxel
  const b = S.b = step, { nx, ny, nz } = V; S.nx = Math.ceil(nx / b); S.ny = Math.ceil(ny / b); S.nz = Math.ceil(nz / b); if (b === 1) { B = { col: V.col, lab: V.lab, gone: V.gone }; return; }
  const n = S.nx * S.ny * S.nz; B = { col: new Uint8Array(n), lab: new Uint16Array(n), gone: new Uint8Array(n) }; let o = 0; const q = b >> 1;
  for (let z = 0; z < S.nz; z++) for (let y = 0; y < S.ny; y++) for (let x = 0; x < S.nx; x++, o++) { let best = -1; for (const [dx, dy, dz] of [[q, q, q], [0, 0, 0], [b - 1, b - 1, b - 1], [0, b - 1, 0], [b - 1, 0, b - 1]]) { const i = Math.min(nx - 1, x * b + dx) + nx * (Math.min(ny - 1, y * b + dy) + ny * Math.min(nz - 1, z * b + dz)); if (V.lab[i]) { best = i; break; } } if (best >= 0) { B.col[o] = V.col[best]; B.lab[o] = V.lab[best]; } }
}
let ON = null, ok = null;
function visible() { ok = new Uint8Array(V.names.length + 1); for (let i = 1; i < ok.length; i++) ok[i] = solo ? +(i === solo) : +layer.has(GR[V.grp[i]]); const n = B.lab.length; if (!ON || ON.length !== n) ON = new Uint8Array(n); const [x0, x1, y0, y1, z0, z1] = lims(), { nx, ny } = S; ON.fill(0); for (let z = z0; z < z1; z++) for (let y = y0; y < y1; y++) for (let x = x0, i = x0 + nx * (y + ny * z); x < x1; x++, i++) ON[i] = ok[B.lab[i]] && !B.gone[i]; }
const lims = () => [Math.floor(cut[0] * S.nx), Math.ceil(cut[1] * S.nx), Math.floor(cut[2] * S.ny), Math.ceil(cut[3] * S.ny), Math.floor(cut[4] * S.nz), Math.ceil(cut[5] * S.nz)];
// six faces: outward direction, the two directions along the face
const F = [[1, 0, 0, 0, 1, 0, 0, 0, 1], [-1, 0, 0, 0, 0, 1, 0, 1, 0], [0, 1, 0, 0, 0, 1, 1, 0, 0], [0, -1, 0, 1, 0, 0, 0, 0, 1], [0, 0, 1, 1, 0, 0, 0, 1, 0], [0, 0, -1, 0, 1, 0, 1, 0, 0]], AO = [0.5, 0.68, 0.85, 1];
let P0 = new Float32Array(3e5), C0 = new Uint8Array(3e5);
function mesh(cx, cy, cz) {
  const { nx, ny, nz } = S, key = cx + ',' + cy + ',' + cz; let n = 0; const st = [1, nx, nx * ny], at = (x, y, z) => x >= 0 && y >= 0 && z >= 0 && x < nx && y < ny && z < nz && ON[x + nx * (y + ny * z)];
  for (let z = cz * CH; z < Math.min(nz, cz * CH + CH); z++) for (let y = cy * CH; y < Math.min(ny, cy * CH + CH); y++) for (let x = cx * CH, i = x + nx * (y + ny * z); x < Math.min(nx, cx * CH + CH); x++, i++) {
    if (!ON[i]) continue; const c = B.col[i] * 3;
    for (const f of F) {
      const X = x + f[0], Y = y + f[1], Z = z + f[2]; if (X >= 0 && Y >= 0 && Z >= 0 && X < nx && Y < ny && Z < nz && ON[i + f[0] * st[0] + f[1] * st[1] + f[2] * st[2]]) continue;
      if ((n + 6) * 3 > P0.length) { const a = new Float32Array(P0.length * 2), b = new Uint8Array(P0.length * 2); a.set(P0); b.set(C0); P0 = a; C0 = b; }
      const v = []; for (const [a, b] of [[0, 0], [1, 0], [1, 1], [0, 1]]) { const ux = a ? 1 : -1, vx = b ? 1 : -1, s1 = at(X + f[3] * ux, Y + f[4] * ux, Z + f[5] * ux), s2 = at(X + f[6] * vx, Y + f[7] * vx, Z + f[8] * vx), s3 = at(X + f[3] * ux + f[6] * vx, Y + f[4] * ux + f[7] * vx, Z + f[5] * ux + f[8] * vx); v.push([x + (f[0] > 0) + f[3] * a + f[6] * b, y + (f[1] > 0) + f[4] * a + f[7] * b, z + (f[2] > 0) + f[5] * a + f[8] * b, AO[s1 && s2 ? 0 : 3 - !!s1 - !!s2 - !!s3]]); }
      const sh = f[1] < 0 ? 1 : f[2] < 0 ? 0.98 : f[2] > 0 ? 0.62 : f[1] > 0 ? 0.8 : 0.86, w = v[0][3] + v[2][3] > v[1][3] + v[3][3] ? [0, 1, 2, 0, 2, 3] : [1, 2, 3, 1, 3, 0];
      for (const q of w) { const e = v[q], k = n * 3; P0[k] = e[0]; P0[k + 1] = e[1]; P0[k + 2] = e[2]; const g = e[3] * sh * 255; C0[k] = V.pal[c] * g; C0[k + 1] = V.pal[c + 1] * g; C0[k + 2] = V.pal[c + 2] * g; n++; }
    }
  }
  const old = chunks.get(key); if (old) { group.remove(old); old.geometry.dispose(); chunks.delete(key); } if (!n) return; const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P0.slice(0, n * 3), 3)); g.setAttribute('color', new THREE.BufferAttribute(C0.slice(0, n * 3), 3, true)); const m = new THREE.Mesh(g, MATL); m.frustumCulled = true; group.add(m); chunks.set(key, m);
}
const MATL = new THREE.MeshBasicMaterial({ vertexColors: true, side: THREE.DoubleSide });
let queue = [];
function rebuild(all = true, box) {                                        // box: only the chunks that this part of the grid touches
  visible(); const n = [S.nx, S.ny, S.nz].map((v) => Math.ceil(v / CH)), lo = box ? box[0].map((v) => Math.max(0, Math.floor((v - 1) / CH))) : [0, 0, 0], hi = box ? box[1].map((v, d) => Math.min(n[d] - 1, Math.floor((v + 1) / CH))) : n.map((v) => v - 1), Q = [];
  for (let z = lo[2]; z <= hi[2]; z++) for (let y = lo[1]; y <= hi[1]; y++) for (let x = lo[0]; x <= hi[0]; x++) Q.push([x, y, z]); if (box) { for (const q of Q) mesh(...q); dirty = true; return; }
  const c = n[1]; Q.sort((a, b) => a[1] - b[1]); queue = Q; work(24);
}
function work(ms) { const e = performance.now() + ms; while (queue.length && performance.now() < e) mesh(...queue.shift()); dirty = true; }
function place() { const s = S.b, k = V.mm / 1000; group.scale.set(k * s, -k * s, -k * s); group.rotation.set(0, 0, 0); group.position.set(-V.nx * k / 2, V.nz * k / 2, V.ny * k / 2); group.matrixAutoUpdate = false; group.matrix.set(k * s, 0, 0, -V.nx * k / 2, 0, 0, -k * s, V.nz * k / 2, 0, -k * s, 0, V.ny * k / 2, 0, 0, 0, 1); group.updateMatrixWorld(true); }
async function use(s, k) {
  const my = ++job; U.wait.hidden = false; try { const d = await load(s, k); if (my !== job) return; V = d; sex = s; reg = k; solo = 0; hot = 0; undo = []; cut = [0, 1, 0, 1, 0, 1]; layer = new Set(GR); step = 1; for (const m of chunks.values()) m.geometry.dispose(); chunks.clear(); group.clear(); coarse(); place(); rebuild(); view(); ui(); list(); try { history.replaceState(null, '', `#cubes=${s}.${k}`); } catch { /* framed page */ } } finally { if (my === job) U.wait.hidden = true; }
}
function view(az = 28, up = 12) { const k = V.mm / 1000, H = Math.max(V.nz * k, V.nx * k / Math.max(0.5, cam.aspect)), d = H * 1.92 + V.ny * k / 2, a = az * Math.PI / 180, b = up * Math.PI / 180; ctl.target.set(0, 0, 0); cam.position.set(Math.sin(a) * Math.cos(b) * d, Math.sin(b) * d, Math.cos(a) * Math.cos(b) * d); ctl.minDistance = 0.05; ctl.maxDistance = d * 2.2; ctl.update(); dirty = true; }

/* ------------------------------------------------------------------ picking: walk through the grid */
const ray = new THREE.Raycaster(), inv = new THREE.Matrix4(), o3 = new THREE.Vector3(), d3 = new THREE.Vector3();
function hit(e) {
  const r = U.cv.getBoundingClientRect(); ray.setFromCamera({ x: (e.clientX - r.left) / r.width * 2 - 1, y: 1 - (e.clientY - r.top) / r.height * 2 }, cam); inv.copy(group.matrixWorld).invert(); o3.copy(ray.ray.origin).applyMatrix4(inv); d3.copy(ray.ray.direction).transformDirection(inv); const N = [S.nx, S.ny, S.nz], o = o3.toArray(), d = d3.toArray().map((v) => v || 1e-9); let t0 = 0, t1 = 1e9;
  for (let a = 0; a < 3; a++) { let p = (0 - o[a]) / d[a], q = (N[a] - o[a]) / d[a]; if (p > q) [p, q] = [q, p]; t0 = Math.max(t0, p); t1 = Math.min(t1, q); } if (t0 >= t1) return null;
  const p = o.map((v, a) => v + d[a] * (t0 + 1e-4)), c = p.map((v, a) => Math.max(0, Math.min(N[a] - 1, Math.floor(v)))), s = d.map((v) => v > 0 ? 1 : -1), dt = d.map((v) => Math.abs(1 / v)), tm = c.map((v, a) => (v + (d[a] > 0 ? 1 : 0) - o[a]) / d[a]);
  for (let g = 0; g < 2500; g++) { const i = c[0] + S.nx * (c[1] + S.ny * c[2]); if (ON[i]) return { c: c.slice(), i, lab: B.lab[i] }; const a = tm[0] < tm[1] ? (tm[0] < tm[2] ? 0 : 2) : tm[1] < tm[2] ? 1 : 2; c[a] += s[a]; tm[a] += dt[a]; if (c[a] < 0 || c[a] >= N[a]) return null; } return null;
}
function dig(q) { const r = Math.max(2, Math.round(U.rad.value / S.b)), [x, y, z] = q.c, now = []; for (let c = -r; c <= r; c++) for (let b = -r; b <= r; b++) for (let a = -r; a <= r; a++) { if (a * a + b * b + c * c > r * r + 1) continue; const X = x + a, Y = y + b, Z = z + c; if (X < 0 || Y < 0 || Z < 0 || X >= S.nx || Y >= S.ny || Z >= S.nz) continue; const i = X + S.nx * (Y + S.ny * Z); if (ON[i]) { B.gone[i] = 1; now.push(i); } } if (now.length) { undo.push(now); if (undo.length > 60) undo.shift(); rebuild(false, [[x - r, y - r, z - r], [x + r, y + r, z + r]]); ui(); } }

/* ------------------------------------------------------------------ page */
function build() {
  const btn = (x, on, cls) => h('button', { type: 'button', onclick: on, cls: cls || null }, x), seg = (...k) => h('div', { cls: 'cuSeg', role: 'group' }, ...k);
  U = {}; U.cv = h('canvas', { tabindex: 0, 'aria-label': t('cu_title') }); U.tip = h('div', { cls: 'stip', hidden: '' }); U.wait = h('i', { cls: 'swait', hidden: '' }); U.reg = seg(...REG.map(([k, n]) => btn(t(n), () => use(sex, k).catch(C.error)))); U.sex = seg(...['m', 'f'].map((s) => btn(t(s === 'm' ? 'male' : 'female'), () => use(s, reg).catch(C.error))));
  U.tool = seg(...[['look', 'cu_look'], ['dig', 'cu_dig']].map(([k, n]) => btn(t(n), () => { tool = k; ui(); }))); U.rad = h('input', { type: 'range', min: 2, max: 14, value: 5, 'aria-label': t('cu_size') }); U.size = seg(...[1, 2, 3].map((b) => btn('', () => { step = b; coarse(); undo = []; chunks.forEach((m) => { group.remove(m); m.geometry.dispose(); }); chunks.clear(); place(); rebuild(); ui(); })));
  U.lay = h('div', { cls: 'cuLay' }, ...GR.map((g) => h('button', { type: 'button', 'data-g': g, onclick: () => { layer.has(g) ? layer.delete(g) : layer.add(g); solo = 0; rebuild(); ui(); } }, t('cu_' + g)))); const sl = (k, n) => { const i = h('input', { type: 'range', min: 0, max: 1000, value: k % 2 ? 1000 : 0, 'aria-label': n, oninput: () => { const v = +i.value / 1000; cut[k] = k % 2 ? Math.max(v, cut[k - 1] + 0.01) : Math.min(v, cut[k + 1] - 0.01); clearTimeout(sl.t); sl.t = setTimeout(() => rebuild(), 25); } }); return i; };
  U.cuts = [2, 3, 0, 1, 4, 5].map((k) => sl(k, t('cu_cut'))); const CN = ['d_front', 'd_back', 'd_right', 'd_left', 'd_top', 'cu_bottom'];
  U.undo = btn(t('dis_undo'), () => { const a = undo.pop(); if (a) { for (const i of a) B.gone[i] = 0; rebuild(); ui(); } }); U.q = h('input', { type: 'search', placeholder: t('lib_search'), 'aria-label': t('lib_search'), oninput: () => list() }); U.list = h('div', { cls: 'cuList' }); U.cap = h('p', { cls: 'cuCap', hidden: '' });
  U.tour = btn(t('cu_tour'), () => (tour ? stopTour() : startTour()));
  el = h('section', { id: 'cubeView', hidden: '' }, h('header', {}, h('h2', {}, t('cu_title')), U.sex, U.reg, h('span', { cls: 'sgap' }), btn('×', close, 'libX')), h('div', { cls: 'cuB' }, h('div', { cls: 'cuStage' }, U.cv, U.tip, U.wait, U.cap), h('aside', {},
    h('div', { cls: 'cuRow' }, U.tool, U.tour), U.radRow = h('label', { cls: 'cuR' }, h('span', {}, t('cu_size')), U.rad), h('h4', {}, t('cu_block')), U.size, h('h4', {}, t('cu_layers')), U.lay, h('h4', {}, t('cu_cut')), h('div', { cls: 'cuCuts' }, ...U.cuts.map((c, i) => h('label', {}, h('span', {}, t(CN[i])), c))), h('div', { cls: 'cuRow' }, U.undo, btn(t('cu_reset'), reset)), h('h4', {}, t('cu_only')), U.q, U.list)), h('footer', { dir: 'ltr' }, 'Visible Human Project. Courtesy of the U.S. National Library of Medicine. Colours and names: this atlas.'));
  document.body.append(el); R = new THREE.WebGLRenderer({ canvas: U.cv, antialias: true, powerPreference: 'high-performance' }); R.outputColorSpace = THREE.SRGBColorSpace; scene = new THREE.Scene(); scene.background = new THREE.Color('#0d1015'); cam = new THREE.PerspectiveCamera(32, 1, 0.01, 30); ctl = new OrbitControls(cam, U.cv); ctl.enableDamping = true; ctl.dampingFactor = 0.1; ctl.addEventListener('change', () => { dirty = true; }); group = new THREE.Group(); scene.add(group); events();
}
function reset() { stopTour(); B.gone.fill(0); undo = []; solo = 0; layer = new Set(GR); cut = [0, 1, 0, 1, 0, 1]; rebuild(); ui(); view(); }
function ui() {
  const on = (box, i) => [...box.children].forEach((b, k) => b.classList.toggle('on', k === i)); on(U.reg, REG.findIndex((r) => r[0] === reg)); on(U.sex, sex === 'm' ? 0 : 1); on(U.tool, tool === 'dig' ? 1 : 0); on(U.size, step - 1); [...U.size.children].forEach((b, i) => { b.textContent = `${V.mm * (i + 1)} mm`; }); for (const b of U.lay.children) b.classList.toggle('on', !solo && layer.has(b.dataset.g)); [2, 3, 0, 1, 4, 5].forEach((k, i) => { U.cuts[i].value = cut[k] * 1000; }); U.undo.disabled = !undo.length; U.radRow.hidden = tool !== 'dig'; U.cv.style.cursor = tool === 'dig' ? 'crosshair' : 'grab'; U.tour.classList.toggle('on', !!tour); for (const b of U.list.children) b.classList.toggle('on', +b.dataset.i === solo);
}
function list() { const q = U.q.value.trim().toLowerCase(), A = V.names.map((l, i) => [dn(l[0]), i + 1, l]).filter(([n, , l]) => !q || n.toLowerCase().includes(q) || l[0].toLowerCase().includes(q)).sort((a, b) => a[0].localeCompare(b[0])); U.list.replaceChildren(...A.map(([n, i]) => h('button', { type: 'button', 'data-i': i, cls: i === solo ? 'on' : '', dir: 'auto', onclick: () => { solo = solo === i ? 0 : i; rebuild(); ui(); } }, n))); }
// the tour takes the body apart in steps
const TOUR = { base: [['cu_t1', {}], ['cu_t2', { cut: [0, 1, 0.5, 1, 0, 1], v: [18, 8] }], ['cu_t3', { off: ['skin', 'other'], v: [30, 10] }], ['cu_t4', { off: ['skin', 'other', 'muscles'], v: [-24, 8] }], ['cu_t5', { off: ['skin', 'other', 'muscles', 'bones'], v: [12, 6] }], ['cu_t6', { off: ['skin', 'other', 'muscles', 'organs', 'vessels', 'nerves'], v: [26, 10] }], ['cu_t7', { cut: [0.5, 1, 0, 1, 0, 1], v: [-70, 8] }]] };
function startTour() { let i = 0; const go = () => { if (!el || el.hidden) return stopTour(); const [k, q] = TOUR.base[i]; solo = 0; layer = new Set(GR.filter((g) => !(q.off || []).includes(g))); cut = q.cut ? q.cut.slice() : [0, 1, 0, 1, 0, 1]; rebuild(); view(...(q.v || [28, 12])); U.cap.hidden = false; U.cap.textContent = `${i + 1} / ${TOUR.base.length}  ${t(k)}`; ui(); i = (i + 1) % TOUR.base.length; tour = setTimeout(i ? go : () => { reset(); }, 5200); }; tour = 1; go(); }
function stopTour() { clearTimeout(tour); tour = 0; if (U.cap) U.cap.hidden = true; if (V) ui(); }
function events() {
  const cv = U.cv; cv.addEventListener('pointerdown', (e) => { if (tour) stopTour(); down = { x: e.clientX, y: e.clientY, moved: false }; if (tool === 'dig' && e.button === 0) { const q = hit(e); if (q) { ctl.enabled = false; down.dig = true; dig(q); last = performance.now(); } } }, true);
  cv.addEventListener('pointermove', (e) => { if (down) { if (down.dig && performance.now() - last > 45) { last = performance.now(); const q = hit(e); if (q) dig(q); } U.tip.hidden = true; return; } if (e.pointerType !== 'mouse' || performance.now() - last < 40 || !V) return; last = performance.now(); say(hit(e), e); });
  const up = (e) => { const d = down; down = null; ctl.enabled = true; if (d && !d.dig && Math.hypot(e.clientX - d.x, e.clientY - d.y) < 6 && V) { const q = hit(e); say(q, e); if (q && tool === 'look' && e.pointerType === 'mouse') { solo = solo ? 0 : q.lab; rebuild(); ui(); U.list.querySelector('.on')?.scrollIntoView({ block: 'nearest' }); } } }; cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', () => { down = null; ctl.enabled = true; }); cv.addEventListener('pointerleave', () => { U.tip.hidden = true; });
  if (!events.on) { events.on = true; addEventListener('keydown', (e) => { if (el && !el.hidden && e.key === 'Escape') { e.stopImmediatePropagation(); if (solo) { solo = 0; rebuild(); ui(); } else close(); } }, true); }
}
function say(q, e) { U.tip.hidden = !q; if (!q) return; const r = U.cv.getBoundingClientRect(); U.tip.textContent = dn(V.names[q.lab - 1][0]); U.tip.style.transform = `translate(${Math.min(e.clientX - r.left + 14, r.width - U.tip.offsetWidth - 8)}px,${Math.max(4, e.clientY - r.top - 34)}px)`; }
function loop() { raf = requestAnimationFrame(loop); if (!V) return; if (queue.length) work(14); ctl.update(); const b = U.cv.parentElement.getBoundingClientRect(), dp = Math.min(devicePixelRatio || 1, 2); if (U.cv.width !== Math.round(b.width * dp) || U.cv.height !== Math.round(b.height * dp)) { R.setPixelRatio(dp); R.setSize(b.width, b.height, false); cam.aspect = b.width / Math.max(1, b.height); cam.updateProjectionMatrix(); dirty = true; } if (dirty) { dirty = false; R.render(scene, cam); } }
export async function open(arg = '') { const m = /^([mf])\.([a-z]+)$/.exec(arg); if (!el) build(); el.hidden = false; document.body.classList.add('lib'); cancelAnimationFrame(raf); loop(); await new Promise((f) => setTimeout(f, 30)); const s = m ? m[1] : V ? sex : C.sex() === 'female' ? 'f' : 'm', k = m && REG.some((r) => r[0] === m[2]) ? m[2] : reg; if (!V || V && (s !== sex || k !== reg)) await use(s, k); else history.replaceState(null, '', `#cubes=${s}.${k}`); }
export function close() { if (!el) return; stopTour(); cancelAnimationFrame(raf); el.hidden = true; document.body.classList.remove('lib'); if (/^#cubes/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); }
export function langChanged() { if (!el) return; const was = !el.hidden; stopTour(); cancelAnimationFrame(raf); R.dispose(); for (const m of chunks.values()) m.geometry.dispose(); chunks.clear(); el.remove(); el = null; V = null; if (was) open(`${sex}.${reg}`).catch(C.error); }
