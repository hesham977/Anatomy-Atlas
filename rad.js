/* Imaging section: CT, MRI and simulated radiographs with labelled structures.
   Data: TotalSegmentator v3.0.0 (CT and MRI datasets, CC BY 4.0), packaged by tools/build_rad.py.
   Volumes are stored vol[z][y][x]: x toward the patient's left, y toward posterior, z toward inferior,
   so every view is drawn in radiological convention (patient's right on the viewer's left, anterior on the left of sagittal views). */
import { t, dn, latinOf } from './i18n.js?v=ui14';

const $ = (s) => document.querySelector(s);
const DIR = 'data-rad/', VER = 'r3';
const PLANES = { ax: 'c_tra', cor: 'c_cor', sag: 'c_sag' };
const GROUPS = ['bone', 'cartilage', 'muscle', 'heart', 'artery', 'vein', 'resp', 'dig', 'uro', 'repro', 'endo', 'nerve', 'finding'];
const ORIENT = { ax: ['A', 'P', 'R', 'L'], cor: ['S', 'I', 'R', 'L'], sag: ['S', 'I', 'A', 'P'], ap: ['S', 'I', 'R', 'L'], lat: ['S', 'I', 'A', 'P'] };
const WIN_CT = ['soft', 'lung', 'bone', 'brain', 'liver'];

const D = {};                                  // loaded studies, by key 'ct_s0777', 'xr_s0777'...
let CASES = null;                              // cases.json: { ct: [...], mr: [...], xr: [...] }
const S = { mod: 'ct', ovm: { ct: true, mr: true, xr: false }, cases: {}, plane: 'ax', xv: 'ap', idx: {}, win: {}, ov: true, op: 0.45, sel: 0, zoom: 1, panX: 0, panY: 0, quiz: null, score: [0, 0], filter: '' };
let cv, g, off, offG, view = null, started = false, raf = 0;

/* ---------------------------------------------------------------- loading */
async function gunzip(res) {
  const buf = await res.arrayBuffer(), u8 = new Uint8Array(buf);
  if (u8[0] === 0x1f && u8[1] === 0x8b) return new Uint8Array(await new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer());
  return u8;
}
async function get(name) { const r = await fetch(`${DIR}${name}?v=${VER}`); if (!r.ok) throw new Error(`${name}: ${r.status}`); return r; }
function setBusy(on) { $('#radBusy').hidden = !on; }

const key = (m = S.mod) => `${m}_${S.cases[m]}`;
async function load(mod) {
  const k = key(mod), id = S.cases[mod];
  if (D[k]) return D[k];
  setBusy(true);
  try {
    if (mod === 'xr') {
      const J = await (await get(`xr_${id}.json`)).json();
      for (const v of ['ap', 'lat']) {
        const V = J.views[v];
        const img = new Image(); img.src = `${DIR}xr_${id}_${v}.png?v=${VER}`; await img.decode();
        const c = document.createElement('canvas'); c.width = V.w; c.height = V.h;
        const cg = c.getContext('2d', { willReadFrequently: true }); cg.drawImage(img, 0, 0);
        const rgba = cg.getImageData(0, 0, V.w, V.h).data, gray = new Uint8Array(V.w * V.h);
        for (let i = 0; i < gray.length; i++) gray[i] = rgba[i * 4];
        const lab = await gunzip(await get(`xr_${id}_${v}.lab.bin.gz`));
        V.img = gray; V.lab = lab.subarray(0, V.w * V.h); V.lab2 = lab.subarray(V.w * V.h);
      }
      D[k] = prep(J);
    } else {
      const J = await (await get(`${k}.json`)).json();
      const [img, lab] = await Promise.all([get(`${k}.img.bin.gz`).then(gunzip), get(`${k}.lab.bin.gz`).then(gunzip)]);
      J.img = img; J.lab = lab;
      const [nx, ny, nz] = J.dim;
      J.idx = { ax: Math.round(nz * 0.45), cor: Math.round(ny * 0.45), sag: Math.round(nx / 2) };
      D[k] = prep(J);
    }
    if (!S.win[k]) S.win[k] = mod === 'ct' ? (S.win.ctLast || J_win(D[k], 'soft')).slice() : [128, 256];
    return D[k];
  } finally { setBusy(false); }
}
function J_win(J, k) { return J.windows[k].slice(); }
function prep(J) {
  J.byId = new Map(J.labels.map(e => [e.id, e]));
  J.rgb = new Uint8Array(256 * 3);
  for (const e of J.labels) { const h = e.col; for (let k = 0; k < 3; k++) J.rgb[e.id * 3 + k] = parseInt(h.slice(1 + 2 * k, 3 + 2 * k), 16); }
  return J;
}

