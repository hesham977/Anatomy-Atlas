/* Common anatomical variations. Every drawing is original schematic work for this atlas; frequencies are approximate and compared with Moore's Clinically Oriented Anatomy 9e,
   Grant's Atlas of Anatomy 14e and Gray's Anatomy 42e. */
const A = '#e0483e', A2 = '#ff9f43', V = '#4f8fe0', GOLD = '#ffd24a', DK = '#5a1712', BILE = '#5fae5a', NRV = '#f2d34a', TIS = '#d9b8a0', TL = '#8a6f5c', KID = '#a9584a', GUT = '#e2a48e', BONE = '#e9dcc0', MUS = '#b4564c', C = 'Anatomical variations';
const T = 'var(--txt)';
// one tube with a dark edge; the tubes of a panel are drawn edge first, so that joined tubes look like one tree
const tree = (g, L) => { for (const [P, w] of L) g.line(P, DK, w + 0.35); for (const [P, w, c = A] of L) g.line(P, c, w); };
const cap = (g, x, y, t, pc, hot) => { const L = t.length > 26 ? (() => { const m = t.length / 2; let b = -1; for (let i = 0; i < t.length; i++) if (t[i] === ' ' && Math.abs(i - m) < Math.abs(b - m)) b = i; return [t.slice(0, b), t.slice(b + 1)]; })() : [t]; L.forEach((z, i) => g.t(z, x, y + i * 2, { size: 1.75, c: 'var(--gold)', w: 700 })); if (pc) g.t(pc, x, y + L.length * 2 + 0.2, { size: 1.75, w: 700 }); };
const n = (g, t, x, y, a = 'middle', c = T) => g.t(t, x, y, { size: 1.42, a, c, w: 600 });
const sep = (g, k, w, h) => { for (let i = 1; i < k; i++) g.str([[i * w, 1], [i * w, h - 1]], 'rgba(160,150,140,.35)', 0.12); };

export const VAR = [];
const fig = (id, title, box, draw, note) => VAR.push({ cat: C, id, title, box, draw, note, grp: 'v' });

fig('v-cow', 'Circle of Willis', [0, 0, 125, 45], (g) => {
  const W = 25; sep(g, 5, W, 45);
  const P = [['Complete ring', 'textbook pattern', {}], ['Posterior cerebral from the internal carotid', 'about 1 in 3, one side', { fetal: 1 }], ['Posterior communicating absent', 'one or both sides', { nop: 1 }], ['Small first part of one anterior cerebral', 'wide anterior communicating', { a1: 1 }], ['Two anterior communicating arteries', '', { dbl: 1 }]];
  P.forEach(([t, pc, o], i) => { const x = i * W + 12.5, L = [], s1 = 1, X = (s, v) => x + s * v;
    for (const s of [1, -1]) { L.push([[[X(s, 5), 15.5], [X(s, 7.6), 14.6], [X(s, 10.4), 15.4]], 1, A]); const sm = o.a1 && s === s1; L.push([[[X(s, 5), 15.2], [X(s, 4), 11.4], [X(s, 1.5), 9]], sm ? 0.32 : 0.95, sm ? GOLD : A]); L.push([[[X(s, 1.5), 9], [X(s, 1.3), 5.6], [X(s, 1.4), 2.4]], 0.95, A]);
      const f = o.fetal && s === s1; L.push([[[X(s, 5), 16], [X(s, 4.9), 20], [X(s, 4.7), 23.4]], f ? 1.05 : 0.4, f ? GOLD : A2]); if (o.nop && s === s1) L.pop(); L.push([[[x, 23], [X(s, 2.2), 22.8], [X(s, 4.7), 23.4]], f ? 0.3 : 0.95, A]); L.push([[[X(s, 4.7), 23.4], [X(s, 8), 25], [X(s, 10.2), 28.4]], 0.95, f ? GOLD : A]); L.push([[[x, 32.4], [X(s, 1.4), 34.4], [X(s, 2.6), 37]], 0.95, A]); }
    if (o.dbl) { L.push([[[x - 1.4, 7], [x + 1.4, 7]], 0.45, GOLD], [[[x - 1.5, 8.9], [x + 1.5, 8.9]], 0.45, GOLD]); } else L.push([[[x - 1.5, 8.8], [x, 9], [x + 1.5, 8.8]], o.a1 ? 0.85 : 0.5, o.a1 ? GOLD : A2]);
    L.push([[[x, 23], [x, 27], [x, 32.4]], 1.15, A]); tree(g, L); for (const s of [1, -1]) g.el(X(s, 5), 15.6, 0.95, 0.95, '#a5221a', 0, '#fff', 0.14);
    if (!i) { n(g, 'Anterior', x - 2.4, 4.4, 'end'); n(g, 'cerebral', x - 2.4, 6, 'end'); n(g, 'Anterior com.', x + 2.4, 7.2, 'start'); n(g, 'Middle', x + 8.8, 11.4); n(g, 'cerebral', x + 8.8, 12.9); n(g, 'Internal', x - 6.4, 17.6, 'end'); n(g, 'carotid', x - 6.4, 19.1, 'end'); n(g, 'Posterior', x + 6, 19, 'start'); n(g, 'com.', x + 6, 20.5, 'start'); n(g, 'Posterior', x - 6.4, 28.6); n(g, 'cerebral', x - 6.4, 30.1); n(g, 'Basilar', x + 1.4, 28.6, 'start'); n(g, 'Vertebral', x + 3, 35.4, 'start'); }
    if (o.nop) { n(g, 'absent', x + 6, 19.8, 'start', 'var(--gold)'); }
    cap(g, x, 39.4, t, pc); });
}, 'Seen from below, front at the top. Yellow marks the variation. A complete ring with vessels of equal size is found in a minority of people, so sudden block of one internal carotid is not always compensated.');

