/* Names with leader lines on the 3D pictures of the body systems (skeleton, muscles, vessels, organs ...).
   The names follow the view: every structure that can be seen is measured on the screen, the line ends on its widest visible part,
   and smaller structures get their names when the picture is enlarged. The detailed brain and reproductive views have their own names (brainsec.js). */
import * as nm from './namemode.js?v=ui134';
const live = () => nm.on() || !!C?.only?.();                              // in the clean picture only the bony points that were asked for are named
let C, svg, due = 0, items = [], ext = null, rt = null, mat = null, lay = [], wasBusy = true;
export function init(ctx) { C = ctx; svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.id = 'sysLabels'; document.body.appendChild(svg); for (const ev of ['pointermove', 'pointerdown']) addEventListener(ev, (e) => { if (lay.length && (ev === 'pointerdown' || !e.buttons)) hot([e.clientX, e.clientY]); }, { passive: true }); }
export const shown = () => nm.on();
export const names = () => [...lay].sort((a, b) => a.s - b.s || a.Y - b.Y).map(l => l.t0);
export const area = () => C.area();
export function reset() { items = []; draw(); invalidate(); }
export function invalidate() { due = performance.now() + 240; }
let zone = null;                                          // a limb view: its own structures come first
export function focus(f) { zone = f; invalidate(); }
export function clear() { items = []; draw(); }