/* ---------------------------------------------------------------- slices */
// A view is a 2D window into a source array: pixel (c, r) = src[base + c*sc + r*sr]; pw, ph = pixel size in mm.
function currentView() {
  if (S.mod === 'xr') {
    const J = D[key()]; if (!J) return null; const V = J.views[S.xv];
    return { J, img: V.img, lab: V.lab, lab2: V.lab2, w: V.w, h: V.h, base: 0, sc: 1, sr: V.w, pw: V.sp[0], ph: V.sp[1], n: 1, k: 0, o: ORIENT[S.xv] };
  }
  const J = D[key()]; if (!J) return null;
  const [nx, ny, nz] = J.dim, [sx, sy, sz] = J.sp, p = S.plane, k = J.idx[p];
  if (p === 'ax') return { J, img: J.img, lab: J.lab, w: nx, h: ny, base: k * nx * ny, sc: 1, sr: nx, pw: sx, ph: sy, n: nz, k, o: ORIENT.ax };
  if (p === 'cor') return { J, img: J.img, lab: J.lab, w: nx, h: nz, base: k * nx, sc: 1, sr: nx * ny, pw: sx, ph: sz, n: ny, k, o: ORIENT.cor };
  return { J, img: J.img, lab: J.lab, w: ny, h: nz, base: k, sc: nx, sr: nx * ny, pw: sy, ph: sz, n: nx, k, o: ORIENT.sag };
}
function grayTable() {
  const J = D[key()], [L, W] = S.win[key()], lo = L - W / 2, G = new Uint8ClampedArray(256);
  for (let b = 0; b < 256; b++) { const v = S.mod === 'ct' ? J.lut[b] : b; G[b] = (v - lo) / W * 255; }
  return G;
}