fig('v-arch', 'Branches of the arch of the aorta', [0, 0, 150, 42], (g) => {
  const W = 25; sep(g, 6, W, 42);
  const P = [['Three branches', 'about 65 %'], ['Left common carotid from the brachiocephalic trunk', 'about 27 %'], ['Left vertebral from the arch', 'about 5 %'], ['Four separate arteries', 'about 2.5 %'], ['Two brachiocephalic trunks', 'about 1.2 %'], ['Right subclavian last, behind the esophagus', 'rare']];
  P.forEach(([t, pc], i) => { const x = i * W + 12.5, L = [], q = (P2, w, c) => L.push([P2.map(([a, b]) => [x + a, b]), w, c]);
    if (i === 5) { g.poly([[x - 1, 3], [x + 2, 3], [x + 2.1, 32], [x - 1.1, 32]], '#d9a08a', TL, 0.15); n(g, 'Esophagus', x + 0.5, 1.8); q([[6.2, 19.6], [3, 14.6], [-3, 11.6], [-10, 9.6]], 1.15, GOLD); tree(g, L); L.length = 0; g.poly([[x - 0.8, 3], [x + 1.8, 3], [x + 1.8, 15.4], [x - 0.8, 15.4]], '#d9a08a', TL, 0.12); }
    q([[-5.4, 32.6], [-5.6, 27], [-3.6, 21.4], [1, 19.2], [5.4, 20.8], [7.2, 25.4], [7.2, 32.6]], 3.2, A);
    const RC = [[-6.4, 12], [-6, 8], [-5.6, 3]], RS = [[-6.4, 12], [-8.4, 10], [-11.4, 9.8]], LC = (a, b) => [[a, b], [2.6, 11], [3, 3]], LS = [[5.4, 20], [6.6, 13], [8.4, 10.4], [11.4, 10]];
    if (i === 0 || i === 1 || i === 2) { q([[-3, 20.6], [-4.6, 16], [-6.4, 12]], 1.9, A); q(RC, 1.1, A); q(RS, 1.2, A); q(LS, 1.25, A); if (i === 1) q([[-4.4, 16.4], [-1.4, 13], [2, 8], [2.8, 3]], 1.1, GOLD); else q(LC(1.4, 19), 1.1, A); if (i === 2) q([[3.5, 19.4], [4.8, 12], [5, 3]], 0.7, GOLD); }
    if (i === 3) { q([[-3.4, 20.6], [-7, 13], [-11.4, 9.8]], 1.2, GOLD); q([[-1.6, 19.6], [-4.4, 11], [-5, 3]], 1.1, GOLD); q(LC(1.6, 19), 1.1, A); q(LS, 1.25, A); }
    if (i === 4) { q([[-3, 20.6], [-4.6, 16], [-6.4, 12]], 1.9, A); q(RC, 1.1, A); q(RS, 1.2, A); q([[3.2, 19.6], [4.2, 15.6], [5.6, 12]], 1.9, GOLD); q([[5.6, 12], [4.8, 8], [4.6, 3]], 1.1, GOLD); q([[5.6, 12], [8, 10.2], [11.4, 10]], 1.2, GOLD); }
    if (i === 5) { q([[-3, 20.6], [-5, 11], [-5.2, 3]], 1.1, A); q(LC(2.2, 19).map(([a, b]) => [a + 1.4, b]), 1.1, A); q([[4.8, 20], [7, 13], [8.6, 10.4], [11.4, 10]], 1.25, A); }
    tree(g, L); if (i === 5) { g.t('behind', x - 8.4, 12.6, { size: 1.3, c: 'var(--gold)' }); }
    if (!i) { n(g, 'R. subclavian', x - 12, 7.6, 'start'); n(g, 'R. common', x - 12.2, 3, 'start'); n(g, 'carotid', x - 12.2, 4.5, 'start'); n(g, 'L. common', x + 4.2, 2.6, 'start'); n(g, 'carotid', x + 4.2, 4.1, 'start'); n(g, 'L. subclavian', x + 12.2, 8, 'end'); n(g, 'Brachiocephalic', x - 12.2, 17, 'start'); n(g, 'trunk', x - 12.2, 18.5, 'start'); }
    if (i === 2) n(g, 'L. vertebral', x + 5.6, 5, 'start', 'var(--gold)'); cap(g, x, 36.6, t, pc); });
}, 'Seen from the front. R., right; L., left. Yellow marks the variation. A right subclavian artery behind the esophagus may cause difficulty in swallowing; the right laryngeal nerve is then non-recurrent.');

fig('v-cor', 'Coronary dominance', [0, 0, 120, 46], (g) => {
  const W = 30; sep(g, 4, W, 46); const O = [[-2, 3.4], [4, 3], [9.4, 6], [12, 12], [10, 19], [4, 26], [-3, 32.4], [-8.4, 34.6], [-11, 32.4], [-12.4, 25], [-12.6, 17], [-10.6, 9.4], [-7, 5]];
  const P = [['Right dominant', 'about 67 %'], ['Left dominant', 'about 15 %'], ['Balanced (co-dominant)', 'less common'], ['Circumflex from the right aortic sinus', 'rare']];
  P.forEach(([t, pc], i) => { const x = i * W + 15, m = (Q) => Q.map(([a, b]) => [x + a, b]);
    if (i < 3) { g.poly(m(O), TIS, TL, 0.2); g.line(m([[-11.4, 13.4], [-6, 14.6], [0, 15.4], [6, 14.6], [11, 14.4]]), '#a98a74', 1.7); g.line(m([[0.4, 15.4], [-2.6, 22], [-8.2, 32]]), '#a98a74', 1.7); const L = [], R = V;
      const rc = [[11.3, 13.4], [8, 14.8], [4, 15.2], [0.6, 15.4]], cx = [[-11.8, 13.2], [-8, 14.2], [-4, 15]], pd = [[0.4, 15.4], [-2.6, 22], [-7.4, 30.4]];
      if (i === 0) L.push([m(rc), 1.05, R], [m(pd), 0.85, GOLD], [m([[0.6, 15.4], [-3, 17.6], [-5.4, 21.4]]), 0.6, R], [m(cx.slice(0, 2)), 0.9, A], [m([[-8, 14.2], [-9.4, 19], [-9.2, 24]]), 0.6, A]);
      if (i === 1) L.push([m(rc.slice(0, 2)), 0.75, R], [m([...cx, [0.4, 15.4]]), 1.1, A], [m(pd), 0.85, GOLD], [m([[-6, 14.6], [-7.6, 19], [-7.4, 23.4]]), 0.6, A]);
      if (i === 2) L.push([m(rc), 1, R], [m([[0.8, 15.4], [-1, 22], [-6, 29.6]]), 0.6, GOLD], [m([...cx, [-1, 15.4]]), 0.95, A], [m([[-2, 15.3], [-4.6, 21.6], [-8.4, 29]]), 0.6, GOLD]);
      tree(g, L); g.t('LEFT', x - 12.4, 4, { size: 1.3 }); g.t('RIGHT', x + 12.2, 4, { size: 1.3 }); if (!i) { n(g, 'Right coronary', x + 5.4, 11.8, 'middle', '#2a211c'); n(g, 'Circumflex', x - 6.4, 11.4, 'middle', '#2a211c'); n(g, 'Posterior', x + 3.9, 28.4, 'start', 'var(--gold)'); n(g, 'interventricular', x + 3.9, 29.9, 'start', 'var(--gold)'); g.str(m([[3.6, 28.4], [-4.4, 25.4]]), '#ffd24a', 0.14); } if (i === 1) { n(g, 'Circumflex', x - 5.6, 11.6, 'middle', '#2a211c'); n(g, 'Right coronary', x + 5.6, 11.8, 'middle', '#2a211c'); } }
    else { g.el(x - 1, 17, 5.2, 5.2, '#e8a79c', 0, DK, 0.25); g.el(x + 5.6, 8.6, 4.8, 4.4, '#8db4e6', -20, '#1f4f8a', 0.25); n(g, 'Aorta', x - 1, 17.2, 'middle', '#2a211c'); n(g, 'Pulmonary', x + 5.8, 8, 'middle', '#2a211c'); n(g, 'trunk', x + 5.8, 9.5, 'middle', '#2a211c');
      tree(g, [[m([[-4.6, 13.4], [-8.6, 12.4], [-12, 16], [-12.6, 24]]), 1.05, V], [m([[-5, 19.8], [-6.6, 24], [-1, 26.4], [5, 26], [10.6, 24]]), 0.95, GOLD], [m([[3.4, 14.6], [8.6, 14.4], [12.4, 10.4], [12.8, 4]]), 1.05, A]]); n(g, 'Right coronary', x - 14, 10.4, 'start'); n(g, 'Anterior', x + 14.6, 18.6, 'end'); n(g, 'interventricular', x + 14.6, 20.1, 'end'); n(g, 'Circumflex, behind the aorta', x, 29.6, 'middle', 'var(--gold)'); g.t('FRONT', x - 11, 3, { size: 1.3 }); g.t('BACK', x, 33, { size: 1.3 }); }
    cap(g, x, 38.6, t, pc); });
}, 'First three: the heart from behind and below; fourth: the great vessels from below, as on CT. The dominant artery is the one that gives the posterior interventricular artery (yellow). Blue: right coronary; red: left coronary. The sinu-atrial node is supplied by the right coronary in about 60 % and the atrioventricular node in about 80 %.');

