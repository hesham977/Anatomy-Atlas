"""Adds areas that were missing on one bone, to the packed groups of data-les/attach.
The area is carried over from the same area on the neighbouring bone (the two bones are fitted on each other), moved along the bone, or set by hand on a named place.
Areas that are already there are never painted over. Run from the atlas folder on the published files: python3 tools/attach/add.py, then split.py."""
import gzip, json, os, re, sys, numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
D = 'data-les/attach/'
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
M = [p for p in json.load(open('data/manifest.json'))['parts'] if p['s'] == 'skeletal']; BX = np.array([p['b'] for p in M]) * 1000
R = lambda n: f'Right {n}'
C = lambda n: f'{n} cervical vertebra'; T_ = lambda n: f'{n} thoracic vertebra'
# group, muscle, o/i, bone, how: ('from', bone) | ('shift', key, mm towards the spine) | ('at', point, direction of the surface, mm2, stretch on x y z)
ADD = [
 ('cerv', 'Scalenus medius', 'o', C('Fifth'), ('from', C('Sixth'))),
 ('cerv', 'Scalenus posterior', 'o', C('Fourth'), ('from', C('Fifth'))),
 ('cerv', 'Scalenus anterior', 'o', C('Third'), ('from', C('Fourth'))),
 ('cerv', 'Longus capitis', 'o', C('Third'), ('from', C('Fourth'))),
 ('thor', 'Splenius capitis', 'o', T_('Third'), ('from', T_('Second'))),
 ('ribs', 'Iliocostalis thoracis', 'o', R('eighth rib'), ('from', R('ninth rib'))),
 ('ribs', 'Iliocostalis thoracis', 'o', R('eleventh rib'), ('from', R('tenth rib'))),
 ('ribs', 'Iliocostalis thoracis', 'o', R('twelfth rib'), ('from', R('eleventh rib'))),
 ('ribs', 'Levatores costarum', 'i', R('second rib'), ('from', R('third rib'))),
 ('ribs', 'Levatores costarum', 'i', R('first rib'), ('from', R('second rib'))),
 ('ribs', 'Levatores costarum', 'i', R('twelfth rib'), ('from', R('eleventh rib'))),
 # the costal part of the diaphragm: the front end of the rib beside its cartilage (Gray 42e, ch. 55)
 ('ribs', 'Diaphragm', 'o', R('eighth rib'), ('at', (-51, -98, 36), (.9, .1, -.3), 420, (1, 1, 1))),
 ('ribs', 'Diaphragm', 'o', R('ninth rib'), ('at', (-50.6, -125.7, 8.4), (.9, .1, -.2), 420, (1, 1, 1))),
 ('ribs', 'Diaphragm', 'o', R('tenth rib'), ('at', (-46.2, -150.5, -9.6), (.9, .1, 0), 420, (1, 1, 1))),
 *[('ribs', 'Iliocostalis cervicis', 'o', R(n + ' rib'), ('shift', 'iliocostalis_thoracis_i', 9)) for n in ('third', 'fourth', 'fifth', 'sixth')],
 ('foot', 'Tibialis posterior', 'i', 'third metatarsal', ('from', 'second metatarsal')),
 ('foot', 'Tibialis posterior', 'i', 'fourth metatarsal', ('from', 'third metatarsal')),
 ('foot', 'Extensor digitorum longus', 'i', 'iddle phalanx of right third toe', ('from', 'iddle phalanx of right second toe')),
 ('foot', 'Extensor digitorum brevis', 'i', 'iddle phalanx of right fourth toe', ('from', 'iddle phalanx of right third toe')),
 ('leg', 'Extensor digitorum longus', 'o', 'Right tibia', ('at', (-33, 151, 3), (-1, 0, .2), 95, (.9, 1, .8))),
 ('foot', 'Tibialis posterior', 'i', 'ntermediate cuneiform', ('at', (15, -3, -9), (0, -1, 0), 20, (1, 1, 1))),
 ('foot', 'Tibialis posterior', 'i', 'cuboid', ('at', (5, -11, -28), (.4, -1, 0), 22, (1, 1, 1))),
 ('cerv', 'Splenius cervicis', 'i', C('Third'), ('at', (-27, 29, 15), (-.4, .2, -1), 14, (1, 1, 1))),
 ('axis', 'Scalenus medius', 'o', 'Axis', ('at', (-24.5, -8, 14), (-.7, -.8, .5), 14, (1, 1, 1))),
 ('cerv', 'Iliocostalis thoracis', 'i', C('Seventh'), ('at', (-31, -24, 11), (-.4, .1, -1), 22, (1, 1, 1))),
 ('foot', 'Tibialis posterior', 'i', 'calcaneus', ('at', (50, 5, -47.5), (.85, -.2, .5), 24, (1, .7, 1))),
 ('hand', 'Flexor carpi radialis', 'i', 'third metacarpal', ('at', (7, 48, -21), (-.2, .2, 1), 16, (1, 1, 1))),
 ('axis', 'Splenius cervicis', 'i', 'Axis', ('at', (-24, -8, 8), (-.6, 0, -.7), 16, (1, 1, 1))),
 ('skull', 'Medial pterygoid', 'o', 'Right maxilla', ('at', (-28, -70, 40), (-.5, 0, -1), 34, (1, .7, 1))),
 ('skull', 'Medial pterygoid', 'o', 'Right palatine', ('at', (-24, -72, 41), (-.3, 0, -1), 20, (1, 1, 1))),
 ('sacrum', 'Iliacus', 'o', 'Sacrum', ('at', (-51, 47, 14), (0, .6, .8), 130, (.6, 1.2, 1.2))),
 # long muscles of the back on the transverse processes, from medial to lateral: semispinalis cervicis, longissimus capitis, longissimus cervicis (Gray 42e, ch. 46)
 ('thor', 'Semispinalis cervicis', 'o', T_('First'), ('at', (-26, 157, 9), (-.25, 0, -1), 14, (1, 1, 1))),
 ('thor', 'Semispinalis cervicis', 'o', T_('Second'), ('at', (-25, 142, -2.5), (-.25, 0, -1), 14, (1, 1, 1))),
 ('thor', 'Semispinalis cervicis', 'o', T_('Third'), ('at', (-22.2, 117, -13.6), (-.25, 0, -1), 14, (1, 1, 1))),
 ('thor', 'Semispinalis cervicis', 'o', T_('Fourth'), ('at', (-24, 95.5, -24), (-.25, 0, -1), 14, (1, 1, 1))),
 ('thor', 'Semispinalis cervicis', 'o', T_('Fifth'), ('at', (-24.5, 69, -31.8), (-.25, 0, -1), 14, (1, 1, 1))),
 ('thor', 'Semispinalis cervicis', 'o', T_('Sixth'), ('at', (-25.5, 40, -36), (-.25, 0, -1), 14, (1, 1, 1))),
 ('thor', 'Longissimus capitis', 'o', T_('First'), ('at', (-31.3, 154.8, 8.5), (-.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus capitis', 'o', T_('Second'), ('at', (-30.5, 139.3, -6), (-.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus capitis', 'o', T_('Third'), ('at', (-28.8, 112.5, -15.5), (-.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus capitis', 'o', T_('Fourth'), ('at', (-30, 91, -26.5), (-.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus capitis', 'o', T_('Fifth'), ('at', (-28.6, 65, -34.2), (-0.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus cervicis', 'o', T_('First'), ('at', (-35.2, 155.5, 9), (-.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus cervicis', 'o', T_('Second'), ('at', (-34, 140, -5.5), (-.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus cervicis', 'o', T_('Third'), ('at', (-31.7, 119.7, -14), (-.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus cervicis', 'o', T_('Fourth'), ('at', (-33.3, 99, -26), (-.25, 0, -1), 11, (1, 1, 1))),
 ('thor', 'Longissimus cervicis', 'o', T_('Fifth'), ('at', (-33.3, 72.8, -31.5), (-.25, 0, -1), 11, (1, 1, 1))),
 ('cerv', 'Longissimus capitis', 'o', C('Fourth'), ('at', (-24.7, 14, 11.5), (-.75, 0, -.65), 14, (1, 1, 1))),
 ('cerv', 'Longissimus capitis', 'o', C('Fifth'), ('at', (-24.6, -2.5, 10.5), (-.75, 0, -.65), 14, (1, 1, 1))),
 ('cerv', 'Longissimus capitis', 'o', C('Sixth'), ('at', (-23.6, -12.5, 8), (-.75, 0, -.65), 14, (1, 1, 1))),
 ('cerv', 'Longissimus capitis', 'o', C('Seventh'), ('at', (-25.5, -23, 9.5), (-.75, 0, -.65), 14, (1, 1, 1))),
 ('axis', 'Longissimus cervicis', 'i', 'Axis', ('at', (-20.5, -7, 6.5), (-.7, -.2, -.65), 9, (1, 1, 1))),
 ('cerv', 'Longissimus cervicis', 'i', C('Third'), ('at', (-25, 28.5, 14.3), (-.65, 0, -.75), 9, (1, 1, 1))),
 ('cerv', 'Longissimus cervicis', 'i', C('Fourth'), ('at', (-22, 14.5, 19.3), (-.65, 0, -.75), 9, (1, 1, 1))),
 ('cerv', 'Longissimus cervicis', 'i', C('Fifth'), ('at', (-23.8, -0.5, 19.4), (-.65, 0, -.75), 9, (1, 1, 1))),
 ('cerv', 'Longissimus cervicis', 'i', C('Sixth'), ('at', (-26.2, -12.8, 18), (-.65, 0, -.75), 9, (1, 1, 1))),
 ('cerv', 'Iliocostalis cervicis', 'i', C('Fifth'), ('at', (-27.4, -1.6, 21.6), (-.65, 0, -.75), 11, (1, 1, 1))),
 ('cerv', 'Iliocostalis cervicis', 'i', C('Sixth'), ('at', (-29.2, -14, 19.6), (-.65, 0, -.75), 11, (1, 1, 1))),
 # deep head of flexor pollicis brevis: trapezoid and capitate (Gray 42e, ch. 51)
 ('hand', 'Flexor pollicis brevis, deep head', 'o', 'Right trapezoid', ('at', (3.6, 58.3, -25), (0, .1, 1), 20, (1, 1, 1))),
 ('hand', 'Flexor pollicis brevis, deep head', 'o', 'Right capitate', ('at', (10.6, 61.5, -27), (-.1, .1, 1), 18, (1, 1, 1))),
]
# areas that ran too far along the rib: transversus abdominis belongs to the costal cartilages 7 to 12, the diaphragm to the cartilages and the ends of the ribs
CLEAR = [('ribs', m, 'o', R(n + ' rib')) for m in ('Transversus abdominis', 'Diaphragm') for n in ('eighth', 'ninth', 'tenth')]
# on the articular process instead of the posterior tubercle
CLEAR2 = [('cerv', 'Iliocostalis cervicis', 'i', C(n)) for n in ('Fifth', 'Sixth')]
slug = lambda n, r: re.sub(r'[^a-z0-9]+', '_', n.lower()).strip('_') + '_' + r

def dec(g):
    u = gzip.decompress(open(f'{D}{g}.bin.gz', 'rb').read()); hl = int.from_bytes(u[:4], 'little'); H = json.loads(u[4:4 + hl]); n = H['nv']; o = 4 + hl; u8 = np.frombuffer(u, np.uint8); C_ = []
    for _ in range(2):
        z = u8[o:o + n * 3].astype(int) | u8[o + n * 3:o + n * 6].astype(int) << 8; o += n * 6; z = (z >> 1) ^ -(z & 1); C_.append(np.cumsum(z.reshape(3, n), 1).T)
    lo, hi = np.array(H['lo'], float), np.array(H['hi'], float); P = lo + C_[0] * (hi - lo) / 16383; b = 0; G = {}
    for k, _, _, nv, nt in H['g']:
        idx = np.empty(nt * 3, np.int64); nx = 0
        for i in range(nt * 3):
            r = s = 0
            while True:
                c = int(u8[o]); o += 1; r |= (c & 127) << s; s += 7
                if not c & 128: break
            if r: idx[i] = nx - r
            else: idx[i] = nx; nx += 1
        G[k] = [P[b:b + nv], C_[1][b:b + nv] / 127, idx.reshape(-1, 3)]; b += nv
    return H, G

def order(v, F, big):
    q = v[F].mean(1); o = np.lexsort((q[:, 0], np.round(q[:, 2] / big * 30), np.round(q[:, 1] / big * 30))); E = {}; adj = [[] for _ in F]
    for f, t in enumerate(F.tolist()):
        for i in range(3):
            e = tuple(sorted((t[i], t[(i + 1) % 3])))
            if e in E: adj[f].append(E[e]); adj[E[e]].append(f)
            else: E[e] = f
    seen = np.zeros(len(F), bool); out = []
    for s in o:
        if seen[s]: continue
        st = [s]; seen[s] = True
        while st:
            f = st.pop(); out.append(f)
            for w in adj[f]:
                if not seen[w]: seen[w] = True; st.append(w)
    return F[out]

def enc(g, H, G):
    lo, hi = np.array(H['lo']), np.array(H['hi']); big = (hi - lo).max(); pos = []; nor = []; ib = bytearray(); L = []
    for k, (v, n, F) in G.items():
        Q = np.clip(np.round((v - lo) / (hi - lo) * 16383), 0, 16383).astype(np.int32); Nq = np.round(n * 127).astype(np.int32); mp = {}; nx = 0
        for t in order(v, F, big).tolist():
            for x in t:
                j = mp.get(x)
                if j is None: mp[x] = nx; pos.append(Q[x]); nor.append(Nq[x]); nx += 1; d = 0
                else: d = nx - j
                while d > 127: ib.append((d & 127) | 128); d >>= 7
                ib.append(d)
        L.append([k, 0, 0, nx, len(F)])
    z = lambda A: (lambda E: ((E << 1) ^ (E >> 31)))(np.diff(np.array(A), axis=0, prepend=0).astype(np.int32)); a, b = z(pos), z(nor); H['nv'] = len(pos); H['g'] = L
    h = json.dumps(H, separators=(',', ':')).encode(); h += b' ' * (-len(h) % 4)
    raw = len(h).to_bytes(4, 'little') + h + b''.join((q & 255).astype(np.uint8).T.tobytes() + (q >> 8).astype(np.uint8).T.tobytes() for q in (a, b)) + bytes(ib); open(f'{D}{g}.bin.gz', 'wb').write(gzip.compress(raw, 9, mtime=0))

def label(H, G):
    """name of the bone of every triangle"""
    keys = [k for k in G if k != 'occ']; V = np.vstack([G[k][0] for k in keys]); off = np.cumsum([0] + [len(G[k][0]) for k in keys]); F = np.vstack([G[k][2] + o for k, o in zip(keys, off)]); own = np.repeat(np.arange(len(keys)), [len(G[k][2]) for k in keys])
    u, inv = np.unique(np.round(V / .012), axis=0, return_inverse=True); t = inv.ravel()[F]; n = len(u); m, l = connected_components(coo_matrix((np.ones(len(t) * 2), (np.r_[t[:, 0], t[:, 1]], np.r_[t[:, 1], t[:, 2]])), shape=(n, n)), False); tl = l[t[:, 0]]; c = np.array(H['c']); nm = []
    for i in range(m):
        p = V[F[tl == i].ravel()] + c; d = np.abs(BX - np.r_[p.min(0), p.max(0)]).max(1); j = d.argmin(); nm.append(M[j]['n'] if d[j] < 1.5 else '')
    lab = np.array(nm, object)[tl]; return {k: lab[own == i] for i, k in enumerate(keys)}

def cloud(G, L, bone, only=None):
    P = []; N = []; K = []
    for k in L:
        q = np.array([bone in x for x in L[k]]); 
        if not q.any(): continue
        v = np.unique(G[k][2][q]); P.append(G[k][0][v]); N.append(G[k][1][v]); K += [k] * len(v)
    return np.vstack(P), np.vstack(N), np.array(K)

def fit(A, NA, B, NB):
    """similarity that lays A on B"""
    s, Rm, t = 1., np.eye(3), B.mean(0) - A.mean(0); ext = lambda X: np.linalg.norm(np.ptp(X, 0)); s = ext(B) / ext(A); t = B.mean(0) - s * A.mean(0); tr = cKDTree(B); rng = np.random.default_rng(1); J = rng.choice(len(A), min(6000, len(A)), False)
    for it in range(70):
        X = s * A[J] @ Rm.T + t; d, i = tr.query(X); ok = (np.einsum('ij,ij->i', NA[J] @ Rm.T, NB[i]) > .3); th = np.quantile(d[ok], .85); ok &= d <= th; x, y = A[J][ok], B[i[ok]]; mx, my = x.mean(0), y.mean(0); U, S, Vt = np.linalg.svd((y - my).T @ (x - mx)); E = np.diag([1, 1, np.sign(np.linalg.det(U @ Vt))]); Rm = U @ E @ Vt; s = np.trace(np.diag(S) @ E) / ((x - mx) ** 2).sum(); t = my - s * Rm @ mx
    return s, Rm, t, float(np.median(d))

def cut(G, k, f, sel):
    """triangles of the bare bone where f > 0 go to the area k; the ones on the border are divided"""
    V, N, F = G['bone']; V = V.copy(); NV, NN = [], []; E = {}; nx = len(V); keep = []; got = []
    def mid(i, j):
        nonlocal nx
        e = (min(i, j), max(i, j))
        if e not in E: i, j = e; w = np.clip(f[i] / (f[i] - f[j]), .06, .94); NV.append(V[i] + (V[j] - V[i]) * w); q = N[i] * (1 - w) + N[j] * w; NN.append(q / (np.linalg.norm(q) + 1e-9)); E[e] = nx; nx += 1
        return E[e]
    pos = f > 0; cnt = pos[F].sum(1); cnt[~sel] = 0; keep.append(F[cnt == 0]); got.append(F[cnt == 3])
    for t, c in zip(F[(cnt == 1) | (cnt == 2)].tolist(), cnt[(cnt == 1) | (cnt == 2)]):
        i = next(i for i in range(3) if pos[t[i]] == (c == 1)); x, y, z = t[i], t[(i + 1) % 3], t[(i + 2) % 3]; p, q = mid(x, y), mid(z, x); one = [[x, p, q]]; two = [[p, y, z], [p, z, q]]
        (got if c == 1 else keep).append(np.array(one)); (keep if c == 1 else got).append(np.array(two))
    V2 = np.vstack([V] + ([np.array(NV)] if NV else [])); N2 = np.vstack([N] + ([np.array(NN)] if NN else [])); K = np.vstack(keep); Q = np.vstack(got)
    G['bone'] = [V2, N2, K]
    if k in G: o = len(G[k][0]); G[k] = [np.vstack([G[k][0], V2]), np.vstack([G[k][1], N2]), np.vstack([G[k][2], Q + o])]
    else: occ = G.pop('occ'); G[k] = [V2, N2, Q]; G['occ'] = occ
    v = V2[Q]; a = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1) / 2; c = v.mean(1); m = (c * a[:, None]).sum(0) / a.sum(); j = np.linalg.norm(c - m, axis=1).argmin(); n = N2[Q[j]].mean(0); n /= np.linalg.norm(n); return a.sum(), np.r_[c[j] + n * .15, n].round(3).tolist()

def clear(H, G, name, role, bone, log=print):
    """gives an area on one bone back to the bare bone"""
    k = slug(name, role); L = label(H, G); q = np.array([bone in x for x in L[k]]) if k in L else np.zeros(1, bool)
    if not q.any(): return
    V, N, F = G[k]; T = F[q]; v = V[T]; a = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1).sum() / 2; B, BN, BF = G['bone']; A = np.vstack([B, V]); AN = np.vstack([BN, N]); X = np.vstack([BF, T + len(B)])
    u, i, inv = np.unique(np.round(np.hstack([A / .01, AN * 3])).astype(int), axis=0, return_index=True, return_inverse=True); X = inv.ravel()[X]; X = X[(X[:, 0] != X[:, 1]) & (X[:, 1] != X[:, 2]) & (X[:, 0] != X[:, 2])]; G['bone'] = [A[i], AN[i], X]
    t0, t1 = cKDTree(v.mean(1)), cKDTree(V[F[~q]].mean(1)); H['at'][k] = [x for x in H['at'][k] if t0.query(x[:3])[0] > t1.query(x[:3])[0]]; G[k] = [V, N, F[~q]]
    p = next(p for p in H['p'] if p[0] == k); p[3] = round(p[3] - a); log(f'{name} {role.upper()} taken off {bone}: {a:.0f} mm2')

def add(H, G, name, role, bone, how, log=print):
    k = slug(name, role); L = label(H, G); sel = np.array([bone in x for x in L['bone']]); assert sel.any(), bone
    if k in L and any(bone in x for x in L[k]): log('already there', k, bone); return
    V, N, F = G['bone']; vs = np.unique(F[sel]); f = np.full(len(V), -1.)
    if how[0] == 'at':
        P, NP = V[vs], N[vs]; w = np.array(how[2], float); w /= np.linalg.norm(w); face = NP @ w > .5; j = np.flatnonzero(face)[np.linalg.norm(P[face] - how[1], axis=1).argmin()]; e = np.array(how[4]); g = 6 - np.linalg.norm((P - P[j]) / e, axis=1); g[NP @ NP[j] < .1] = -3; res = 0; log('   place', P[j].round(1), NP[j].round(2)); area0 = how[3]
        near = np.linalg.norm(P - P[j], axis=1); g[near > 25] = -3; g = np.clip(g, -20, 6)
    elif how[0] == 'from':
        A, NA, KA = cloud(G, L, how[1]); B, NB, _ = cloud(G, L, bone); s, Rm, t, res = fit(A, NA, B, NB); A2 = s * A @ Rm.T + t; N2 = NA @ Rm.T; src = KA == k; assert src.any(), (k, how)
    elif how[0] == 'shift':                                            # the same bone: the area of a neighbour muscle, moved along the bone towards the spine
        A2, N2, KA = cloud(G, L, bone); src0 = KA == how[1]; res = 0; m = A2[src0].mean(0); near = A2[(np.linalg.norm(A2 - m, axis=1) < 22)]; ax = np.linalg.svd(near - near.mean(0), full_matrices=False)[2][0]; ax *= np.sign(ax[0]); A2 = A2 + ax * how[2]; src = src0
    if how[0] != 'at':
        P, NP = V[vs], N[vs]; ti, to = cKDTree(A2[src]), cKDTree(A2[~src]); di, ii = ti.query(P); do, _ = to.query(P); g = do - di; g[np.einsum('ij,ij->i', NP, N2[src][ii]) < .2] = -3; g[di > 3.5] = -3
    # a little smoothing, so that the border is a calm line
    I = {v: i for i, v in enumerate(vs)}; Fs = np.vectorize(I.get)(F[sel]); n = len(vs); W = coo_matrix((np.ones(len(Fs) * 6), (np.r_[Fs[:, 0], Fs[:, 1], Fs[:, 2], Fs[:, 1], Fs[:, 2], Fs[:, 0]], np.r_[Fs[:, 1], Fs[:, 2], Fs[:, 0], Fs[:, 0], Fs[:, 1], Fs[:, 2]])), shape=(n, n)).tocsr(); dg = np.asarray(W.sum(1)).ravel()
    if how[0] != 'at': g = np.clip(g, -3, 3)
    for _ in range(4): g = .5 * g + .5 * (W @ g) / dg
    # the border is put where the area has the size it has on the neighbour bone (not under 14 mm2, to be visible)
    v = P[Fs]; ta = np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1) / 2; va = np.zeros(n); np.add.at(va, Fs.ravel(), np.repeat(ta / 3, 3))
    if how[0] == 'at': goal = how[3]
    else:
        q = G[k][2][np.array([how[1] in x for x in L[k]])] if how[0] == 'from' else G[how[1]][2][np.array([bone in x for x in L[how[1]]])]; v = G[k if how[0] == 'from' else how[1]][0][q]; goal = max(14, np.linalg.norm(np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]), axis=1).sum() / 2)
    o = np.argsort(-g); lv = g[o][min(np.searchsorted(np.cumsum(va[o]), goal), n - 1)]; g = g - (lv if how[0] == 'at' else max(lv, -2)) - 1e-6
    if (g > 0).sum() < 8: log('NO ROOM', name, role, bone, int((g > 0).sum())); return
    f[vs] = g; area, at = cut(G, k, f, sel); H['at'].setdefault(k, []).append(at); p = next((p for p in H['p'] if p[0] == k), None)
    if p: p[3] = round(p[3] + area)
    else: H['p'].append([k, name, role, round(area)])
    log(f'{name} {role.upper()} on {bone}: {area:.0f} mm2 (wanted {goal:.0f}), bones fitted to {res:.2f} mm')

if __name__ == '__main__':
    for g in dict.fromkeys(a[0] for a in ADD):
        H, G = dec(g); n0 = sum(len(x[2]) for x in G.values())
        rev = H.get('rev', '')
        for r, l in (('ui124', CLEAR), ('ui125', CLEAR2)):
            for a in l:
                if a[0] == g and rev < r: clear(H, G, *a[1:])
        H['rev'] = 'ui125'
        for a in ADD:
            if a[0] == g: add(H, G, *a[1:])
        if sum(len(x[2]) for x in G.values()) == n0: continue          # nothing new: the file stays as it is
        enc(g, H, G); H2, G2 = dec(g); assert [len(x[2]) for x in G2.values()] == [len(x[2]) for x in G.values()]; print(g, n0, '->', sum(len(x[2]) for x in G2.values()))