/* ---------------------------------------------------------------- wording */
// the side is part of the name where the right and the left structure are not mirror images of each other
const KEEP = /bundle branch|lymphatic duct|ventric|atri(um|al|a)\b|coronary|cardiac|marginal (vein|artery|branch)|\bgastric|\bgastro-?epip|colic|hepat|portal|cusp|leaflet|valve|liver|\blungs?\b|bronch|pulmonary|segmental|lingular|lobar|basal (seg|art|vein)|thym|brachiocephalic|papillary|circumflex branch|interventricular|biliary/i;
const PAIR = /\b(left|right)\b\s*|\s*\((left|right) (half|part)\)|\s*\((left|right)\)/gi;
const cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
const ORG = /^(digestive|respiratory|urinary|reproductive|endocrine|lymphatic|cardiac)$/;
export function baseName(n) {
  let t = n; const side = /\bleft\b/i.test(n) ? 'l' : /\bright\b/i.test(n) ? 'r' : '';
  if (side && !KEEP.test(n)) t = cap(n.replace(PAIR, '').replace(/\s+/g, ' ').trim());
  t = t.replace(/^Trunk of (the )?/i, '').replace(/^Heart (left|right)/, (a, b) => cap(b)).replace(/ \((adrenal gland|vertebra prominens|flexor accessorius|superior intercostal artery)\)/, '').replace(/ muscle$/, (a) => /intercostal|papillary/i.test(t) ? a : '').replace(/^(Proximal|Middle|Distal) part of (ileum|jejunum)$/, (a, b, c) => cap(c)).replace(/ of forebrain$/, '');
  t = t.replace(/^(Left|Right) cardiac atrium$/, '$1 atrium').replace(/^Trachea cartilage$/, 'Tracheal cartilages').replace(/ \(compact bone\)$/, '').replace(/^Lateral hemisphere of cerebellum$/, 'Cerebellar hemisphere').replace(/^Hepatovenous segment.*/, 'Hepatic veins of the liver segments');
  t = t.replace(/ \([a-z]\)$/, '').replace(/ permanent /, ' ');
  t = t.replace(/ (trunk|cord) of brachial plexus$/, ' $1');
  return [cap(t), side && t !== n && !KEEP.test(n) ? side : ''];
}
// on the whole body small neighbours share one name, as on a wall chart
const FAR = [
  [/costal cartilage$/, 'Costal cartilages'], [/\brib$/, 'Ribs'], [/intervertebral disc/i, 'Intervertebral discs'], [/cervical vertebra|^(atlas|axis)$/i, 'Cervical vertebrae'], [/thoracic vertebra/i, 'Thoracic vertebrae'], [/lumbar(-type)? vertebra/i, 'Lumbar vertebrae'],
  [/phalanx.*(finger|thumb)$/, 'Phalanges of the hand'], [/phalanx.*toe$/, 'Phalanges of the foot'], [/metacarpal bone/, 'Metacarpal bones'], [/metatarsal bone/, 'Metatarsal bones'], [/^(scaphoid|lunate|triquetral|pisiform|trapezium|trapezoid|capitate|hamate)/i, 'Carpal bones'], [/^(calcaneus|talus|cuboid|navicular|.*cuneiform bone)/i, 'Tarsal bones'],
  [/tooth$/, 'Teeth'], [/^(manubrium|body of sternum|xiphoid)/i, 'Sternum'], [/biliary tree/, 'Bile ducts'], [/^taenia/i, 'Taeniae coli'], [/segmental bronch|lingular bronch|bronchial tree/, 'Segmental bronchi'],
  [/segment of spinal cord|segment of \w+ spinal cord/i, 'Spinal cord'], [/^liver segment/i, 'Liver'], [/lobe of (left|right) lung|bronchopulmonary segment/, (n) => /left|lingular/i.test(n) ? 'Left lung' : 'Right lung'],
  [/^(superficial|deep|long|short|medial|lateral|superior|inferior|oblique|transverse|humeral|ulnar|anterior|posterior|frontal|occipital|orbital|palpebral|abdominal|clavicular|sternocostal|acromial|spinal|ascending|descending|transverse)( intermediate)? (part|head|belly) of (?!small|middle cerebral|lung|liver)/i, (n) => cap(n.replace(/^.*? (part|head|belly) of /, ''))],
];
const FINE = /branch|tributary|segmental|segment |digital|perforating|metacarpal (artery|vein)|metatarsal (artery|vein)|recurrent|communicating| part of |ciliary/i;   // drawn on the whole body, but too fine to name there
const MAJOR = /^(arch of aorta|ascending aorta|descending (thoracic )?aorta|abdominal aorta|pulmonary trunk|brachiocephalic trunk|(left|right) (brachiocephalic vein|pulmonary artery)|common carotid|internal carotid|subclavian|axillary|brachial|radial artery|ulnar artery|common iliac|external iliac|internal iliac|femoral|deep femoral|popliteal|anterior tibial (artery|vein)|posterior tibial (artery|vein)|fibular|renal|celiac trunk|superior mesenteric|dorsalis pedis|superior vena cava|inferior vena cava|internal jugular|cephalic|basilic|median cubital|great saphenous|small saphenous|hepatic portal|splenic|wall of)/i;
const NERVE = /^(sciatic|femoral|tibial|common fibular|deep fibular|superficial fibular|median|ulnar|radial|musculocutaneous|axillary|vagus|intercostal|phrenic|obturator|saphenous|sural|superior gluteal|pudendal|long thoracic|lateral femoral cutaneous|medial plantar) nerve|^sympathetic trunk|^intercostal nerves/i;
const CORD = [[/cauda equina/, 'Cauda equina'], [/ganglion/, 'Dorsal root ganglia'], [/^(dorsal|ventral) root/i, (n) => /^d/i.test(n) ? 'Dorsal roots' : 'Ventral roots'], [/spinal nerve$/, 'Spinal nerves'], [/segment/, 'Spinal cord']];
export const label = (p) => nameOf(p, false, false);
function nameOf(p, far, mid) {
  if (C.lang() !== 'en') { const d = C.dn(p.n); if (d !== p.n) { const m = / \([^()]*\)$/.exec(d), keep = KEEP.test(p.n) || !/\b(left|right)\b/i.test(p.n); return [keep || !m ? d : d.slice(0, m.index), keep ? '' : /\bleft\b/i.test(p.n) ? 'l' : 'r']; } }
  const [t, s] = baseName(p.n);
  if (mid && /spinal cord segment$|segment of .*spinal cord/i.test(t)) return ['Spinal cord', s];
  if (mid && p.s === 'cord') for (const [re, r] of CORD) if (re.test(t)) return [typeof r === 'string' ? r : r(t), s];
  if (mid && !far && /^skeletal/.test(p.s)) for (const [re, r] of FAR.slice(6, 12)) if (re.test(t)) return [r, s];   // hand and foot: one name for each row of bones until they are enlarged
  if (far) {
    if (/^(arterial|venous|nerv|cord|nodes)/.test(p.s) && FINE.test(t) && !/spinal cord/.test(t)) return null;
    for (const [re, r] of FAR) if (re.test(t)) return [typeof r === 'string' ? r : r(t), s || (r === 'Costal cartilages' || r === 'Ribs' ? s : '')];
  }
  return [t, s];
}

