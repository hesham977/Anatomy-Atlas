"""Every bone alone: the groups of data-les/attach (forearm, hand, foot, skull ...) hold separate, closed bones.
Writes data-les/attach/single.json: for each bone the runs of triangles that belong to it, its centre and size, and the places of its labels.
Run from the atlas folder: python3 -I tools/attach/split.py"""
import gzip, json, re, numpy as np
from scipy.cluster.vq import kmeans2
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.spatial import cKDTree
D = 'data-les/attach/'
REG = {'skull': 'head', 'cerv': 'back', 'thor': 'back', 'lumb': 'back', 'ribs': 'thorax', 'forearm': 'upper_extremity', 'hand': 'upper_extremity', 'leg': 'lower_extremity', 'foot': 'lower_extremity'}
ORD = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth']

def dec(path):
    u = gzip.decompress(open(path, 'rb').read()); hl = int.from_bytes(u[:4], 'little'); H = json.loads(u[4:4 + hl]); n = H['nv']; o = 4 + hl; u8 = np.frombuffer(u, np.uint8); C = []
    for _ in range(2):
        z = u8[o:o + n * 3].astype(int) | u8[o + n * 3:o + n * 6].astype(int) << 8; o += n * 6; z = (z >> 1) ^ -(z & 1); C.append(np.cumsum(z.reshape(3, n), 1).T)
    lo, hi = np.array(H['lo'], float), np.array(H['hi'], float); P = lo + C[0] * (hi - lo) / 16383; b = 0; G = {}
    for k, _, _, nv, nt in H['g']:
        idx = np.empty(nt * 3, np.int64); nx = 0
        for i in range(nt * 3):
            r = s = 0
            while True:
                c = int(u8[o]); o += 1; r |= (c & 127) << s; s += 7
                if not c & 128: break
            if r: idx[i] = nx - r
            else: idx[i] = nx; nx += 1
        G[k] = (P[b:b + nv], idx.reshape(-1, 3)); b += nv
    return H, G

def runs(a):
    cut = np.flatnonzero(np.diff(a)) + 1; s = np.r_[0, cut]; e = np.r_[cut, len(a)]
    return [(int(a[i]), int(i), int(j - i)) for i, j in zip(s, e)]

def places(P, T):
    """points of the labels: the middle of the area, as a point on it with its direction"""
    v = P[T]; n = np.cross(v[:, 1] - v[:, 0], v[:, 2] - v[:, 0]); a = np.linalg.norm(n, axis=1); n /= a[:, None] + 1e-12; a /= 2; c = v.mean(1); g = min(4, max(1, int(a.sum() / 90) + 1), len(c)); lb = np.zeros(len(c), int)
    if g > 1: lb = kmeans2(np.hstack([c, n * 18]), g, seed=3, minit='++')[1]
    out = []
    for i in range(g):
        q = lb == i
        if not q.any() or a[q].sum() < .06 * a.sum(): continue
        m = (c[q] * a[q, None]).sum(0) / a[q].sum(); j = np.flatnonzero(q)[np.linalg.norm(c[q] - m, axis=1).argmin()]; near = np.linalg.norm(c - c[j], axis=1) < 2.5; w = (n[near] * a[near, None]).sum(0); w /= np.linalg.norm(w) + 1e-12
        out.append((c[j] + w * .15, w))
    return out