const LIV = [[-13.4, 5], [-8, 2.4], [0, 2.6], [6, 4.4], [8.4, 7], [3, 9], [-3, 10.4], [-9, 12.6], [-13, 11]];
fig('v-hep', 'Hepatic arteries', [0, 0, 128, 44], (g) => {
  const W = 32; sep(g, 4, W, 44); const P = [['Usual pattern', ''], ['Right hepatic from the superior mesenteric', 'about 10–15 %'], ['Left hepatic from the left gastric', 'about 10–20 %'], ['Whole hepatic artery from the superior mesenteric', 'about 4 %']];
  P.forEach(([t, pc], i) => { const x = i * W + 16, m = (Q) => Q.map(([a, b]) => [x + a, b]), L = [], q = (Q, w, c = A) => L.push([m(Q), w, c]); g.poly(m(LIV), '#a8604c', '#5a2a20', 0.2); n(g, 'Liver', x - 9.8, 5.4, 'middle', '#fff');
    q([[6, 12], [6, 24], [6, 33.4]], 2.8); q([[6, 18], [4.4, 16.8]], 1.5); q([[4.4, 16.8], [7, 13.8], [11, 11.6]], 0.8); q([[5, 17.2], [9.6, 16.6], [14.6, 18]], 1.05); q([[6, 23.4], [3.6, 27], [3, 33.6]], 1.4);
    if (i < 3) { q([[4.4, 16.8], [0, 17.2], [-3.4, 18]], 1.1); q([[-3.4, 18], [-4, 22], [-3.4, 27]], 0.8); q([[-3.4, 18], [-4, 14.6]], 0.95); if (i !== 1) q([[-4, 14.6], [-6.6, 11.6], [-8.6, 9]], 0.8); if (i !== 2) q([[-4, 14.6], [-2, 11.6], [0, 7.6]], 0.75); }
    if (i === 1) tree(g, [[m([[3.4, 28], [-2.4, 25.4], [-7.6, 18], [-9, 9]]), 0.85, GOLD]]); if (i === 2) q([[8.6, 12.7], [5.6, 9.6], [1.6, 7]], 0.8, GOLD);
    if (i === 3) { q([[3.4, 28], [0, 25], [-3.4, 19.6], [-4, 14.6]], 1.05, GOLD); q([[-3.6, 20.6], [-4.8, 24], [-4.4, 28.6]], 0.8, GOLD); q([[-4, 14.6], [-6.6, 11.6], [-8.6, 9]], 0.8, GOLD); q([[-4, 14.6], [-2, 11.6], [0, 7.6]], 0.75, GOLD); }
    tree(g, L); if (!i) { n(g, 'Left gastric', x + 15.4, 10, 'end'); n(g, 'Splenic', x + 15.4, 20, 'end'); n(g, 'Common hepatic', x - 2, 20); n(g, 'Gastroduodenal', x - 5, 24.6, 'end'); n(g, 'Hepatic proper', x - 5.4, 16, 'end'); n(g, 'Right', x - 9.6, 9.4, 'end', '#fff'); n(g, 'Left', x + 1.4, 7, 'start', '#fff'); n(g, 'Superior', x + 2, 31, 'end'); n(g, 'mesenteric', x + 2, 32.5, 'end'); n(g, 'Aorta', x + 8.2, 31, 'start'); }
    if (i === 1) { n(g, 'Right hepatic', x - 5.8, 24.6, 'end', 'var(--gold)'); } if (i === 2) n(g, 'Left hepatic', x + 7.4, 9.4, 'start', 'var(--gold)'); cap(g, x, 37.4, t, pc); });
}, 'Seen from the front. The aberrant artery may replace the usual one or be added to it (accessory). A right hepatic artery from the superior mesenteric runs behind the portal vein and the head of the pancreas: look for its pulse before pancreatic or bile duct surgery.');