function paint() {
  raf = 0;
  view = currentView(); if (!view || !cv) return;
  const { J, img, lab, w, h, base, sc, sr } = view, G = grayTable();
  if (off.width !== w || off.height !== h) { off.width = w; off.height = h; }
  const id = offG.createImageData(w, h), px = id.data, rgb = J.rgb;
  const q = S.quiz && !S.quiz.done ? S.quiz.id : 0, sel = q || S.sel;
  const showAll = S.ov && !q, a = S.op, dim = sel && showAll ? 0.45 : 1;
  for (let r = 0, o = 0; r < h; r++) {
    let s = base + r * sr;
    for (let c = 0; c < w; c++, s += sc, o += 4) {
      const v = G[img[s]], l = lab[s];
      let R = v, Gc = v, B = v;
      if (l && (l === sel || showAll)) {
        const k = l === sel ? Math.min(0.85, a + 0.25) : a * dim, j = l * 3;
        R = v + (rgb[j] - v) * k; Gc = v + (rgb[j + 1] - v) * k; B = v + (rgb[j + 2] - v) * k;
        if (l === sel) {                           // outline of the selected structure
          const e = (c > 0 && lab[s - sc] !== l) || (c < w - 1 && lab[s + sc] !== l) || (r > 0 && lab[s - sr] !== l) || (r < h - 1 && lab[s + sr] !== l);
          if (e) { R = 255; Gc = 240; B = 120; }
        }
      }
      px[o] = R; px[o + 1] = Gc; px[o + 2] = B; px[o + 3] = 255;
    }
  }
  offG.putImageData(id, 0, 0);
  draw();
}
function fit() {
  const W = cv.clientWidth, H = cv.clientHeight, mw = view.w * view.pw, mh = view.h * view.ph;
  const rail = S.mod === 'xr' ? 0 : W < 600 ? 50 : 70;
  const s = Math.min((W - 40 - 2 * rail) / mw, (H - 70) / mh) * S.zoom;
  const dw = mw * s, dh = mh * s;
  return { s, x: (W - dw) / 2 + S.panX, y: (H - dh) / 2 + S.panY + 10, dw, dh };
}
function draw() {
  const dpr = devicePixelRatio || 1, W = cv.clientWidth, H = cv.clientHeight;
  if (cv.width !== Math.round(W * dpr) || cv.height !== Math.round(H * dpr)) { cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); }
  g.setTransform(dpr, 0, 0, dpr, 0, 0);
  g.fillStyle = '#000'; g.fillRect(0, 0, W, H);
  const f = fit();
  g.imageSmoothingEnabled = true; g.imageSmoothingQuality = 'high';
  g.drawImage(off, f.x, f.y, f.dw, f.dh);
  // scale bar: 5 cm
  const L = 50 * f.s, bx = W - 26 - L, by = H - 26;
  g.strokeStyle = '#e4c07e'; g.lineWidth = 2; g.beginPath(); g.moveTo(bx, by - 5); g.lineTo(bx, by); g.lineTo(bx + L, by); g.lineTo(bx + L, by - 5); g.stroke();
  g.fillStyle = '#e4c07e'; g.font = '600 11px system-ui,sans-serif'; g.textAlign = 'center'; g.direction = 'ltr'; g.fillText('5 cm', bx + L / 2, by - 7);
  // orientation letters
  const o = view.o, ol = $('#radOri').children;
  const put = (el, x, y) => { el.style.left = `${x}px`; el.style.top = `${y}px`; };
  put(ol[0], f.x + f.dw / 2, Math.max(f.y, 6) + 4); put(ol[1], f.x + f.dw / 2, Math.min(f.y + f.dh, H - 6) - 22);
  put(ol[2], Math.max(f.x, 6) + 4, f.y + f.dh / 2 - 9); put(ol[3], Math.min(f.x + f.dw, W - 6) - 18, f.y + f.dh / 2 - 9);
  for (let i = 0; i < 4; i++) ol[i].textContent = o[i];
  head();
}
function head() {
  const J = view.J;
  let p;
  if (S.mod === 'xr') p = [t('m_xr'), t(S.xv === 'ap' ? 'xr_ap' : 'xr_lat'), t('xr_sim')];
  else {
    const mm = (view.k * (S.plane === 'ax' ? J.sp[2] : S.plane === 'cor' ? J.sp[1] : J.sp[0])).toFixed(0);
    p = [t(S.mod === 'ct' ? 'm_ct' : 'm_mr'), t(PLANES[S.plane]), `\u2066${view.k + 1} / ${view.n}\u2069`, `\u2066${mm} mm\u2069`];
    if (S.mod === 'ct') { const [L, W] = S.win[key()]; p.push(`\u2066W ${Math.round(W)} L ${Math.round(L)}\u2069`); }
  }
  $('#radHead').textContent = p.map(x => `\u2068${x}\u2069`).join(' · ');
  const sl = $('#radSlice');
  sl.hidden = S.mod === 'xr'; $('#radSliceBox').hidden = S.mod === 'xr';
  if (S.mod !== 'xr') { sl.max = view.n - 1; sl.value = view.n - 1 - view.k; }
}
const redraw = () => { if (!raf) raf = requestAnimationFrame(paint); };

