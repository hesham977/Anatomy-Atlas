/* Brain sections and names, spinal cord, cranial nerves and tracts.
   1. Section: the cut face of the brain is drawn from a 0.5 mm label volume (Allen Human Reference Atlas 3D, 2020, CC BY 4.0), so every nucleus, capsule and gyrus
      has its own clean area with a name and a leader line. The three planes are the brain's own axial, coronal and sagittal planes.
   2. Names: on the whole brain, the structures that are visible from the current side are named the same way. */
import { TRACTS, tractOf, ORDC, ORDN } from './tracts.js?v=ui115';
import * as nm from './namemode.js?v=ui115';
import { tb } from './i18n.js?v=ui115';
let C = null;                                         // three.js objects and helpers handed over by app.js
let D = null, vol = null, loading = null;             // description, label volume
let hiL = 0, quads = [], tex = null, cv = null, cur = null;    // cut face
let items = [], svg = null, spots = [], hot = null;
const PXV = 4;                                        // texture pixels per voxel
export const RANGE = { tra: [-62, 78], cor: [-100, 66], sag: [-66, 66] };
export const LEVELS = {
  tra: [[44, 'Centrum semiovale'], [24, 'Lateral ventricles'], [5, 'Internal capsule & basal nuclei'], [-13, 'Midbrain'], [-28, 'Pons'], [-50, 'Medulla']],
  cor: [[14, 'Head of caudate'], [0, 'Anterior commissure'], [-10, 'Internal capsule & basal nuclei'], [-26, 'Thalamus & hippocampus'], [-60, 'Cerebellum']],
  sag: [[0, 'Midline'], [-11, 'Caudate & thalamus'], [-23, 'Lentiform nucleus'], [-37, 'Insula']],
};
export const START = { tra: 5, cor: -10, sag: 0 };
let natural = true;                                   // natural colours of a fresh section, or one colour per structure

export function init(ctx) {
  C = ctx;
  svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.id = 'secLabels'; document.body.appendChild(svg);
}
export const ready = () => kind === 'repro' || !!vol;
export async function load() {
  if (vol) return; if (loading) return loading;
  loading = (async () => {
    const d = await C.net.json(`data/brain_vol.json?v=${C.ver}`);
    vol = new Uint8Array(await C.inflate(await C.net.bytes(`${d.file}?v=${C.ver}`))); D = d;
    const hex = (c) => [parseInt(c.slice(1, 3), 16), parseInt(c.slice(3, 5), 16), parseInt(c.slice(5, 7), 16)];
    D.rgb = D.col.map(hex); D.kind = D.names.map(kindOf); D.nat = D.names.map((n, i) => hex(NAT.find(e => e[0].test(n))?.[1] || (D.kind[i] === 1 ? '#c98f78' : '#d2a084')));
  })();
  try { await loading; } finally { loading = null; }
}

// natural colours: grey matter brown-pink, white matter cream, nuclei in the tones they have on a fresh brain
const NAT = [[/^Head of caudate|^Body of caudate|^Tail of caudate|utamen|accumbens/, '#b3745f'], [/^External segment/, '#cf9b7d'], [/^Internal segment/, '#dcb294'], [/^Claustrum/, '#b67a65'], [/ventricle|aqueduct|Central canal/, '#4a3a4c'], [/internal capsule/, '#fbf1dd'],
  [/^External capsule|^Extreme capsule/, '#f6e8d4'], [/orpus callosum|ornix|ommissure|Forceps|tract$|radiation/, '#fcf4e4'], [/White matter/, '#f4e6d2'], [/Septum/, '#e9d6c2'], [/^Substantia nigra/, '#5d4540'], [/^Red nucleus/, '#c9705c'], [/^Subthalamic|^Zona/, '#bb8169'],
  [/^Pulvinar|^Lateral (dorsal|posterior)/, '#c58c74'], [/^Mediodorsal|^Anterior nuclear/, '#bd8069'], [/^Ventral/, '#cc967c'], [/thalamus|Interthalamic|geniculate|Habenul/, '#c78e75'], [/^Pineal/, '#b8866a'], [/peduncle|^Basilar|^Pyramid/, '#f0dfc8'], [/olive|Deep cerebellar/, '#c08a70'],
  [/tegmentum|colliculus|retectal/, '#dcbb9f'], [/hippocamp/, '#bd8068'], [/amygdal|ambiens/i, '#c58b73'], [/cerebell/, '#c98d74']];
// 1 = cortex, 2 = white matter, 3 = nuclei and the rest, 4 = fluid
const kindOf = (n) => !n ? 0 : /ventricle|aqueduct|Central canal/.test(n) ? 4 : /hite matter|capsule|orpus callosum|ornix|ommissure|Forceps|radiation|peduncle|tract/.test(n) ? 2 : /gyr|lobule|cuneus|pole|operc|planum|insula|insular|cerebellum|vermis/i.test(n) && !/nucle/.test(n) ? 1 : 3;

/* ---------------------------------------------------------------- geometry: brain millimetres <-> body metres */
const mats = {};
function mat(side) {                                  // side 'L' = right half of the body, as in the part ids of the source
  const k = C.sex() + side; if (mats[k]) return mats[k];
  const m = D.m[C.sex()][side], f = new C.THREE.Matrix4().set(...m[0], ...m[1], ...m[2], 0, 0, 0, 1);
  return (mats[k] = { f, i: f.clone().invert() });
}
const _p = () => new C.THREE.Vector3();
// signed position: x < 0 is the right half
function toBody(x, y, z) { return _p().set(-Math.abs(x), y, z).applyMatrix4(mat(x <= 0 ? 'L' : 'R').i); }
const ROW = { sag: 0, cor: 1, tra: 2 };
export function normal(axis) {
  if (axis === 'sag') return _p().set(1, 0, 0);
  const a = mat('L').f.elements, b = mat('R').f.elements, r = ROW[axis]; return _p().set(0, a[r + 4] + b[r + 4], a[r + 8] + b[r + 8]).normalize();
}
export function setPlane(plane, axis, mm) {           // keeps the lower / posterior / right part
  const n = normal(axis), p = axis === 'sag' ? toBody(mm, -20, 5) : axis === 'cor' ? toBody(-20, mm, 5) : toBody(-20, -20, mm);
  plane.normal.copy(n).negate(); plane.constant = n.dot(p);
  if (axis !== 'sag') { const q = axis === 'cor' ? toBody(20, mm, 5) : toBody(20, -20, mm); plane.constant = Math.min(plane.constant, n.dot(q)); }
  plane.constant -= 0.0011;
}
export const centre = () => toBody(0, -17, 6).setX(0);

/* ---------------------------------------------------------------- the cut face */
function labelGrid(axis, mm) {
  const [nx, ny, nz] = D.dim, o = D.org, W = axis === 'sag' ? ny : nx, H = axis === 'tra' ? ny : nz;
  const x = axis === 'sag' ? -Math.max(1.6, Math.abs(mm)) : mm, r = ROW[axis];
  const k = Math.max(0, Math.min(D.dim[r] - 1, Math.round((x - o[r]) / D.vox))), g = new Uint8Array(W * H);
  const mid = axis === 'sag' && Math.abs(mm) < 1.6, k2 = Math.round((-3.6 - o[0]) / D.vox), k1 = Math.round((-1 - o[0]) / D.vox);
  for (let v = 0; v < H; v++) for (let u = 0; u < W; u++) {
    if (mid) { const b = (v * ny + u) * nx, m = vol[b + k1], c = vol[b + k2]; g[v * W + u] = m && D.kind[m] !== 1 ? m : D.kind[c] === 1 || (!m && D.kind[c] === 2) ? c : m; continue; }   // midline: the medial cortex lies a little to the side
    g[v * W + u] = axis === 'tra' ? vol[(k * ny + v) * nx + u] : axis === 'cor' ? vol[(v * ny + k) * nx + u] : vol[(v * ny + u) * nx + k];
  }
  return { g, W, H };
}
const NOISE = (() => { const n = new Float32Array(65536); let q = 7; for (let i = 0; i < n.length; i++) { q = (q * 1103515245 + 12345) & 0x7fffffff; n[i] = q / 0x7fffffff - 0.5; } return n; })();
const vn = (x, y) => { const i = Math.floor(x), j = Math.floor(y), f = x - i, g = y - j, a = f * f * (3 - 2 * f), b = g * g * (3 - 2 * g), N = (p, q) => NOISE[((q & 255) << 8) | (p & 255)]; return (N(i, j) * (1 - a) + N(i + 1, j) * a) * (1 - b) + (N(i, j + 1) * (1 - a) + N(i + 1, j + 1) * a) * b; };
function depthMap({ g, W, H }) {                       // distance of every cortex cell from the outer surface and from the white matter, in cells
  const K = D.kind, out = new Float32Array(W * H).fill(99), inn = new Float32Array(W * H).fill(99);
  for (let i = 0; i < g.length; i++) { const k = K[g[i]]; if (!g[i]) out[i] = 0; if (k === 2) inn[i] = 0; }
  const sweep = (d) => { for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x; if (x) d[i] = Math.min(d[i], d[i - 1] + 1); if (y) d[i] = Math.min(d[i], d[i - W] + 1); if (x && y) d[i] = Math.min(d[i], d[i - W - 1] + 1.41); if (y && x < W - 1) d[i] = Math.min(d[i], d[i - W + 1] + 1.41); }
    for (let y = H - 1; y >= 0; y--) for (let x = W - 1; x >= 0; x--) { const i = y * W + x; if (x < W - 1) d[i] = Math.min(d[i], d[i + 1] + 1); if (y < H - 1) d[i] = Math.min(d[i], d[i + W] + 1); if (x < W - 1 && y < H - 1) d[i] = Math.min(d[i], d[i + W + 1] + 1.41); if (x && y < H - 1) d[i] = Math.min(d[i], d[i + W - 1] + 1.41); } };
  sweep(out); sweep(inn); return { out, inn };
}
function paint(G, hi) {                               // smooth outlines: every pixel takes the label with the largest weight around it
  const { g, W, H } = G, w = W * PXV, h = H * PXV, K = D.kind, pal = natural ? D.nat : D.rgb; if (!G.d) G.d = depthMap(G); const dO = G.d.out, dI = G.d.inn;
  if (!cv) cv = document.createElement('canvas');
  if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h; tex?.dispose(); }
  const c2 = cv.getContext('2d'), im = c2.createImageData(w, h), a = im.data, B = [];
  for (let s = 0; s < PXV; s++) { const f = (s + 0.5) / PXV; B.push([0.5 * (1 - f) * (1 - f), 0.75 - (f - 0.5) * (f - 0.5), 0.5 * f * f]); }
  const lb = new Uint8Array(9), wt = new Float32Array(9), nb = new Uint8Array(9);
  for (let v = 0; v < H; v++) for (let u = 0; u < W; u++) {
    const ci = v * W + u, c = g[ci]; let same = true, q9 = 0;
    for (let j = -1; j < 2; j++) for (let i = -1; i < 2; i++) { const uu = Math.min(W - 1, Math.max(0, u + i)), vv = Math.min(H - 1, Math.max(0, v + j)), q = g[vv * W + uu]; nb[q9++] = q; if (q !== c) same = false; }
    if (same && !c) continue;
    const cort = dO[ci] / Math.max(1, dO[ci] + dI[ci]);        // 0 at the surface of the cortex, 1 at the white matter
    for (let sy = 0; sy < PXV; sy++) for (let sx = 0; sx < PXV; sx++) {
      let l1 = c, l2 = c, w1 = 1, w2 = 0;
      if (!same) {
        let n = 0;
        for (let j = 0, q = 0; j < 3; j++) for (let i = 0; i < 3; i++, q++) { const ww = B[sy][j] * B[sx][i], l = nb[q]; let t = 0; while (t < n && lb[t] !== l) t++; if (t === n) { lb[n] = l; wt[n++] = 0; } wt[t] += ww; }
        w1 = 0; w2 = 0; for (let t = 0; t < n; t++) if (wt[t] > w1) { w2 = w1; l2 = l1; w1 = wt[t]; l1 = lb[t]; } else if (wt[t] > w2) { w2 = wt[t]; l2 = lb[t]; }
      }
      const X = u * PXV + sx, Y = v * PXV + sy, px = ((h - 1 - Y) * w + X) * 4, d = w1 - w2;
      if (!l1) { if (d < 0.1 && l2) { const q = pal[l2]; a[px] = q[0] * .42; a[px + 1] = q[1] * .38; a[px + 2] = q[2] * .38; a[px + 3] = 255 * (0.5 - d * 5); } continue; }
      const k1 = K[l1], k2 = K[l2], q = pal[l1]; let k = 1;
      if (natural) {
        const nn = vn(X / 5.3, Y / 5.3) * 0.6 + vn(X / 1.9, Y / 1.9) * 0.4;
        if (k1 === 1) k = 0.86 + 0.2 * cort + nn * 0.10; else if (k1 === 2) k = 0.985 + nn * 0.045; else if (k1 === 4) k = 0.9 + nn * 0.1; else k = 0.98 + nn * 0.13;
        if (l2 !== l1 && d < 0.34) { const e = 1 - d / 0.34; if (!l2) k *= 1 - 0.34 * e; else if (k1 !== k2) k *= 1 - 0.13 * e; else if (k1 === 3 || (k1 === 1 && D.par?.[l1] !== D.par?.[l2])) k *= 1 - 0.07 * e; }
        if (l2 !== l1 && l2 && d < 0.5 && k1 !== k2) { const o = pal[l2], m = 0.5 - d; a[px] = (q[0] * (1 - m) + o[0] * m) * k; a[px + 1] = (q[1] * (1 - m) + o[1] * m) * k; a[px + 2] = (q[2] * (1 - m) + o[2] * m) * k; if (hi && l1 !== hi) { a[px] *= .84; a[px + 1] *= .84; a[px + 2] *= .84; } a[px + 3] = 255; continue; }
      } else k = l2 === l1 || d > 0.2 ? 1 : 0.62 + 1.9 * d;
      if (hi) { if (l1 === hi) { const y = natural ? 0.45 : 0; a[px] = (q[0] * (1 - y) + 255 * y) * k; a[px + 1] = (q[1] * (1 - y) + 190 * y) * k; a[px + 2] = (q[2] * (1 - y) + 60 * y) * k; a[px + 3] = 255; continue; } k *= 0.84; }
      a[px] = q[0] * k; a[px + 1] = q[1] * k; a[px + 2] = q[2] * k; a[px + 3] = 255;
    }
  }
  c2.putImageData(im, 0, 0);
}
function buildQuads(axis, mm) {
  const { THREE } = C, [nx, ny, nz] = D.dim, o = D.org, v = D.vox, x0 = o[0] - v / 2, y0 = o[1] - v / 2, y1 = y0 + ny * v, z0 = o[2] - v / 2, z1 = z0 + nz * v;
  if (!tex) { tex = new THREE.CanvasTexture(cv); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8; }
  const sides = axis === 'sag' ? [mm <= 0 ? -1 : 1] : [-1, 1];
  while (quads.length < 2) {
    const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(12), 3)); g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array([0, 0, 1, 0, 1, 1, 0, 1]), 2)); g.setIndex([0, 1, 2, 0, 2, 3]);
    const m = new THREE.Mesh(g, new THREE.MeshBasicMaterial({ map: tex, transparent: true, alphaTest: 0.35, side: THREE.DoubleSide, toneMapped: false })); m.frustumCulled = false; m.renderOrder = 5; m.visible = false; C.scene.add(m); quads.push(m);
  }
  const off = normal(axis).multiplyScalar(0.0003);
  quads.forEach((m, i) => {
    m.visible = i < sides.length; if (!m.visible) return; const s = sides[i], P = m.geometry.attributes.position;
    // the medial edge of each half is drawn up to the midline so the two halves meet
    const X = axis === 'sag' ? mm : 0, xm = x0 + nx * v;
    const pt = axis === 'tra' ? [[x0, y0, mm], [xm, y0, mm], [xm, y1, mm], [x0, y1, mm]] : axis === 'cor' ? [[x0, mm, z0], [xm, mm, z0], [xm, mm, z1], [x0, mm, z1]] : [[X, y0, z0], [X, y1, z0], [X, y1, z1], [X, y0, z1]];
    const M = mat(s < 0 ? 'L' : 'R').i;
    pt.forEach((q, j) => { const p = _p().set(axis === 'sag' ? -Math.abs(q[0]) : q[0], q[1], q[2]).applyMatrix4(M).add(off); P.setXYZ(j, p.x, p.y, p.z); });
    P.needsUpdate = true; m.geometry.computeBoundingSphere(); m.userData.side = s;
  });
}
export function show(axis, mm) {
  if (!vol) return;
  const G = labelGrid(axis, mm); hiL = 0; cur = { axis, mm, G };
  paint(G, 0);
  buildQuads(axis, mm); tex.needsUpdate = true; sectionItems(); C.markDirty();
}
export function hide() { if (!cur) return; cur = null; for (const q of quads) q.visible = false; items = []; surfDue = 0; draw(); C.markDirty(); }
export const active = () => !!cur;
export const nameOf = (l) => D.names[l];
export function setNatural(on) { natural = on; if (cur) { paint(cur.G, 0); tex.needsUpdate = true; C.markDirty(); } }
export const isNatural = () => natural;
// label under the pointer: { id, name }
export function pick(ray) {
  if (!cur) return null;
  for (const h of ray.intersectObjects(quads.filter(q => q.visible), false)) {
    const { g, W, H } = cur.G, u = Math.min(W - 1, Math.floor(h.uv.x * W)), v = Math.min(H - 1, Math.floor(h.uv.y * H)), l = g[v * W + u];
    if (l) return { label: l, id: partId(l, h.object.userData.side < 0 ? 'L' : 'R') };
  }
  return null;
}
function partId(l, s) {
  while (D.par[l]) l = D.par[l];
  const pre = C.sex() === 'male' ? 'HB_' : 'Allen_', b = D.ids[l]; let id = `${pre}${b}_${s}`;
  if (!C.partById.has(id)) id = `${pre}${b.replace('precentral_gyrus', 'primary_motor_cortex')}_${s}`;
  return C.partById.has(id) ? id : null;
}
export function highlight(label) { if (!cur || label === hiL) return; hiL = label; paint(cur.G, label); tex.needsUpdate = true; C.markDirty(); }