const ducts = (g, x, o = {}) => { const m = (Q) => Q.map(([a, b]) => [x + a, b]); g.poly(m([[-8, 13], [-6.4, 10.6], [-5.6, 13], [-6.6, 17.4], [-9.6, 23], [-12.6, 24], [-13, 20.6], [-10.6, 16.6]]), '#7fbf6a', '#2f5d2a', 0.2); return [[m([[-3.4, 4], [-1, 7.4], [0, 10]]), 1], [m([[3.4, 4], [1, 7.4], [0, 10]]), 1], [m([[0, 10], [0, 20], [0.4, 33]]), 1.4], ...(o.cd === 0 ? [] : [[m(o.cd || [[-6.8, 11.6], [-5, 13], [-3, 17], [-0.2, 21]]), 0.85]])]; };
const bt = (g, L) => { for (const [P, w] of L) g.line(P, '#2f5d2a', w + 0.35); for (const [P, w, c = BILE] of L) g.line(P, c, w); };
fig('v-cys', 'Right hepatic and cystic arteries', [0, 0, 145, 43], (g) => {
  const W = 29; sep(g, 5, W, 43); const P = [['Right hepatic behind the bile passages', 'about 64 %'], ['Right hepatic in front of the bile passages', 'about 24 %'], ['Right hepatic from the superior mesenteric', 'about 12 %'], ['Cystic artery stays on the right of the duct', 'about 75 %'], ['Cystic artery starts on the left and crosses in front', 'about 24 %']];
  P.forEach(([t, pc], i) => { const x = i * W + 15, m = (Q) => Q.map(([a, b]) => [x + a, b]), D = ducts(g, x), hp = [[8, 33], [5.4, 26], [4.4, 18], [4, 14]], lh = [[4, 14], [5, 9], [6.4, 4]], rh = [[4, 14], [0, 13.2], [-3.4, 9], [-6, 4.6]], cy = [[-2.6, 10], [-4.4, 12], [-6.8, 15]];
    const base = [[m(hp), 1.1], [m(lh), 0.8]]; if (i === 0 || i === 3 || i === 4) { tree(g, [...base, [m(rh), 0.85, i ? A : GOLD]]); bt(g, D); if (i < 4) tree(g, [[m(cy), 0.5, i === 3 ? GOLD : A]]); else tree(g, [[m([[4.4, 18], [0, 16.4], [-3.6, 14.6], [-6.8, 15.4]]), 0.55, GOLD]]); }
    if (i === 1) { tree(g, base); bt(g, D); tree(g, [[m(rh), 0.85, GOLD], [m(cy), 0.5]]); } if (i === 2) { tree(g, base); bt(g, D); tree(g, [[m([[5, 34], [-2.6, 29], [-3.6, 20], [-3.4, 10], [-6, 4.6]]), 0.85, GOLD], [m([[-3.4, 12], [-5, 12.6], [-7, 15]]), 0.5]]); }
    if (!i) { n(g, 'Gallbladder', x - 9.8, 26.2); n(g, 'Bile duct', x - 1.4, 30.4, 'end'); n(g, 'Hepatic', x + 7, 22, 'start'); n(g, 'artery', x + 7, 23.5, 'start'); n(g, 'proper', x + 7, 25, 'start'); n(g, 'Common', x + 6.8, 10.4, 'start'); n(g, 'hepatic', x + 6.8, 11.9, 'start'); n(g, 'duct', x + 6.8, 13.4, 'start'); g.str(m([[6.6, 12], [0.8, 12]]), '#ddd', 0.12); n(g, 'Right hepatic', x - 14, 2.6, 'start', 'var(--gold)'); } if (i === 3) n(g, 'Cystic artery', x - 14.2, 8.8, 'start', 'var(--gold)'); cap(g, x, 36.2, t, pc); });
}, 'Seen from the front (165 bodies, Grant). Green: bile passages. In cholecystectomy the cystic artery is tied only after it is seen to enter the gallbladder.');

fig('v-bil', 'Cystic duct and accessory hepatic duct', [0, 0, 145, 43], (g) => {
  const W = 29; sep(g, 5, W, 43); const P = [['Usual union', 'above the duodenum'], ['Low union', ''], ['High union', ''], ['Duct crosses and joins on the left', ''], ['Accessory hepatic duct', 'about 7 %']];
  P.forEach(([t, pc], i) => { const x = i * W + 15, m = (Q) => Q.map(([a, b]) => [x + a, b]); g.poly(m([[-10, 27], [-4, 25.4], [5, 25.6], [9, 27.4], [9, 31], [4, 30.4], [-4, 30.6], [-9.6, 32.6]]), GUT, '#8a4b3a', 0.2, 'opacity=".55"');
    const cds = [null, [[-6.8, 11.6], [-4.6, 13], [-2.6, 18], [-2, 25], [-0.2, 29.6]], [[-6.8, 11.6], [-4.6, 11.4], [-2.4, 11.6], [-0.2, 12.4]], 0, null]; const D = ducts(g, x, { cd: cds[i] === null ? undefined : cds[i] }); if (i === 1 || i === 2) D.at(-1)[2] = GOLD; if (i === 4) D.push([m([[-8, 4], [-5, 8], [-0.4, 14.6]]), 0.6, GOLD]);
    bt(g, D); if (i === 3) bt(g, [[m([[-6.8, 11.6], [-4, 13.4], [0, 17], [2.6, 19.4], [2, 22.4], [0.4, 23.4]]), 0.85, GOLD]]);
    if (!i) { n(g, 'Right', x - 4.6, 4, 'end'); n(g, 'Left', x + 4.6, 4, 'start'); n(g, 'Common', x + 1.6, 13, 'start'); n(g, 'hepatic duct', x + 1.6, 14.5, 'start'); n(g, 'Cystic duct', x - 5.8, 8.8, 'end'); n(g, 'Bile duct', x + 1.6, 23.4, 'start'); n(g, 'Duodenum', x - 5.4, 28.4, 'middle', '#fff'); } cap(g, x, 36.2, t, pc); });
}, 'Seen from the front. Yellow marks the variation. An accessory duct that is cut and not tied leaks bile. Seven of 95 specimens had accessory ducts (Grant).');

