// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* The knife of the real ear: a plane that cuts the bone and shows the photograph of the real slice, with colours and names from a label volume (data-sec/ear, tools/ear). */
import * as THREE from 'three';
import { bytes } from './net.js?v=ui136';
import { t } from './i18n.js?v=ui136';
import { earCT, go } from './ext.js?v=ui136d3';
const BASE = 'data-sec/ear/', VER = 'r4', BONE = ['bone', 'dura', 'cells', 'tymp', 'antr', 'eac', 'iam'], AX = { ax: 1, co: 2, sa: 0 }, VIEW = { ax: innerHeight <= 700 && innerWidth > 760 ? [0, 86, 78, -3, 0, 2] : [0, 86, 78, -3, 0, -4], co: [-10, 10, 74, -3, -3, 0], sa: [-90, 5, 72, 0, -3, -6] };
export async function addCut(m, colours) {
  const I = await (await fetch(`${BASE}index.json?v=${VER}`)).json(); let raw = await bytes(`${BASE}labels.bin.gz?v=${VER}`); if (raw[0] === 0x1f && raw[1] === 0x8b) raw = new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  const { o, n, h, names } = I.l, idOf = (x, y, z) => { const i = Math.round((x - o[0]) / h), j = Math.round((y - o[1]) / h), k = Math.round((z - o[2]) / h); return i < 0 || j < 0 || k < 0 || i >= n[0] || j >= n[1] || k >= n[2] ? '' : names[raw[(k * n[1] + j) * n[0] + i]] || ''; };
  const geo = new THREE.PlaneGeometry(1, 1), film = new THREE.Mesh(geo, new THREE.MeshBasicMaterial({ transparent: true, alphaTest: .5, side: THREE.DoubleSide, toneMapped: false })), cv = document.createElement('canvas'), g = cv.getContext('2d'); let tint = null;
  const over = new THREE.Mesh(new THREE.PlaneGeometry(1, 1), new THREE.MeshBasicMaterial({ transparent: true, side: THREE.DoubleSide, toneMapped: false, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 })); over.renderOrder = 3; film.visible = over.visible = false; film.renderOrder = 1; over.raycast = () => {}; m.root.add(film, over);
  // at the start the bone is a thin glass around the ear, so that the parts are seen in their place
  let ghost = null; m.root.traverse((x) => { if (x.userData.k === 'bone' && !ghost) ghost = x; }); if (ghost) { const g0 = ghost.geometry, dep = new THREE.Mesh(g0, new THREE.MeshBasicMaterial({ colorWrite: false, side: THREE.DoubleSide })); dep.raycast = () => {}; dep.renderOrder = 4; ghost = new THREE.Mesh(g0, new THREE.MeshPhysicalMaterial({ color: '#e9dcc0', roughness: .7, transparent: true, opacity: .2, depthWrite: false, side: THREE.DoubleSide })); ghost.raycast = () => {}; ghost.renderOrder = 5; dep.material.transparent = true; ghost.add(dep); m.root.add(ghost); }
  const S = { on: '', i: { ax: 0, co: 0, sa: 0 }, col: true, front: true }, plane = new THREE.Plane(), tex = new Map(); let A = null, job = 0, dirty = false, shown = new Set(m.start || []); const own = new Map(m.parts.map((p) => [p.id, p.at]));
  for (const k in I.p) S.i[k] = Math.round((0.6 - I.p[k].a) / I.step);
  const load = (k, i) => { const u = `${BASE}${k}/${String(i).padStart(3, '0')}.webp?v=${VER}`; if (!tex.has(u)) { tex.set(u, new THREE.TextureLoader().loadAsync(u).then((x) => { x.colorSpace = THREE.SRGBColorSpace; x.anisotropy = 8; return x; })); if (tex.size > 90) { const f = tex.keys().next().value; tex.get(f).then((x) => { if (x !== film.material.map) x.dispose(); }).catch(() => {}); tex.delete(f); } } return tex.get(u); };
  const place = (q, k, u0, u1, v0, v1, pos) => { const w = u1 - u0, e = v1 - v0, a = (u0 + u1) / 2, b = (v0 + v1) / 2; q.scale.set(w, e, 1); q.rotation.set(k === 'ax' ? -Math.PI / 2 : 0, k === 'sa' ? -Math.PI / 2 : 0, 0); k === 'ax' ? q.position.set(a, pos, -b) : k === 'co' ? q.position.set(a, b, pos) : q.position.set(pos, b, a); };
  // colours of the slice, and one point for the name of every structure in it
  function paintSlice(k, pos) {
    const [a, b] = k === 'ax' ? [0, 2] : k === 'co' ? [0, 1] : [2, 1], W = n[a], H = n[b], fix = Math.round((pos - o[AX[k]]) / h); cv.width = W; cv.height = H; const d = g.createImageData(W, H), sum = {}, at = (i, j) => { const c = [0, 0, 0]; c[AX[k]] = fix; c[a] = i; c[b] = j; return raw[(c[2] * n[1] + c[1]) * n[0] + c[0]]; };
    if (fix >= 0 && fix < n[AX[k]]) for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { const l = at(i, j); if (!l) continue; const id = names[l], s = (sum[id] ||= [0, 0, 0]); s[0] += i; s[1] += j; s[2]++; if (id === 'bone' || id === 'dura' || !colours[id]) continue; const c = colours[id], q = ((k === 'ax' ? j : H - 1 - j) * W + i) * 4; d.data[q] = c[0]; d.data[q + 1] = c[1]; d.data[q + 2] = c[2]; d.data[q + 3] = 120; }
    g.putImageData(d, 0, 0); tint?.dispose(); tint = new THREE.CanvasTexture(cv); tint.colorSpace = THREE.SRGBColorSpace; over.material.map = tint; over.material.needsUpdate = true; const lo = (x) => o[x] - h / 2, hi = (x) => o[x] + (n[x] - .5) * h; k === 'ax' ? place(over, k, lo(0), hi(0), -hi(2), -lo(2), pos) : place(over, k, lo(a), hi(a), lo(b), hi(b), pos);
    const pt = {}; for (const id in sum) { const [x, y, c] = sum[id]; if (c < 4) continue; const mx = x / c, my = y / c; let bi = 0, bj = 0, bd = 1e9; for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) { if (names[at(i, j)] !== id) continue; const e = (i - mx) ** 2 + (j - my) ** 2; if (e < bd) { bd = e; bi = i; bj = j; } } const c3 = [0, 0, 0]; c3[AX[k]] = pos; c3[a] = o[a] + bi * h; c3[b] = o[b] + bj * h; pt[id] = c3; } return pt;
  }
  async function draw() {
    const my = ++job, k = S.on; B.forEach((b) => b.classList.toggle('on', b.dataset.k === k)); box.hidden = !k; bc.classList.toggle('on', S.col); bf.classList.toggle('on', S.front);
    const mats = (all) => m.root.traverse((x) => { const id = x.userData.k; if (!id) return; x.material.clippingPlanes = k && (all || BONE.includes(id)) ? [plane] : null; });
    if (!k) { film.visible = over.visible = false; mats(false); for (const p of m.parts) { p.at = own.get(p.id); p._a = null; } dirty = true; A?.sync(); return; }
    const P = I.p[k]; rg.max = P.n - 1; rg.value = S.i[k]; const pos = P.a + S.i[k] * I.step, x = await load(k, S.i[k]).catch(() => null); if (my !== job || !x) return;
    film.material.map = x; film.material.needsUpdate = true; place(film, k, ...P.u, ...P.v, pos); film.visible = true; plane.set(k === 'ax' ? new THREE.Vector3(0, -1, 0) : k === 'co' ? new THREE.Vector3(0, 0, -1) : new THREE.Vector3(1, 0, 0), k === 'sa' ? -pos : pos); mats(!S.front);
    const pt = paintSlice(k, pos); over.visible = S.col; for (const p of m.parts) { p.at = pt[p.id] || (S.front && !BONE.includes(p.id) ? own.get(p.id) : [0, 0, 0]); p._a = pt[p.id] || (S.front && !BONE.includes(p.id)) ? null : []; } dirty = true; A?.sync(); for (const q of [S.i[k] + 1, S.i[k] - 1]) if (q >= 0 && q < P.n) load(k, q).catch(() => {});
  }
  const mk = (tag, cls, tx) => { const e = document.createElement(tag); if (cls) e.className = cls; if (tx) e.textContent = tx; return e; }, btn = (tx, on) => { const b = mk('button', '', tx); b.type = 'button'; b.onclick = on; return b; };
  let bar, box, rg, bc, bf, B = [];
  function set(k) { const was = S.on; S.on = k; if (A) { if (k && !was) { shown = new Set(A.off()); for (const id of BONE) if (id !== 'dura') A.off().delete(id); } if (!k && was) { for (const id of BONE) shown.has(id) ? A.off().add(id) : A.off().delete(id); } if (k) A.go(VIEW[k]); } draw(); }
  function build() {
    bar = mk('div', 'st3t'); const seg = mk('div', 'sseg'); B = [['', 'ear_off'], ['ax', 'sec_ax'], ['co', 'sec_cor'], ['sa', 'sec_sag']].map(([k, key]) => { const b = btn(t(key), () => set(k)); b.dataset.k = k; return b; }); seg.append(...B); box = mk('div', 'st3u'); rg = mk('input'); rg.type = 'range'; rg.min = 0; rg.step = 1; rg.setAttribute('aria-label', t('ear_sec')); rg.oninput = () => { S.i[S.on] = +rg.value; draw(); };
    bc = btn(t('ear_col'), () => { S.col = !S.col; draw(); }); bf = btn(t('ear_front'), () => { S.front = !S.front; draw(); }); box.append(rg, bc, bf); const ct = btn(`${t('m_ct')} · ${t('rad_nav')} ↗`, () => go(earCT(S.on, S.on ? I.p[S.on].a + S.i[S.on] * I.step : 0))); ct.className = 'earct'; bar.append(mk('b', '', t('ear_sec')), seg, ct, box);
  }
  const hit0 = m.hit; m.hit = (k) => k.object === film ? idOf(k.point.x, k.point.y, k.point.z) : hit0(k);
  m.attach = (api) => { A = api; build(); S.on = ''; draw(); return bar; };
  let cover = null; const tk = m.tick; m.tick = (now) => { if (ghost) { const g = !S.on && !!A && A.off().has('bone'); if (g !== ghost.visible) { ghost.visible = g; dirty = true; } } const c = !S.on && !!A && (!A.off().has('bone') || !A.off().has('dura')); if (c !== cover && !S.on) { cover = c; for (const p of m.parts) p._a = c && !['bone', 'dura', 'ica', 'eac', 'iam'].includes(p.id) ? [] : null; dirty = true; } if (S.on) cover = null; const r = dirty; dirty = false; return tk?.(now) || r; };
  m.cut = (k, i) => { if (k in I.p && i != null) S.i[k] = Math.max(0, Math.min(I.p[k].n - 1, Math.round((i - I.p[k].a) / I.step))); set(k); };
  return m;
}
