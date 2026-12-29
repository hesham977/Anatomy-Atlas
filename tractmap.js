// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* One pathway at a time, as a simple diagram: the levels from the cortex to the cord, a line for every neuron, a circle at its cell body and a mark where it crosses.
   Seen from the front, so the right side of the body is on the left of the picture. x: distance from the midline, y: level. */
import { TRACTS, tractOf, card, ORDC, ORDN } from './tracts.js?v=ui121';
import { tb, t } from './i18n.js?v=ui121';
const NS = 'http://www.w3.org/2000/svg';
const CX = 78, TH = 196, MB = 312, PO = 412, MU = 512, ML = 596, CC = 698, CL = 806;
// neuron: [order, points, label of the cell body, side of the label, options]
const T3 = (x = 70, lab = 'VPL nucleus of thalamus') => [3, [[x, TH + 6], [104, TH - 34], [128, CX + 14]], lab, 1], IN = (L, dy = -20) => [[-236, L + 14], [-150, L + dy]];
const LMN = (L, x = 26) => [3, [[x, L + 16], [90, L + 24], [168, L + 30], [236, L + 34]], 'Anterior horn cell', 1, { m: 1, l: [38, L + 48] }], INT = (L, x = 26, o = 2) => [o, [[x + 20, L - 5], [x + 9, L + 9]], 'Interneuron', 1, { l: [82, L - 28] }];
const DRG = 'Dorsal root ganglion', MC = 'Motor cortex', SC = [146, CX + 6];
const F = {
  dcml: { n: [[1, [...IN(CL), [-12, CL - 15], [-12, ML - 8]], DRG, -1, { c: 1 }], [1, [...IN(CC), [-30, CC - 13], [-30, ML - 8]], '', -1, { c: 1 }], [2, [[-21, ML - 8], [-4, ML + 8], [12, ML + 2], [14, MU + 4], [34, PO + 4], [58, MB + 2], [70, TH + 10]], 'Gracile and cuneate nuclei', -1], T3()], x: [2, ML + 9], a: 1 },
  lstt: { n: [[1, [...IN(CL), [-46, CL - 14], [-32, CL - 8]], DRG, -1, { c: 1 }], [2, [[-29, CL - 7], [0, CL + 7], [40, CL + 5], [60, CL - 14], [62, CC], [62, ML], [64, MU], [66, PO], [70, MB], [74, TH + 10]], 'Substantia gelatinosa', -1, { l: [-34, CL + 30] }], T3(74)], x: [0, CL + 7] },
  astt: { n: [[1, [...IN(CL), [-46, CL - 14], [-32, CL - 8]], DRG, -1, { c: 1 }], [2, [[-29, CL - 7], [-6, CL + 6], [16, CL + 14], [30, CL - 14], [34, CC + 14], [52, ML + 4], [62, MU], [66, PO], [70, MB], [74, TH + 10]], 'Substantia gelatinosa', -1, { l: [-34, CL + 30] }], T3(74)], x: [2, CL + 9] },
  ttl: { n: [[1, [[-236, PO - 26], [-160, PO - 12], [-64, PO + 2]], 'Trigeminal ganglion', -1, { c: 1 }], [1, [[-160, PO - 12], [-70, PO + 6], [-58, MU], [-52, ML]], '', -1, { c: 0 }], [2, [[-58, PO + 4], [0, PO + 2], [46, PO - 10], [60, MB], [62, TH + 12]], 'Principal sensory nucleus', -1, { l: [-150, PO + 30] }], [2, [[-50, ML], [0, ML + 6], [44, MU + 10], [50, PO + 12], [62, MB + 6], [62, TH + 12]], 'Spinal nucleus', -1], T3(62, 'VPM nucleus of thalamus')], x: [0, PO + 2], x2: [0, ML + 6] },
  psc: { n: [[1, [...IN(CL), [-40, CL - 12], [-26, CL - 4]], DRG, -1, { c: 1 }], [2, [[-22, CL - 3], [-66, CL - 14], [-68, CC - 4], [-68, ML - 4], [-74, MU - 2], [-120, PO + 58], [-190, PO + 40]], 'Nucleus dorsalis (Clarke)', 1]], cb: 1 },
  asc: { n: [[1, [...IN(CL), [-40, CL - 12], [-26, CL - 4]], DRG, -1, { c: 1 }], [2, [[-24, CL - 2], [0, CL + 7], [48, CL + 8], [66, CL - 8], [66, CC + 6], [66, ML], [68, MU], [68, PO], [54, MB + 26], [-10, PO - 30], [-150, PO + 22]], 'Base of the posterior horn', -1, { l: [-34, CL + 32] }]], x: [0, CL + 7], x2: [4, PO - 34], cb: 1 },
  ccb: { n: [[1, [...IN(CC), [-32, CC - 13], [-36, ML - 2]], DRG, -1, { c: 1 }], [2, [[-40, ML - 4], [-70, ML - 22], [-80, MU - 4], [-124, PO + 58], [-190, PO + 40]], 'Accessory cuneate nucleus', -1, { l: [-150, ML + 4] }]], cb: 1 },
  stec: { n: [[1, [...IN(CC), [-46, CC - 14], [-32, CC - 8]], DRG, -1, { c: 1 }], [2, [[-29, CC - 7], [0, CC + 7], [50, CC + 6], [62, ML], [64, MU], [64, PO], [38, MB - 18]], 'Posterior horn', -1, { l: [-34, CC + 30] }]], x: [0, CC + 7], e: ['Superior colliculus', 38, MB - 18] },
  sret: { n: [[1, [...IN(CC), [-46, CC - 14], [-32, CC - 8]], DRG, -1, { c: 1 }], [2, [[-29, CC - 7], [-46, CC - 24], [-46, ML], [-36, MU], [-34, PO], [-34, MB]], 'Posterior horn', -1, { l: [-34, CC + 30] }]], e: ['Reticular formation', -34, MB] },
  sol: { n: [[1, [...IN(CC), [-46, CC - 14], [-32, CC - 8]], DRG, -1, { c: 1 }], [2, [[-29, CC - 7], [0, CC + 7], [48, CC + 12], [58, ML + 6], [48, MU + 12]], 'Posterior horn', -1, { l: [-34, CC + 30] }], [3, [[46, MU + 10], [0, MU + 2], [-62, MU - 6], [-120, PO + 58], [-190, PO + 40]], 'Inferior olivary nucleus', 1]], x: [0, CC + 7], x2: [0, MU + 2], cb: 1 },
  lcst: { n: [[1, [[-128, CX + 10], [-104, TH - 30], [-92, TH + 14], [-76, MB + 16], [-40, PO + 16], [-20, MU + 18], [-14, ML + 12], [14, ML + 30], [56, ML + 48], [62, CC], [62, CL - 34], [54, CL - 15]], MC, -1], INT(CL), LMN(CL)], x: [0, ML + 21] },
  acst: { n: [[1, [[-128, CX + 10], [-104, TH - 30], [-92, TH + 14], [-76, MB + 16], [-40, PO + 16], [-20, MU + 18], [-14, ML + 14], [-12, CC - 14], [-10, CC + 12], [8, CC + 11], [14, CC - 6], [36, CC - 9]], MC, -1], INT(CC), LMN(CC)], x: [0, CC + 13] },
  cbt: { n: [[1, [[-146, CX + 26], [-88, TH - 20], [-78, TH + 14], [-62, MB + 16], [-34, PO + 12], [8, PO], [36, PO - 7]], 'Motor cortex, face area', -1], INT(PO, 26), [3, [[26, PO + 16], [96, PO + 18], [168, PO + 6], [236, PO + 10]], 'Motor nucleus of the cranial nerve', 1, { m: 1, l: [38, PO + 50] }]], x: [-2, PO + 3] },
  rub: { n: [[1, [[-26, MB + 2], [0, MB + 12], [40, MB + 14], [54, PO], [58, MU], [58, ML], [60, CC - 32], [54, CC - 15]], 'Red nucleus', -1], INT(CC), LMN(CC)], x: [0, MB + 12] },
  tec: { n: [[1, [[-32, MB - 18], [0, MB - 2], [14, MB + 14], [12, PO], [12, MU], [12, ML], [14, CC - 26], [36, CC - 10]], 'Superior colliculus', -1], INT(CC), LMN(CC)], x: [0, MB - 2] },
  ves: { n: [[1, [[58, MU - 12], [44, ML], [32, CC + 12], [40, CL - 15]], 'Lateral vestibular nucleus', 1], INT(CL), LMN(CL)] },
  prs: { n: [[1, [[24, PO], [16, MU], [14, ML], [16, CC + 10], [18, CL - 26], [36, CL - 10]], 'Reticular formation of the pons', 1], INT(CL), LMN(CL)] },
  mrs: { n: [[1, [[28, MU], [44, ML], [52, CC + 4], [54, CL - 34], [50, CL - 16]], 'Reticular formation of the medulla', 1], INT(CL), LMN(CL)] },
  hyp: { n: [[1, [[14, TH + 28], [40, MB], [50, PO], [54, MU], [54, ML], [52, CC], [44, CL - 4]], 'Hypothalamus', -1], [2, [[42, CL - 3], [96, CL + 14], [150, CL - 6], [152, CC], [152, ML]], 'Lateral horn of T1', -1, { l: [-20, CL + 32] }], [3, [[152, ML - 2], [156, MU], [170, PO + 10], [236, MB + 20]], 'Superior cervical ganglion', 1, { m: 1 }]], w: { CL: 'Spinal cord: T1' }, e: ['Dilator pupillae', 236, MB + 20] },
  aud: { n: [[1, [[-236, MU - 26], [-160, MU - 22], [-78, MU - 18]], 'Spiral ganglion', -1, { c: 1 }], [2, [[-74, MU - 18], [-40, PO + 36], [40, PO + 24]], 'Cochlear nuclei', -1, { l: [-104, MU + 14] }], [2, [[-74, MU - 18], [-56, PO + 30], [-46, PO + 22]], '', -1, { c: 0 }], [3, [[42, PO + 22], [58, PO], [52, MB - 8], [70, MB - 40], [84, TH + 22]], 'Superior olivary nucleus', 1], [3, [[-46, PO + 20], [-58, PO], [-52, MB - 8], [-70, MB - 40], [-84, TH + 22]], '', 1], [4, [[86, TH + 20], [116, TH - 16], [152, TH - 44]], 'Medial geniculate body', 1], [4, [[-86, TH + 20], [-116, TH - 16], [-152, TH - 44]], '', 1]], x: [0, PO + 29], e: ['Transverse temporal gyri', 152, TH - 44] },
  gus: { n: [[1, [[-236, PO + 8], [-160, PO + 20], [-54, MU - 8]], 'Ganglia of VII, IX, X', -1, { c: 1 }], [2, [[-46, MU - 8], [-36, PO], [-46, MB], [-58, TH + 12]], 'Nucleus of the solitary tract', -1, { l: [-104, MU + 24] }], [3, [[-60, TH + 8], [-108, TH - 14], [-150, TH - 46]], 'VPM nucleus of thalamus', -1]], e: ['Insula and frontal operculum', -150, TH - 46] },
  vsn: { n: [[1, [[-236, MU - 30], [-160, MU - 24], [-66, MU - 14]], 'Vestibular ganglion', -1, { c: 1 }], [2, [[-60, MU - 14], [0, PO + 14], [40, PO - 10], [52, MB], [68, TH + 12]], 'Vestibular nuclei', -1, { l: [-104, MU + 16] }], [2, [[-60, MU - 14], [-40, PO], [-52, MB], [-68, TH + 12]], '', -1, { c: 0 }], [3, [[70, TH + 8], [112, TH - 16], [156, TH - 52]], 'Ventral posterior nuclei of thalamus', 1], [3, [[-70, TH + 8], [-112, TH - 16], [-156, TH - 52]], '', 1]], x: [0, PO + 14], e: ['Vestibular cortex', 156, TH - 52] },
};
const LV = [['Cerebral cortex', CX], ['Internal capsule and thalamus', TH], ['Midbrain', MB], ['Pons', PO], ['Upper medulla', MU], ['Lower medulla', ML], ['Spinal cord: cervical', CC], ['Spinal cord: lumbar', CL]];
// Arabic text with a Latin name inside it keeps its order
const esc = (s) => (/[\u0600-\u06ff]/.test(s) ? `\u202b${s}\u202c` : String(s)).replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]);
// a smooth line through the points
function curve(p) { let d = `M${p[0]}`; for (let i = 0; i < p.length - 1; i++) { const a = p[i - 1] || p[i], b = p[i], c = p[i + 1], e = p[i + 2] || c, k = .16; d += `C${b[0] + (c[0] - a[0]) * k} ${b[1] + (c[1] - a[1]) * k} ${c[0] - (e[0] - b[0]) * k} ${c[1] - (e[1] - b[1]) * k} ${c[0]} ${c[1]}`; } return d; }
function ground(q) {
  const disc = (y, rx, ry, extra = '') => `<path class="gd" d="M${-rx} ${y}v13a${rx} ${ry} 0 0 0 ${2 * rx} 0v-13"/><ellipse class="gt" cx="0" cy="${y}" rx="${rx}" ry="${ry}"/>${extra}`;
  const horn = (y, k = 1) => `<path class="gg" d="M-8 ${y - 3}C-16 ${y - 6} -24 ${y - 15 * k} -34 ${y - 17 * k}C-40 ${y - 12} -30 ${y - 2} -34 ${y + 4}C-40 ${y + 12} -30 ${y + 18 * k} -20 ${y + 14 * k}C-14 ${y + 9} -12 ${y + 4} 0 ${y + 4}C12 ${y + 4} 14 ${y + 9} 20 ${y + 14 * k}C30 ${y + 18 * k} 40 ${y + 12} 34 ${y + 4}C30 ${y - 2} 40 ${y - 12} 34 ${y - 17 * k}C24 ${y - 15 * k} 16 ${y - 6} 8 ${y - 3}Z"/>`;
  const root = (y) => [-1, 1].map((s) => `<path class="gr" d="M${s * 66} ${y - 12}C${s * 100} ${y - 24} ${s * 130} ${y - 22} ${s * 172} ${y - 16}M${s * 62} ${y + 14}C${s * 96} ${y + 24} ${s * 130} ${y + 22} ${s * 172} ${y - 12}"/><ellipse class="gt" cx="${s * 150}" cy="${y - 20}" rx="17" ry="9"/>`).join('');
  let s = [-1, 1].map((g) => `<path class="gt" d="M${g * 5} 30C${g * 60} 6 ${g * 150} 20 ${g * 178} 84C${g * 192} 128 ${g * 176} 150 ${g * 160} 152C${g * 184} 168 ${g * 172} 214 ${g * 138} 212C${g * 116} 212 ${g * 112} 190 ${g * 120} 168C${g * 112} 176 ${g * 104} 226 ${g * 86} 236L${g * 12} 236C${g * 14} 200 ${g * 8} 150 ${g * 5} 130Z"/><path class="gl" d="M${g * 14} 46C${g * 60} 26 ${g * 136} 36 ${g * 160} 88C${g * 170} 116 ${g * 160} 138 ${g * 146} 146"/><ellipse class="gg" cx="${g * 62}" cy="${TH + 8}" rx="32" ry="21"/><path class="gg" d="M${g * 112} ${TH - 28}L${g * 138} ${TH - 40}L${g * 122} ${TH + 4}Z"/>`).join('');
  if (q.cb) s += [-1, 1].map((g) => `<path class="gt cb" d="M${g * 96} ${PO + 40}C${g * 110} ${PO + 4} ${g * 190} ${PO - 6} ${g * 220} ${PO + 30}C${g * 236} ${PO + 66} ${g * 190} ${PO + 90} ${g * 150} ${PO + 82}C${g * 120} ${PO + 78} ${g * 98} ${PO + 64} ${g * 96} ${PO + 40}Z"/><path class="gl" d="M${g * 120} ${PO + 24}Q${g * 170} ${PO + 8} ${g * 212} ${PO + 34}M${g * 112} ${PO + 42}Q${g * 170} ${PO + 26} ${g * 222} ${PO + 50}M${g * 122} ${PO + 60}Q${g * 170} ${PO + 48} ${g * 214} ${PO + 66}"/>`).join('');
  s += disc(MB, 98, 30, `<path class="gt" d="M-88 ${MB + 14}Q-60 ${MB + 40} -26 ${MB + 28}L-20 ${MB + 18}M88 ${MB + 14}Q60 ${MB + 40} 26 ${MB + 28}L20 ${MB + 18}"/><circle class="gg" cx="-26" cy="${MB + 2}" r="9"/><circle class="gg" cx="26" cy="${MB + 2}" r="9"/><circle class="gh" cx="0" cy="${MB - 14}" r="3.5"/>`);
  s += disc(PO, 108, 33, `<ellipse class="gh" cx="0" cy="${PO - 23}" rx="26" ry="5"/>`) + disc(MU, 92, 28, `<ellipse class="gh" cx="0" cy="${MU - 20}" rx="22" ry="4.5"/><path class="gl" d="M-58 ${MU + 8}q8 -8 14 2t14 0M58 ${MU + 8}q-8 -8 -14 2t-14 0"/>`) + disc(ML, 78, 26, horn(ML, .8)) + root(CC) + disc(CC, 76, 25, horn(CC)) + root(CL) + disc(CL, 72, 25, horn(CL));
  return s;
}
const STD = (k, q, st) => {
  let s = `<line class="mid" x1="0" y1="14" x2="0" y2="860"/>${ground(q)}`; const L = q.w?.CL ? LV.map((l) => l[1] === CL ? [q.w.CL, CL] : l) : LV;
  s += L.map(([n, y]) => `<text class="lv nm" x="-452" y="${y + 4}">${esc(tb(n))}</text>`).join('');
  return { s: s + lines(q, st), vb: '-460 0 920 880' };
};
const show = (st, o) => !st || o <= st;
function lines(q, st) {
  let a = '', b = '';
  for (const [o, p, lab, side, x = {}] of q.n) {
    const d = curve(p), dim = show(st, o) ? '' : ' dim', c = ORDC[o], e = p.at(-1), f = p.at(-2), an = Math.atan2(e[1] - f[1], e[0] - f[0]) * 180 / Math.PI;
    a += `<g class="nr${dim}" style="--c:${c}"><path class="hal" d="${d}"/><path class="ln" d="${d}"/>${x.s ? '' : `<path class="fl" d="${d}"/>`}<path class="ar" transform="translate(${e}) rotate(${an})" d="M6 0L-9 -7.500L-5 0L-9 7.500Z"/></g>`;
    if (x.c !== 0 && !x.s) { const h = x.c ? p[1] : p[0]; b += `<g class="nr${dim}" style="--c:${c}"><circle class="cl" cx="${h[0]}" cy="${h[1]}" r="10.500"/><text class="no" x="${h[0]}" y="${h[1] + 4.500}">${o}</text></g>`;
      if (lab) { const [X, Y] = x.l || (x.c ? [h[0], h[1] - 18] : side > 0 ? [h[0] + 18, h[1] - 12] : [h[0] - 18, h[1] - 12]); b += `<text class="cb2 nm${dim}" x="${X}" y="${Y}" text-anchor="${x.c ? 'middle' : (x.l ? X < 0 : side < 0) ? 'end' : 'start'}">${esc(tb(lab))}</text>`; } }
    if (x.m) b += `<g class="nm${dim}"><path class="mu" d="M${e[0] + 4} ${e[1]}q20 -15 44 0q-24 15 -44 0Z"/></g>`;
  }
  if (q.e) b += `<text class="en nm" x="${q.e[1] + (q.e[1] > 150 || q.e[1] >= 0 ? 14 : -14)}" y="${q.e[2] - 12}" text-anchor="${q.e[1] >= 0 ? 'start' : 'end'}">${esc(tb(q.e[0]))}</text>`;
  for (const [i, x] of [q.x, q.x2].entries()) if (x) b += `<g class="xx"><circle cx="${x[0]}" cy="${x[1]}" r="15"/><path d="M${x[0] - 6} ${x[1] - 6}l12 12m0 -12l-12 12"/></g>` + (i || q.x2 ? '' : '');
  return a + b;
}
// the visual pathway, seen from above: the right half of the visual field reaches the left hemisphere
const VIS = (k, q, st) => {
  const L = '#2f8fff', c = (o) => ORDC[o], ln = (o, p) => `<g class="nr${show(st, o) ? '' : ' dim'}" style="--c:${c(o)}"><path class="hal" d="${curve(p)}"/><path class="ln" d="${curve(p)}"/><path class="fl" d="${curve(p)}"/></g>`, tx2 = (n, x, y, a = 'start', cl = 'cb2') => `<text class="${cl} nm" x="${x}" y="${y}" text-anchor="${a}">${esc(tb(n))}</text>`, eye = (x) => `<circle class="gt" cx="${x}" cy="210" r="58"/><path class="gl" d="M${x - 24} 158q24 -26 48 0"/>`, dot = (o, x, y) => `<g class="nr${show(st, o) ? '' : ' dim'}" style="--c:${c(o)}"><circle class="cl" cx="${x}" cy="${y}" r="10.500"/><text class="no" x="${x}" y="${y + 4.500}">${o}</text></g>`;
  let s = `<path class="vf" d="M0 24H250V96H0Z"/><path class="vf o" d="M-250 24H0V96H-250Z"/>` + eye(-120) + eye(120);
  s += `<path class="gt" d="M-250 560C-262 700 -150 850 -14 848V560C-60 520 -210 500 -250 560ZM250 560C262 700 150 850 14 848V560C60 520 210 500 250 560Z"/>`;
  s += `<path class="lt" d="M150 60L-146 240M150 60L94 252"/>`;
  s += ln(1, [[-150, 246], [-138, 262]]) + ln(1, [[92, 254], [104, 266]]);
  s += ln(2, [[-138, 264], [-104, 330], [-34, 400], [-60, 460], [-104, 520]]) + ln(2, [[104, 268], [70, 332], [24, 392], [-20, 424], [-64, 474], [-104, 520]]) + ln(3, [[-106, 526], [-190, 610], [-160, 740], [-30, 806]]);
  s += dot(1, -156, 238) + dot(1, 86, 246) + dot(2, -136, 272) + dot(2, 106, 276) + dot(3, -106, 526) + `<g class="xx"><circle cx="8" cy="404" r="15"/><path d="M2 398l12 12m0 -12l-12 12"/></g>`;
  s += tx2('Right half of the visual field', 125, 64, 'middle', 'vft') + tx2('Left half of the visual field', -125, 64, 'middle', 'vft') + tx2('Left eye', -200, 176, 'end', 'lv') + tx2('Right eye', 200, 176, 'start', 'lv') + tx2('Optic nerve', 84, 344) + tx2('Optic chiasm', 34, 418) + tx2('Optic tract', -96, 462, 'end') + tx2('Lateral geniculate body', -126, 512, 'end') + tx2('Optic radiation', -206, 640, 'end') + tx2('Visual cortex (calcarine sulcus)', 10, 830, 'start', 'en');
  return { s, vb: '-460 0 920 880' };
};
const OLF = (k, q, st) => {
  const tx2 = (n, x, y, a = 'start', cl = 'cb2') => `<text class="${cl} nm" x="${x}" y="${y}" text-anchor="${a}">${esc(tb(n))}</text>`, Q = { n: [[1, [[-250, 690], [-246, 640], [-236, 560], [-214, 500]], '', 1], [1, [[-210, 700], [-206, 650], [-204, 580], [-200, 502]], '', 1], [1, [[-170, 696], [-172, 640], [-180, 570], [-186, 502]], '', 1], [2, [[-196, 480], [-90, 440], [40, 410], [130, 440], [210, 420]], '', 1]] };
  let s = `<path class="gt" d="M-330 470C-360 230 -130 90 90 110C300 130 380 280 340 420C320 500 220 480 170 500C90 530 40 450 -40 470C-150 500 -300 520 -330 470Z"/><path class="gl" d="M-270 380Q-150 300 -20 360T250 330M-240 260Q-80 180 100 240T300 260"/><path class="gt" d="M-236 486C-240 462 -190 456 -164 464C-140 472 -150 500 -190 504C-220 506 -234 500 -236 486Z"/><path class="gg" d="M-300 540H-120V556H-300Z"/><path class="gt" d="M-300 660C-260 640 -150 640 -120 664V722C-160 706 -260 706 -300 722Z"/>` + lines(Q, st);
  s += tx2('Nasal mucosa: olfactory receptor neurons', -100, 694) + tx2('Cribriform plate', -104, 553) + tx2('Olfactory bulb: mitral cells', -150, 520) + tx2('Olfactory tract', -60, 418) + tx2('Primary olfactory cortex', 214, 404, 'start', 'en') + tx2('It reaches the cortex without the thalamus', 40, 620);
  return { s, vb: '-460 40 920 760' };
};
let el = null, cur = 'dcml', step = 0, names = true, play = true, onClose = null, had = null;
const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const k in a) if (k === 'cls') e.className = a[k]; else if (k.startsWith('on')) e[k] = a[k]; else e.setAttribute(k, a[k]); e.append(...kids); return e; };
export const isOpen = () => !!el;
export function close() { if (!el) return; el.remove(); el = null; document.body.classList.remove('sec'); if (/^#tract=/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); had?.focus?.(); onClose?.(cur); }
export function open(k, done) { if (TRACTS.some((q) => q.k === k)) cur = k; onClose = done || onClose; step = 0; if (!el) { had = document.activeElement; el = h('section', { id: 'tmView', cls: 'tm', role: 'dialog', 'aria-modal': 'true', 'aria-label': tb('Pathways, one by one') }); document.body.append(el); document.body.classList.add('sec'); } draw(); el.querySelector('.tmX').focus(); }
export function langChanged() { if (el) draw(); }
function draw() {
  const at = TRACTS.findIndex((q) => q.k === cur), q = TRACTS[at], go = (i) => { cur = TRACTS[(i + TRACTS.length) % TRACTS.length].k; step = 0; draw(); }, top = Math.max(...(F[cur]?.n.map((n) => n[0]) || [cur === 'vis' ? 3 : 2])), b = (txt, on, f, c = '') => h('button', { type: 'button', cls: (on ? 'on ' : '') + c, onclick: f }, txt);
  const S = h('select', { 'aria-label': tb('Pathway'), onchange: (e) => go(+e.target.value) }); for (const g of new Set(TRACTS.map((e) => e.g))) { const G = h('optgroup', { label: tb(g) }); TRACTS.forEach((e, i) => { if (e.g === g) { const o = h('option', { value: i }, `${i + 1}. ${tb(e.t)}`); o.selected = i === at; G.append(o); } }); S.append(G); }
  const R = (cur === 'vis' ? VIS : cur === 'olf' ? OLF : STD)(cur, F[cur], step), svg = document.createElementNS(NS, 'svg'); svg.setAttribute('viewBox', R.vb); svg.setAttribute('role', 'img'); svg.setAttribute('aria-label', tb(q.t)); svg.innerHTML = R.s;
  const st = h('div', { cls: 'sseg', role: 'group' }, b(tb('Whole pathway'), !step, () => { step = 0; draw(); }), ...Array.from({ length: top }, (_, i) => b(tb(ORDN[i + 1] + ' neuron'), step === i + 1, () => { step = i + 1; draw(); })));
  for (const [i, x] of [...st.children].entries()) if (i) x.style.setProperty('--c', ORDC[i]);
  const c = card(cur); c.id = ''; c.className = 'tr tmC';
  el.className = `tm${names ? '' : ' bare'}${play ? '' : ' still'}`; el.replaceChildren(h('header', {}, h('h2', {}, tb('Pathways, one by one')), h('div', { cls: 'tmP' }, b('‹', false, () => go(at - 1)), S, b('›', false, () => go(at + 1))), h('span', { cls: 'sgap' }), b(t(names ? 'nm_off' : 'nm_show'), names, () => { names = !names; draw(); }), b(tb('Movement'), play, () => { play = !play; draw(); }), b('×', false, close, 'tmX')), h('div', { cls: 'tmB' }, h('div', { cls: 'tmS' }, st, svg, ...(cur === 'vis' || cur === 'olf' ? [] : [h('p', { cls: 'tmN' }, tb('Seen from the front: the right side of the body is on the left. In each slice, front is below.'))])), h('aside', {}, c, h('p', { cls: 'tmK' }, h('i', {}, '✕'), tb('where it crosses the midline')))));
  const [p, n] = el.querySelectorAll('.tmP button'); p.setAttribute('aria-label', tb('Previous pathway')); n.setAttribute('aria-label', tb('Next pathway')); el.querySelector('.tmX').setAttribute('aria-label', t('close'));
  history.replaceState(null, '', '#tract=' + cur);
}
addEventListener('keydown', (e) => { if (!el || /SELECT|INPUT|TEXTAREA/.test(e.target.tagName)) return; const at = TRACTS.findIndex((q) => q.k === cur), k = e.key; if (k === 'Escape') close(); else if (k === 'ArrowRight' || k === 'ArrowLeft') { cur = TRACTS[(at + (k === 'ArrowRight' ? 1 : -1) + TRACTS.length) % TRACTS.length].k; step = 0; draw(); } else if (/^n$/i.test(k)) { names = !names; draw(); } else return; e.preventDefault(); e.stopImmediatePropagation(); }, true);