fig('v-ren', 'Renal arteries and horseshoe kidney', [0, 0, 128, 44], (g) => {
  const W = 32; sep(g, 4, W, 44); const P = [['One artery to each kidney', 'about 70 %'], ['Accessory artery to the hilum', 'accessory arteries: about 25–30 %'], ['Polar artery crosses in front of the ureter', 'may block the ureter'], ['Horseshoe kidney', 'about 1 in 600']];
  const K = (s) => [[7.4, 9], [10.4, 6.4], [13.6, 8.4], [14.6, 14], [13, 20.4], [9.8, 22], [7.8, 19], [9, 14.4]].map(([a, b]) => [s * a, b]);
  P.forEach(([t, pc], i) => { const x = i * W + 16, m = (Q) => Q.map(([a, b]) => [x + a, b]);
    if (i < 3) { const L = [[m([[0, 3], [0, 20], [0, 34]]), 2.8]]; for (const s of [1, -1]) { g.poly(m(K(s)), KID, '#4a1f18', 0.2); L.push([m([[0, 12], [s * 4, 12.6], [s * 9, 13.4]]), 1]); }
      const u = (s) => g.line(m([[s * 9.2, 15.4], [s * 7, 17.4], [s * 6, 24], [s * 5.4, 34]]), '#e8d59a', 0.9); if (i === 1) L.push([m([[0, 17], [4, 16.4], [8.8, 15]]), 0.7, GOLD]); u(1); u(-1); tree(g, L); if (i === 2) tree(g, [[m([[1.2, 23], [5, 21.8], [10.6, 20.4]]), 0.7, GOLD]]); if (!i) { n(g, 'Kidney', x + 12, 24); n(g, 'Renal artery', x - 4.6, 10.6); n(g, 'Aorta', x + 2, 5.4, 'start'); n(g, 'Ureter', x + 7, 29, 'start'); } }
    else { tree(g, [[m([[0, 3], [0, 20], [0, 34]]), 2.8], [m([[0, 10], [5, 11.4], [9, 13]]), 0.9], [m([[0, 10], [-5, 11.4], [-9, 13]]), 0.9]]); g.poly(m([[9, 7], [12.6, 8], [13.6, 14], [11.4, 21], [6, 26], [0, 27.4], [-6, 26], [-11.4, 21], [-13.6, 14], [-12.6, 8], [-9, 7], [-7.6, 11], [-8, 16], [-5, 20.6], [0, 22], [5, 20.6], [8, 16], [7.6, 11]]), KID, '#4a1f18', 0.2); tree(g, [[m([[0.6, 19.6], [2, 20.6]]), 0.8, GOLD], [m([[1.6, 20.4], [3.4, 24], [4.4, 33]]), 0.8, GOLD]]); for (const s of [1, -1]) g.line(m([[s * 8, 14.4], [s * 7, 19], [s * 7.4, 26], [s * 7, 34]]), '#e8d59a', 0.8); n(g, 'Inferior', x + 8.4, 29.6, 'start', 'var(--gold)'); n(g, 'mesenteric', x + 8.4, 31.1, 'start', 'var(--gold)'); n(g, 'Isthmus', x - 1, 25, 'middle', '#fff'); }
    cap(g, x, 37.4, t, pc); });
}, 'Seen from the front. Segmental and accessory renal arteries are end arteries: tying one kills its part of the kidney. The isthmus of a horseshoe kidney is held below the inferior mesenteric artery.');

fig('v-app', 'Positions of the appendix', [-30, 0, 34, 44], (g) => {
  const P = (Q, c) => { g.line(Q, '#6b2f24', 2.5); g.line(Q, c, 2.05); }; P([[1.6, 26], [8, 25.8], [14.6, 20.6], [16.6, 13], [16.8, 7.6]], '#f0c9b4'); 
  g.line([[-5, 27.6], [-6.4, 20], [-6, 12]], '#6b2f24', 2.3); g.line([[-5, 27.6], [-6.4, 20], [-6, 12]], GOLD, 1.9);
  g.poly([[-11, 2], [1, 2], [1.6, 10], [2, 14.4], [2.4, 22], [1, 27.4], [-4, 30.6], [-9.4, 29], [-12, 23.6], [-11.6, 12]], GUT, '#6b2f24', 0.25, 'opacity=".72"'); g.poly([[1.6, 15.6], [8, 13.4], [15, 14.6], [22, 11], [24, 13.6], [16, 18.4], [8, 17.2], [2, 19.8]], '#eab7a4', '#6b2f24', 0.25);
  P([[1.4, 25.6], [5, 30], [6.4, 36], [9.4, 40]], '#f3a35c'); P([[-1.6, 29.4], [-4, 33.6], [-10, 33.8]], '#8fbf4a'); P([[1.6, 24.4], [6.4, 21.4], [9.6, 15.4], [10.4, 8.4]], '#7db4ee');
  n(g, 'Cecum', -5, 19.6, 'middle', '#2a211c'); n(g, 'Ileum', 4.8, 16.8, 'middle', '#2a211c');
  for (const [t, x, y, c, s] of [['Retrocecal: about 64 %', -6.2, 14, GOLD, -1], ['Subcecal: about 2 %', -9, 33.8, '#8fbf4a', -1], ['Pelvic: about 32 %', 8, 38.4, '#f3a35c', 1], ['In front of the ileum (pre-ileal): about 1 %', 10.4, 9.4, '#7db4ee', 1], ['Behind the ileum (post-ileal): about 0.5 %', 16.8, 8.6, '#f0c9b4', 1]].sort((a, b) => a[2] - b[2])) g.L(t, x, y, c, s);
}, 'Seen from the front; only one position is present in one person. The base is constant: where the three taeniae meet on the cecum. A retrocecal appendix gives loin pain and a positive psoas test; a pelvic one gives pain on rectal examination.');

fig('v-obt', 'Obturator artery', [0, 0, 120, 44], (g) => {
  const W = 40; sep(g, 3, W, 44); const P = [['From the internal iliac', 'usual'], ['Accessory: a second artery from the inferior epigastric', ''], ['Replaced: only from the inferior epigastric', '']];
  P.forEach(([t, pc], i) => { const x = i * W + 20, m = (Q) => Q.map(([a, b]) => [x + a, b]); g.poly(m([[17, 20], [12, 21.4], [4, 24], [-3, 25.6], [-8, 27], [-9, 31], [-4, 33], [2, 33.4], [10, 31], [17, 28]]), BONE, TL, 0.2, 'opacity=".8"'); g.el(x + 1.6, 29.8, 4.4, 2.2, '#4a3a30', -10, TL, 0.2);
    g.line(m([[-7, 9.4], [2, 11.9], [10, 12.7], [17.6, 13]]), V, 1.9); const L = [[m([[-15.4, 3], [-9, 5.4], [2, 8.4], [15.6, 1.8]].slice(0, 2)), 2], [m([[-9, 5.4], [2, 8.6], [14.6, 9.6], [17.6, 10]]), 1.9], [m([[-9, 5.4], [-11, 10], [-11.4, 15]]), 1.6], [m([[10.6, 9.4], [9.4, 6], [10.4, 2]]), 0.95]];
    if (i < 2) L.push([m([[-11.2, 13], [-7, 18.4], [-2, 24.6], [1, 28.6]]), 0.95]); if (i) L.push([m([[9.6, 7], [6.6, 12.6], [4.6, 20], [2.2, 28.4]]), 0.85, GOLD]); else L.push([m([[9.6, 7], [6.6, 12.6], [4.8, 19]]), 0.32]); tree(g, L);
    if (!i) { n(g, 'External iliac', x - 1.4, 4.8); n(g, 'Internal', x - 12.6, 13, 'end'); n(g, 'iliac', x - 12.6, 14.5, 'end'); n(g, 'Inferior epigastric', x + 9, 2.6, 'end'); n(g, 'Pubic branch', x + 7, 16.6, 'start'); n(g, 'Obturator', x - 7, 20.4, 'end'); n(g, 'Pubis', x + 12.6, 24.8, 'middle', '#2a211c'); n(g, 'Obturator canal', x - 0.4, 35.2); } if (i === 1) { n(g, 'near the', x + 7.4, 16.4, 'start', 'var(--gold)'); n(g, 'femoral ring', x + 7.4, 17.9, 'start', 'var(--gold)'); } cap(g, x, 37.6, t, pc); });
}, 'Pelvic wall seen from inside, schematic. An accessory or replaced obturator artery is found in about 20 % of people. It lies close to the femoral ring and the lacunar ligament, and can bleed in repair of a femoral hernia.');