/* ---------------------------------------------------------------- names */
const DEEP = [   // [pattern on the structure name, label]; the order is the order of importance when there is not enough room
  [/^Head of caudate/, 'Caudate nucleus, head'], [/^Anterior limb of/, 'Internal capsule, anterior limb'], [/^Genu of internal/, 'Internal capsule, genu'], [/^Posterior limb of/, 'Internal capsule, posterior limb'], [/^Retrolent/, 'Internal capsule, retrolenticular part'],
  [/utamen/, 'Lentiform nucleus: putamen'], [/^External segment of globus/, 'Lentiform nucleus: globus pallidus, external'], [/^Internal segment of globus/, 'Lentiform nucleus: globus pallidus, internal'],
  [/\bthalamus$|^Midline nuclear/i, 'Thalamus'], [/^External capsule/, 'External capsule'], [/^Claustrum/, 'Claustrum'], [/^Extreme capsule/, 'Extreme capsule'], [/insular gyri|^Limen|insular cortex/, 'Insula'],
  [/^Genu of corpus/, 'Corpus callosum, genu', 1], [/^Splenium/, 'Corpus callosum, splenium', 1], [/^Trunk of corpus/, 'Corpus callosum, trunk', 1], [/^Rostrum/, 'Corpus callosum, rostrum', 1], [/^Forceps minor/, 'Forceps minor (anterior)', 1], [/^Forceps major/, 'Forceps major (posterior)', 1],
  [/^Septum/, 'Septum pellucidum', 1], [/^Column of/, 'Column of fornix', 1], [/^Body of fornix/, 'Body of fornix', 1], [/^Crus of fornix/, 'Crus of fornix', 1], [/^Interthal/, 'Interthalamic adhesion', 1], [/^Third ventricle/, 'Third ventricle', 1],
  [/^Anterior horn/, 'Lateral ventricle, anterior horn', 1], [/^Body of lateral/, 'Lateral ventricle, body', 1], [/^Atrium/, 'Lateral ventricle, atrium (collateral trigone)', 1], [/^Posterior horn/, 'Lateral ventricle, posterior horn', 1], [/^Inferior horn/, 'Lateral ventricle, inferior horn'],
  [/^Fourth ventricle/, 'Fourth ventricle', 1], [/^Cerebral aqueduct/, 'Cerebral aqueduct', 1], [/^Red nucleus/, 'Red nucleus'], [/^Substantia nigra/, 'Substantia nigra'], [/^Cerebral peduncle/, 'Cerebral peduncle (crus cerebri)'], [/^Basilar pons/, 'Basilar part of pons'], [/^Pontine tegmentum/, 'Tegmentum of pons', 1],
  [/^Middle cerebellar/, 'Middle cerebellar peduncle'], [/^Pyramid/, 'Pyramid of medulla'], [/^Inferior olive/, 'Inferior olivary nucleus'], [/^Deep cerebellar/, 'Deep cerebellar nuclei (dentate and others)'],
  [/hippocampus$/, 'Hippocampus'], [/amygdal|of amygdala/i, 'Amygdaloid body'], [/^Tail of caudate/, 'Caudate nucleus, tail'], [/^Body of caudate/, 'Caudate nucleus, body'], [/hypothalamus$/i, 'Hypothalamus'], [/^Subthalamic/, 'Subthalamic nucleus'], [/^Anterior commissure/, 'Anterior commissure'],
  [/^Superior colliculus/, 'Superior colliculus', 1], [/^Inferior colliculus/, 'Inferior colliculus', 1], [/^Pineal/, 'Pineal body', 1], [/^Habenular/, 'Habenula', 1], [/^Optic radiation/, 'Optic radiation'], [/^Nucleus accumbens/, 'Nucleus accumbens'], [/^Septal/, 'Septal nuclei', 1],
  [/^Midbrain tegmentum/, 'Tegmentum of midbrain', 1], [/^Superior cerebellar/, 'Superior cerebellar peduncle'], [/^Inferior cerebellar/, 'Inferior cerebellar peduncle'], [/^Cerebellar vermis/, 'Vermis of cerebellum', 1], [/^Tegmentum of medulla/, 'Tegmentum of medulla'], [/^Optic tract/, 'Optic tract'], [/^Olfactory tract/, 'Olfactory tract'],
];
const short = (n) => n.replace(/ \((primary[^)]*|Heschl's gyrus|rostral part[^)]*|gyrus rectus|brachium[^)]*)\)/, '').replace(/^Occipitotemporal fusiform gyrus, temporal part$/, 'Fusiform gyrus').replace(/^Occipital fusiform gyrus$/, 'Fusiform gyrus').replace(/^Lateral hemisphere of cerebellum$/, 'Cerebellar hemisphere').replace(/^Basilar pons.*/, 'Pons').replace(/^Paravermis of cerebellum$/, 'Paravermis');
const GEN = /nucle(us|i)|region|ambiens|olfactory|area$|zona|tract|Basal forebrain|^Paravermis|peduncle|medulla|geniculate|canal/;
// centre of the widest place of every group: chamfer distance to the nearest other group
function widest(grp, W, H, nG) {
  const d = new Float32Array(W * H);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x, c = grp[i]; if (!c) continue; const f = (j, q) => grp[j] === c ? d[j] + q : 0.5; d[i] = x && y ? Math.min(f(i - 1, 1), f(i - W, 1), f(i - W - 1, 1.41), x < W - 1 ? f(i - W + 1, 1.41) : 0.5) : 0.5; }
  const best = Array.from({ length: nG }, () => [0, 0, 0, 0]);
  for (let y = H - 1; y >= 0; y--) for (let x = W - 1; x >= 0; x--) { const i = y * W + x, c = grp[i]; if (!c) continue; const f = (j, q) => grp[j] === c ? d[j] + q : 0.5;
    const e = x < W - 1 && y < H - 1 ? Math.min(d[i], f(i + 1, 1), f(i + W, 1), f(i + W + 1, 1.41), x ? f(i + W - 1, 1.41) : 0.5) : Math.min(d[i], 0.5); d[i] = e; const b = best[c]; b[3]++; if (e > b[0]) { b[0] = e; b[1] = x; b[2] = y; } }
  return best;
}
function gridToBody(axis, mm, u, v, s) {
  const o = D.org, k = D.vox, a = (i, q) => o[i] + q * k;
  return axis === 'tra' ? toBody(s * Math.abs(Math.min(-0.01, a(0, u))), a(1, v), mm) : axis === 'cor' ? toBody(s * Math.abs(Math.min(-0.01, a(0, u))), mm, a(2, v)) : toBody(mm || -0.01, a(1, u), a(2, v));
}
function sectionItems() {
  const { axis, mm, G } = cur, { g, W, H } = G, map = [0], T = [null];
  D.names.forEach((n, l) => { if (!l) return; let k = DEEP.findIndex(e => e[0].test(n)), t = k >= 0 ? DEEP[k][1] : short(n), deep = k >= 0 && !DEEP[k][2]; if (k < 0) { deep = false; k = GEN.test(n) ? 90 : 60; }
    if (/^White matter of forebrain/.test(n)) { t = axis === 'tra' ? (mm > 32 ? 'Centrum semiovale' : mm > 17 ? 'Corona radiata' : 'Cerebral white matter') : axis === 'cor' ? 'Corona radiata' : 'Cerebral white matter'; k = mm > 17 && axis === 'tra' ? 2 : 62; } if (/^White matter of hindbrain/.test(n)) { t = 'Cerebellar white matter'; k = 63; }
    let i = T.findIndex(e => e && e.text === t); if (i < 0) { i = T.length; T.push({ text: t, deep, rank: k, col: (natural ? D.nat : D.rgb)[l], labels: [] }); } T[i].labels.push(l); map[l] = i; });
  const grp = new Uint8Array(W * H); for (let i = 0; i < grp.length; i++) grp[i] = map[g[i]] || 0;
  const best = widest(grp, W, H, T.length); items = [];
  // the right half of the brain carries the deep structures, the left half the gyri; a sagittal section carries both
  T.forEach((e, i) => { if (!e) return; const [r, u, v, n] = best[i]; if (r < (e.rank < 60 ? 0.9 : 2.6) || n < (e.rank < 60 ? 8 : 60)) return;
    const s = axis === 'sag' ? 0 : e.deep ? -1 : 1; items.push({ ...e, area: n, p: gridToBody(axis, mm, u, v, axis === 'sag' ? 0 : s).add(normal(axis).multiplyScalar(0.0005)), s }); });
  // spaces between the parts
  if (axis === 'tra' && mm > -12) for (const [y, s] of [[58, 1], [-88, 1]]) items.push({ text: 'Longitudinal cerebral fissure', deep: false, rank: 40, col: [90, 70, 70], area: 9, p: toBody(0.01, y, mm).add(normal(axis).multiplyScalar(0.0005)), s });
  if (axis === 'cor') items.push({ text: 'Longitudinal cerebral fissure', deep: false, rank: 40, col: [90, 70, 70], area: 9, p: toBody(0.01, mm, 62 - Math.abs(mm + 20) * 0.1), s: 1 });
  const seen = new Set(); items = items.filter(e => !seen.has(e.text) && seen.add(e.text));
  draw();
}

/* ---------------------------------------------------------------- whole brain: gyri, lobes, functional areas, ventricles, brain stem
   The names come from a small off-screen picture in which every pixel knows its part, its functional area and its place, so only what is visible is named. */
let mode = 'gyri', medial = false, kind = 'brain';
export const GROUPS = [['Cerebrum', [['gyri', 'Gyri & sulci'], ['lobes', 'Lobes'], ['func', 'Functional areas'], ['wm', 'White matter fibres']]], ['Deep brain', [['bg', 'Basal nuclei'], ['thal', 'Thalamus'], ['hypo', 'Hypothalamus & pituitary'], ['limb', 'Limbic system']]], ['Ventricles & CSF', [['vent', 'Ventricles'], ['csf', 'CSF & cisterns']]],
  ['Brain stem', [['stem', 'Parts'], ['nerves', 'Cranial nerves'], ['nuc', 'CN nuclei'], ['ret', 'Reticular formation']]], ['Cerebellum', [['cbl', 'Parts'], ['cbt', 'Connections']]], ['Spinal cord', [['cord', 'Cord & roots']]],
  ['Tractology', [['tr', 'One pathway at a time']]], ['Pathways', [['motor', 'Corticospinal'], ['desc', 'Other descending'], ['sens', 'Ascending'], ['vis', 'Visual'], ['aud', 'Auditory'], ['olf', 'Olfactory']]], ['Vessels & dura', [['art', 'Arteries'], ['dura', 'Dura & sinuses']]], ['Sections', [['sec', 'Sections']]]];
export const MODES = GROUPS.flatMap(g => g[1]);
export const getMode = () => mode;
/* the same study view for the reproductive system: sections and dissections of the 'repro_s' layer */
const R_ = {
  male: [['r_org', 'Organs', /^(RD_(?!cf|ta_|pp_|da_|gn_)|FJ31[34])/], ['r_med', 'Median section', /^RM_/], ['r_tes', 'Testis & epididymis', /^RT_/], ['r_cord', 'Spermatic cord', /^RD_(cf|ta|pp|da|gn|dd_|te|e[hbt]|at)/], ['r_cs', 'Cord section', /^RC_/], ['r_pen', 'Penis', /^RP_/], ['r_ps', 'Penis section', /^RX_/], ['r_ure', 'Prostate & urethra', /^RU_/], ['r_per', 'Perineum', /^RI_|^RD_(bug|ur_memb)/]],
  female: [['r_org', 'Organs', /^RD_/], ['r_med', 'Median section', /^RM_/], ['r_uts', 'Uterus & vagina', /^RO_(per|myo|ist|cmu|csu|cva|pal|vmu|vwa|hym|cav[01]|t(in|is|am|if)_[RL]|pli_R|fi[mo]_[RL]|ov_L|o[tcm]_R|f[gcoa210]_R|c[lah]_R|ol_[RL])$/], ['r_ute', 'Uterus, tubes & vessels', /^RO_/], ['r_ova', 'Ovary', /^RO_(ot|oc|om|f[gcoa210]|cl|ca|ch|ol|fi[mo]|tif|tam|pli|ms|mv|oa|vn)_R/], ['r_vul', 'External genitalia', /^RV_/], ['r_cli', 'Clitoris & bulbs', /^RK_/], ['r_per', 'Deep perineum', /^RI_/], ['r_mri', 'Real pelvis (MRI)', /^MR_/]] };
const REPRO = new Set([...R_.male, ...R_.female].map(e => e[0]));
export const setKind = (k) => { if (k !== kind) { kind = k; items = []; } if ((kind === 'repro') !== REPRO.has(mode)) setMode(kind === 'repro' ? 'r_org' : 'gyri', false); };
export const getKind = () => kind;
export const modes = () => kind === 'repro' ? R_[C.sex()] : MODES;
export const rModeOf = (p) => (/^RO_/.test(p.id) && (R_[C.sex()].find(e => e[0] === 'r_ova' && e[2].test(p.id)) || R_[C.sex()].find(e => e[0] === 'r_ute')) || R_[C.sex()].find(e => (e[0] !== 'r_org' || p.s === 'reproductive') && e[2].test(p.id)))?.[0] || 'r_org';
const MRI = { bones: /^MR_(hip|fem|sac|L\d|si_|sym|hj_|d[45S1])/, art: /^MR_(ao|ci|ei|fa|pf|ii)/, ner: /^MR_(du|rl|fn|lf|ls|sp|sg|sn|dr)/ }, mriOn = { bones: true, art: true, ner: true };
export const mriGet = (k) => mriOn[k]; export const mriSet = (k, v) => { mriOn[k] = v; };
let fat = true; export const getFat = () => fat; export const setFat = (f) => { fat = f; };
const rShow = (p) => (R_[C.sex()].find(e => e[0] === mode) || R_[C.sex()][0])[2].test(p.id) && (fat || p.id !== 'RM_fat') && !(mode === 'r_mri' && Object.keys(MRI).some(k => !mriOn[k] && MRI[k].test(p.id)));
const rLabel = (p) => { let t = p.n.replace(/^(Right|Left) ovary: (\w)/, (a, b, c) => mode === 'r_ova' ? c.toUpperCase() : 'Ovary: ' + c).replace(/^(Right|Left) (\w)/, (a, b, c) => c.toUpperCase()).replace(/ of (right|left) (ductus|uterine)/, ' of $2').replace(/ \((opened view|outline)\)/, ''); return [t, p.col]; };
// spaces, pouches and levels without a part of their own: body millimetres
const RMARK = {
  male: { r_med: [['Retropubic space', 0, 862, 1], ['Rectovesical pouch', 0, 889, -52], ['Cavity of urinary bladder', 0, 892, -8], ['Ampulla of rectum', 0, 885, -62], ['Superficial perineal pouch', 0, 836.5, -27]], r_tes: [['Cavity of tunica vaginalis', -17, 787, 64.4]], r_pen: [], r_ure: [['Internal urethral orifice', 0, 868, -17]] },
  female: { r_med: [['Vesico-uterine pouch', -12.6, 817.2, -50], ['Recto-uterine pouch (of Douglas)', -12.6, 812, -107], ['Anterior fornix of vagina', -12.6, 804, -79], ['Posterior fornix of vagina', -12.6, 807.5, -101.5], ['Cavity of uterus', -12.6, 834.5, -52.5], ['External os of uterus', -12.6, 808, -90], ['Internal os of uterus', -12.6, 823, -68.7], ['Cavity of urinary bladder', -12.6, 806, -36], ['Retropubic space', -12.6, 776, -45], ['Vestibule of vagina', -12.6, 742.5, -58], ['Rectovaginal septum', -12.6, 785, -92]],
    r_ute: [['Fundus of uterus', -12.5, 861, -55], ['Cavity of uterus', -12.5, 844, -54], ['Internal os', -12.5, 816, -54.5], ['Cervical canal', -11.5, 803, -53.5], ['External os', -12.5, 790, -55], ['Lateral fornix of vagina', 1.2, 795, -53], ['Uterine horn (cornu)', 7.5, 850, -55], ['Abdominal ostium of uterine tube', 60.5, 833, -57]],
    r_ova: [['Hilum of ovary', 41.5, 845.2, -62]], r_vul: [['Interlabial sulcus', -2.2, 737.6, -56], ['Anterior commissure of labia majora', -12.5, 750, -29], ['Site of perineal body', -12.5, 739.6, -92]], r_uts: [['Fundus of uterus', -12.5, 861, -55], ['Cavity of uterus', -12.5, 844, -54], ['Internal os', -12.5, 816, -54.5], ['Cervical canal', -11.5, 803, -53.5], ['External os', -12.5, 790, -55], ['Lateral fornix of vagina', 1.2, 795, -53]], r_cli: [['Angle (knee) of clitoris', -12.5, 777.5, -29], ['External urethral orifice', -12.5, 746, -52.4], ['Vaginal orifice', -12.5, 746, -66]], r_per: [] } };
export const isMedial = () => medial;
const LOBE = [
  ['Insula', '#8f86c9', /nsula/i],
  ['Frontal lobe', '#e07a6c', /precentral|frontal gyrus|orbital|rectus|frontal pole|frontomarginal|^Rostral gyrus|rostral \(anterior\) part|Frontal operculum|Paracingulate/i],
  ['Parietal lobe', '#5fa8d8', /postcentral|parietal|upramarginal|ngular gyrus|recuneus|caudal \(posterior\) part/i],
  ['Temporal lobe', '#6fb26c', /emporal|lanum|usiform gyrus, temporal|erirhinal/i],
  ['Occipital lobe', '#e3b04b', /ccipital|uneus|ingual/i],
  ['Limbic lobe', '#b27cc4', /ingulate|arahippocampal|ubcallosal|mbiens/i],
  ['Cerebellum', '#c79a76', /erebellum|ermis/i],
  ['Midbrain', '#7fb58a', /idbrain|olliculus|^Cerebral peduncle|retectal|ubstantia nigra|ed nucleus/i], ['Pons', '#7f9fd0', /pons|Pontine|Middle cerebellar/i], ['Medulla oblongata', '#d69a63', /medulla|Inferior olive|Inferior cerebellar ped/i],
];
const FCOL = ['#c9c2ba', '#d9483f', '#ef8f3c', '#e8b23a', '#f2d64b', '#e79aa2', '#c98fb2', '#8c5fd0', '#3f78d6', '#6fb4ea', '#58c0b0', '#3f9f86', '#3fae4e', '#9ed36a', '#e35fa0', '#e8c21f', '#f3e08a', '#a8b9c9', '#8fa3b8', '#b49ad6', '#c3a589'];
const VENT = [['Lateral ventricle, anterior horn', '#2f86e0', /^Anterior horn/], ['Lateral ventricle, body', '#4a9be8', /^Body of lateral/], ['Lateral ventricle, atrium (collateral trigone)', '#66b0f0', /^Atrium/], ['Lateral ventricle, posterior horn', '#2a6fc4', /^Posterior horn/], ['Lateral ventricle, inferior horn', '#3c7ad0', /^Inferior horn/],
  ['Third ventricle', '#e2513f', /^Third/], ['Cerebral aqueduct', '#f2c230', /aqueduct/], ['Fourth ventricle', '#43b05c', /^Fourth/], ['Central canal', '#9a62d0', /^Central canal/]];
const STEM = [['Thalamus', '#b9a3cf', /\bthalamus$|^Midline nuclear/i], ['Medial geniculate body', '#8f77b5', /^Medial geniculate/], ['Lateral geniculate body', '#7a62a5', /^Dorsal lateral geniculate/], ['Pineal body', '#c98a5a', /^Pineal/], ['Habenula', '#a07a52', /^Habenular/],
  ['Hypothalamus: mammillary region (mammillary body)', '#b0607e', /^Mammillary region/], ['Hypothalamus: tuber cinereum', '#d08fa4', /^Tuberal/], ['Hypothalamus', '#c77a92', /hypothalamus$/i], ['Optic tract', '#e8cf7a', /^Optic tract/],
  ['Midbrain: superior colliculus', '#5fa673', /^Superior colliculus/], ['Midbrain: inferior colliculus', '#7dbb8a', /^Inferior colliculus/], ['Midbrain: cerebral peduncle (crus cerebri)', '#8cc79a', /^Cerebral peduncle/], ['Midbrain: tegmentum', '#6fb082', /^Midbrain tegmentum/], ['Midbrain: substantia nigra', '#54585a', /^Substantia/], ['Midbrain: red nucleus', '#c4594a', /^Red nucleus/], ['Midbrain: pretectal region', '#93c9a0', /^Pretectal/],
  ['Pons: basilar part', '#86a9dc', /^Basilar pons/], ['Pons: tegmentum', '#6f92c8', /^Pontine teg/], ['Superior cerebellar peduncle', '#d8b25e', /^Superior cerebellar/], ['Middle cerebellar peduncle', '#c99f4a', /^Middle cerebellar/], ['Inferior cerebellar peduncle', '#e6c67c', /^Inferior cerebellar/],
  ['Medulla: pyramid', '#e39a62', /^Pyramid/], ['Medulla: olive (inferior olivary nucleus)', '#c9713f', /^Inferior olive/], ['Medulla: tegmentum', '#efb98a', /^Tegmentum of medulla/], ['Fourth ventricle (cast of the cavity)', '#5a7fa0', /^Fourth/]];
const core = (p) => p.n.replace(/^(Right|Left) (\w)/, (q, a, b) => b.toUpperCase()).replace(/ \((left|right) half\)/, '');
const isBrain = (p) => /^(HB_|Allen_)/.test(p.id);
// midline structures of the medial surface: [name test, label, colour]
const MID = [[/^Corpus callosum/, 'Corpus callosum', '#f2cf73'], [/^Fornix/, 'Fornix', '#e59a55'], [/^Septal/, 'Septum pellucidum and septal nuclei', '#d8c3b4'], [/^Anterior commissure/, 'Anterior commissure', '#f7e3a1'], [/^Pineal/, 'Pineal body', '#c98a5a'],
  [/lateral ventricle/, 'Lateral ventricle', '#79b4e8'], [/^Third ventricle/, 'Third ventricle', '#4a8fd6'], [/aqueduct/, 'Cerebral aqueduct', '#4a8fd6'], [/^Fourth ventricle/, 'Fourth ventricle', '#4a8fd6'], [/\bthalamus$|^Midline nuclear/i, 'Thalamus', '#a98bc6'], [/ypothalamus/, 'Hypothalamus', '#c962c1'], [/colliculus/, 'Tectum of midbrain (colliculi)', '#7dbb8a'], [/^Midbrain teg/, 'Tegmentum of midbrain', '#6fb082']];
const midOf = (n) => medial && (mode === 'gyri' ? MID.find(e => e[0].test(n)) : /^(lobes|func)$/.test(mode) && MID[0][0].test(n) ? MID[0] : null) || null;
const table = () => mode === 'lobes' ? LOBE : mode === 'vent' ? VENT : mode === 'stem' ? STEM : null;
const CORTEX = /gyr|lobule|cuneus|pole|opercul|planum|fusiform|erebellum|vermis|insula/i;
/* spinal cord, cranial nerves, nuclei and tracts: the 'cord' layer (and the cord segments of the female body) */
const isCord = (p) => p.s === 'cord' || /^VH_F_.*spinal/i.test(p.id), isBone = (p) => p.s === 'skeletal' && /vertebra|^sacrum|^coccyx|^atlas|^axis/i.test(p.n) && !/disc/i.test(p.n);
/* ---------------------------------------------------------------- arteries, meninges, fibres, special senses, cerebellum ...: the 'neuro' layer (tools/build_neuro.py)
   Every mode: list of pictures [key, button, parts of the 'neuro' layer, parts of the 'cord' layer, look of the brain, box to fill the screen with]. */
const GL = (o = 0.06, c = '#d9c4bb') => (n) => /capsule|White matter|ventricle|aqueduct|canal/.test(n) ? null : [c, CORTEX.test(n) ? o * 0.8 : o];
const only = (rx, rest) => (n) => rx.test(n) ? [null, 1] : rest ? rest(n) : null;
const SOL = (n) => /capsule|White matter/.test(n) ? null : ['#dcc6b4', 1];
const STEMG = (o) => (n) => STEM.some(e => e[2].test(n)) && !/halam|geniculate|Pineal|Habenul|region|ventricle/.test(n) ? ['#e2cbb8', o] : null;
const CSFG = (v, o) => (n) => /ventricle|aqueduct|^Central canal/.test(n) ? ['#6fb0ee', v] : GL(o)(n);
const TH = /\bthalamus$|^Midline nuclear|^Pulvinar|^Ventral |^Mediodorsal|^Anterior nuclear|^Lateral (dorsal|posterior)|geniculate|^Centromedian|^Parafascicular/;
const HYG = (n) => /hypothalamus/i.test(n) ? ['#dcc6b4', 0.1] : null;
const CORTEXV = /^NV_(a_(a|m|p)_|a_(a1|m1|p1|sca|pica|aica)_)/;
// thalamic nuclei: limbic and association violet-green, motor relays orange-red, sensory relays blue, vision and hearing yellow
const TC = (n) => [[/^Anterior nuclear/, '#e0607a'], [/^Mediodorsal/, '#8d62cf'], [/^Ventral anterior/, '#f2b04e'], [/^Ventral lateral/, '#e8823c'], [/^Ventral posterior lateral/, '#3f7fe6'], [/^Ventral posterior medial/, '#6fc3f0'], [/^Pulvinar/, '#58b08a'], [/^Lateral posterior/, '#9ed08a'], [/^Lateral dorsal/, '#cfe39a'], [/lateral geniculate/, '#f2d34a'], [/^Medial geniculate/, '#c98a2e'], [/^Centromedian/, '#d98fb8'], [/^Parafascicular/, '#b06a94'], [/^Midline|reuniens/, '#a9a0b8']].find(e => e[0].test(n))?.[1] || '#cbb8d8';
const NM = {
  art: [['cow', 'Circle of Willis', /^NV_a_(ica|oph|pcom|a1|acom|bas|m1|vert|p1|sca|aica|pica|lab|pon|acha)/, /^CORD_chiasm/, STEMG(0.16), /^NV_a_(pcom|acom|bas|m1|p1|sca|aica)/], ['cort', 'Cortical branches', CORTEXV, null, SOL, 'brain'], ['terr', 'Territories', CORTEXV, null, (n) => SOL(n) && ['terr', 1], 'brain'], ['deep', 'Deep branches', /^NV_a_(ica|acha|a1|acom|m1|heub|len|p1|p_c_|bas|pcom)/, null, only(/audate|utamen|globus|\bthalamus$|accumb/, GL(0.05)), 'deep'], ['bs', 'Brain stem', /^NV_a_(bas|vert|pica|aica|lab|pon|sca|p1|asa|psa)/, null, (n) => STEM.some(e => e[2].test(n)) && !/halam|region/.test(n) || /erebell|ermis/.test(n) ? ['#dcc6b4', 1] : null, 'bs'], ['cord', 'Cord', /^NV_a_(asa|psa|rad|adam|vert|bas)/, /^CORD_seg|^VH_F_/, STEMG(0.3), /^NV_a_(asa|psa)/]],
  dura: [['fold', 'Dural folds', /^NV_d_/, null, GL(0.05), 'brain'], ['sin', 'Venous sinuses', /^NV_v_(?!scv|mcv|tro|lab|icv|bas)|^NV_v_gra/, null, GL(0.07), 'brain'], ['all', 'Folds + sinuses', /^NV_(d_|v_(?!scv|mcv|tro|lab|icv|bas))/, null, GL(0.05), 'brain'], ['vein', 'Cerebral veins', /^NV_v_(scv|mcv|tro|lab|sss|conf|occ|tra|sig)/, null, SOL, 'brain'], ['dv', 'Deep veins', /^NV_v_(icv|bas|gal|str|iss|conf|sss)/, null, only(/\bthalamus$|audate/, GL(0.05)), 'brain']],
  wm: [['ass', 'Association', /^NV_w_(slf|arc|unc|cin|ilf|fof|per|uf)/, null, GL(0.06), 'brain'], ['com', 'Commissural', /^NV_w_(fmin|fmaj|ros|tr|tap|ac|ac2|pc|hc|fc)/, null, GL(0.06), 'brain'], ['pro', 'Projection', /^NV_w_cr/, /^CORD_cst/, only(/audate|utamen|globus|\bthalamus$/, GL(0.05)), 'brain'], ['cc', 'Corpus callosum', /^NV_w_(fmin|fmaj|ros|tr|tap)/, null, only(/^Corpus callosum/, GL(0.04)), 'brain']],
  bg: [['all', 'All', null, null, only(/audate|utamen|globus|laustrum|mygdal|\bthalamus$|^Subthalamic|^Substantia nigra|accumbens/, GL(0.03)), 'deep'], ['str', 'Corpus striatum', null, null, only(/audate|utamen|globus|accumbens/, GL(0.03)), 'deep'], ['ic', 'With internal capsule', null, null, (n) => /audate|utamen|globus|\bthalamus$/.test(n) ? [null, 1] : /internal capsule/.test(n) ? ['#fff1cf', 1] : GL(0.05)(n), 'deep']],
  thal: [['nuc', 'Nuclei', null, null, (n) => TH.test(n) ? [TC(n), 1] : null, 'thal'], ['con', 'With third ventricle & pineal', null, null, (n) => TH.test(n) ? [TC(n), 1] : /^Pineal|^Habenul|hypothal/i.test(n) ? [null, 1] : /^Third|aqueduct/.test(n) ? ['#5a9fe0', 1] : null, 'thal']],
  hypo: [['nuc', 'Nuclei', /^NV_h_(?!sht|sha|por|post|ant)/, /^CORD_chiasm/, (n) => /^(Midbrain|Cerebral ped|Superior coll|Pineal|Anterior comm)/.test(n) ? ['#dcc6b4', 0.16] : HYG(n), 'hypo'], ['neu', 'Neural route', /^NV_h_(so|pv|sht|post|ant|inf)/, /^CORD_chiasm/, HYG, 'hypo'], ['por', 'Portal route', /^NV_h_(post|ant|inf|sha|por|arc)|^NV_a_ica/, /^CORD_chiasm/, HYG, 'hypo']],
  limb: [['all', 'Structures', /^NV_l_(st|fx|mb|mtt|sm|vaf)/, null, only(/ippocamp(us|al area)$|mygdal|^(Anterior|Posterior|Isthmus of) cingulate|arahippocampal|^Anterior nuclear|^Septal|ubcallosal|mbiens/, GL(0.05)), 'brain'], ['pap', 'Papez circuit', /^NV_l_(fx|mb|mtt|atr)|^NV_w_cin/, null, only(/ippocampus$|^Anterior nuclear/, GL(0.05)), 'brain']],
  ret: [['all', 'Columns & nuclei', /^NV_r_(?!ara)/, null, STEMG(0.13), 'bs'], ['ara', 'Activating system', /^NV_r_/, null, (n) => /\bthalamus$/.test(n) ? [null, 0.35] : GL(0.05)(n), 'brain']],
  cbl: [['lobe', 'Lobes', /^NV_b_/, null, () => null, 'cb'], ['lob', 'Lobules', /^NV_b_/, null, () => null, 'cb'], ['sag', 'Midsagittal', /^NV_(bs_|f_cp4_L|b_(smv|imv)|b_\w+_L)/, null, (n) => /^(Fourth ventricle|Cerebral aqueduct|Central canal)/.test(n) ? ['#6fb0ee', 1] : /olliculus|idbrain teg|^Cerebral peduncle|pons|Pontine teg|Tegmentum of medulla|^Pyramid|^Inferior olive|^Pineal|^Pretectal/.test(n) ? ['#e2cbb8', 1] : null, 'cbs'], ['zone', 'Zones', /^NV_b_/, null, () => null, 'cb'], ['nuc', 'Deep nuclei', /^NV_c_(den|emb|glo|fas)/, null, (n) => /erebell(?!ar ped)|ermis/.test(n) && !/nuclei|peduncle/.test(n) ? ['#d9b9a4', 0.12] : STEMG(0.12)(n), 'cbn'], ['ped', 'Peduncles', null, null, (n) => /cerebellar peduncle/.test(n) ? [/^Sup/.test(n) ? '#e0574c' : /^Mid/.test(n) ? '#4f8fe0' : '#62b56a', 1] : /erebell(?!ar ped)|ermis/.test(n) && !/nuclei/.test(n) ? ['#d9b9a4', 0.10] : STEM.some(e => e[2].test(n)) && !/halam|geniculate|Pineal|Habenul|region|ventricle|tract/.test(n) ? ['#dcc6b4', 1] : null, 'cbn']],
  csf: [['cp', 'Choroid plexus', /^NV_f_cp/, null, CSFG(0.26, 0.05), 'ven'], ['flow', 'Circulation', /^NV_f_([1-6]|cp)|^NV_v_(sss|gra)/, null, CSFG(0.2, 0.05), 'brain'], ['cis', 'Cisterns', /^NV_f_z/, null, (n) => STEMG(1)(n) || GL(0.05)(n), 'cis'], ['lum', 'Lumbar cistern', /^NV_f_lum/, /^CORD_(seg|dr|vr|filum)|^VH_F_/, () => null, /^NV_f_lum/]],
  cbt: [['aff', 'Afferent', /^NV_c_(cpc|oli|psc|asc|ccb|ves)/, null, GL(0.05), 'brain'], ['eff', 'Efferent', /^NV_c_(dtt|ger|den|emb|glo|fas|fab)/, null, only(/^Red nucleus|^Ventral lateral/, GL(0.05)), 'brain'], ['sp', 'Spinocerebellar', /^NV_c_(psc|asc|ccb)/, /^CORD_ghost/, STEMG(0.1), 'bs']],
  desc: [['bs', 'Brain stem', /^NV_t_(rub|tec|ves|prs|mrs|mlf)/, /^CORD_ghost/, only(/^Red nucleus|^Superior coll/, STEMG(0.09)), 'bs'], ['lat', 'Lateral group', /^NV_t_rub/, /^CORD_(ghost|lcst|dec|cst_(leg|arm|trunk))/, only(/^Red nucleus/, STEMG(0.09)), 'bs'], ['med', 'Medial group', /^NV_t_(tec|ves|prs|mrs)/, /^CORD_(ghost|acst)/, only(/^Superior coll/, STEMG(0.09)), 'bs'], ['all', 'Whole length', /^NV_t_(rub|tec|ves|prs|mrs)/, /^CORD_ghost/, only(/^Red nucleus|^Superior coll/, STEMG(0.09)), /^NV_t_(ves|rub)/]],
  vis: [['all', 'Whole pathway', /^NV_s_(eye|ret|unc|crs|lg|orp|orl|orm)/, null, (n) => /^(Cuneus|Lingual|Occipital pole)/.test(n) ? ['#e8c86a', 0.35] : GL(0.05)(n), 'brain'], ['rad', 'Optic radiation', /^NV_s_(unc|crs|lg|orp|orl|orm)/, null, (n) => /^(Cuneus|Lingual|Occipital pole)/.test(n) ? ['#e8c86a', 0.35] : /ventricle/.test(n) ? ['#7fb8e6', 0.3] : GL(0.05)(n), 'brain'], ['lr', 'Light reflex', /^NV_s_(eye|unc|crs|pt|ptn|ptc|cg|cn3|scn|sc|lg)/, /^CORD_n_ew/, STEMG(0.1), /^NV_s_(eye|sc|lg)/]],
  aud: [['all', 'Whole pathway', /^NV_s_(coc|spg|cnc|cnu|sol|tz|ips|ll|ic|bic|mg|acr)/, null, (n) => /^Transverse temporal/.test(n) ? ['#e35fa0', 1] : GL(0.05)(n), 'brain'], ['bs', 'Brain stem part', /^NV_s_(coc|spg|cnc|cnu|sol|tz|ips|ll|ic|bic|mg)/, null, STEMG(0.1), 'bs']],
  olf: [['all', 'Pathway', /^NV_s_(onv|ob|los|mos|pir|ent)|^NV_w_ac2/, null, only(/^Amygdaloid/, GL(0.06)), 'olf']],
};
// tractology: one pathway at a time, on one side, every neuron in the colour of its order
NM.tr = TRACTS.map(q => [q.k, q.t, new RegExp(`^NV_y_${q.k}_`), q.z === 'brain' ? null : /^CORD_ghost/, (n) => q.h?.test(n) ? ['#d8b8ff', 0.3] : STEMG(0.12)(n) || GL(0.03)(n), 'tr']);
const trMat = (c) => { const k = 'tr' + c; if (!mix.has(k)) { const m = C.mkMat(c, { transparent: true, opacity: 0.999, emissive: new C.THREE.Color(c), emissiveIntensity: 0.45, roughness: 0.55 }, { fat: 1.5 }); mix.set(k, m); } return mix.get(k); };
let trZ = 'bn'; export const TRZ = [['bn', 'Brain & neck'], ['brain', 'Brain'], ['bs', 'Close-up'], ['all', 'Whole length']];
const trCord = (k) => tractOf(k).z !== 'brain' && !/^(ttl|cbt|aud|gus|vsn)$/.test(k); const trLeg = (k) => /^(dcml|lstt|astt|psc|asc|lcst|ves|prs|mrs)$/.test(k);
export const trZones = () => TRZ.filter(e => e[0] === 'bn' ? trCord(zoomK) : e[0] === 'all' ? trLeg(zoomK) : e[0] === 'bs' ? !/^(vis|olf)$/.test(zoomK) : true);
export const getTrZ = () => trZ; export const setTrZ = (z) => { trZ = z; items = []; draw(); invalidate(); };
export const trView = (k) => tractOf(k).v || 'post';
const NMK = Object.keys(NM);
export const NEURO = new Set(NMK);
const isN = (p) => p.s === 'neuro';
const nsub = () => NM[mode] && (NM[mode].find(e => e[0] === zoomK) || NM[mode][0]);
export const nModeOf = (p) => { if (/^NV_b_/.test(p.id)) return ['cbl', /mv$/.test(p.id) ? 'sag' : 'lob']; for (const m of NMK) for (const e of NM[m]) if (e[2]?.test(p.id) && !/^(cow|sin|all)$/.test(e[0]) || (e[2]?.test(p.id) && e === NM[m][0])) return [m, e[0]]; for (const m of NMK) for (const e of NM[m]) if (e[2]?.test(p.id)) return [m, e[0]]; return p.id.startsWith('NV_t_ttl') || p.id.startsWith('NV_t_s') ? ['sens', 'brain'] : ['desc', 'bs']; };
// lobes of the cerebellum and arterial territories, by position in brain millimetres (approximate borders)
const TCOL = { ACA: '#e8705f', MCA: '#6fa6ec', PCA: '#5cc084', SCA: '#a3cc5a', AICA: '#c98a4a', PICA: '#f0c274', BA: '#d9b26a', VA: '#e8cf9a', AN: '#e07a6c', PO: '#6aa3d8', FN: '#f2c84a', ZV: '#e0574c', ZP: '#f2b04e', ZL: '#5b93d6' };
const TNAME = { ACA: 'Territory of anterior cerebral artery', MCA: 'Territory of middle cerebral artery', PCA: 'Territory of posterior cerebral artery', SCA: 'Territory of superior cerebellar artery', AICA: 'Territory of anterior inferior cerebellar artery', PICA: 'Territory of posterior inferior cerebellar artery', BA: 'Pontine branches of basilar artery', VA: 'Vertebral, anterior spinal artery and PICA', AN: 'Anterior lobe', PO: 'Posterior (middle) lobe', FN: 'Flocculonodular lobe', ZV: 'Vermis (trunk, balance)', ZP: 'Intermediate zone, paravermis (distal limbs)', ZL: 'Lateral zone (planning of movement)' };
const TK = Object.keys(TCOL);
function terr(n, x, y, z) {
  x = Math.abs(x);
  if (/erebell|ermis/.test(n)) return y > -60 && z < -30 - (y + 60) * 0.12 && x > 13 ? 'AICA' : z > -33 - Math.max(0, x - 10) * 0.12 ? 'SCA' : 'PICA';
  if (/pons|Pontine|Middle cerebellar/i.test(n)) return 'BA'; if (/medulla|olive|Inferior cerebellar ped|Pyramid/i.test(n)) return 'VA';
  if (/idbrain|olliculus|peduncle|retectal|nigra|ed nucleus|Pineal|geniculate|halamus|ippocamp|arahippocampal|erirhinal|usiform|uneus$|^Cuneus|ingual|ccipital|^Inferior temporal|^Isthmus/.test(n) && !/^Precuneus/.test(n)) return 'PCA';
  if (/^Precuneus|ingulate|rectus|ubcallosal|^Superior frontal|^Medial orbital|aracentral|^Rostral|^Corpus/.test(n)) return 'ACA';
  if (/^(Precentral|Postcentral|Superior parietal|Middle frontal)/.test(n)) return x < 25 && z > 55 ? 'ACA' : 'MCA'; if (/^Frontal pole|rontomarginal/.test(n)) return x < 22 ? 'ACA' : 'MCA';
  return 'MCA';
}
const zoneC = (n, x) => { x = Math.abs(x); return x < 5.4 ? 'ZV' : x < 15.5 ? 'ZP' : 'ZL'; };
// lobules of the cerebellum: lobe and number of the lobule in the Schmahmann nomenclature
const LOBULE = { lin: ['AN', 'I–II'], cen: ['AN', 'III'], cul: ['AN', 'IV–V'], dec: ['PO', 'VI'], fol: ['PO', 'VIIAf'], tub: ['PO', 'VIIAt–VIIB'], pyr: ['PO', 'VIII'], uvu: ['PO', 'IX'], nod: ['FN', 'X'], ala: ['AN', 'III'], aqu: ['AN', 'IV–V'], sim: ['PO', 'VI'], ssl: ['PO', 'crus I'], isl: ['PO', 'crus II'], gra: ['PO', 'VIIB'], biv: ['PO', 'VIII'], ton: ['PO', 'IX'], flo: ['FN', 'X'], pfl: ['FN'] };
const lobuleOf = (p) => /^NV_bs?_(\w+?)(_[LR])?$/.exec(p.id)?.[1];
function byPlace(m, p, k) {                          // colours per corner of the mesh
  const key = 'col_' + k, G = m.geometry; if (!m.userData[key]) {
    const P = G.attributes.position, c = new Float32Array(P.count * 3), id = new Uint8Array(P.count), v = _p(), q = new C.THREE.Color(), M = mat(p.id.endsWith('_L') ? 'L' : 'R').f, n = core(p); m.updateMatrixWorld();
    for (let i = 0; i < P.count; i++) { v.fromBufferAttribute(P, i).applyMatrix4(m.matrixWorld).applyMatrix4(M); const t = (k === 'terr' ? terr : zoneC)(n, v.x, v.y, v.z); q.set(TCOL[t]); c.set([q.r, q.g, q.b], i * 3); id[i] = 32 + TK.indexOf(t); }
    m.userData[key] = [new C.THREE.BufferAttribute(c, 3), new C.THREE.BufferAttribute(id, 1)];
  }
  if (G.attributes.color !== m.userData[key][0]) { m.userData.fa0 ||= G.attributes.fa || null; m.userData.colFor = key; G.setAttribute('color', m.userData[key][0]); G.setAttribute('fa', m.userData[key][1]); }
}
function restoreFa(m) { if (m.userData.colFor) { m.geometry.deleteAttribute('color'); if (m.userData.fa0) m.geometry.setAttribute('fa', m.userData.fa0); else m.geometry.deleteAttribute('fa'); m.userData.colFor = null; } }
function neuroMaterial(m, p) {
  m.renderOrder = 0; if (/^NV_y_/.test(p.id)) { m.renderOrder = 9; return trMat(p.col); }   // drawn after the glass brain, so the colour of the neuron stays strong
  if (/^NV_b_/.test(p.id)) { const k = lobuleOf(p), e = LOBULE[k]; if (!e) return null; if (zoomK === 'zone' && k !== 'flo' && k !== 'pfl') { byPlace(m, p, 'zone'); return get('terr', '#ffffff', { vertexColors: true }, m); } const c = zoomK === 'zone' ? '#8f86c9' : zoomK === 'lobe' ? TCOL[e[0]] : zoomK === 'sag' ? '#cfa892' : p.col; return get('n' + c, c, {}, m); }
  if (p.id === 'NV_f_lum') return glassMat(p.col, 0.4);
  if (isN(p)) return p.id.startsWith('NV_h_la') ? glassMat(p.col, 0.28) : /^NV_d_/.test(p.id) ? glassMat(p.col, zoomK === 'all' ? 0.3 : 0.62, true) : /^NV_s_eye/.test(p.id) ? glassMat(p.col, 0.22) : null;
  if (isCord(p)) return kindC(p) === 'gh' ? glassMat('#e9d9c6', 0.14) : kindC(p) === 'seg' ? get('segN', '#e2cbb8', {}, m) : null;
  const n = core(p), s = nsub()[4](n); if (!s) return null;
  if (s[0] === 'terr') { byPlace(m, p, s[0]); return get('terr', '#ffffff', { vertexColors: true }, m); }
  if (s[1] < 1) return glassMat(s[0] || p.col, s[1]); return s[0] ? get('n' + s[0], s[0], {}, m) : null;
}
function neuroHides(p) {
  const e = nsub(); if (isN(p)) return !e[2]?.test(p.id) || (medial && p.id.endsWith('_R')) || (medial && e[0] === 'cort' && /^NV_a_m/.test(p.id)); if (isCord(p)) return !e[3]?.test(p.id);
  return !isBrain(p) || !e[4](core(p)) || (medial && p.id.endsWith('_R'));
}
const NBOX = { deep: [[-46, -52, -26], [46, 34, 32]], thal: [[-27, -36, -14], [27, 2, 20]], hypo: [[-15, -18, -36], [15, 9, 0]], cb: [[-58, -106, -64], [58, -22, 2]], cbs: [[-20, -84, -66], [20, -14, 4]], ven: [[-40, -80, -62], [40, 32, 32]], cis: [[-56, -70, -72], [56, 40, 40]], cbn: [[-46, -96, -70], [46, -12, -4]], olf: [[-34, -24, -48], [34, 52, 0]], bs: [[-24, -52, -72], [24, -2, 8]] };
export function neuroBox(boxOf) {                    // corners to fill the screen with
  if (nsub()[5] === 'tr') {
    if (trZ === 'brain') return null; const b = new C.THREE.Box3(); if (trZ === 'bs') { for (const x of [-34, 34]) for (const y of [-56, 2]) for (const z of [-76, 6]) b.expandByPoint(toBody(x, y, z)); return b; }
    for (const p of C.partById.values()) if (nsub()[2].test(p.id)) b.union(boxOf(p)); for (const y of [-90, 40]) for (const z of [-60, 78]) b.expandByPoint(toBody(-46, y, z)).expandByPoint(toBody(46, y, z));
    if (trZ === 'bn') { const g = C.partById.get('CORD_dg_C8_L'); if (g) b.min.y = Math.max(b.min.y, g.b[1] - 0.012); } return b;
  }
  const e = nsub()[5]; if (e === 'brain') return null; const b = new C.THREE.Box3();
  if (NBOX[e]) for (const x of [0, 1]) for (const y of [0, 1]) for (const z of [0, 1]) b.expandByPoint(toBody(NBOX[e][x][0], NBOX[e][y][1], NBOX[e][z][2])); else for (const p of C.partById.values()) if (isN(p) && e.test(p.id)) b.union(boxOf(p));
  return b;
}
const NNAME = [[/^NV_s_unc/, 'Uncrossed fibres (temporal half of retina)'], [/^NV_s_crs/, 'Crossed fibres (nasal half of retina)'], [/^NV_s_orp/, 'Optic radiation: upper fibres'], [/^NV_s_orl/, "Optic radiation: Meyer's loop"], [/^NV_s_orm/, 'Optic radiation: macular fibres'], [/^NV_s_acr/, 'Acoustic radiation'], [/^NV_s_tz/, 'Trapezoid body (crossing cochlear fibres)'], [/^NV_s_cn3/, 'Oculomotor nerve: parasympathetic fibres'], [/^NV_s_pt_/, 'Fibres to the pretectal nucleus'], [/^NV_s_ptc/, 'Fibres to both Edinger-Westphal nuclei'], [/^NV_s_pir/, 'Primary olfactory cortex (uncus)'],
  [/^NV_c_dtt/, 'Dentatothalamocortical pathway'], [/^NV_c_ger/, 'Globose-emboliform-rubral pathway'], [/^NV_c_cpc/, 'Corticopontocerebellar pathway'], [/^NV_c_oli/, 'Olivocerebellar (climbing) fibres'], [/^NV_c_psc/, 'Posterior spinocerebellar tract'], [/^NV_c_asc/, 'Anterior spinocerebellar tract'], [/^NV_c_ccb/, 'Cuneocerebellar tract'], [/^NV_c_ves/, 'Vestibulocerebellar fibres'], [/^NV_c_fab/, 'Fastigial efferents'],
  [/^NV_t_rub/, 'Rubrospinal tract'], [/^NV_t_tec/, 'Tectospinal tract'], [/^NV_t_ves/, 'Vestibulospinal tract (lateral)'], [/^NV_t_prs/, 'Pontine (medial) reticulospinal tract'], [/^NV_t_mrs/, 'Medullary (lateral) reticulospinal tract'], [/^NV_t_ttl/, 'Trigeminal lemniscus'], [/^NV_w_tr/, 'Fibres of the trunk (body)'], [/^NV_w_fmin/, 'Forceps minor (genu)'], [/^NV_w_fmaj/, 'Forceps major (splenium)'], [/^NV_w_ros/, 'Fibres of the rostrum'], [/^NV_w_tap/, 'Tapetum'], [/^NV_w_cr/, 'Corona radiata'], [/^NV_w_ac2/, 'Anterior commissure: anterior bundle'], [/^NV_w_ac/, 'Anterior commissure'],
  [/^NV_l_fx/, 'Fornix (fimbria, crus, body, column)'], [/^NV_l_atr/, 'Thalamocingulate fibres'], [/^NV_l_sm/, 'Stria medullaris thalami & habenula'], [/^NV_r_ara/, 'Ascending reticular activating system'], [/^NV_r_mdl/, 'Medial column (large neurons)'], [/^NV_r_lat/, 'Lateral column (small neurons)'], [/^NV_r_med/, 'Median column (raphe nuclei)'], [/^NV_a_p_c_/, 'Thalamoperforating & posterior choroidal arteries'], [/^NV_a_a_fr/, 'ACA: orbital & frontopolar branches'], [/^NV_a_a_ip/, 'ACA: internal parietal branches'], [/^NV_a_adam/, 'Artery of Adamkiewicz (great radicular)'], [/^NV_a_rad/, 'Radicular arteries'], [/^NV_a_a1_/, 'Anterior cerebral artery'], [/^NV_a_m1/, 'Middle cerebral artery (M1)'], [/^NV_a_m2/, 'Middle cerebral artery, insular part (M2)'], [/^NV_a_p_cal/, 'PCA: calcarine branch'], [/^NV_a_p_po/, 'PCA: parieto-occipital branch'], [/^NV_a_p_t/, 'PCA: temporal branches'], [/^NV_h_sht/, 'Hypothalamohypophysial tract'], [/^NV_h_tm/, 'Tuberomammillary & lateral tuberal nuclei'], [/^NV_t_mlf/, 'Medial longitudinal fasciculus (MLF)'], [/^NV_t_ste/, 'Spinotectal & spinoreticular fibres']];
const FLOWN = { 1: '1. Lateral ventricles → interventricular foramina', 2: '2. Third ventricle → cerebral aqueduct', 3: '3. Fourth ventricle → median aperture', 4: '4. Lateral apertures → pontine cistern', 5: '5. Down around the spinal cord', 6: '6. Over the hemispheres → arachnoid granulations' };
const neuroLabel = (p) => { if (/^NV_y_/.test(p.id)) return null; const lb = lobuleOf(p); if (lb) {
    if (/^NV_b_/.test(p.id) && zoomK === 'sag' && !/mv$/.test(lb)) return null; const L = LOBULE[lb]; if (/^NV_b_/.test(p.id) && zoomK === 'lobe') return L ? [TNAME[L[0]], TCOL[L[0]]] : null; if (zoomK === 'zone') return L?.[0] === 'FN' && /fl/.test(lb) ? ['Flocculus (vestibular; eye movements, balance)', '#8f86c9'] : null; if (lb === 'wm' && zoomK !== 'sag') return ['White matter of cerebellum (cut)', '#f3e6cf'];
    const t = core(p).replace(/^Half of the |^Midsagittal section: |, midsagittal section$/g, ''); return [t[0].toUpperCase() + t.slice(1) + (L?.[1] ? ` (${L[1]})` : ''), p.col]; }
  if (/^NV_f_[1-6]/.test(p.id)) return [FLOWN[p.id[5]], p.col];
  const e = NNAME.find(e => e[0].test(p.id)); return [e ? e[1] : core(p).replace('middle cerebral artery', 'MCA').replace(/^Middle cerebral artery: (.)/, (a, b) => 'MCA: ' + b).replace(/ \((right|left) half\)/, ''), p.col]; };
const NMARK = {
  'cbl:lobe': [['Primary fissure', -18, -57.7, -14], ['Horizontal fissure', 48, -70.3, -44.2], ['Posterior cerebellar notch', 0, -82, -25], ['Anterior cerebellar notch', 0, -41, -10]],
  'cbl:lob': [['Primary fissure', -18, -57.7, -14], ['Posterior superior (postlunate) fissure', 28, -80.3, -20.6], ['Horizontal fissure', 48, -70.3, -44.2], ['Ansoparamedian fissure', 26, -81.3, -52.2], ['Prepyramidal (prebiventral) fissure', -24, -69.7, -60.9], ['Retrotonsillar fissure', 12.3, -65, -60.4]],
  'cbl:sag': [['Precentral fissure', 1.1, -42.6, -18.6], ['Primary fissure', 1.1, -69, -11.5], ['Preculminate fissure', 1.1, -46.5, -10], ['Posterior superior fissure', 1.1, -78, -20.8], ['Horizontal fissure', 1.1, -78.6, -25], ['Prepyramidal fissure', 1.1, -78, -36.5], ['Secondary (postpyramidal) fissure', 1.1, -65, -45], ['Posterolateral fissure', 1.1, -50.5, -36.6], ['Fastigium of fourth ventricle', 1.1, -50.6, -30], ['Median aperture (of Magendie)', 1.1, -50.2, -57]],
  'csf:cp': [['Interventricular foramen (of Monro)', -3.5, 0.5, 2.2], ['Cerebral aqueduct', 0, -34, -12], ['Median aperture (of Magendie)', 0, -49, -57], ['Lateral aperture (of Luschka)', -17, -42.6, -46], ['Glomus of choroid plexus', -24.5, -42, 10]],
  'csf:cis': [['Lateral aperture (of Luschka)', -17, -42.6, -46]],
  'vis:all': [['Optic chiasm', 0, 5.6, -19.5], ['Optic nerve', -20, 34, -31], ['Optic tract', -13, -8, -16], ['Visual cortex (calcarine sulcus)', -6, -90, 3]], 'vis:lr': [['Optic chiasm', 0, 5.6, -19.5], ['Iris: sphincter pupillae', -31, 71, -37]], 'aud:all': [['Auditory cortex (transverse temporal gyrus, BA 41, 42)', -47, -20, 10]], 'olf:all': [['Anterior perforated substance', -15, 5, -17]],
  'wm:pro': [['Internal capsule', -20, -8, 8], ['Crus cerebri', -13, -16, -15]], 'hypo:nuc': [['Lateral hypothalamic area', -6.6, -4, -10]], 'dura:fold': [['Tentorial notch', -21, -26, -16]], 'limb:pap': [['Cingulate gyrus', -8, 8, 36], ['Entorhinal cortex', -24, -12, -25]], 'cbt:eff': [['Motor cortex', 34, -18, 60], ['Superior cerebellar peduncle', -5, -40, -21], ['Decussation of superior cerebellar peduncles', 0, -29, -13.4]], 'cbt:aff': [['Pontine nuclei', -6, -19, -31], ['Middle cerebellar peduncle', 22, -37, -38], ['Inferior cerebellar peduncle', -11.4, -44, -46]],
};
const KIND = [['seg', /^CORD_seg|^VH_F_/], ['gh', /^CORD_ghost/], ['root', /^CORD_(dr|vr|dg|sn)_/], ['fil', /^CORD_filum/], ['cn', /^CORD_(cn|g5|chiasm|infund|pituit)/], ['nuc', /^CORD_(n_|fn7)/], ['motor', /^CORD_(cst|lcst|acst|dec)/], ['sens', /^CORD_/]];
const kindC = (p) => (p._k ||= KIND.find(e => e[1].test(p.id))[0]);
const SHOWS = { nerves: ['cn'], nuc: ['nuc', 'cn'], cord: ['seg', 'root', 'fil'], motor: ['motor', 'gh'], sens: ['sens', 'gh'] };
export const CORDMODES = new Set(Object.keys(SHOWS));
export const cordMode = () => CORDMODES.has(mode) || REPRO.has(mode) || !!NM[mode];
// parts that lie inside the brain or cord: shown only in the study view
export const inner = (p) => p.s === 'neuro' || p.s === 'cord' && (/^(nuc|motor|sens|gh)$/.test(kindC(p)) || /^CORD_(cn2|chiasm|infund|pituit)/.test(p.id));
export const modeOf = (p) => ({ nuc: 'nuc', motor: 'motor', sens: 'sens', cn: 'nerves' })[kindC(p)] || 'cord';
let bones = false, zoomK = 'all';
export const getBones = () => bones; export const setBones = (b) => { bones = b; };
export const getZoom = () => NM[mode] ? nsub()[0] : zoomK; export const setZoom = (z) => { if (mode === 'tr') trZ = tractOf(z).z || 'bn'; zoomK = z; items = []; draw(); invalidate(); };
export const ZOOMS = { ...Object.fromEntries(NMK.map(k => [k, NM[k].length > 1 ? NM[k].map(e => [e[0], e[1]]) : []])), cord: [['all', 'Whole cord'], ['cerv', 'Cervical'], ['thor', 'Thoracic'], ['lum', 'Lumbosacral enlargement'], ['cauda', 'Cauda equina']], motor: [['all', 'Whole pathway'], ['brain', 'Brain'], ['bs', 'Decussation'], ['cerv', 'Cervical cord']], sens: [['all', 'Whole pathway'], ['brain', 'Brain'], ['bs', 'Lemnisci'], ['cerv', 'Cervical cord']], nerves: [], nuc: [] };
const ZR = { cerv: ['C1', 'T1'], thor: ['T2', 'T12'], lum: ['T12', 'S5'], cauda: ['S1', 'zz'] };
const segName = (p) => p.id.startsWith('CORD_seg_') ? p.id.slice(9) : (/^[CTLS]\d/.exec(p.n)?.[0] || (() => { const w = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eigh?th', 'ninth', 'tenth', 'eleventh', 'twelfth'].findIndex(q => new RegExp('^' + q, 'i').test(p.n)); return (/thoracic/i.test(p.n) ? 'T' : /lumbar/i.test(p.n) ? 'L' : 'S') + (w + 1); })());
// box of the region to look at: { min, max } in body space
export function regionBox(boxOf) {
  if (REPRO.has(mode) || zoomK === 'brain') return null; const b = new C.THREE.Box3(), e = new C.THREE.Vector3();
  if (zoomK === 'bs') { for (const p of [[-24, -52, -72], [-24, -2, 8], [24, -52, -72], [24, -2, 8]]) b.expandByPoint(toBody(...p)); return b.expandByVector(e.set(0, 0.006, 0)); }
  const R = ZR[zoomK]; for (const p of C.partById.values()) if (isCord(p)) {
    const k = kindC(p); if (zoomK === 'all' ? SHOWS[mode].includes(k) : zoomK === 'cauda' ? /fil|root/.test(k) && /_(L[3-5]|S\d|Co)_|filum/.test(p.id) : k === 'seg' && (() => { const s = segName(p), o = (q) => 'CTLSz'.indexOf(q[0]) * 20 + +q.slice(1) || 0; return s !== 'Co' && o(s) >= o(R[0]) && o(s) <= o(R[1]); })()) b.union(boxOf(p));
  }
  if (zoomK !== 'all') b.expandByVector(e.set(zoomK === 'cauda' ? 0 : 0.022, 0.004, 0)); else if (mode === 'cord') for (const p of [[-24, -52, -40], [24, -2, 8]]) b.expandByPoint(toBody(...p));
  return b;
}
// name and colour of a cord-layer part in the current picture
const REG = { C: ['Cervical segments (C1–C8)', '#e8b04a'], T: ['Thoracic segments (T1–T12)', '#6fae8f'], L: ['Lumbar segments (L1–L5)', '#5b93d6'], S: ['Sacral and coccygeal segments', '#c77ab8'] };
function cordLabel(p) {
  const k = kindC(p), c = p.col, q = p.id.split('_'), near = zoomK !== 'all';
  if (k === 'gh') return null; if (k === 'seg') { const s = segName(p); const g = REG[s[0] === 'C' && s !== 'Co' ? 'C' : s === 'Co' ? 'S' : s[0]]; return near ? [/^(S[345]|Co)$/.test(s) ? 'Conus medullaris' : `${s} segment`, g[1]] : g; }
  if (k === 'root') { if (!near) return q[1] === 'dg' || !/cauda/.test(p.n) ? null : ['Cauda equina', '#8fb8e8']; const s = q[2] === 'Co' ? 'Coccygeal' : q[2];
    return q[1] === 'sn' ? [`${s} spinal nerve`, c] : q[1] === 'dg' ? ['Dorsal root ganglion', c] : /cauda/.test(p.n) && zoomK === 'cauda' ? ['Cauda equina', '#8fb8e8'] : [q[1] === 'dr' ? 'Dorsal root' : 'Ventral root', c]; }
  let t = p.n.replace(/^(Right|Left) (\w)/, (a, b, d) => d.toUpperCase()).replace(/ \((crossed|uncrossed|lower limb|upper limb|pain)[^)]*\)/, '').replace(/^Thalamocortical fibres to the (\w)/, (a, b) => 'Thalamocortical fibres: ' + b).replace(/ of the postcentral gyrus/, '').replace(/ crossing in the.*/, '').replace(/: fibres of the .*/, '').replace(/ of the (right|left) gracile and cuneate nuclei/, '').replace('Corticospinal tract: fibres from the ', 'Corticospinal fibres: ');
  t = t.replace(' with its spinal root', ''); if (/^CORD_cn5b/.test(p.id)) t = 'Trigeminal divisions (V1, V2, V3)'; if (/^CORD_fn7/.test(p.id)) t = 'Internal genu of facial nerve'; if (/^CORD_tcr_face/.test(p.id)) t = 'Thalamocortical fibres: face area (from VPM)'; if (/^CORD_sl/.test(p.id)) t = 'Spinal lemniscus (spinothalamic)'; if (/^CORD_cst_head/.test(p.id)) t = 'Corticobulbar fibres (head area)'; if (/^CORD_filum_ext/.test(p.id)) t = 'Filum terminale externum'; if (/^CORD_filum_int/.test(p.id)) t = 'Filum terminale internum';
  if (/^CORD_fg/.test(p.id)) t += ' (leg)'; if (/^CORD_fc/.test(p.id)) t += ' (arm)';
  return [t, c];
}
// landmarks of the pathways, in brain millimetres (+ = left half)
const MARK = {
  motor: [['Precentral gyrus (motor cortex)', -44, -10, 50], ['Corona radiata', -25.5, -15, 30], ['Internal capsule, posterior limb', -20.5, -13, 9], ['Internal capsule, genu', -17.5, -5.5, 9], ['Cerebral peduncle (crus cerebri)', -13.5, -16, -15], ['Basilar pons', -8, -23, -33], ['Pyramid of medulla', -3.5, -32, -53]],
  sens: [['Postcentral gyrus (sensory cortex)', -44, -25, 52], ['Internal capsule, posterior limb', -23, -22, 15], ['Thalamus: VPL and VPM nuclei', -17, -21, 3], ['Gracile and cuneate nuclei', -2.6, -47.6, -64]],
};
const mix = new Map();
const glassMat = (c, o, lab) => { const k = c + o + !!lab; if (!mix.has(k)) { const m = C.mkMat(c, { transparent: true, opacity: o, depthWrite: false, ...(lab ? { side: C.THREE.DoubleSide } : {}) }); m.userData.sg = lab ? 0 : 1; mix.set(k, m); } return mix.get(k); };
function cordMaterial(m, p) {
  if (isN(p) && !NM[mode]) return null;
  if (NM[mode]) return neuroMaterial(m, p);
  if (REPRO.has(mode)) return null;
  if (isBone(p)) return glassMat('#e6d9bd', 0.13);
  if (isCord(p)) { const k = kindC(p); if (k === 'gh') return glassMat('#e9d9c6', 0.17); if (k === 'seg') { const s = segName(p); return get('seg' + s[0] + (s === 'Co'), s === 'Co' ? REG.S[1] : REG[s[0]][1], {}, m); } if (mode === 'nuc' && k === 'cn') return glassMat(p.col, 0.3); return null; }
  const n = core(p);
  if (mode === 'nerves') { const e = STEM.find(e => e[2].test(n)); return get('stem' + (e ? e[0] : 'x'), /Optic tract|lfactory/.test(n) ? '#f4e6b0' : /^Fourth/.test(n) ? '#8a7d78' : '#dcc3ae', {}, m); }
  if (mode === 'cord') return get('stemc', '#dcc3ae', {}, m);
  if (mode === 'nuc') return glassMat('#e6cdb8', 0.13);
  if (mode === 'motor' ? /^Precentral|rostral \(anterior\) part/.test(n) && /recentral|aracentral/.test(n) : /^Postcentral|aracentral lobule, caudal/.test(n)) return glassMat(mode === 'motor' ? '#f0705f' : '#6aa0ee', 0.30);
  if (mode === 'motor' ? /^Cerebral peduncle|^Basilar pons|^Pyramid/.test(n) : /^Ventral posterior/.test(n)) return glassMat(mode === 'motor' ? '#f2d9a8' : '#b79ad8', 0.24);
  return glassMat('#d9c4bb', CORTEX.test(n) ? 0.045 : 0.05);
}
// parts that do not belong to the current picture
export function hides(p) {
  if (REPRO.has(mode)) return !/^(repro|pelvis_mri)/.test(p.s) || !rShow(p);
  if (NM[mode]) return neuroHides(p);
  if (isN(p)) return !(mode === 'sens' && (zoomK === 'bs' || /ttl/.test(p.id)) && /^NV_t_(ttl|ste)/.test(p.id));
  if (isBone(p)) return !(bones && cordMode());
  if (isCord(p)) return !cordMode() || !SHOWS[mode].includes(kindC(p));
  if (cordMode()) { if (!isBrain(p)) return true; const n = core(p); if (mode === 'motor' || mode === 'sens') return /capsule|White matter|ventricle|aqueduct|canal/.test(n); return !(STEM.some(e => e[2].test(n)) || (mode === 'nerves' && /^Olfactory (bulb|tract)/.test(n))) || (mode === 'nuc' && /halam|geniculate|Pineal|Habenul|region|Optic|ventricle/.test(n)); }
  if (!isBrain(p)) return true; if (mode === 'sec') return /capsule/.test(p.n);
  const n = core(p), s = p.id.slice(-1); if (/capsule/.test(n)) return true;
  if (mode === 'vent') return !VENT.some(e => e[2].test(n)) && (!CORTEX.test(n) || /nucle/.test(n));
  if (mode === 'stem') return !STEM.some(e => e[2].test(n));
  if (medial && /^White matter of forebrain/.test(n)) return true;   // its cut face would cover the corpus callosum, the septum and the fornix
  return medial && s === 'R';
}
const look = new Map();
export function material(m, p) {                       // the material of the current mode, or null for the part's own
  if (m.userData.colFor && !(NM[mode] && /^(terr|lobe)$/.test(nsub()[4](core(p))?.[0]))) restoreFa(m);
  if (cordMode()) return cordMaterial(m, p); const md = isBrain(p) && midOf(core(p)); if (md) return get('mid', md[2], {}, m); if (mode === 'gyri' || !isBrain(p)) return null; const n = core(p), T = table();
  if (mode === 'sec') { if (!natural || !D) return null; const l = D.names.indexOf(n), q = l > 0 ? D.nat[l] : [205, 150, 128]; return get('nat' + q.join(), `rgb(${q.join(',')})`, {}, m); }
  if (mode === 'vent' && !VENT.some(e => e[2].test(n))) return glassMat('#d9c4bb', 0.06);
  if (mode === 'func') {
    if (!m.geometry.attributes.fa) return grey(p, m);
    if (!m.geometry.attributes.color) { const fa = m.geometry.attributes.fa, c = new Float32Array(fa.count * 3), q = new C.THREE.Color(); for (let i = 0; i < fa.count; i++) { q.set(FCOL[fa.array[i]]); c.set([q.r, q.g, q.b], i * 3); } m.geometry.setAttribute('color', new C.THREE.BufferAttribute(c, 3)); }
    return get('func', '#ffffff', { vertexColors: true }, m);
  }
  const e = T.find(e => e[2].test(n)); return e ? get(e[0], e[1], {}, m) : grey(p, m);
}
const get = (k, c, x, m) => { const cav = !!m.geometry.attributes.cav, key = k + c + cav; if (!look.has(key)) look.set(key, C.mkMat(c, { roughness: 0.55, ...x }, { cav })); return look.get(key); };
const grey = (p, m) => get('grey', '#cdbfb2', {}, m);

let rt = null, idMat = null, surfDue = 0;
export function invalidate() { surfDue = performance.now() + 240; if (!cur && items.length) draw(); }
export function tick(now, on) {
  if (cur) return;
  if (!on) { if (items.length) { items = []; draw(); } return; }
  if (surfDue && now > surfDue) { surfDue = 0; surfaceItems(); }
}
const nBrainLabel = (n, p) => {
  const s = nsub()?.[4](n); if (!s || (s[0] && !/^(cbl|bg|thal|aud|art)$/.test(mode)) || (mode === 'art' && !/pons|Medulla|Pyramid|olive/.test(n))) return null; if (mode === 'art') return null;
  if (mode === 'cbl') { if (zoomK === 'sag') { const q = /^Fourth|aqueduct/.test(n) ? n : STEM.find(e => e[2].test(n))?.[0]; return q && !/olive/.test(q) ? [q.replace(/ \(cast.*/, ''), s[0]] : null; } return zoomK === 'ped' ? /cerebellar peduncle/.test(n) ? [n.replace(/ \(.*/, '') + (/^Sup/.test(n) ? ' (to midbrain)' : /^Mid/.test(n) ? ' (to pons)' : ' (to medulla)'), s[0]] : null : null; }
  if (/^Third|aqueduct/.test(n)) return [n, '#5a9fe0']; const d = mode === 'thal' ? null : DEEP.find(e => e[0].test(n)); return [d ? d[1] : n.replace(/ of thalamus$/, '').replace(/^Dorsal lateral geniculate nucleus/, 'Lateral geniculate body').replace(/^Medial geniculate nuclei/, 'Medial geniculate body').replace(/^Ventral posterior lateral nucleus/, 'Ventral posterolateral nucleus (VPL)').replace(/^Ventral posterior medial nucleus/, 'Ventral posteromedial nucleus (VPM)').replace(/^Ventral anterior nucleus/, 'Ventral anterior nucleus (VA)').replace(/^Ventral lateral nucleus/, 'Ventral lateral nucleus (VL)').replace(/^Mediodorsal nucleus/, 'Mediodorsal (dorsomedial) nucleus').replace(/^Centromedian nucleus/, 'Centromedian nucleus (intralaminar)').replace(/^Parafascicular nucleus/, 'Parafascicular nucleus (intralaminar)'), mode === 'thal' ? TC(n) : p.col];
};
const SULCI = [['Olfactory sulcus', /rectus/, /^Medial orbital/], ['Occipitotemporal sulcus', /usiform/, /^Inferior (temporal|occipital)/], ['Rhinal sulcus', /^Anterior parahippocampal|mbiens/, /erirhinal/], ['Inferior temporal sulcus', /^Middle temporal/, /^Inferior temporal/], ['Callosal sulcus', /^Corpus callosum/, /ingulate/], ['Subparietal sulcus', /^Precuneus/, /^Posterior cingulate/], ['Central sulcus', /^Precentral|rostral \(anterior\) part/, /^Postcentral|caudal \(posterior\) part/], ['Lateral sulcus', /^Superior temporal|^Planum/, /percul|^Precentral|^Postcentral|^Supramarginal|^Triangular|orbital/], ['Parieto-occipital sulcus', /^Precuneus|^Superior parietal/, /^Cuneus|^Superior occipital/], ['Calcarine sulcus', /^Cuneus/, /^Lingual/], ['Superior temporal sulcus', /^Superior temporal/, /^Middle temporal/],
  ['Superior frontal sulcus', /^Superior frontal/, /^Middle frontal/], ['Inferior frontal sulcus', /^Middle frontal/, /^(Triangular|Opercular)/], ['Precentral sulcus', /^Precentral/, /^(Middle|Superior) frontal/], ['Postcentral sulcus', /^Postcentral/, /^(Superior parietal|Supramarginal)/], ['Intraparietal sulcus', /^Superior parietal/, /^(Supramarginal|Angular)/], ['Cingulate sulcus', /^Anterior cingulate|^Posterior cingulate/, /^Paracingulate|^Superior frontal|^Paracentral|^Precuneus/], ['Collateral sulcus', /arahippocampal|^Lingual/, /usiform/]];
const LOBESUL = new Set(['Central sulcus', 'Lateral sulcus', 'Parieto-occipital sulcus', 'Calcarine sulcus']);
function surfaceItems() {
  const { THREE, renderer, scene, camera, canvas } = C, w = 640, h = Math.round(w * canvas.clientHeight / canvas.clientWidth);
  if (!rt || rt.height !== h) { rt?.dispose(); rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.FloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false }); }
  if (!idMat) {
    idMat = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, clipping: true, clippingPlanes: C.clip, uniforms: { id: { value: 0 }, pass: { value: 0 } },
      vertexShader: `#include <common>\n#include <clipping_planes_pars_vertex>\nin float fa; out vec3 vP; flat out float vF;\nvoid main(){ vec3 transformed = position; vec4 mvPosition = modelViewMatrix * vec4(position, 1.0); gl_Position = projectionMatrix * mvPosition; vClipPosition = -mvPosition.xyz; vP = position; vF = fa; }`.replace('vClipPosition = -mvPosition.xyz;', '\n#if NUM_CLIPPING_PLANES > 0\n vClipPosition = -mvPosition.xyz;\n#endif\n'),
      fragmentShader: `#include <common>\n#include <clipping_planes_pars_fragment>\nuniform float id; uniform float pass; in vec3 vP; flat in float vF; layout(location=0) out vec4 o0;\nvoid main(){ vec4 diffuseColor = vec4(1.0);\n#include <clipping_planes_fragment>\n o0 = pass < 0.5 ? vec4(id, vF, 0.0, 1.0) : vec4(vP, 1.0); }` });
  }
  const ms = C.meshes().filter(m => !m.material.transparent || /^NV_d_/.test(m.userData.id)), old = [], hid = [], list = [null];
  scene.traverse(o => { if ((o.isMesh || o.isLine || o.isPoints) && o.visible && !ms.includes(o)) { hid.push(o); o.visible = false; } });
  ms.forEach((m, i) => { old.push([m.material, m.onBeforeRender]); if (!m.geometry.attributes.fa) m.geometry.setAttribute('fa', new THREE.BufferAttribute(new Uint8Array(m.geometry.attributes.position.count), 1)); m.userData.noFa ??= false; m.material = idMat; m.onBeforeRender = () => { idMat.uniforms.id.value = i + 1; idMat.uniformsNeedUpdate = true; }; list.push(m); });
  const bg = scene.background, sh = renderer.shadowMap.enabled, nu = renderer.shadowMap.needsUpdate, cc = new THREE.Color(), ca = renderer.getClearAlpha(); renderer.getClearColor(cc);
  scene.background = null; renderer.shadowMap.needsUpdate = false; renderer.setClearColor(0, 0); renderer.setRenderTarget(rt);
  const A = new Float32Array(w * h * 4), P = new Float32Array(w * h * 4); for (const [k, buf] of [[0, A], [1, P]]) { idMat.uniforms.pass.value = k; renderer.clear(); renderer.render(scene, camera); renderer.readRenderTargetPixels(rt, 0, 0, w, h, buf); }
  renderer.setRenderTarget(null); renderer.setClearColor(cc, ca); scene.background = bg; renderer.shadowMap.enabled = sh; renderer.shadowMap.needsUpdate = nu; ms.forEach((m, i) => { [m.material, m.onBeforeRender] = old[i]; }); hid.forEach(o => { o.visible = true; });
  // group the pixels
  const T = table(), G = [null], key = new Map(), pg = new Uint16Array(w * h), pid = new Uint16Array(w * h), nm = list.map(m => m && core(C.partById.get(m.userData.id)));
  const grp = (i, fa) => {
    const p = C.partById.get(list[i].userData.id), n = nm[i], right = p.id.endsWith('_L'); let t, c, s = right ? 'r' : 'l';
    if (REPRO.has(mode)) { if (p.id === 'RM_fat') return 0; const e = rLabel(p), k = e[0]; if (!key.has(k)) { key.set(k, G.length); G.push({ text: k, col: e[1], s: '', lead: true }); } return key.get(k); }
    if (/White matter/.test(n) || isBone(p)) return 0;
    const md = midOf(n); if (md) { if (!key.has(md[1])) { key.set(md[1], G.length); G.push({ text: md[1], col: md[2], s: '', mid: true }); } return key.get(md[1]); }
    if (NM[mode] || isN(p)) { const e = isN(p) && fa >= 32 && zoomK === 'zone' ? [TNAME[TK[fa - 32]], TCOL[TK[fa - 32]]] : isN(p) ? (mode === 'art' && zoomK === 'terr' ? null : neuroLabel(p)) : isCord(p) ? (kindC(p) === 'seg' ? ['Spinal cord', '#e2cbb8'] : cordLabel(p)) : fa >= 32 ? [TNAME[TK[fa - 32]], TCOL[TK[fa - 32]]] : nBrainLabel(n, p); if (!e) return 0; const k = e[0]; if (!key.has(k)) { key.set(k, G.length); G.push({ text: k, col: e[1], s: '', lead: isN(p) || fa >= 32 }); } return key.get(k); }
    if (cordMode()) { const e = isCord(p) ? cordLabel(p) : mode === 'nerves' ? STEM.find(e => e[2].test(n) && !/ventricle|^Hypothalamus$/.test(e[0])) || (/lfactory/.test(n) ? [n, '#f4e6b0'] : null) : mode === 'cord' ? ['Brain stem and diencephalon', '#dcc3ae'] : null; if (!e) return 0; const k = e[0]; if (!key.has(k)) { key.set(k, G.length); G.push({ text: k, col: e[1], s: '', lead: isCord(p) }); } return key.get(k); }
    if (mode === 'func' && fa) { t = D.fa[fa]; c = FCOL[fa]; if (/^Broca/.test(t)) t = right ? 'Area opposite Broca (BA 44, 45), right side' : "Broca's area (BA 44, 45)"; if (/^Wernicke/.test(t)) t = right ? 'Area opposite Wernicke (posterior BA 22), right side' : "Wernicke's area (posterior BA 22)"; }
    else if (T) { const e = T.find(e => e[2].test(n)); if (!e) return 0; t = e[0]; c = e[1]; }
    else if (mode === 'func') return 0; else { t = short(n); c = p.col || '#cccccc'; if (/ventricle/i.test(t)) return 0; }
    if (!t) return 0; const k = t + s; if (!key.has(k)) { key.set(k, G.length); G.push({ text: t, col: c, s }); } return key.get(k);
  };
  const memo = new Map();
  for (let i = 0; i < pg.length; i++) { const id = Math.round(A[i * 4]); if (A[i * 4 + 3] < 0.5 || !id || !list[id]) continue; pid[i] = id; const fa = Math.round(A[i * 4 + 1]), k = id * 64 + fa; let g = memo.get(k); if (g === undefined) memo.set(k, g = grp(id, fa)); pg[i] = g; }
  const best = widest(pg, w, h, G.length), seen = new Map(), at = (i) => _p().set(P[i * 4], P[i * 4 + 1], P[i * 4 + 2]), small = mode === 'vent' || mode === 'stem', fine = cordMode() && mode !== 'thal', slab = mode === 'thal';
  best.forEach(([r, x, y, n], i) => { const midl = G[i]?.mid; if (!i || r < (midl ? 0.9 : fine ? 0.4 : small || slab ? 1.6 : mode === 'func' ? 2.8 : 5) || n < (midl ? 10 : fine ? 4 : small ? 14 : slab ? 30 : mode === 'func' ? 60 : 130)) return; const e = G[i], was = seen.get(e.text); if (was && was.area >= n) return; seen.set(e.text, { text: e.text, col: e.col, area: n, rank: e.lead ? -1e6 - n : e.mid ? -9500 - n : -n, p: at(y * w + x), s: 0 }); });
  const ccg = key.get('Corpus callosum'); if (mode === 'gyri' && ccg && seen.has('Corpus callosum')) {   // its four parts, each marked in the middle of its thickness
    const Q = []; for (let i = 0; i < pg.length; i++) if (pg[i] === ccg) { let r = 1; const x = i % w; while (r < 14 && x >= r && x < w - r && pg[i - r] === ccg && pg[i + r] === ccg && pg[i - r * w] === ccg && pg[i + r * w] === ccg) r++; const q = at(i); Q.push([i, r, q.y, q.z]); }
    const z0 = Math.min(...Q.map(q => q[3])), z1 = Math.max(...Q.map(q => q[3])), y0 = Math.min(...Q.map(q => q[2])), y1 = Math.max(...Q.map(q => q[2])), was = seen.get('Corpus callosum');
    seen.delete('Corpus callosum'); for (const [t, f] of [['Corpus callosum: rostrum', (a, b) => a < 0.42 && b > 0.5 && b < 0.88], ['Corpus callosum: genu', (a, b) => a > 0.3 && a < 0.75 && b > 0.86], ['Corpus callosum: trunk (body)', (a, b) => a > 0.7 && b > 0.42 && b < 0.62], ['Corpus callosum: splenium', (a, b) => b < 0.16]]) {
      let b = null; for (const q of Q) if (f((q[2] - y0) / (y1 - y0), (q[3] - z0) / (z1 - z0)) && (!b || (/rostrum/.test(t) ? q[1] > 1 && (b[1] < 2 || q[3] < b[3]) : q[1] > b[1]))) b = q; if (b) seen.set(t, { ...was, text: t, rank: -2e6, p: at(b[0]) });
    }
  }
  if (mode === 'gyri' || mode === 'lobes' || mode === 'func') for (const [t, a, b] of SULCI) {   // a sulcus is named where the two gyri that border it meet
    if (mode !== 'gyri' && !LOBESUL.has(t)) continue; if (/Cingulate|Calcarine|Callosal|Subparietal/.test(t) && !medial) continue; if (mode === 'func' && t !== 'Central sulcus' && t !== 'Lateral sulcus') continue;
    const ia = nm.map(n => !!n && a.test(n)), ib = nm.map(n => !!n && b.test(n)), hit = [];
    for (let y = 1; y < h - 2; y++) for (let x = 1; x < w - 2; x++) { const i = y * w + x, p = pid[i]; if (!p) continue; for (const j of [i + 1, i + w, i + 2, i + 2 * w]) { const q = pid[j]; if (q && q !== p && (ia[p] && ib[q] || ib[p] && ia[q]) && at(i).distanceTo(at(j)) < 0.012) { hit.push(i); break; } } }
    if (hit.length < 14) continue; let mx = 0, my = 0; for (const i of hit) { mx += i % w; my += Math.floor(i / w); } mx /= hit.length; my /= hit.length;
    let bi = hit[0], bd = 1e9; for (const i of hit) { const d = (i % w - mx) ** 2 + (Math.floor(i / w) - my) ** 2; if (d < bd) { bd = d; bi = i; } } seen.set(t, { text: t, col: '#ffffff', sul: true, area: hit.length, rank: -9000, p: at(bi), s: 0 });
  }
  items = [...seen.values()];
  const hiddenMark = (q) => { const v = q.clone().project(C.camera), X = Math.round((v.x * 0.5 + 0.5) * w), Y = Math.round((v.y * 0.5 + 0.5) * h), j = Y * w + X; return X >= 0 && X < w && Y >= 0 && Y < h && !!pid[j] && C.camera.position.distanceTo(q) - C.camera.position.distanceTo(at(j)) > 0.004; };
  if (mode === 'vent') for (const [t, q] of [['Interventricular foramen (of Monro)', D.pt.ivf], ['Lateral recess and aperture (of Luschka)', D.pt.lat], ['Median aperture (of Magendie), site', D.pt.med], ['Optic recess', [0, 3.5, -14]], ['Infundibular recess', [0, -1.5, -17.5]], ['Suprapineal recess', [0, -26, 4.4]]]) items.push({ text: t, col: '#ffffff', sul: true, area: 1, rank: -8000, p: toBody(sideShown() * Math.abs(q[0]), q[1], q[2]), s: 0 });
  for (const [t, ...q] of RMARK[C.sex()]?.[mode] || []) if (mode !== 'r_cli' || !hiddenMark(_p().set(q[0] / 1000, q[1] / 1000, q[2] / 1000))) items.push({ text: t, col: '#ffffff', sul: true, area: 1, rank: -2e6, p: _p().set(q[0] / 1000, q[1] / 1000, q[2] / 1000), s: 0 });
  if (NM[mode]) for (const [t, ...q] of NMARK[mode + ':' + nsub()[0]] || []) {   // a mark behind an opaque part (more than 7 mm in front of it) is left out: its line would seem to point at that part
    const b = toBody(...q), v = b.clone().project(C.camera), X = Math.round((v.x * 0.5 + 0.5) * w), Y = Math.round((v.y * 0.5 + 0.5) * h), j = Y * w + X;
    if (X >= 0 && X < w && Y >= 0 && Y < h && pid[j] && C.camera.position.distanceTo(b) - C.camera.position.distanceTo(at(j)) > 0.007) continue;
    items.push({ text: t, col: '#ffffff', sul: true, area: 1, rank: -2e6, p: b, s: 0 });
  }
  if (mode === 'csf' && zoomK === 'lum') { const c = D.cord[C.sex()], q = C.partById.get('NV_f_lum'), y = (q.b[1] + q.b[4]) / 2, mk = (t, p) => items.push({ text: t, col: '#ffffff', sul: true, area: 1, rank: -2e6, p: _p().set(...p), s: 0 });
    mk('Tip of conus medullaris (L1–L2 vertebral level)', c.tip); mk('Lumbar cistern', [(c.tip[0] + c.dural[0]) / 2, y, (q.b[2] + q.b[5]) / 2]); mk('Lower end of dural sac (S2 vertebral level)', c.dural); }
  if (mode === 'tr') { const box = neuroBox(p => p._bx ||= new C.THREE.Box3(new C.THREE.Vector3(...p.b.slice(0, 3)), new C.THREE.Vector3(...p.b.slice(3)))), seen = new Set(); if (trZ !== 'bn' && trZ !== 'all' || !box) box?.expandByScalar(0.004);
    for (const p of C.partById.values()) if (nsub()[2].test(p.id)) for (const [t, x, y, z, n] of p.cb || []) { const q = _p().set(x, y, z); if (box && (trZ === 'bs' ? !box.containsPoint(q) : y < box.min.y)) continue; const k = t.replace(/ \((C|T|L)\d\)$/, '') + n + (trZ === 'all' ? y > box.max.y - 0.3 : ''); if (seen.has(k) && !n) continue; if (seen.has(k)) { items.push({ text: '', col: ORDC[n], num: n, area: 1, rank: -1e6, p: q, s: 0 }); continue; } seen.add(k);
      items.push({ text: n ? tb(`${ORDN[n]} order: `) + tb(t) : t, col: n ? ORDC[n] : /CROSSING/.test(t) ? '#ffffff' : p.col, num: n, sul: !n && !/CROSSING/.test(t), cross: /CROSSING/.test(t), area: 1, rank: n ? -3e6 : -2e6, p: q, s: 0 }); } }
  if (MARK[mode] && (zoomK === 'all' || zoomK === 'brain' || zoomK === 'bs')) for (const [t, ...q] of MARK[mode]) items.push({ text: t, col: '#ffffff', sul: true, area: 1, rank: -2e6, p: toBody(...q), s: 0 });
  if (mode === 'cord') { const c = D.cord[C.sex()], at = (s) => { for (const p of C.partById.values()) if (isCord(p) && kindC(p) === 'seg' && segName(p) === s) return _p().set((p.b[0] + p.b[3]) / 2, (p.b[1] + p.b[4]) / 2, (p.b[2] + p.b[5]) / 2); };
    if (zoomK === 'all') items.push({ text: 'Cervical enlargement (C5–T1)', col: '#ffffff', sul: true, area: 1, rank: -2e6, p: at('C6'), s: 0 }, { text: 'Lumbosacral enlargement (L1–S3)', col: '#ffffff', sul: true, area: 1, rank: -2e6, p: at('L3'), s: 0 });
    if (/all|cauda|lum/.test(zoomK)) items.push({ text: 'Tip of conus medullaris (L1–L2 vertebral level)', col: '#ffffff', sul: true, area: 1, rank: -2e6, p: _p().set(...c.tip), s: 0 });
    if (/all|cauda/.test(zoomK)) items.push({ text: 'Lower end of dural sac (S2 vertebral level)', col: '#ffffff', sul: true, area: 1, rank: -2e6, p: _p().set(...c.dural), s: 0 }); }
  draw(); C.markDirty();
}
const sideShown = () => (C.camera.position.x - C.controls.target.x > 0.02 ? 1 : -1);
export function setMode(m, med = medial) { if (m !== mode) zoomK = NM[m] ? (m === 'tr' && (trZ = 'bn'), NM[m][0][0]) : m === 'motor' || m === 'sens' ? 'brain' : 'all'; mode = m; medial = med; items = []; draw(); invalidate(); }

/* ---------------------------------------------------------------- drawing: names in two columns beside the brain, straight leader lines */
let lay = [], dots = [];
const bi = (t) => /[\u0600-\u06ff]/.test(t) ? `\u2067${t}\u2069` : t;      // an Arabic name keeps its own direction (brackets, numbers)
const css = (c) => Array.isArray(c) ? `rgb(${c.join(',')})` : c;
export function draw() {
  if (!svg) return;
  spots = []; if (!items.length || C.busy()) { svg.replaceChildren(); lay = []; return; }
  const w = C.canvas.clientWidth, h = C.canvas.clientHeight, box = C.area(), v = _p(); let RH = w < 1100 ? 20 : 23, fs = w < 1100 ? 11.5 : 13;
  let P = items.map(e => { v.copy(e.p).project(C.camera); return { e: { ...e, text: tb(e.text) }, x: (v.x * 0.5 + 0.5) * w, y: (-v.y * 0.5 + 0.5) * h }; }).filter(q => q.x > box.l && q.x < box.r && q.y > box.t - 10 && q.y < box.b + 10);
  if (!P.length) { svg.replaceChildren(); lay = []; return; }
  dots = P.filter(q => q.e.num).map(q => ({ x: q.x, y: q.y, n: q.e.num, c: q.e.col })); P = P.filter(q => q.e.text); spots = P.map(q => ({ x: q.x, y: q.y, t: q.e.text })); const SP = (q) => `<circle class="sp${q.t === hot ? ' hot' : ''}" cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="${q.t === hot ? 5.5 : 3}"/>`;
  for (let it = 0; it < 12; it++) for (let i = 0; i < dots.length; i++) for (let j = i + 1; j < dots.length; j++) { const a = dots[i], b = dots[j]; let dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy); if (d >= 18) continue; if (d < 0.5) { dx = 0; dy = 1; d = 1; } const k = (18 - d) / 2 / d; a.x -= dx * k; a.y -= dy * k; b.x += dx * k; b.y += dy * k; }
  const DOT = () => dots.map(d => `<circle class="cb" cx="${d.x.toFixed(1)}" cy="${d.y.toFixed(1)}" r="8.5" style="fill:${d.c}"/><text class="cbn" x="${d.x.toFixed(1)}" y="${(d.y + 4).toFixed(1)}" text-anchor="middle">${d.n}</text>`).join('');
  if (w <= 760 && h > 480 && mode === 'tr') { lay = []; svg.setAttribute('viewBox', `0 0 ${w} ${h}`); svg.innerHTML = DOT(); return; }
  if (nm.hover()) { lay = []; svg.setAttribute('viewBox', `0 0 ${w} ${h}`); svg.innerHTML = spots.map(SP).join('') + DOT() + (cur ? marks(w, h) : ''); return; }   // a clean picture: only the points, the name comes under the pointer
  if (w <= 760 && h > 480) return phone(P, w, h, box);
  const ext = C.extent(), cx = (ext.l + ext.r) / 2, one = P.filter(q => q.e.s).length > P.length / 2;
  let dR = 1; if (one) { const a = P.filter(q => q.e.s < 0), m = a.reduce((s, q) => s + q.x, 0) / Math.max(1, a.length); dR = m > cx ? 1 : -1; }
  const cols = { 1: [], '-1': [] }; for (const q of P) cols[one && q.e.s ? (q.e.s < 0 ? dR : -dR) : (q.x > cx ? 1 : -1)].push(q);
  if (cordMode()) for (let n = 0; n < 40; n++) { const a = cols[1].length > cols['-1'].length ? 1 : -1, B = cols[a], S = cols[-a]; if (B.length - S.length < 3) break; let j = 0; B.forEach((q, i) => { if (Math.abs(q.x - cx) < Math.abs(B[j].x - cx)) j = i; }); if (Math.abs(B[j].x - cx) > (ext.r - ext.l) * 0.3) break; S.push(B.splice(j, 1)[0]); }
  if (mode === 'gyri' && medial) { const n = Math.max(cols[1].length, cols['-1'].length), r = (box.b - box.t) / (n + 1.05); if (r < RH) { RH = Math.max(15.5, r); fs = Math.min(fs, RH * 0.66); } }   // many names: closer rows instead of missing names
  const B0 = box.b; const cap = Math.max(4, Math.floor((box.b - box.t) / RH) - 1); lay = [];
  for (const s of [1, -1]) {
    let L = cols[s]; if (L.length > cap) L = L.sort((a, b) => a.e.rank - b.e.rank).slice(0, cap); L.sort((a, b) => a.y - b.y); if (!L.length) continue;
    if (cordMode()) box.b = s > 0 && w > 760 ? Math.min(B0, h - 74) : B0;
    const y = L.map(q => q.y); for (let it = 0; it < 60; it++) { for (let i = 1; i < y.length; i++) { const o = RH - (y[i] - y[i - 1]); if (o > 0) { y[i - 1] -= o / 2; y[i] += o / 2; } } if (y[0] < box.t) y[0] = box.t; if (y.at(-1) > box.b) y[y.length - 1] = box.b; }
    for (let i = 1; i < y.length; i++) y[i] = Math.max(y[i], y[i - 1] + RH - 0.5);
    if (y.at(-1) > box.b) { y[y.length - 1] = box.b; for (let i = y.length - 2; i >= 0; i--) y[i] = Math.min(y[i], y[i + 1] - RH + 0.5); }
    // leader lines do not cross: swap two names whenever that untangles their lines
    const X0 = s > 0 ? ext.r + 26 : ext.l - 26, cr = (i, j) => { const f = (q, yy, x) => q.y + (yy - q.y) * (x - q.x) / (X0 - q.x || 1), xs = s > 0 ? Math.max(L[i].x, L[j].x) : Math.min(L[i].x, L[j].x); return (f(L[i], y[i], xs) - f(L[j], y[j], xs)) * (y[i] - y[j]) < 0; };
    for (let it = 0; it < 40; it++) { let ch = false; for (let i = 0; i < L.length; i++) for (let j = i + 1; j < Math.min(L.length, i + 9); j++) if (cr(i, j)) { [L[i], L[j]] = [L[j], L[i]]; ch = true; } if (!ch) break; }
    const free = (s > 0 ? box.r - ext.r : ext.l - box.l) - 26, fit = (t) => Math.max(fs * 0.74, Math.min(fs, (free - 22) / (t.length * 0.56))), maxW = Math.max(...L.map(q => q.e.text.length * fit(q.e.text))) * 0.56 + 22;
    const X = s > 0 ? Math.min(ext.r + 26, box.r - maxW) : Math.max(ext.l - 26, box.l + maxW);
    L.forEach((q, i) => lay.push({ t: q.e.text, f: fit(q.e.text), c: q.e.col, u: q.e.sul, k: q.e.cross, x: q.x, y: q.y, X, Y: y[i], s }));
  }
  const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
  if (nm.test()) nm.count(names());
  svg.innerHTML = lay.map(l => `<path class="o" d="M${l.x.toFixed(1)} ${l.y.toFixed(1)}L${(l.X - l.s * 2).toFixed(1)} ${l.Y.toFixed(1)}"/><path class="l" d="M${l.x.toFixed(1)} ${l.y.toFixed(1)}L${(l.X - l.s * 2).toFixed(1)} ${l.Y.toFixed(1)}"/><circle cx="${l.x.toFixed(1)}" cy="${l.y.toFixed(1)}" r="2.6"/>${nm.covered(l.t) ? nm.cover(l, esc) : `<rect x="${l.s > 0 ? l.X + 1 : l.X - 9}" y="${l.Y - 5}" width="8" height="10" rx="2.5" fill="${css(l.c)}"/><text${l.u ? ' class="u"' : l.k ? ' class="cr"' : ''} x="${l.X + l.s * 14}" y="${l.Y + l.f * 0.35}" font-size="${l.f.toFixed(1)}" text-anchor="${l.s > 0 ? 'start' : 'end'}">${esc(bi(l.t))}</text>`}`).join('')
    + DOT() + (cur ? marks(w, h) : '');
}
// phones: numbers on the picture and the names in a list below it
function phone(P, w, h, box) {
  const top = box.b + 16, rows = Math.max(4, Math.floor((h - 14 - top) / 15)), N = rows * 2, esc = (t) => t.replace(/&/g, '&amp;'), keep = []; lay = [];
  for (const q of P.sort((a, b) => a.e.rank - b.e.rank)) { if (keep.length >= N) break; if (keep.some(k => Math.hypot(k.x - q.x, k.y - q.y) < 10)) continue; keep.push(q); }
  keep.sort((a, b) => a.y - b.y || a.x - b.x); svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
  phoneNames = keep.map(q => q.e.text); if (nm.test()) nm.count(phoneNames);
  svg.innerHTML = keep.map((q, i) => { const c = Math.floor(i / rows), y = top + (i % rows) * 15; return `<circle cx="${q.x.toFixed(1)}" cy="${q.y.toFixed(1)}" r="6.5" class="n"/><text class="nn" x="${q.x.toFixed(1)}" y="${(q.y + 3).toFixed(1)}" text-anchor="middle">${i + 1}</text><text x="${12 + c * (w - 20) / 2}" y="${y}" font-size="10.5"${nm.covered(q.e.text) ? ` class="tq" data-q="${esc(q.e.text).replace(/"/g, '&quot;')}"` : ''}>${i + 1}. ${nm.covered(q.e.text) ? '? ? ?' : esc(bi(q.e.text.length > 33 ? q.e.text.slice(0, 32) + '…' : q.e.text))}</text>`; }).join('');
}
function marks(w, h) {   // orientation letters around the section
  const e = C.extent(), a = cur.axis, c = [(e.l + e.r) / 2, (e.t + e.b) / 2], L = a === 'tra' ? ['A', 'P'] : a === 'cor' ? ['S', 'I'] : ['S', 'I'];
  return `<text class="k" x="${c[0]}" y="${e.t - 8}" text-anchor="middle">${tb({ A: 'Anterior', P: 'Posterior', S: 'Superior', I: 'Inferior' }[L[0]])}</text>`;
}
export function drawOn(g, k, white) {                  // the same names on the saved image
  g.save(); g.font = `600 ${13 * k}px system-ui,sans-serif`; g.textBaseline = 'middle';
  for (const l of lay) { g.strokeStyle = white ? '#333' : '#fff'; g.lineWidth = k; g.beginPath(); g.moveTo(l.x * k, l.y * k); g.lineTo((l.X - l.s * 2) * k, l.Y * k); g.stroke(); g.fillStyle = css(l.c); g.fillRect((l.s > 0 ? l.X + 1 : l.X - 9) * k, (l.Y - 5) * k, 8 * k, 10 * k); g.fillStyle = white ? '#111' : '#fff'; g.textAlign = l.s > 0 ? 'left' : 'right'; g.fillText(nm.covered(l.t) ? '?' : l.t, (l.X + l.s * 14) * k, l.Y * k); }
  for (const d of dots) { g.fillStyle = d.c; g.strokeStyle = '#fff'; g.lineWidth = 1.5 * k; g.beginPath(); g.arc(d.x * k, d.y * k, 8.5 * k, 0, 7); g.fill(); g.stroke(); g.fillStyle = '#000'; g.textAlign = 'center'; g.fillText(d.n, d.x * k, d.y * k); }
  g.restore();
}
let phoneNames = [];
export const names = () => lay.length ? [...lay].sort((a, b) => a.s - b.s || a.Y - b.Y).map(l => l.t) : phoneNames;
export function near(x, y, r = 13) { let b = null, e = r; if (nm.hover()) for (const q of spots) { const d = Math.hypot(q.x - x, q.y - y); if (d < e) { e = d; b = q.t; } } if (b !== hot) { hot = b; draw(); } return b; }   // the named point under the pointer
// corners of the brain in body space, for the camera and the label columns
export function corners() {
  const o = D ? D.org : [-72, -106, -72], y = [-104, 72], z = cur && cur.axis === 'tra' ? [cur.mm, cur.mm] : [-66, 80], r = [];
  const Y = cur && cur.axis === 'cor' ? [cur.mm, cur.mm] : y;
  for (const x of cur && cur.axis === 'sag' ? [cur.mm] : [-68, 68]) for (const b of Y) for (const c of z) r.push(toBody(x || -0.01, b, c));
  return r;
}
