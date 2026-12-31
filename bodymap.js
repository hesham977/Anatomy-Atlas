// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Where does it hurt? A window is opened in the skin over a painful place, a group of muscles or an organ, and the structures below it are named with arrows.
   The body, its meshes and the renderer belong to app.js; this file has its own scene, camera and materials. Texts: bodytext.js. */
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import * as nm from './namemode.js?v=ui134';
import { t, tb, dn, tx, lang } from './i18n.js?v=ui134';
import { widest, label } from './names3d.js?v=ui134';
import { PAIN, MUS, ORG } from './bodytext.js?v=ui134';
let C, T, el, stage, svg, scene, cam, ctl, on = false, tab = 'pain', cur = null, depth = 1, at = null, sel = null, run = 0, mats = [], ms = [], marks = [], lay = [], due = 0, dirty = true, rt = null, tw = null, had = null, order = [];
const SETS = { pain: PAIN, mus: MUS, org: ORG }, TABS = [['pain', 'Where does it hurt?'], ['mus', 'Muscles'], ['org', 'Organs']];
const $ = (s) => el.querySelector(s), h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const k in a) if (k === 'cls') e.className = a[k]; else if (k.startsWith('on')) e[k] = a[k]; else if (a[k] !== undefined) e.setAttribute(k, a[k]); e.append(...kids.filter((x) => x !== null && x !== undefined && x !== false)); return e; };
export const active = () => on;
export function init(c) { C = c; T = c.THREE; }
const U = {}, MC = document.createElement('canvas').getContext('2d');
/* ---------------------------------------------------------------- materials: the look of the atlas, with the window cut out */
function wrap(m, rank, id, skin) {
  const own = { uR: { value: 0 }, uId: { value: id } }, b0 = m.onBeforeCompile, k0 = m.customProgramCacheKey?.bind(m);
  m.clippingPlanes = null; m.userData.rank = rank; m.userData.own = own;
  m.onBeforeCompile = (s, r) => {
    b0?.call(m, s, r); Object.assign(s.uniforms, U, own);
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vBW;').replace('#include <project_vertex>', '#include <project_vertex>\nvBW = (modelMatrix * vec4(transformed, 1.0)).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vBW; uniform vec3 uC; uniform vec3 uD; uniform vec3 uS; uniform vec3 uV; uniform vec2 uE; uniform float uZ; uniform float uPass; uniform float uR; uniform float uId; float bwE;')
      .replace('#include <clipping_planes_fragment>', '#include <clipping_planes_fragment>\n { vec3 q = vBW - uC; bwE = 9.0; if (uR > 0.0 && dot(q, uD) > -uZ) { bwE = length(vec2(dot(q, uS), dot(q, uV)) / uE) - uR; if (bwE < 0.0) discard; }' + (skin ? '' : ' float bo = length(vec2(dot(q, uS), dot(q, uV)) / uE); if (bo > 1.35 || (bo > 1.03 && dot(q, uD) > -0.2)) discard;') + ' }')
      .replace('#include <dithering_fragment>', `#include <dithering_fragment>\n if (uPass > 0.5) gl_FragColor = vec4(vBW, uId); else { ${skin ? 'if (!gl_FrontFacing) gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(0.80, 0.66, 0.42), 0.5); float e0 = 1.0 - smoothstep(0.018, 0.034, bwE); gl_FragColor.rgb = mix(gl_FragColor.rgb, vec3(0.80, 0.16, 0.14), e0);' : 'float e0 = 1.0 - smoothstep(0.0, 0.02, bwE); gl_FragColor.rgb *= 1.0 - 0.35 * e0;'} }`);
  };
  m.customProgramCacheKey = () => (k0 ? k0() : '') + (skin ? '|bs' : '|bw'); return m;
}
const RANK = (p) => p.s === 'integumentary' ? 0 : /^(muscular|fascia)/.test(p.s) ? (/diaphragm|papillary|rectus\b(?!.*(abdominis|femoris|capitis))|oblique$|vocal|aryten|coccyg|puborect/i.test(p.n) && !/external oblique|internal oblique/i.test(p.n) ? 9 : 1) : /^(skeletal|connective|joints)/.test(p.s) ? 2 : 9;
const WALL = /epigastric|musculophrenic|intercostal|internal thoracic|subcostal|deep circumflex iliac|lateral thoracic|segmental hepatic|segmental tributary|segmental branch of (left |right )?(portal|hepatic)/i;
const LEVELS = [['Muscles', 1], ['Bones, vessels and nerves', 2], ['Organs', 3]];
const base = ['integumentary', 'skeletal', 'skeletal_h', 'skeletal_d', 'connective', 'connective_h'], musc = ['muscular', 'muscular_h', 'muscular_z'], VN = ['arterial', 'arterial_h', 'venous', 'venous_h', 'nerves_z'];
const need = (q) => [...base, ...musc, ...(q.sys || VN)].filter((s) => C.has(s));
/* ---------------------------------------------------------------- the place of a card on this body */
const mid = (p) => [(p.b[0] + p.b[3]) / 2, (p.b[1] + p.b[4]) / 2, (p.b[2] + p.b[5]) / 2];
const sideOk = (p, q) => q.mid ? true : /\b(left)\b/i.test(p.n) ? !!q.left : /\b(right)\b/i.test(p.n) ? !q.left : true;
const find = (re, q, sys) => C.parts().filter((p) => (!sys || sys.test(p.s)) && (q.sys?.includes(p.s) || !/^(neuro|cord|attach|variants|repro_s|pelvis|pregnancy|brain_hra)/.test(p.s)) && re.test(p.n) && sideOk(p, q));
function box(q) { const b = new T.Box3(), a = new T.Vector3(); let L = find(q.at, q, /^(skeletal|connective)/); if (!L.length) L = find(q.at, q); for (const p of L) { b.expandByPoint(a.set(p.b[0], p.b[1], p.b[2])); b.expandByPoint(a.set(p.b[3], p.b[4], p.b[5])); } return b; }
function place(q, P) {
  const k = C.scale(), b = box(q), c = P ? P.clone() : b.isEmpty() ? new T.Vector3(0, 1 * k, 0) : b.getCenter(new T.Vector3()); if (!P && q.off) c.add(new T.Vector3(...q.off).multiplyScalar(k));
  let [az, e] = q.dir || [0, 4]; az *= Math.PI / 180; e *= Math.PI / 180; const d = new T.Vector3(Math.sin(az) * Math.cos(e), Math.sin(e), Math.cos(az) * Math.cos(e)); if (P) c.addScaledVector(d, -(q.in ?? .05) * k);
  const s = new T.Vector3(0, 1, 0).cross(d).normalize(), v = d.clone().cross(s).normalize(); return { c, d, s, v, r: (q.r || .1) * k, e: q.e || [1, 1], z: (q.z || 0) * k };
}
/* ---------------------------------------------------------------- opening, closing */
export async function open(which, key, P) {
  if (!el) build(); if (!on) { had = document.activeElement; on = true; document.body.classList.add('bmap'); el.hidden = false; await C.enter(); size(); }
  if (which && SETS[which]) tab = which; let q = key && SETS[tab][key]; if (q?.sex && q.sex !== C.sex()) q = null; at = P || null; sel = null; marks = []; cur = q ? key : null; depth = q ? q.depth || 1 : 0; panel(); hash(); await show(q); if (!P) $('.bmX').focus({ preventScroll: true });
}
export function close(quiet) { if (!on) return; on = false; run++; drop(); el.hidden = true; document.body.classList.remove('bmap'); if (!quiet && /^#guide/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); C.leave(); had?.focus?.(); }
const hash = () => history.replaceState(null, '', '#guide=' + tab + (cur ? '.' + cur : ''));
export function langChanged() { if (on) { panel(); due = 1; } }
function drop() { for (const m of ms) scene.remove(m); for (const m of mats) { C.forget(m); m.dispose(); } ms = []; mats = []; marks = []; lay = []; if (svg) svg.replaceChildren(); }
async function show(q) {
  const my = ++run, W = q ? place(q, at) : null; aim(W); let sk = 0; const list = q ? need(q) : base.slice(0, 1); $('.bmWait').hidden = false; $('.bmWait').textContent = t('loading');
  if (!ms.length) { await C.ensure(list[0]); if (my !== run) return; fill(q, W, [list[0]]); }
  void sk; for (const group of q ? [list.slice(0, 6).filter((s) => base.includes(s)), list.filter((s) => !base.includes(s))] : []) { await Promise.all(group.map((s) => C.ensure(s))); if (my !== run) return; }
  fill(q, W, list); $('.bmWait').hidden = true;
}
function fill(q, W, list) {
  drop(); const ids = new Set(), S = new T.Sphere(W?.c || new T.Vector3(), W ? W.r * Math.max(...W.e) * 1.5 + .02 : 0), keep = q ? new Set((q.s || []).flatMap(([re]) => find(re, q).map((p) => p.id))) : new Set(), bb = new T.Box3(), thin = q?.thin, gone = q?.gone; order = [null];
  if (W) { U.uC.value.copy(W.c); U.uD.value.copy(W.d); U.uS.value.copy(W.s); U.uV.value.copy(W.v); U.uE.value.set(W.r * W.e[0], W.r * W.e[1]); U.uZ.value = W.z; }
  for (const s of list) for (const m0 of C.meshes(s)) {
    const p = C.part(m0.userData.id); if (!p || ids.has(p.id) || /pubic hair/i.test(p.n)) continue; const skin = s === 'integumentary', key = keep.has(p.id);
    if (!skin) { if (!q) continue; bb.min.set(p.b[0], p.b[1], p.b[2]); bb.max.set(p.b[3], p.b[4], p.b[5]); if (!key && !bb.intersectsSphere(S)) continue; if (!key && (/^(fascia|joints|organs|nodes)/.test(s) || /rectus capitis posterior|platysma|hepatovenous segment/i.test(p.n) || gone?.test(p.n) || (tab === 'org' && /^(arterial|venous)/.test(s) && WALL.test(p.n)) || (!q.mid && !sideOk(p, q) && p.b[4] < .95 * C.scale()))) continue; }
    ids.add(p.id); const u = m0.userData, see = !key && thin?.test(p.n), id = order.length; order.push(p);
    const m = skin ? new T.MeshStandardMaterial({ color: /hair|brow/i.test(p.n) ? '#3b2c24' : /lip/i.test(p.n) ? '#b9766a' : '#d8b29a', roughness: .62, side: T.DoubleSide }) : C.mk(u.col0, { ...u.fin, transparent: !!see, opacity: see ? .25 : 1, depthWrite: !see }, u.look);
    wrap(m, key ? 9 : RANK(p), id, skin); m.userData.id = p.id; mats.push(m); const g = new T.Mesh(m0.geometry, m); g.matrixAutoUpdate = false; g.userData = { p, key, rank: m.userData.rank, skin }; scene.add(g); ms.push(g);
  }
  level();
}
function level() { const q = cur && SETS[tab][cur]; for (const g of ms) { const r = g.userData.rank, u = g.material.userData.own.uR; u.value = !q ? 0 : r === 0 ? 1 : r < depth ? 1 - .09 * r : 0; g.visible = !(q && depth === 1 && q.deep === 1 && /^(digestive|urinary|respiratory|cardiac|reproductive)/.test(g.userData.p.s)); } dirty = true; due = performance.now() + 60; glowSel(); }
function glowSel() { for (const g of ms) if (g.material.emissive) { const hot = sel && g.userData.p.id === sel; g.material.emissive.set(hot ? '#ff8a1f' : '#000'); g.material.emissiveIntensity = hot ? .45 : 0; } dirty = true; }
/* ---------------------------------------------------------------- camera */
function free() { const r = stage.getBoundingClientRect(); return { x: r.left, y: r.top, w: r.width, h: r.height, cx: r.left + r.width / 2, cy: r.top + r.height / 2 }; }
function size() { if (!on) return; const w = innerWidth, H = innerHeight, f = free(); cam.aspect = w / H; cam.fov = w < H ? 40 : 30; cam.setViewOffset(w, H, w / 2 - f.cx, H / 2 - f.cy, w, H); cam.updateProjectionMatrix(); svg.setAttribute('viewBox', `0 0 ${w} ${H}`); dirty = true; due = performance.now() + 120; }
function aim(W) {
  const f = free(), k = 2 * Math.tan(cam.fov * Math.PI / 360), s = C.scale(); let c, d, D;
  if (W) { c = W.c; d = W.d; const R = W.r * Math.max(W.e[1], W.e[0] * Math.min(1, f.h / f.w * 1.25)); D = R * innerHeight / (k * .36 * f.h); if (f.w < 620) D = Math.max(D, W.r * W.e[0] * innerHeight / (k * .30 * f.w)); }
  else { c = new T.Vector3(0, .88 * s, 0); d = new T.Vector3(0, .02, 1).normalize(); D = 1.86 * s * innerHeight / (k * .94 * f.h); }
  const pb = c.clone().addScaledVector(d, D), quick = matchMedia('(prefers-reduced-motion:reduce)').matches; tw = { t0: performance.now(), ms: quick ? 1 : 900, a: ctl.target.clone(), b: c.clone(), pa: cam.position.clone(), pb }; ctl.minDistance = .06; ctl.maxDistance = 5; svg.replaceChildren(); lay = []; dirty = true;
}
export function frame(now) {
  if (tw) { const k = Math.min(1, (now - tw.t0) / tw.ms), e = k < .5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2; ctl.target.lerpVectors(tw.a, tw.b, e); cam.position.lerpVectors(tw.pa, tw.pb, e); cam.lookAt(ctl.target); if (k >= 1) { tw = null; due = now + 80; } dirty = true; } else if (ctl.update()) dirty = true;
  if (!dirty && !(due && now > due && !tw)) return; if (dirty) { dirty = false; C.fat(cam.position.distanceTo(ctl.target)); C.renderer.render(scene, cam); draw(); } if (due && now > due && !tw) { due = 0; measure(); draw(); }
}
/* ---------------------------------------------------------------- names: every structure is measured where it can be seen */
function shoot(w, hh) {
  const R = C.renderer; if (!rt || rt.width !== w || rt.height !== hh) { rt?.dispose(); rt = new T.WebGLRenderTarget(w, hh, { type: T.FloatType, minFilter: T.NearestFilter, magFilter: T.NearestFilter, generateMipmaps: false }); }
  const cc = new T.Color(), ca = R.getClearAlpha(), hid = ms.filter((g) => g.visible && g.material.transparent), A = new Float32Array(w * hh * 4); R.getClearColor(cc); hid.forEach((g) => { g.visible = false; });
  try { U.uPass.value = 1; R.setRenderTarget(rt); R.setClearColor(0, 0); R.clear(); R.render(scene, cam); R.readRenderTargetPixels(rt, 0, 0, w, hh, A); } finally { U.uPass.value = 0; R.setRenderTarget(null); R.setClearColor(cc, ca); hid.forEach((g) => { g.visible = true; }); } return A;
}
function measure() {
  marks = []; const q = cur && SETS[tab][cur]; if (!q) return; const w = Math.min(1100, Math.round(innerWidth * .8)), hh = Math.round(w * innerHeight / innerWidth), A = shoot(w, hh), pg = new Uint16Array(w * hh), G = [null], of = new Uint16Array(order.length), keys = new Map(), note = q.s || [];
  order.forEach((p, i) => { if (!p || p.s === 'integumentary') return; if (!sideOk(p, q)) return; const k = note.findIndex(([re]) => re.test(p.n) && sideOk(p, q)); let n = k >= 0 && note[k][1] ? tb(note[k][1]) : label(p)?.[0]; if (!n) return; if (!keys.has(n)) { keys.set(n, G.length); G.push({ n, id: p.id, k: k >= 0 ? k : 99, c: '#' + (ms.find((g) => g.userData.p === p)?.material.color.getHexString() || 'fff') }); } of[i] = keys.get(n); const g = G[of[i]]; if (k >= 0 && k < g.k) { g.k = k; g.id = p.id; } });
  for (let i = 0; i < pg.length; i++) { const id = Math.round(A[i * 4 + 3]); if (id > 0) pg[(hh - 1 - (i / w | 0)) * w + i % w] = of[id] || 0; }
  const L = widest(pg, w, hh, G.length).map(([d, x, y, n], i) => { if (!i || !G[i] || d < (G[i].k < 99 ? 1.2 : 2.5) || n < (G[i].k < 99 ? 22 : 150)) return null; const j = ((hh - 1 - y) * w + x) * 4; return { ...G[i], a: n, P: new T.Vector3(A[j], A[j + 1], A[j + 2]) }; }).filter(Boolean);
  const max = innerWidth <= 760 ? 9 : 16; L.sort((a, b) => a.k - b.k || b.a - a.a); marks = L.slice(0, Math.max(max, L.filter((e) => e.k < 99).length));
  for (const e of el.querySelectorAll('.bmS button')) { const i = +e.dataset.i; e.classList.toggle('off', !marks.some((m) => m.k === i)); }
}
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
function draw() {
  if (!nm.on() || !marks.length || tw) { if (svg.childNodes.length) svg.replaceChildren(); lay = []; return; }
  const f = free(), v = new T.Vector3(), W = innerWidth, H = innerHeight, small = W <= 760, fs = small ? 11 : 13.5, rh = small ? 22 : 27, P = marks.map((m) => { v.copy(m.P).project(cam); return { m, x: (v.x * .5 + .5) * W, y: (-v.y * .5 + .5) * H, z: v.z }; }).filter((e) => e.z < 1 && e.x > f.x && e.x < f.x + f.w && e.y > f.y && e.y < f.y + f.h); if (!P.length) { svg.replaceChildren(); return; }
  v.copy(U.uC.value).project(cam); const mx = Math.max(f.x + 90, Math.min(f.x + f.w - 90, (v.x * .5 + .5) * W)); P.sort((a, b) => a.x - b.x); let nl = P.filter((e) => e.x < mx).length; const cap = Math.max(4, Math.floor((f.h - 84) / rh)); nl = Math.max(P.length - cap, Math.floor(P.length * .35), Math.min(nl, Math.ceil(P.length * .65), cap)); lay = [];
  for (const [s, L] of [[-1, P.slice(0, nl)], [1, P.slice(nl)]]) { L.sort((a, b) => a.y - b.y); const y = L.map((e) => e.y), top = f.y + 18, bot = f.y + f.h - 62; for (let it = 0; it < 60; it++) { for (let i = 1; i < y.length; i++) { const o = rh - y[i] + y[i - 1]; if (o > 0) { y[i - 1] -= o / 2; y[i] += o / 2; } } if (y.length && y[0] < top) y[0] = top; if (y.length && y.at(-1) > bot) y[y.length - 1] = bot; } for (let i = 1; i < y.length; i++) y[i] = Math.max(y[i], y[i - 1] + rh - .5); L.forEach((e, i) => lay.push({ ...e, s, Y: y[i] })); }
  const wide = Math.min(small ? 132 : 300, f.w * .38), tw_ = (n) => { MC.font = `600 ${fs}px system-ui,"Noto Sans Arabic",sans-serif`; return MC.measureText(n).width; }, cut = (n) => { if (tw_(n) <= wide - 16) return n; while (n.length > 4 && tw_(n + '…') > wide - 16) n = n.slice(0, -1).trimEnd(); return n + '…'; };
  svg.innerHTML = lay.map((e) => { const n = cut(e.m.n), w = tw_(n) + 18, X = e.s < 0 ? f.x + 8 + w : f.x + f.w - 8 - w, hot = e.m.id === sel ? ' hot' : '', key = e.m.k < 99 ? ' key' : '', l = { x: e.x, y: e.y, X, Y: e.Y }; e.X = X; e.w = w;
    return `<g class="bl${hot}${key}" data-id="${esc(e.m.id)}"><path class="o" d="M${e.x.toFixed(1)} ${e.y.toFixed(1)}L${X.toFixed(1)} ${e.Y.toFixed(1)}"/><path class="l" d="M${e.x.toFixed(1)} ${e.y.toFixed(1)}L${X.toFixed(1)} ${e.Y.toFixed(1)}"/>${nm.tip(l)}<rect x="${(e.s < 0 ? X - w : X).toFixed(1)}" y="${(e.Y - rh * .44).toFixed(1)}" width="${w.toFixed(1)}" height="${(rh * .88).toFixed(1)}" rx="7"/><text x="${(e.s < 0 ? X - w / 2 : X + w / 2).toFixed(1)}" y="${(e.Y + fs * .35).toFixed(1)}" font-size="${fs}" text-anchor="middle">${esc(n)}</text></g>`; }).join('');
}
/* ---------------------------------------------------------------- the panel */
const chips = (L, f) => h('div', { cls: 'bmC' }, ...L.map(([k, n, o]) => h('button', { type: 'button', cls: o ? 'on' : '', onclick: () => f(k) }, n)));
const para = (head, txt, c = '') => txt ? h('section', { cls: 'bmP ' + c }, h('h3', {}, tb(head)), ...(Array.isArray(txt) ? [h('ul', {}, ...txt.map((x) => h('li', {}, tb(x))))] : [h('p', {}, tb(txt))])) : null;
function link(u) { let [a, n] = u; if (a.startsWith('#skin=')) a = '#skin=' + C.sex()[0] + '0'; return h('a', /^http/.test(a) ? { href: a, target: '_blank', rel: 'noopener' } : { href: a, onclick: () => setTimeout(() => { if (!/^#guide/.test(location.hash)) close(true); }) }, tb(n) + (/^http/.test(a) ? ' ↗' : '')); }
function panel() {
  const q = cur && SETS[tab][cur]; $('.bmT').replaceChildren(...TABS.map(([k, n]) => h('button', { type: 'button', cls: k === tab ? 'on' : '', 'aria-pressed': String(k === tab), onclick: () => open(k) }, tb(n)))); $('.bmX').setAttribute('aria-label', t('close')); $('.bmY').textContent = C.sex() === 'male' ? t('female') + ' ♀' : t('male') + ' ♂'; $('.bmN').textContent = t(nm.on() ? 'nm_off' : 'nm_show'); $('.bmN').classList.toggle('on', nm.on());
  $('.bmH').textContent = tb('Tap a place on the body, or choose from the list.'); $('.bmH').hidden = !!q;
  $('.bmL').hidden = !q; if (q) $('.bmL').replaceChildren(h('b', {}, tb('Show')), ...LEVELS.filter(([, d]) => d < 3 || q.deep !== 0).map(([n, d]) => h('button', { type: 'button', cls: d === depth ? 'on' : '', 'aria-pressed': String(d === depth), onclick: () => { depth = d; panelLevel(); level(); } }, tb(n))));
  const A = $('aside'), S = Object.entries(SETS[tab]).filter(([, v]) => !v.sex || v.sex === C.sex()); A.scrollTop = 0; el.classList.toggle('one', !!q);
  if (!q) { A.replaceChildren(h('p', { cls: 'bmI' }, tb({ pain: 'Choose a painful place. The atlas opens a window in the skin and shows which structures can give the pain, and why.', mus: 'Choose a group of muscles: attachments, nerve, action, how it is tested and what is lost when its nerve is damaged.', org: 'Choose an organ: where it lies under the skin, how it is examined and where its pain is felt.' }[tab])), chips(S.map(([k, v]) => [k, tb(v.n)]), (k) => open(tab, k)), h('p', { cls: 'bmW' }, tb('For learning anatomy only. It does not diagnose or treat. Anyone who is ill should see a doctor; in an emergency call the local emergency number.'))); return; }
  const i = S.findIndex(([k]) => k === cur), step = (d) => open(tab, S[(i + d + S.length) % S.length][0]);
  const list = (q.s || []).filter(([re]) => find(re, q).length).map((s) => [s, q.s.indexOf(s)]);
  A.replaceChildren(...[h('div', { cls: 'bmB' }, h('button', { type: 'button', onclick: () => open(tab) }, tb('Whole body')), h('span', { cls: 'sgap' }), h('button', { type: 'button', 'aria-label': tb('Previous'), onclick: () => step(-1) }, '‹'), h('button', { type: 'button', 'aria-label': tb('Next'), onclick: () => step(1) }, '›')), h('h2', {}, tb(q.n)), q.i ? h('p', { cls: 'bmI' }, tb(q.i)) : null, ...(tab === 'pain' ? [para('Red flags: see a doctor at once', q.red, 'red')] : []),
    list.length ? h('section', { cls: 'bmP bmS' }, h('h3', {}, tb(tab === 'pain' ? 'Structures that can hurt here' : tab === 'mus' ? 'Muscles of the group' : 'Parts and neighbours')), ...list.map(([s, k]) => { const p = find(s[0], q)[0], b = h('button', { type: 'button', 'data-i': k, onclick: () => pickId(p.id) }, h('b', {}, s[1] ? tb(s[1]) : label(p)?.[0] || dn(p.n)), s[2] ? h('span', {}, tb(s[2])) : null); if (tab === 'mus') { const d = C.muscle(s[3] || p.n); if (d) b.append(h('dl', {}, ...['Origin', 'Insertion', 'Nerve', 'Action'].flatMap((x, j) => [h('dt', {}, tb(x)), h('dd', {}, tx(d[j]))]))); } return b; })) : null,
    ...(tab === 'pain' ? [para('Skin area (dermatome)', q.derm), para('Referred pain, and why', q.ref), para('Examine', q.ex)] : tab === 'mus' ? [para('Action of the group', q.act), para('Test its power', q.test), para('Damage to its nerve', q.les, 'red'), para('An exercise that shows the action', q.exr)] : [para('Where it lies under the skin', q.surf), para('Examine', q.ex), para('Where its pain is felt, and why', q.ref), para('Red flags: see a doctor at once', q.red, 'red')]),
    q.go?.length ? h('section', { cls: 'bmP bmG' }, h('h3', {}, tb('Go on in the atlas')), ...q.go.filter(([u]) => C.web || !/^http/.test(u)).map(link)) : null, h('p', { cls: 'bmW' }, tb('For learning anatomy only. It does not diagnose or treat. Anyone who is ill should see a doctor; in an emergency call the local emergency number.'))].filter(Boolean));
}
function panelLevel() { [...$('.bmL').querySelectorAll('button')].forEach((b, i) => { b.classList.toggle('on', i + 1 === depth); b.setAttribute('aria-pressed', String(i + 1 === depth)); }); }
function pickId(id) { sel = sel === id ? null : id; glowSel(); draw(); for (const e of el.querySelectorAll('.bmS button')) { const s = SETS[tab][cur].s[+e.dataset.i], p = C.part(sel); e.classList.toggle('on', !!p && s[0].test(p.n) && sideOk(p, SETS[tab][cur])); } }
// the place that was tapped: the nearest card of this list
function tap(x, y) {
  const w = Math.min(900, innerWidth), hh = Math.round(w * innerHeight / innerWidth), A = shoot(w, hh), j = ((hh - 1 - Math.floor(y / innerHeight * hh)) * w + Math.floor(x / innerWidth * w)) * 4, p = order[Math.round(A[j + 3])]; dirty = true; if (!p) return;
  if (p.s !== 'integumentary') return pickId(p.id); const P = new T.Vector3(A[j], A[j + 1], A[j + 2]), front = cam.position.z > ctl.target.z; let best = null, bd = 9;
  for (const [k, q] of Object.entries(SETS[tab])) { if (q.sex && q.sex !== C.sex()) continue; const b = box({ ...q, left: undefined }), W = place(q), c = W.c.clone(); if (b.isEmpty()) continue; if (!q.mid && P.x > 0 !== c.x > 0) c.x = -c.x; const back = W.d.z < -.3; let d = Math.hypot(c.x - P.x, c.y - P.y) / Math.max(.5, W.r / .1) + (tab !== 'org' && back === front && Math.abs(W.d.z) > .3 ? .5 : 0); if (d < bd) { bd = d; best = k; } }
  if (best) open(tab, best, null);
}
function build() {
  Object.assign(U, { uC: { value: new T.Vector3() }, uD: { value: new T.Vector3(0, 0, 1) }, uS: { value: new T.Vector3(1, 0, 0) }, uV: { value: new T.Vector3(0, 1, 0) }, uE: { value: new T.Vector2(1, 1) }, uZ: { value: 0 }, uPass: { value: 0 } });
  stage = h('div', { cls: 'bmO' }); svg = document.createElementNS('http://www.w3.org/2000/svg', 'svg'); svg.setAttribute('class', 'bmV');
  el = h('section', { id: 'bmView', role: 'dialog', 'aria-modal': 'true', 'aria-label': tb('Body guide') }, h('header', {}, h('div', { cls: 'sseg bmT', role: 'group' }), h('span', { cls: 'sgap' }), h('button', { type: 'button', cls: 'bmY', onclick: async () => { const k = cur, w = tab, q = k && SETS[w][k]; run++; drop(); await C.body(C.sex() === 'male' ? 'female' : 'male'); if (on) open(w, q && (!q.sex || q.sex === C.sex()) ? k : null); } }), h('button', { type: 'button', cls: 'bmN', onclick: () => { nm.toggle(); panelN(); } }), h('button', { type: 'button', cls: 'bmX', onclick: () => close() }, '×')), h('div', { cls: 'bmM' }, h('div', { cls: 'bmR' }, stage, h('p', { cls: 'bmH' }), h('div', { cls: 'bmL sseg', role: 'group' }), h('div', { cls: 'bmWait', role: 'status' })), h('aside', { tabindex: '0' })), svg); document.body.append(el);
  scene = new T.Scene(); scene.environment = C.env(); scene.environmentIntensity = .42; cam = new T.PerspectiveCamera(30, 1, .01, 20); cam.position.set(0, 1, 4); scene.add(cam); const L = (c, i, x, y, z) => { const d = new T.DirectionalLight(c, i); d.position.set(x, y, z); cam.add(d, d.target); d.target.position.set(0, 0, -1); }; L(0xffffff, 2.1, .35, .9, 1); L(0xdfe8ff, .6, -.8, -.1, .8); L(0xdfeaff, .7, -.7, .5, -1); scene.add(new T.HemisphereLight(0xffffff, 0x445066, .5));
  ctl = new OrbitControls(cam, stage); ctl.enableDamping = true; ctl.dampingFactor = .09; ctl.enablePan = true; ctl.target.set(0, .88, 0); ctl.addEventListener('change', () => { dirty = true; if (!tw) due = performance.now() + 220; });
  let d0 = null; stage.addEventListener('pointerdown', (e) => { d0 = [e.clientX, e.clientY]; tw = null; }); stage.addEventListener('pointerup', (e) => { if (d0 && Math.hypot(e.clientX - d0[0], e.clientY - d0[1]) < 6) tap(e.clientX, e.clientY); d0 = null; });
  svg.addEventListener('click', (e) => { const g = e.target.closest('.bl'); if (g) pickId(g.dataset.id); }); addEventListener('resize', () => { if (on) { size(); aim(cur ? place(SETS[tab][cur], at) : null); } });
  addEventListener('keydown', (e) => { if (!on) return; if (e.key === 'Escape') { if (cur) open(tab); else close(); } else if (/^n$/i.test(e.key)) { nm.toggle(); panelN(); } else if (e.key === 'Tab') { const f = [...el.querySelectorAll('button,a,aside')].filter((x) => x.offsetParent), a = f[0], z = f.at(-1); if (e.shiftKey && document.activeElement === a) { z.focus(); e.preventDefault(); } else if (!e.shiftKey && document.activeElement === z) { a.focus(); e.preventDefault(); } e.stopImmediatePropagation(); return; } else { e.stopImmediatePropagation(); return; } e.preventDefault(); e.stopImmediatePropagation(); }, true);
}
function panelN() { $('.bmN').textContent = t(nm.on() ? 'nm_off' : 'nm_show'); $('.bmN').classList.toggle('on', nm.on()); dirty = true; due = performance.now(); }