fig('v-sci', 'Sciatic nerve and piriformis', [0, 0, 108, 46], (g) => {
  const W = 36; sep(g, 3, W, 46); const P = [['Whole nerve below the muscle', 'about 87 %'], ['Common fibular part through the muscle', 'about 12 %'], ['Common fibular part above the muscle', 'about 0.5 %']]; const F = '#ff9f43';
  P.forEach(([t, pc], i) => { const x = i * W + 18, m = (Q) => Q.map(([a, b]) => [x + a, b]); const pir = [[-13, 8], [-13, 16], [-2, 18.4], [12, 17.4], [12, 14.6], [0, 11]];
    const N = (Q, w, c) => { g.line(m(Q), '#6b5510', w + 0.35); g.line(m(Q), c, w); }; const tib = [[-9, 13], [-4, 19.6], [-1.4, 25], [-0.6, 37]];
    N(tib, 1.5, NRV); if (i === 0) N([[-7.4, 13], [-2, 19.4], [0.6, 25], [1.2, 37]], 1.3, F);
    g.poly(m(pir), MUS, '#5f221c', 0.2); for (const k of [0.25, 0.5, 0.75]) g.line(m([[-13, 8 + 8 * k], [0, 11.4 + 7 * k], [12, 14.8 + 2.6 * k]]), '#8f3d35', 0.18);
    if (i === 1) { N([[0.4, 14.8], [1.6, 20], [1.6, 28], [1.3, 37]], 1.25, F); g.el(x + 0.3, 14.6, 1.1, 0.8, '#3a130f', 0, '#5f221c', 0.15); } if (i === 2) N([[-8, 7], [-2, 8.4], [3, 13], [3.6, 20], [1.8, 28], [1.4, 37]], 1.25, F);
    n(g, 'Piriformis', x - 7.6, 13.4, 'middle', '#fff'); n(g, 'Tibial part', x - 2.4, 29, 'end'); n(g, 'Common fibular', x + 3, 30, 'start', F); n(g, 'part', x + 3, 31.5, 'start', F); cap(g, x, 39.6, t, pc); });
}, 'Right gluteal region from behind (640 limbs, Grant). A common fibular part that passes through the muscle may be compressed (piriformis syndrome).');

fig('v-ula', 'Arteries of the arm, forearm and hand', [0, 0, 120, 48], (g) => {
  const W = 30; sep(g, 4, W, 47); const P = [['Usual: division in the cubital fossa', ''], ['High division of the brachial artery', 'in the upper or middle arm'], ['Superficial ulnar artery', 'about 3 %'], ['Persistent median artery', 'runs with the median nerve']];
  P.forEach(([t, pc], i) => { const x = i * W + 15, m = (Q) => Q.map(([a, b]) => [x + a, b]); g.poly(m([[-4.6, 1], [4.8, 1], [5, 9], [6, 16], [5.8, 21], [4, 31], [5.4, 36], [4.4, 39.6], [-4.4, 39.6], [-6, 36], [-4.2, 31], [-6, 21], [-5.6, 16], [-4.6, 9]]), TIS, TL, 0.2, 'opacity=".55"');
    const L = [], r = [[0.6, 17.6], [-2, 20], [-3, 27], [-3.6, 34]], u = [[0.6, 17.6], [2.6, 21], [3.4, 27], [3, 34]]; if (i === 1) L.push([m([[2, 1], [1.8, 5]]), 1.3], [m([[1.8, 5], [0, 10], [-1.6, 17], [-3, 27], [-3.6, 34]]), 0.9, GOLD], [m([[1.8, 5], [3, 11], [2.6, 19], [3.4, 27], [3, 34]]), 0.9, GOLD]); else L.push([m([[2, 1], [1.6, 9], [0.6, 17.6]]), 1.3], [m(r), 0.9], [m(i === 2 ? [[0.6, 17.4], [3.8, 19], [4.4, 26], [3, 34]] : u), 0.9, i === 2 ? GOLD : A]);
    if (i !== 1) L.push([m([[1.9, 19.8], [0.8, 22], [0.4, i === 3 ? 26 : 30]]), 0.5]); if (i === 3) L.push([m([[0.6, 22.6], [-0.4, 28], [-0.2, 34.6]]), 0.65, GOLD]); L.push([m([[3, 34], [1.6, 36.4], [-1.6, 36.4], [-3.4, 34.8]]), 0.65]); tree(g, L); if (i === 2) { g.poly(m([[2.6, 19.6], [4, 18.6], [1.6, 24.6], [-1, 28], [-1.8, 27]]), MUS, '#5f221c', 0.12, 'opacity=".55"'); tree(g, [[m([[0.6, 17.4], [3.8, 19], [4.4, 26], [3, 34]]), 0.9, GOLD]]); }
    if (!i) { n(g, 'Brachial', x - 0.6, 8, 'end'); n(g, 'Radial', x - 6.4, 27, 'end'); n(g, 'Ulnar', x + 6, 27, 'start'); g.t('LATERAL', x - 11, 3, { size: 1.2 }); g.t('MEDIAL', x + 11, 3, { size: 1.2 }); } if (i === 1) { n(g, 'median nerve', x + 5.8, 10, 'start'); n(g, 'lies between', x + 5.8, 11.5, 'start'); g.line(m([[2.4, 1], [1.4, 7], [0.8, 16], [0, 26]]), NRV, 0.4); } if (i === 2) { n(g, 'in front of', x + 6.6, 22, 'start', 'var(--gold)'); n(g, 'the flexors', x + 6.6, 23.5, 'start', 'var(--gold)'); } if (i === 3) n(g, 'Median', x - 5.6, 29.6, 'end', 'var(--gold)'); cap(g, x, 41.4, t, pc); });
}, 'Right limb from the front. A superficial artery at the elbow can be mistaken for a vein: feel for a pulse before every injection in the cubital fossa.');