M = [p for p in json.load(open('data/manifest.json'))['parts'] if p['s'] == 'skeletal']; BX = np.array([p['b'] for p in M]) * 1000; ALL = []
for g in REG:
    H, G = dec(f'{D}{g}.bin.gz'); keys = [k for k in G if k != 'occ']; V = np.vstack([G[k][0] for k in keys]); off = np.cumsum([0] + [len(G[k][0]) for k in keys]); T = np.vstack([G[k][1] + o for k, o in zip(keys, off)]); own = np.repeat(np.arange(len(keys)), [len(G[k][1]) for k in keys])
    u, inv = np.unique(np.round(V / .012), axis=0, return_inverse=True); t = inv.ravel()[T]; n = len(u); m, l = connected_components(coo_matrix((np.ones(len(t) * 2), (np.r_[t[:, 0], t[:, 1]], np.r_[t[:, 1], t[:, 2]])), shape=(n, n)), False); tl = l[t[:, 0]]; c = np.array(H['c']); name = {}
    for i in range(m):
        p = V[T[tl == i].ravel()] + c; d = np.abs(BX - np.r_[p.min(0), p.max(0)]).max(1); j = d.argmin()
        if d[j] < 1: name[i] = M[j]['n']
        elif g == 'ribs': name[i] = 'Right seventh rib'            # one piece with the costal cartilages 7 to 10
    bones = {}                                                        # a rib and its cartilage are one bone here
    for i, nm in name.items():
        q = re.match(r'(Right \w+) costal cartilage$', nm); bones.setdefault(q[1] + ' rib' if q else nm, []).append(i)
    inv2 = {i: nm for nm, L in bones.items() for i in L}; lab = np.array([inv2.get(x, '') for x in range(m)], object)[tl]
    keep = [nm for nm in bones if ((lab == nm) & (own > 0)).any()]    # only bones that carry muscles
    ov, ot = G['occ']; tree = cKDTree(V[T].mean(1)); olab = lab[tree.query(ov[ot].mean(1))[1]]
    for nm in keep:
        q = lab == nm; p = V[T[q].ravel()]; lo, hi = p.min(0), p.max(0); mid = (lo + hi) / 2; e = {'g': g, 'n': nm, 'c': mid.round(2).tolist(), 's': round(float((hi - lo).max()), 1), 'r': {}, 'at': {}}
        for j, k in enumerate(keys):
            w = own == j; z = [(a, b) for v, a, b in runs(q[w].astype(int)) if v]
            if not z: continue
            e['r'][k] = [x for a in z for x in a]
            if k != 'bone': P_, T_ = G[k]; e['at'][k] = [np.r_[x - mid, y].round(2).tolist() for x, y in places(P_, T_[q[w]])]
        e['r']['occ'] = [x for v, a, b in runs((olab == nm).astype(int)) if v for x in (a, b)]
        painted = [np.cross(P_[T_[:, 1]] - P_[T_[:, 0]], P_[T_[:, 2]] - P_[T_[:, 0]]) for k in e['at'] for P_, T_ in [(G[k][0], G[k][1][q[own == keys.index(k)]])]]; N = np.vstack(painted)   # the side with most colour comes first
        e['v'] = max((('v_front', [0, 0, 1]), ('v_back', [0, 0, -1]), ('v_side', [-1, 0, 0]), ('v_inside', [1, 0, 0]), ('v_top', [0, 1, 0]), ('v_below', [0, -1, 0])), key=lambda x: np.clip(N @ np.array(x[1]), 0, None).sum() * (1.15 if x[0] in ('v_front', 'v_back') else 1))[0]
        s = re.sub(r'^Right ', '', nm); s = re.sub(r'\s*\(.*|\bright |\s+of right foot|\s+bone\b', '', s.lower().replace('of right ', 'of ')); e['id'] = re.sub(r'[^a-z0-9]', '', s); e['q'] = REG[g]; ALL.append(e)
f = lambda e: (list(REG).index(e['g']), {'metacarpal': 1, 'metatarsal': 1}.get(next((w for w in ('metacarpal', 'metatarsal') if w in e['n']), ''), 2 if 'halanx' in e['n'] else 0), next((i for i, w in enumerate(['thumb', 'big toe', 'index', 'second toe', 'middle finger', 'third toe', 'ring', 'fourth toe', 'little']) if w in e['n']), 0), next((i for i, w in enumerate(ORD) if re.search(rf'\b{w}\b', e['n'].lower())), 0), {'Proximal': 0, 'Middle': 1, 'Distal': 2}.get(e['n'].split()[0], 0), e['n'])
ALL.sort(key=f); assert len({e['id'] for e in ALL}) == len(ALL)
json.dump(ALL, open(D + 'single.json', 'w'), separators=(',', ':'), ensure_ascii=False)
print(len(ALL), [e['id'] for e in ALL])