/* ---------------------------------------------------------------- picking */
function pickAt(mx, my) {
  if (!view) return null;
  const f = fit(), c = Math.floor((mx - f.x) / f.dw * view.w), r = Math.floor((my - f.y) / f.dh * view.h);
  if (c < 0 || r < 0 || c >= view.w || r >= view.h) return null;
  const s = view.base + c * view.sc + r * view.sr;
  return { c, r, l: view.lab[s], l2: view.lab2 ? view.lab2[s] : 0, b: view.img[s] };
}
function hover(e) {
  const tip = $('#radTip'), p = pickAt(e.offsetX, e.offsetY);
  if (!p || (S.quiz && !S.quiz.done)) { tip.hidden = true; return; }
  const J = view.J, parts = [];
  if (p.l) parts.push(`<b>${esc(dn(J.byId.get(p.l).n))}</b>`);
  if (p.l2) parts.push(`<small>${esc(t('rad_behind', dn(J.byId.get(p.l2).n)))}</small>`);
  if (S.mod === 'ct') parts.push(`<small>${Math.round(J.lut[p.b])} HU</small>`);
  if (!parts.length) { tip.hidden = true; return; }
  tip.innerHTML = parts.join('<br>'); tip.hidden = false;
  tip.style.left = `${e.offsetX + 16}px`; tip.style.top = `${e.offsetY + 14}px`;
}
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

/* ---------------------------------------------------------------- selection, list, info */
function select(id, go = false) {
  S.sel = id === S.sel && !go ? 0 : id;
  if (S.sel && go && S.mod !== 'xr') { const J = D[key()]; J.idx[S.plane] = bestSlice(J, S.sel, S.plane); }
  card(); listSel(); redraw();
}
// slice of the current plane that shows the largest cross-section of a structure
function bestSlice(J, id, plane) {
  const e = J.byId.get(id), [nx, ny] = J.dim, [x0, y0, z0, x1, y1, z1] = e.b, lab = J.lab;
  const ax = plane === 'ax' ? 2 : plane === 'cor' ? 1 : 0, cnt = new Uint32Array(J.dim[ax]);
  for (let z = z0; z <= z1; z++) for (let y = y0; y <= y1; y++) {
    let o = (z * ny + y) * nx + x0;
    for (let x = x0; x <= x1; x++, o++) if (lab[o] === id) cnt[ax === 2 ? z : ax === 1 ? y : x]++;
  }
  let best = 0; for (let i = 1; i < cnt.length; i++) if (cnt[i] > cnt[best]) best = i;
  return best;
}
function card() {
  const box = $('#radSel'), J = D[key()];
  if (!S.sel || !J) { box.hidden = true; return; }
  const e = J.byId.get(S.sel); box.hidden = false;
  const la = latinOf(e.n);
  box.innerHTML = `<i style="background:${e.col}"></i><div><b>${esc(dn(e.n))}</b>${la && la !== dn(e.n) ? `<small class="la">${esc(la)}</small>` : ''}`
    + `<small>${esc(t('rg_' + e.g))}${S.mod !== 'xr' ? ' · ' + esc(t('rad_vol', e.ml)) : ''}</small></div>`
    + (S.mod !== 'xr' ? `<button class="link" id="radGo">${esc(t('rad_goto'))}</button>` : '');
  const go = $('#radGo'); if (go) go.onclick = () => select(S.sel, true);
}
function buildList() {
  const ul = $('#radList'), J = D[key()]; ul.innerHTML = ''; if (!J) return;
  if (!J.labels.length) { const li = document.createElement('li'); li.className = 'none'; li.textContent = t('rad_nolabels'); ul.appendChild(li); return; }
  const f = S.filter.trim().toLowerCase();
  for (const gk of GROUPS) {
    const items = J.labels.filter(e => e.g === gk && (!f || dn(e.n).toLowerCase().includes(f) || e.n.toLowerCase().includes(f) || latinOf(e.n).toLowerCase().includes(f)));
    if (!items.length) continue;
    const h = document.createElement('li'); h.className = 'grp'; h.textContent = t('rg_' + gk); ul.appendChild(h);
    items.sort((a, b) => a.c[2] - b.c[2]);          // head to foot
    for (const e of items) {
      const li = document.createElement('li'); li.dataset.id = e.id;
      li.innerHTML = `<i style="background:${e.col}"></i><span></span>`; li.lastChild.textContent = dn(e.n);
      li.onclick = () => select(e.id, true);
      ul.appendChild(li);
    }
  }
  listSel();
}
function listSel() { for (const li of document.querySelectorAll('#radList li[data-id]')) li.classList.toggle('on', +li.dataset.id === S.sel); }