fig('v-pop', 'Arteries of the leg', [0, 0, 120, 46], (g) => {
  const W = 30; sep(g, 4, W, 46); const P = [['Usual: division below popliteus', ''], ['High division of the popliteal artery', 'about 2 %'], ['Posterior tibial absent, fibular large', 'about 5 %'], ['Dorsal artery of the foot from the fibular', 'uncommon']];
  P.forEach(([t, pc], i) => { const x = i * W + 15, m = (Q) => Q.map(([a, b]) => [x + a, b]); g.poly(m([[-4.4, 1], [5, 1], [5.6, 7], [5, 13], [3.6, 24], [3.2, 31], [4.4, 37.6], [-4.6, 37.6], [-3.4, 31], [-4.4, 23], [-6.2, 14], [-5.4, 7]]), TIS, TL, 0.2, 'opacity=".55"'); const mus = () => g.poly(m([[4.8, 8.4], [1, 9.6], [-4.6, 14.6], [-3.4, 16.6], [2.4, 12.8]]), MUS, '#5f221c', 0.15, 'opacity=".85"'); if (i === 1) tree(g, [[m([[0.2, 5], [2, 9.6], [2.8, 13], [3.6, 16]]), 0.85, GOLD]]); mus();
    const L = [], q = (Q, w, c) => L.push([m(Q), w, c]); if (i === 1) { q([[0, 1], [0.2, 5]], 1.4); q([[0.2, 5], [-0.4, 11], [-0.6, 18]], 1.15, GOLD); } else { q([[0, 1], [0.2, 9], [-0.4, 15]], 1.4); q([[-0.4, 15], [2, 15.6], [3.6, 17]], i === 3 ? 0.4 : 0.85); q([[-0.4, 15], [-0.6, 18]], 1.1); }
    q([[-0.6, 18], [1.4, 23], [2.2, 30], [2.4, 34]], i === 2 ? 1.25 : i === 3 ? 0.95 : 0.65, i > 1 ? GOLD : A); if (i !== 2) q([[-0.6, 18], [-1.6, 25], [-2.2, 32], [-2, 37]], 0.95); else { q([[2.4, 34], [0, 35], [-2, 37]], 1.1, GOLD); } if (i === 3) q([[2.2, 30], [4.2, 32]], 0.85, GOLD); tree(g, L);
    if (!i) { n(g, 'Popliteal', x - 1.2, 4.6, 'end'); n(g, 'Popliteus', x - 6, 12, 'end'); n(g, 'Anterior', x + 6, 15.6, 'start'); n(g, 'tibial', x + 6, 17.1, 'start'); n(g, 'Posterior', x - 5.2, 27, 'end'); n(g, 'tibial', x - 5.2, 28.5, 'end'); n(g, 'Fibular', x + 4.4, 27, 'start'); g.t('MEDIAL', x - 11, 2.4, { size: 1.2 }); g.t('LATERAL', x + 11, 2.4, { size: 1.2 }); } if (i === 1) { n(g, 'Anterior tibial', x + 5.8, 14.6, 'start', 'var(--gold)'); n(g, 'in front of', x + 5.8, 16.1, 'start', 'var(--gold)'); n(g, 'popliteus', x + 5.8, 17.6, 'start', 'var(--gold)'); } if (i === 3) { n(g, 'to the front', x + 6, 31, 'start', 'var(--gold)'); n(g, 'of the ankle', x + 6, 32.5, 'start', 'var(--gold)'); } cap(g, x, 40.4, t, pc); });
}, 'Right leg from behind. In high division the anterior tibial artery runs in front of popliteus and is at risk in tibial surgery. A missing foot pulse can therefore be normal: compare both sides.');

fig('v-bra', 'Roots of the brachial plexus', [0, 0, 108, 44], (g) => {
  const W = 36; sep(g, 3, W, 44); const R = ['C4', 'C5', 'C6', 'C7', 'C8', 'T1', 'T2']; const P = [['Usual plexus', 'C5 to T1', [1, 5]], ['Prefixed plexus', 'C4 to C8', [0, 4]], ['Postfixed plexus', 'C6 to T2', [2, 6]]];
  P.forEach(([t, pc, [a, b]], i) => { const x = i * W + 4, y = (k) => 4 + k * 4.6, N = (Q, w, c) => { g.line(Q, '#6b5510', w + 0.3); g.line(Q, c, w); }; const u = y(a) + 2.6, md = y(a + 2), lo = y(b) - 2.4;
    R.forEach((r, k) => { const on = k >= a && k <= b, ex = on && (k < 1 || k > 5); g.box(x, y(k) - 1.6, 5, 3.2, r, on ? '#8a6a2a' : '#4a433c', { size: 1.7, r: 0.8 }); if (on) { const e = k < a + 2 ? u : k === a + 2 ? md : lo; N([[x + 5.2, y(k)], [x + 9, y(k) + (e - y(k)) * 0.5], [x + 13, e]], 1, ex ? '#ff9f43' : NRV); } else if (k === 0 || k === 6 || k === 1 || k === 5) g.str([[x + 5.2, y(k)], [x + 8, y(k)]], '#7a7068', 0.3); });
    for (const [e, z] of [[u, 'Upper trunk'], [md, 'Middle trunk'], [lo, 'Lower trunk']]) { N([[x + 13, e], [x + 20, e]], 1.4, NRV); n(g, z, x + 21.4, e, 'start'); } if (i === 2) { g.poly([[x + 12, 33.8], [x + 20, 32.4], [x + 27, 33.6], [x + 26.6, 35.6], [x + 20, 34.4], [x + 12.2, 35.8]], BONE, TL, 0.15); n(g, '1st rib', x + 28, 34.8, 'start'); } cap(g, x + 14, 38.6, t, pc); });
}, 'In a postfixed plexus the lower trunk lies over the first rib and may be compressed, with pain and numbness on the medial side of the forearm and hand.');