/* ---------------------------------------------------------------- what is on the screen */
export function tick(now, idle) {
  const b = C.busy() || !live();
  if (b) { if (!wasBusy || items.length) { items = []; draw(); } wasBusy = true; return; }
  if (wasBusy) { wasBusy = false; invalidate(); }
  if (due && now > due && idle) { due = 0; measure(); }
}
export function widest(grp, W, H, nG) {   // centre of the widest visible place of every group (chamfer distance)
  const d = new Float32Array(W * H), best = Array.from({ length: nG }, () => [0, 0, 0, 0]);
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x, c = grp[i]; if (!c) continue; if (!x || !y || x === W - 1) { d[i] = 0.5; continue; }
    d[i] = Math.min((grp[i - 1] === c ? d[i - 1] : -0.5) + 1, (grp[i - W] === c ? d[i - W] : -0.5) + 1, (grp[i - W - 1] === c ? d[i - W - 1] : -0.9) + 1.41, (grp[i - W + 1] === c ? d[i - W + 1] : -0.9) + 1.41); }
  for (let y = H - 1; y >= 0; y--) for (let x = W - 1; x >= 0; x--) { const i = y * W + x, c = grp[i]; if (!c) continue; let e = d[i];
    if (!x || y === H - 1 || x === W - 1) e = 0.5; else e = Math.min(e, (grp[i + 1] === c ? d[i + 1] : -0.5) + 1, (grp[i + W] === c ? d[i + W] : -0.5) + 1, (grp[i + W + 1] === c ? d[i + W + 1] : -0.9) + 1.41, (grp[i + W - 1] === c ? d[i + W - 1] : -0.9) + 1.41);
    d[i] = e; const b = best[c]; b[3]++; if (e > b[0]) { b[0] = e; b[1] = x; b[2] = y; } }
  return best;
}
function measure() {
  const { THREE, renderer, scene, camera, canvas, controls } = C, cw = canvas.clientWidth, ch = canvas.clientHeight, w = Math.min(1600, Math.max(700, Math.round(cw * 1.3))), h = Math.round(w * ch / cw);
  if (!rt || rt.width !== w || rt.height !== h) { rt?.dispose(); rt = new THREE.WebGLRenderTarget(w, h, { type: THREE.FloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter, generateMipmaps: false }); }
  if (!mat) mat = new THREE.ShaderMaterial({ glslVersion: THREE.GLSL3, clipping: true, clippingPlanes: C.clip, side: THREE.DoubleSide, uniforms: { id: { value: 0 }, pass: { value: 0 }, fat: { value: 0 }, bias: { value: 0 } },
    vertexShader: `#include <common>\n#include <clipping_planes_pars_vertex>\nout vec3 vP; uniform float fat; uniform float bias;\nvoid main(){ vec3 q = position + normal * fat; vec4 mvPosition = modelViewMatrix * vec4(q, 1.0); gl_Position = projectionMatrix * mvPosition; if (bias > 0.0) { vec4 qb = projectionMatrix * vec4(mvPosition.xy, mvPosition.z + bias, 1.0); gl_Position.z = qb.z / qb.w * gl_Position.w; }\n#if NUM_CLIPPING_PLANES > 0\n vClipPosition = -mvPosition.xyz;\n#endif\n vP = (modelMatrix * vec4(q, 1.0)).xyz; }`,
    fragmentShader: `#include <common>\n#include <clipping_planes_pars_fragment>\nuniform float id; uniform float pass; in vec3 vP; layout(location=0) out vec4 o0;\nvoid main(){ vec4 diffuseColor = vec4(1.0);\n#include <clipping_planes_fragment>\n o0 = pass < 0.5 ? vec4(id, 0.0, 0.0, 1.0) : vec4(vP, 1.0); }` });
  const all = C.meshes(), ms = all.filter(m => !m.material.transparent), set = new Set(ms), old = [], hid = [], list = [null];
  if (!ms.length) { items = []; draw(); return; }
  scene.traverse(o => { if ((o.isMesh || o.isLine || o.isPoints) && o.visible && !set.has(o)) { hid.push(o); o.visible = false; } });
  ms.forEach((m, i) => { old.push([m.material, m.onBeforeRender]); const f = (m.material.userData.fat || 0) * C.fat(), bz = m.material.userData.bias || 0; m.material = mat; m.onBeforeRender = () => { mat.uniforms.id.value = i + 1; mat.uniforms.fat.value = f; mat.uniforms.bias.value = bz; mat.uniformsNeedUpdate = true; }; list.push(m); });
  const bg = scene.background, sh = renderer.shadowMap.enabled, nu = renderer.shadowMap.needsUpdate, cc = new THREE.Color(), ca = renderer.getClearAlpha(); renderer.getClearColor(cc);
  const A = new Float32Array(w * h * 4), P = new Float32Array(w * h * 4);
  try {
    scene.background = null; renderer.shadowMap.needsUpdate = false; renderer.setClearColor(0, 0); renderer.setRenderTarget(rt);
    for (const [k, buf] of [[0, A], [1, P]]) { mat.uniforms.pass.value = k; renderer.clear(); renderer.render(scene, camera); renderer.readRenderTargetPixels(rt, 0, 0, w, h, buf); }
  } finally {
    renderer.setRenderTarget(null); renderer.setClearColor(cc, ca); scene.background = bg; renderer.shadowMap.enabled = sh; renderer.shadowMap.needsUpdate = nu; ms.forEach((m, i) => { [m.material, m.onBeforeRender] = old[i]; }); hid.forEach(o => { o.visible = true; });
  }
  const dist = camera.position.distanceTo(controls.target), tall = 2 * dist * Math.tan(camera.fov * Math.PI / 360) / camera.zoom, les = C.lesson?.(), far = !les && tall > 1.45 * C.scale(), mid = !les && tall > 0.55 * C.scale(), G = [null], key = new Map(), of = new Uint16Array(list.length);
  const organs = ms.some(m => !/^(skeletal|connective|integ)/.test(m.userData.sys));
  list.forEach((m, i) => { if (!m) return; const p = C.partById.get(m.userData.id); if ((zone && !zone(p)) || C.unnamed?.(p.id)) return; const e = nameOf(p, far, mid); if (!e) return; const k = e[0] + '|' + e[1];
    if (!key.has(k)) { key.set(k, G.length); G.push({ text: e[0], side: e[1], col: '#' + (les ? old[i - 1][0] : m.userData.base).color.getHexString(), lead: organs && (ORG.test(p.s) || (far && ((MAJOR.test(e[0]) && /^(arterial|venous)/.test(p.s)) || p.s === 'nodes_z' || (p.s === 'nerves_z' && NERVE.test(e[0]))))) ? 1 : 0, thin: /^(arterial|venous|nerv|cord|nodes)/.test(p.s), sel: p.id === C.selected(), id: p.id }); } of[i] = key.get(k); });
  const ar = C.area(), pg = new Uint16Array(w * h); let l = w, r = 0, tt = h, bb = 0;
  for (let i = 0; i < pg.length; i++) { const id = Math.round(A[i * 4]); if (A[i * 4 + 3] < 0.5 || !id || !list[id]) continue; const x = i % w, y = h - 1 - (i / w | 0); if (les && (y * cw / w < ar.tl - 12 || x * cw / w < ar.l)) continue; pg[i] = of[id]; if (x < l) l = x; if (x > r) r = x; if (y < tt) tt = y; if (y > bb) bb = y; }
  const kx = cw / w; ext = { l: l * kx, r: r * kx, t: tt * kx, b: bb * kx };
  if (far) { const v = new THREE.Vector3(); for (const m of all) if (m.material.transparent && /^skeletal/.test(m.userData.sys)) { const b = C.partById.get(m.userData.id).b; for (const x of [b[0], b[3]]) { v.set(x, (b[1] + b[4]) / 2, (b[2] + b[5]) / 2).project(camera); const X = (v.x * 0.5 + 0.5) * cw; ext.l = Math.min(ext.l, X); ext.r = Math.max(ext.r, X); } } }
  const by = new Map();
  widest(pg, w, h, G.length).forEach(([q, x, y, n], i) => { const e = G[i]; if (!i || q < (e.thin ? 0.5 : 1) || n < (e.thin ? 12 : 22)) return; const j = (y * w + x) * 4, at = { p: new THREE.Vector3(P[j], P[j + 1], P[j + 2]), n, id: e.id };
    if (!by.has(e.text)) by.set(e.text, { text: e.text, col: e.col, n: 0, lead: e.lead, thin: e.thin, sel: e.sel, at: [] }); const o = by.get(e.text); o.n += n; o.sel ||= e.sel; o.at.push(at); });
  if (zone && by.size < 6) { zone = null; return measure(); }   // the reader has moved to another part of the body
  // named points of the bones: shown when nothing stands in front of them
  const mk = [], vv = new THREE.Vector3(); for (const m of C.marks?.() || []) { vv.copy(m.p).project(camera); if (vv.z > 1) continue; const x = Math.round((vv.x * 0.5 + 0.5) * w), y = Math.round((vv.y * 0.5 + 0.5) * h); if (x < 3 || y < 3 || x > w - 4 || y > h - 4) continue; if (m.n && vv.copy(camera.position).sub(m.p).normalize().dot(m.n) < -0.3) continue;
    let ok = false; if (m.o) { const j = (y * w + x) * 4; ok = !(A[j + 3] > 0.5 && Math.hypot(P[j] - camera.position.x, P[j + 1] - camera.position.y, P[j + 2] - camera.position.z) < camera.position.distanceTo(m.p) - 0.004); }   // the middle of an opening: nothing may stand before it
    for (let a = -2; a < 3 && !ok; a++) for (let b = -2; b < 3; b++) { const j = ((y + b) * w + x + a) * 4; if (A[j + 3] > 0.5 && Math.hypot(P[j] - m.p.x, P[j + 1] - m.p.y, P[j + 2] - m.p.z) < 0.009) { ok = true; break; } } if (!ok) continue;
    mk.push({ text: C.lesson?.() ? m.t : C.dn(m.t), col: '#' + (old[list.findIndex(q => q && q.userData.id === m.b) - 1]?.[0].color.getHexString() || 'f0cd8f'), n: 1, lead: 0, thin: 0, sel: 0, mark: 1, at: [{ p: m.p, n: 1 }] }); }
  items = C.only?.() ? [] : [...by.values()]; for (const o of items) { const m = Math.max(...o.at.map(a => a.n)); o.at = o.at.filter(a => a.n > m * 0.35); o.rank = -o.n * (o.lead ? (o.thin ? 60 : 6) : 1) * (o.sel ? 1e6 : 1) * (o.thin && FINE.test(o.text) ? 0.35 : 1) * (les ? 1e4 : 1); }
  if (mk.length) { mk.forEach(o => { o.rank = -1e4; }); items.push(...mk); }
  draw(); C.markDirty();
}