function about() {
  const J = D[key()]; if (!J) return;
  const m = J.case, c = CASES[S.mod].find(x => x.id === J.id) || {};
  const P = [];
  const tech = [];
  if (S.mod === 'mr') {
    if (m.magnetic_field_strength && m.magnetic_field_strength !== 'unkown') tech.push(`${(+m.magnetic_field_strength > 100 ? +m.magnetic_field_strength / 10000 : +m.magnetic_field_strength)} T`);
    if (m.repetition_time) tech.push(`TR ${(+m.repetition_time).toFixed(1)} ms`);
    if (m.echo_time) tech.push(`TE ${(+m.echo_time).toFixed(1)} ms`);
  } else {
    if (m.manufacturer && m.manufacturer !== 'not available') tech.push(`${m.manufacturer[0].toUpperCase()}${m.manufacturer.slice(1)} ${(m.scanner_model || '').toUpperCase()}`.trim());
    if (m.kvp && m.kvp !== 'Not available') tech.push(`${+m.kvp} kV`);
  }
  if (m.slice_thickness) tech.push(`${+(+m.slice_thickness).toFixed(2)} mm`);
  P.push(`<b>${esc(caseLabel(c))}</b>`);
  if (S.mod === 'ct' && J.contrast != null) P.push(esc(t(J.contrast ? 'ct_iv' : 'ct_noiv')));
  if (S.mod === 'mr') { P.push(esc(t('seq_long_' + c.seq))); if (J.stations > 1) P.push(esc(t('mr_stations', J.stations))); }
  if (S.mod === 'xr') P.push(esc(t('xr_desc2')));
  if (tech.length && S.mod !== 'xr') P.push(`<span dir="ltr">${esc(tech.join(', '))}</span>`);
  if (c.ped) P.push(esc(t('rad_ped_note')));
  if (m.pathology === 'no_pathology') P.push(esc(t('rad_nopath')));
  const src = S.mod === 'mr'
    ? '<a href="https://doi.org/10.5281/zenodo.22688334" target="_blank" rel="noopener">TotalSegmentator MRI dataset v3.0.0</a> (Wasserthal J, Akinci D\'Antonoli T, University Hospital Basel), <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>; Akinci D\'Antonoli T, et al. <i>Radiology</i> 2025;314:e241613.'
    : '<a href="https://doi.org/10.5281/zenodo.22688904" target="_blank" rel="noopener">TotalSegmentator CT dataset v3.0.0</a> (Wasserthal J, University Hospital Basel), <a href="https://creativecommons.org/licenses/by/4.0/" target="_blank" rel="noopener">CC BY 4.0</a>; Wasserthal J, et al. <i>Radiol Artif Intell</i> 2023;5:e230024.';
  $('#radAbout').innerHTML = `<p>${P.join('<br>')}</p><p class="hint">${esc(t('rad_lab_note'))}</p><p class="hint">${t('rad_src')} ${src} <span dir="ltr">(${esc(J.id)})</span> ${esc(t('rad_adapt_' + S.mod))}</p>`;
}