fig('v-thy', 'Thyroid gland and its vessels', [0, 0, 120, 45], (g) => {
  const W = 30; sep(g, 4, W, 45); const P = [['Usual form', ''], ['Pyramidal lobe', 'about 50 %'], ['Thyroid ima artery', 'about 10 %'], ['Non-recurrent right laryngeal nerve', 'rare']];
  P.forEach(([t, pc], i) => { const x = i * W + 15, m = (Q) => Q.map(([a, b]) => [x + a, b]); g.poly(m([[-2.4, 13], [2.4, 13], [2.6, 34], [-2.6, 34]]), '#dfe5e8', '#7b8a92', 0.2); for (let y = 24; y < 34; y += 2) g.str(m([[-2.5, y], [2.5, y]]), '#a9b8c0', 0.35); g.poly(m([[-5, 3], [-0.6, 5.4], [0.6, 5.4], [5, 3], [4.4, 10], [2, 12.8], [-2, 12.8], [-4.4, 10]]), '#cfdbe2', '#7b8a92', 0.2);
    if (i === 3) { g.line(m([[-9.6, 2], [-9.4, 9], [-9.8, 20], [-10.2, 36]]), '#6b5510', 0.9); g.line(m([[-9.6, 2], [-9.4, 9], [-9.8, 20], [-10.2, 36]]), NRV, 0.6); g.line(m([[-9.5, 10.4], [-6.8, 11.6], [-2.6, 13]]), '#6b5510', 0.95); g.line(m([[-9.5, 10.4], [-6.8, 11.6], [-2.6, 13]]), '#ff9f43', 0.65); g.line(m([[3.6, 36], [3, 28], [2.8, 14]]), NRV, 0.55); }
    const L = [[m([[-8, 36], [-7.4, 22], [-7.6, 2]]), 1.3], [m([[8, 36], [7.4, 22], [7.6, 2]]), 1.3]]; if (i === 0) L.push([m([[-7.5, 5], [-6, 8], [-5.6, 12]]), 0.6], [m([[7.5, 5], [6, 8], [5.6, 12]]), 0.6]); tree(g, L);
    for (const s of [1, -1]) g.poly(m([[s * 1.4, 18.4], [s * 3.4, 13], [s * 5.4, 9.6], [s * 6.6, 14], [s * 6.6, 21], [s * 5, 25.4], [s * 3, 23.6]]), '#c9665a', '#5f221c', 0.2); g.poly(m([[-3, 18], [3, 18], [3, 21.6], [-3, 21.6]]), '#c9665a', '#5f221c', 0.1);
    if (i === 1) g.poly(m([[1.6, 18.6], [2.4, 12], [1.9, 5], [1.1, 5], [0.4, 12], [-0.2, 18.6]]), GOLD, '#8a6a10', 0.2); if (i === 2) tree(g, [[m([[-2.2, 34.4], [-0.8, 29], [0, 22]]), 0.75, GOLD]]);
    if (!i) { n(g, 'Thyroid', x, 9, 'middle', '#2a211c'); n(g, 'cartilage', x, 10.5, 'middle', '#2a211c'); n(g, 'Lobe', x + 4.6, 17, 'middle', '#fff'); n(g, 'Isthmus', x, 19.9, 'middle', '#fff'); n(g, 'Trachea', x, 28.9, 'middle', '#2a211c'); n(g, 'Superior', x - 8.8, 7, 'end'); n(g, 'thyroid', x - 8.8, 8.5, 'end'); n(g, 'Common', x + 9.4, 27, 'start'); n(g, 'carotid', x + 9.4, 28.5, 'start'); } if (i === 2) n(g, 'Ima', x + 3.4, 32.6, 'start', 'var(--gold)'); if (i === 3) { n(g, 'Vagus', x - 11, 27, 'end'); n(g, 'Left', x + 9.4, 29.6, 'start'); n(g, 'recurrent', x + 9.4, 31.1, 'start'); g.str(m([[9.2, 30], [3.4, 30]]), '#ddd', 0.12); } cap(g, x, 38.4, t, pc); });
}, 'Seen from the front. The thyroid ima artery comes from the brachiocephalic trunk or the arch and can bleed in tracheostomy. The laryngeal nerve does not loop when the right subclavian artery arises last from the arch, behind the esophagus.');

VAR.push({ cat: C, id: 'v-tab', title: 'Other common variations (table)', grp: 'v', head: ['Region', 'Variation', 'Frequency', 'Why it matters'], rows: [
  ['Neck', 'Cervical rib (from C7)', 'Up to 1 %', 'Thoracic outlet syndrome: presses on the lower trunk and the subclavian artery'],
  ['Neck', 'Lingual and facial arteries from one trunk', 'About 20 %', 'Tying branches of the external carotid'],
  ['Vertebral column', 'Sacralization of L5, lumbarization of S1', 'Fairly common', 'Wrong level in lumbar puncture or spinal surgery'],
  ['Vertebral column', 'Spina bifida occulta (L5, S1)', 'Up to 24 %', 'Usually without signs; there may be a tuft of hair'],
  ['Vertebral canal', 'Spinal cord ends at L1–L2', '95 %; at T12 in 3 %, L3 in 2 %', 'Lumbar puncture is done at L3–L4 or L4–L5'],
  ['Lung', 'Azygos lobe, right lung', 'About 1 %', 'A fine curved line on the chest X-ray'],
  ['Heart', 'Probe-patent oval foramen', '15–25 %', 'Usually harmless; a clot may cross to the left side'],
  ['Upper limb', 'Palmaris longus absent', 'About 14 %', 'Tendon used for grafts; guide to the median nerve'],
  ['Abdominal wall', 'Pyramidalis absent', 'About 20 %', 'Guide to the linea alba'],
  ['Abdomen', 'Ileal (Meckel) diverticulum', '1–2 %', 'Inflammation resembles appendicitis; may bleed'],
  ['Abdomen', 'Psoas minor present', '33–65 %', 'No loss when absent'],
  ['Kidney', 'Bifid renal pelvis or double ureter', 'Fairly common', 'Infection; risk in pelvic surgery'],
  ['Lower limb', 'Fabella (lateral head of gastrocnemius)', '3–5 % on X-ray, about 20 % in dissection', 'Not a loose body in the knee joint'],
  ['Foot', 'Os trigonum (behind the talus)', 'About 8 %', 'Not a fracture']], note: 'Frequencies are approximate and differ between populations and studies.' });