/* ---------------------------------------------------------------- drawing: the same style as in the brain views */
export function draw() {
  if (!svg) return; lay = [];
  if (!items.length || !live() || C.busy()) { if (svg.childNodes.length) svg.replaceChildren(); return; }
  const w = C.canvas.clientWidth, h = C.canvas.clientHeight, box = C.area(), phone = w <= 760, v = new C.THREE.Vector3(), K = +getComputedStyle(document.documentElement).getPropertyValue('--lbl') || 1, few = !C.lesson?.() && !C.only?.(), dens = (few ? C.dens?.() : 1) || 1, fs0 = (phone ? (few ? 11 : 9.5) : w < 1100 ? 12 : 13) * K, end = (s) => (s > 0 ? box.br : box.bl) ?? box.b;   // few: the free view, where the reader sets how many names are shown
  if (box.bar) { if (ext.l - 14 > box.bar[0] && ext.l - 200 < box.bar[1]) box.tl = Math.max(box.tl, box.low); if (ext.r + 14 < box.bar[1] && ext.r + 200 > box.bar[0]) box.tr = Math.max(box.tr, box.low); }   // a column under the bar of tools begins below it
  const cx = Math.max(box.l + 60, Math.min(box.r - 60, (ext.l + ext.r) / 2)), scr = (p) => { v.copy(p).project(C.camera); return { x: (v.x * 0.5 + 0.5) * w, y: (-v.y * 0.5 + 0.5) * h, z: v.z }; };
  let P = items.map(e => ({ e, a: e.at.map(a => ({ ...scr(a.p), id: a.id })).filter(q => q.z < 1 && q.x > box.l && q.x < box.r && q.y > Math.min(box.tl, box.tr) - 14 && q.y < box.b + 14) })).filter(q => q.a.length);
  const min = few ? Math.max(phone ? 14 : 18.5, (phone ? 21 : 24) / dens) * Math.max(1, K * 0.9) : phone ? 14 : 18.5, capS = { 1: Math.max(3, Math.floor((end(1) - box.tr) / min) + 1), '-1': Math.max(3, Math.floor((end(-1) - box.tl) / min) + 1) };
  let one = !phone && box.r - box.l < 640 ? (Math.max(0, ext.l - box.l) >= Math.max(0, box.r - ext.r) ? -1 : 1) : 0; if (one) { capS[-one] = 0; capS[one] = Math.min(12, capS[one]); }
  if (!one && few && !phone) { const L = ext.l - box.l, R = box.r - ext.r; if (Math.min(L, R) < 140 && Math.max(L, R) > 190) { one = L > R ? -1 : 1; capS[-one] = 0; } }   // a card stands beside the body: all names on the free side
  P.sort((a, b) => a.e.rank - b.e.rank); P = P.slice(0, capS[1] + capS['-1']);
  const cols = { 1: [], '-1': [] }, flex = [];
  for (const q of P) { if (one) { cols[one].push({ e: q.e, x: q.a[0].x, y: q.a[0].y, id: q.a[0].id }); continue; } const R = q.a.filter(s => s.x >= cx), L = q.a.filter(s => s.x < cx); if (R.length && L.length) flex.push([q, L[0], R[0]]); else { const s = R.length ? 1 : -1; cols[s].push({ e: q.e, x: q.a[0].x, y: q.a[0].y, id: q.a[0].id }); } }
  flex.sort((a, b) => a[1].y - b[1].y); let turn = 1;
  for (const [q, L, R] of flex) { const d = cols[1].length - cols['-1'].length, s = d > 1 ? -1 : d < -1 ? 1 : turn; turn = -s; const z = s > 0 ? R : L; cols[s].push({ e: q.e, x: z.x, y: z.y, id: z.id }); }
  // midline structures move to the shorter column
  for (let n = 0; n < 40 && !one; n++) { const a = cols[1].length > cols['-1'].length ? 1 : -1, B = cols[a], S = cols[-a]; if (B.length - S.length < 2 || S.length >= capS[-a]) break; let j = 0; B.forEach((q, i) => { if (Math.abs(q.x - cx) < Math.abs(B[j].x - cx)) j = i; }); if (Math.abs(B[j].x - cx) > (ext.r - ext.l) * 0.28 && B.length <= capS[a]) break; S.push(B.splice(j, 1)[0]); }
  for (const s of [1, -1]) {
    let L = cols[s]; const top = s > 0 ? box.tr : box.tl, bot = end(s); if (L.length > capS[s]) L = L.sort((a, b) => a.e.rank - b.e.rank).slice(0, capS[s]); L.sort((a, b) => a.y - b.y); if (!L.length) continue;
    const RH = Math.min((phone ? (few ? 24 : 17) : few ? 26 : 23) * K, Math.max(min, (bot - top) / Math.max(1, L.length - 1))), fs = Math.min(fs0, RH * 0.63);
    const y = L.map(q => q.y); for (let it = 0; it < 80; it++) { for (let i = 1; i < y.length; i++) { const o = RH - (y[i] - y[i - 1]); if (o > 0) { y[i - 1] -= o / 2; y[i] += o / 2; } } if (y[0] < top) y[0] = top; if (y.at(-1) > bot) y[y.length - 1] = bot; }
    if (y[0] < top) y[0] = top; for (let i = 1; i < y.length; i++) y[i] = Math.max(y[i], y[i - 1] + RH - 0.3);
    if (y.at(-1) > bot) { y[y.length - 1] = bot; for (let i = y.length - 2; i >= 0; i--) y[i] = Math.min(y[i], y[i + 1] - RH + 0.3); }
    const gap = phone ? 10 : 26, X0 = s > 0 ? ext.r + gap : ext.l - gap, cr = (i, j) => { const f = (q, yy, x) => q.y + (yy - q.y) * (x - q.x) / (X0 - q.x || 1), xs = s > 0 ? Math.max(L[i].x, L[j].x) : Math.min(L[i].x, L[j].x); return (f(L[i], y[i], xs) - f(L[j], y[j], xs)) * (y[i] - y[j]) < 0; };
    for (let it = 0; it < 40; it++) { let c = false; for (let i = 0; i < L.length; i++) for (let j = i + 1; j < Math.min(L.length, i + 9); j++) if (cr(i, j)) { [L[i], L[j]] = [L[j], L[i]]; c = true; } if (!c) break; }
    const room = Math.max(phone ? (few ? 110 : 96) : C.lesson?.() ? 236 : 190, (s > 0 ? box.r - ext.r : ext.l - box.l) - gap), wide = (t, f) => t.length * f * 0.56, two = (t) => { if (wide(t, fs * 0.9) <= room - 18 || !/ /.test(t) || RH < 17) return null; let k = -1; for (let i = t.indexOf(' '); i > 0; i = t.indexOf(' ', i + 1)) if (k < 0 || Math.abs(i - t.length / 2) < Math.abs(k - t.length / 2)) k = i; return [t.slice(0, k), t.slice(k + 1)]; },   // a long name goes on two lines, it is not cut
      fit = (t) => Math.max(fs * 0.7, Math.min(fs, (room - 18) / (t.length * 0.56))), cut = (t) => { const n = Math.floor((room - 14) / (fit(t) * (few ? 0.51 : 0.54))); return t.length > n ? t.slice(0, n - 1) + '…' : t; }, T = L.map(q => { const d = two(q.e.text); if (!d) return { a: [cut(q.e.text)], f: fit(q.e.text) }; const f = Math.min(RH * 0.44, fit(d[0]), fit(d[1])); return { a: d.map(cut), f }; }), W = Math.max(...T.map(t => wide(t.a.reduce((m, x) => x.length > m.length ? x : m, ''), t.f))) + 18;
    const X = s > 0 ? Math.min(ext.r + gap, box.r - W) : Math.max(ext.l - gap, box.l + W);
    L.forEach((q, i) => lay.push({ t: T[i].a.join(' '), a: T[i].a, t0: q.e.text, id: q.id, f: T[i].f, c: q.e.col, x: q.x, y: q.y, X, Y: y[i], s }));
  }
  const esc = (t) => t.replace(/&/g, '&amp;').replace(/</g, '&lt;'); svg.setAttribute('viewBox', `0 0 ${w} ${h}`);
  svg.innerHTML = lay.map(l => { const p = `d="M${l.x.toFixed(1)} ${l.y.toFixed(1)}L${(l.X - l.s * 2).toFixed(1)} ${l.Y.toFixed(1)}"`; return `<path class="o" ${p}/><path class="l" ${p}/>${nm.tip(l)}`; }).join('')
    + lay.map(l => nm.covered(l.t0) ? nm.cover(l, esc) : `${few ? plate(l) : ''}<rect x="${(l.s > 0 ? l.X + 1 : l.X - 9).toFixed(1)}" y="${(l.Y - 5).toFixed(1)}" width="8" height="10" rx="2.5" fill="${l.c}"/><text x="${(l.X + l.s * 14).toFixed(1)}" y="${(l.Y + l.f * 0.35).toFixed(1)}" font-size="${l.f.toFixed(1)}" text-anchor="${l.s > 0 ? 'start' : 'end'}">${l.a.length > 1 ? l.a.map((t, i) => `<tspan x="${(l.X + l.s * 14).toFixed(1)}" y="${(l.Y + l.f * (i ? 0.88 : -0.14)).toFixed(1)}">${esc(t)}</tspan>`).join('') : esc(l.t)}</text>`).join('');
  hot(hotAt, true);
  if (nm.test()) nm.count(names());
}
// a quiet ground behind a name, so that it can be read where the column stands on the body
const plate = (l) => { const u = Math.max(...l.a.map(t => t.length)) * l.f * 0.55 + 18, h = l.f * (l.a.length > 1 ? 2.15 : 1.45); return `<rect class="pl" x="${(l.s > 0 ? l.X : l.X - u).toFixed(1)}" y="${(l.Y - h / 2).toFixed(1)}" width="${u.toFixed(1)}" height="${h.toFixed(1)}" rx="4"/>`; };
// the name under the pointer: its line turns gold and the others step back, so that it can be followed in a crowded region
let hotAt = null;
const under = (at) => { for (const l of lay) { const u = Math.max(...l.a.map(t => t.length)) * l.f * 0.58 + 16, x0 = l.s > 0 ? l.X : l.X - u; if (at[0] >= x0 && at[0] <= x0 + u && Math.abs(at[1] - l.Y) < l.f * (l.a.length > 1 ? 1.1 : 0.8)) return l; } return null; };
export const nameUnder = (x, y) => nm.test() ? null : under([x, y])?.id || null;
export function hot(at, same) {     // same: the names were drawn again; the one that was pointed at is found by its structure, not by its place
  if (!svg) return; let n = null; if (nm.test()) hotAt = null; else if (same) n = hotAt && lay.find(l => l.id === hotAt) || null; else { n = under(at); hotAt = n?.id || null; }
  svg.classList.toggle('foc', !!n); for (const e of svg.querySelectorAll('.hot')) e.classList.remove('hot'); if (!n) return;
  const i = lay.indexOf(n), k = svg.children; for (const e of [k[i * 3], k[i * 3 + 1], k[i * 3 + 2]]) e?.classList.add('hot'); const t = [...svg.querySelectorAll('text')][i]; t?.classList.add('hot');
}
export function drawOn(g, k, white) {                  // the same names on the saved image
  g.save(); g.textBaseline = 'middle'; g.direction = document.documentElement.dir || 'ltr';
  for (const l of lay) { g.strokeStyle = white ? '#333' : '#fff'; g.lineWidth = k; g.beginPath(); g.moveTo(l.x * k, l.y * k); g.lineTo((l.X - l.s * 2) * k, l.Y * k); g.stroke(); g.fillStyle = white ? '#111' : '#fff'; nm.head(g, l.x * k, l.y * k, (l.X - l.s * 2) * k, l.Y * k, 9 * k); g.fillStyle = l.c; g.fillRect((l.s > 0 ? l.X + 1 : l.X - 9) * k, (l.Y - 5) * k, 8 * k, 10 * k); g.fillStyle = white ? '#111' : '#fff'; g.font = `600 ${l.f * k}px system-ui,sans-serif`; g.textAlign = l.s > 0 ? 'left' : 'right'; if (nm.covered(l.t0)) g.fillText('?', (l.X + l.s * 14) * k, l.Y * k); else l.a.forEach((t, i) => g.fillText(t, (l.X + l.s * 14) * k, (l.Y + (l.a.length > 1 ? (i - 0.5) * l.f * 1.02 : 0)) * k)); }
  g.restore();
}