/* ---------------------------------------------------------------- self-test */
function quizStart() {
  if (!view) return;
  const cnt = new Map();
  for (let r = 0; r < view.h; r++) for (let c = 0, s = view.base + r * view.sr; c < view.w; c++, s += view.sc) { const l = view.lab[s]; if (l) cnt.set(l, (cnt.get(l) || 0) + 1); }
  const min = S.mod === 'xr' ? 400 : 60, pool = [...cnt].filter(([, n]) => n >= min).map(([l]) => l);
  if (pool.length < 4) { S.quiz = null; $('#radQ').innerHTML = `<p class="hint">${esc(t('rad_noq'))}</p>`; return; }
  const J = view.J, id = pool[Math.floor(Math.random() * pool.length)], e = J.byId.get(id);
  const near = shuffle(pool.filter(l => l !== id && J.byId.get(l).g === e.g)), far = shuffle(pool.filter(l => l !== id && J.byId.get(l).g !== e.g));
  const opts = shuffle([id, ...near.concat(far).slice(0, 3)]);
  S.quiz = { id, opts, done: false };
  $('#radQ').innerHTML = `<p><b>${esc(t('rad_q'))}</b></p><div class="qopts"></div><p class="qfb"></p>`;
  const box = $('#radQ .qopts');
  for (const o of opts) {
    const b = document.createElement('button'); b.textContent = dn(J.byId.get(o).n);
    b.onclick = () => {
      if (S.quiz.done) return; S.quiz.done = true; S.score[1]++;
      const ok = o === id; if (ok) S.score[0]++;
      for (const x of box.children) x.disabled = true;
      b.classList.add(ok ? 'ok' : 'bad'); box.children[opts.indexOf(id)].classList.add('ok');
      $('#radQ .qfb').textContent = (ok ? t('rad_correct') : t('rad_wrong', dn(e.n))) + ' · ' + t('rad_score', S.score[0], S.score[1]);
      S.sel = id; card(); listSel(); redraw();
      const n = document.createElement('button'); n.className = 'gold'; n.textContent = t('rad_next'); n.onclick = quizStart; $('#radQ').appendChild(n);
    };
    box.appendChild(b);
  }
  S.sel = 0; card(); redraw();
}
function quizStop() { S.quiz = null; $('#radQ').innerHTML = ''; $('#radQuiz').classList.remove('on'); redraw(); }
function shuffle(a) { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

/* ---------------------------------------------------------------- controls */
async function setMod(m) {
  if (S.quiz) quizStop();
  S.mod = m; S.sel = 0; S.zoom = 1; S.panX = S.panY = 0;
  S.ov = S.ovm[m]; $('#radOv').checked = S.ov;
  caseMenu();
  for (const b of $('#radMod').children) b.classList.toggle('on', b.dataset.m === m);
  $('#radPlane').hidden = m === 'xr'; $('#radXv').hidden = m !== 'xr';
  $('#radWinCt').hidden = m !== 'ct';
  $('#radSim').hidden = m !== 'xr';
  await showCase();
}
async function showCase() {
  const m = S.mod, k = key();
  let J; try { J = await load(m); } catch (e) { $('#radHead').textContent = e.message; return; }
  if (key() !== k) return;
  if (m !== 'xr') { S.plane = J.plane || 'ax'; for (const b of $('#radPlane').children) b.classList.toggle('on', b.dataset.p === S.plane); }
  syncWin(); buildList(); card(); about(); redraw();
}
function caseLabel(c) {
  const sex = c.sex === 'm' ? t('male') : c.sex === 'f' ? t('female') : '';
  const who = [sex, c.age != null ? (c.age < 1 ? t('rad_lt1') : t('rad_age', Math.round(c.age))) : ''].filter(Boolean).join(', ');
  return `${t('reg_' + c.reg)}${c.seq ? ' · ' + t('seq_' + c.seq) : ''} · ${who}${c.ped ? ' · ' + t('rad_child') : ''}`;
}
function caseMenu() {
  const sel = $('#radCase'), list = CASES[S.mod] || [];
  sel.innerHTML = '';
  for (const c of list) { const o = document.createElement('option'); o.value = c.id; o.textContent = S.mod === 'xr' ? caseLabel(c) : `${caseLabel(c)} (${c.mb} MB)`; sel.appendChild(o); }
  sel.value = S.cases[S.mod];
}
function syncWin() {
  const J = D[key()]; if (!J || !S.win[key()]) return; const [L, W] = S.win[key()];
  for (const b of $('#radWinCt').children) { const w = J.windows && J.windows[b.dataset.w]; b.classList.toggle('on', S.mod === 'ct' && !!w && w[0] === L && w[1] === W); }
}
function bind() {
  cv = $('#radCv'); g = cv.getContext('2d'); off = document.createElement('canvas'); offG = off.getContext('2d');
  $('#radCase').onchange = (e) => { if (S.quiz) quizStop(); S.cases[S.mod] = e.target.value; S.sel = 0; S.zoom = 1; S.panX = S.panY = 0; card(); showCase(); };
  $('#radMod').onclick = (e) => { const m = e.target.closest('button')?.dataset.m; if (m && m !== S.mod) setMod(m); };
  $('#radPlane').onclick = (e) => { const p = e.target.closest('button')?.dataset.p; if (!p) return; S.plane = p; S.zoom = 1; S.panX = S.panY = 0; for (const b of $('#radPlane').children) b.classList.toggle('on', b.dataset.p === p); if (S.quiz) quizStop(); if (S.sel) select(S.sel, true); else redraw(); };
  $('#radXv').onclick = (e) => { const v = e.target.closest('button')?.dataset.v; if (!v) return; S.xv = v; for (const b of $('#radXv').children) b.classList.toggle('on', b.dataset.v === v); if (S.quiz) quizStop(); S.zoom = 1; S.panX = S.panY = 0; redraw(); };
  $('#radWinCt').onclick = (e) => { const w = e.target.closest('button')?.dataset.w, J = D[key()]; if (!w || !J || S.mod !== 'ct') return; S.win[key()] = J_win(J, w); S.win.ctLast = S.win[key()]; syncWin(); redraw(); };
  $('#radOv').onchange = (e) => { S.ov = S.ovm[S.mod] = e.target.checked; redraw(); };
  $('#radOp').oninput = (e) => { S.op = +e.target.value / 100; redraw(); };
  $('#radFilter').oninput = (e) => { S.filter = e.target.value; buildList(); };
  $('#radQuiz').onclick = () => { if (S.quiz) quizStop(); else { $('#radQuiz').classList.add('on'); quizStart(); } };
  $('#radReset').onclick = () => { S.zoom = 1; S.panX = S.panY = 0; const J = D[key()]; if (!J) return; S.win[key()] = S.mod === 'ct' ? J_win(J, 'soft') : [128, 256]; if (S.mod === 'ct') S.win.ctLast = null; syncWin(); redraw(); };
  $('#radSlice').oninput = (e) => { if (S.mod === 'xr' || !view) return; view.J.idx[S.plane] = view.n - 1 - +e.target.value; redraw(); };
  const step = (d) => { if (S.mod === 'xr' || !view) return; const i = view.J.idx; i[S.plane] = Math.max(0, Math.min(view.n - 1, i[S.plane] + d)); redraw(); };
  $('#radUp').onclick = () => step(-1); $('#radDown').onclick = () => step(1);

  cv.addEventListener('wheel', (e) => {
    e.preventDefault();
    if (e.ctrlKey || e.metaKey || S.mod === 'xr') { zoomAt(e.offsetX, e.offsetY, Math.exp(-e.deltaY * 0.0015)); return; }
    step(Math.sign(e.deltaY) * (e.shiftKey ? 5 : 1));
  }, { passive: false });
  cv.addEventListener('contextmenu', (e) => e.preventDefault());
  cv.addEventListener('dblclick', () => { S.zoom = 1; S.panX = S.panY = 0; redraw(); });
  const pts = new Map(); let drag = null, moved = 0, pinch = null;
  cv.addEventListener('pointerdown', (e) => {
    cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.offsetX, e.offsetY]); moved = 0;
    if (pts.size === 2) { const [a, b] = [...pts.values()]; pinch = { d: Math.hypot(a[0] - b[0], a[1] - b[1]), z: S.zoom, m: [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2], px: S.panX, py: S.panY }; drag = null; return; }
    const wl = e.button === 2 || e.shiftKey, touch = e.pointerType === 'touch';
    drag = { x: e.clientX, y: e.clientY, wl, touch, win: (S.win[key()] || [0, 1]).slice(), px: S.panX, py: S.panY, acc: 0 };
  });
  cv.addEventListener('pointermove', (e) => {
    if (pts.has(e.pointerId)) pts.set(e.pointerId, [e.offsetX, e.offsetY]);
    if (pinch && pts.size === 2) {
      const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]), m = [(a[0] + b[0]) / 2, (a[1] + b[1]) / 2];
      S.zoom = Math.max(1, Math.min(8, pinch.z * d / pinch.d)); S.panX = pinch.px + m[0] - pinch.m[0]; S.panY = pinch.py + m[1] - pinch.m[1]; redraw(); return;
    }
    if (!drag) { if (e.pointerType === 'mouse') hover(e); return; }
    const dx = e.clientX - drag.x, dy = e.clientY - drag.y; moved = Math.max(moved, Math.abs(dx) + Math.abs(dy));
    if (drag.wl) {                                       // window width with horizontal, level with vertical movement
      const k = S.mod === 'ct' ? 4 : 1;
      S.win[key()] = [drag.win[0] - dy * k, Math.max(4, drag.win[1] + dx * k)]; if (S.mod === 'ct') S.win.ctLast = S.win[key()]; syncWin(); redraw();
    } else if (drag.touch && S.zoom <= 1 && S.mod !== 'xr') {   // one finger: scroll through slices
      const n = Math.trunc((dy - drag.acc) / 6); if (n) { drag.acc += n * 6; step(n); }
    } else { S.panX = drag.px + dx; S.panY = drag.py + dy; redraw(); }
    $('#radTip').hidden = true;
  });
  const up = (e) => {
    pts.delete(e.pointerId); if (pts.size < 2) pinch = null;
    if (drag && moved < 5 && !drag.wl && !(S.quiz && !S.quiz.done)) { const p = pickAt(e.offsetX, e.offsetY); if (p) select(p.l || 0); }
    drag = null;
  };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('pointerleave', () => { $('#radTip').hidden = true; });
  addEventListener('keydown', (e) => {
    if (!document.body.classList.contains('rad') || e.target.closest('input')) return;
    if (e.key === 'ArrowUp' || e.key === 'PageUp') { step(e.key === 'PageUp' ? -10 : -1); e.preventDefault(); }
    else if (e.key === 'ArrowDown' || e.key === 'PageDown') { step(e.key === 'PageDown' ? 10 : 1); e.preventDefault(); }
  });
  new ResizeObserver(() => { if (document.body.classList.contains('rad')) redraw(); }).observe(cv);
}
function zoomAt(x, y, k) {
  const z = Math.max(1, Math.min(8, S.zoom * k)); k = z / S.zoom;
  const W = cv.clientWidth, H = cv.clientHeight, cx = W / 2 + S.panX, cy = H / 2 + 10 + S.panY;
  S.panX += (x - cx) * (1 - k); S.panY += (y - cy) * (1 - k); S.zoom = z;
  if (z === 1) S.panX = S.panY = 0;
  redraw();
}

/* ---------------------------------------------------------------- public */
export async function openRad() {
  if (!started) {
    started = true; bind();
    CASES = await (await get('cases.json')).json();
    for (const m of ['ct', 'mr', 'xr']) S.cases[m] = CASES[m][0].id;
    await setMod('ct');
  }
  else redraw();
}
export function radLang() { if (!started || !CASES) return; caseMenu(); buildList(); card(); if (D[key()]) about(); if (S.quiz) quizStop(); redraw(); }
