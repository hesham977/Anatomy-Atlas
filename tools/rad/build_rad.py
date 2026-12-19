"""Build the imaging section data (CT, MRI, simulated radiographs) from TotalSegmentator v3.0.0 cases.

Usage:  python3 fetch_cases.py WORKDIR
        python3 build_rad.py ../../data-rad WORKDIR

Storage frame for every volume: vol[z][y][x], x toward patient LEFT, y toward POSTERIOR, z toward INFERIOR
(an axial slice drawn row by row is in radiological convention: patient right on the viewer's left, anterior at the top).
Writes, per case, <mod>_<id>.json / .img.bin.gz / .lab.bin.gz, for CT also xr_<id>.json and simulated radiographs, and cases.json."""
import sys, os, json, gzip, glob
import numpy as np, nibabel as nib, pandas as pd
from scipy import ndimage as ndi
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from labels import describe, GROUP_COLOR

# Cases, in display order. reg: region key (translated in the app); seq: MRI weighting as judged from TR/TE and the image contrast;
# xr: also make simulated radiographs from this CT; ped: child.
CT_CASES = [
    {'id': 's0777', 'reg': 'wb', 'xr': True},
    {'id': 's1159', 'reg': 'wb', 'xr': True},
    {'id': 's0790', 'reg': 'wb', 'xr': True},
    {'id': 's1845', 'reg': 'wb', 'xr': True, 'ped': True},
    {'id': 's1580', 'reg': 'wb', 'xr': True, 'ped': True},
    {'id': 's1621', 'reg': 'wb', 'xr': True, 'ped': True},
    {'id': 's1700', 'reg': 'wb', 'xr': True, 'ped': True},
    {'id': 's1194', 'reg': 'head', 'xr': False},
    {'id': 's0849', 'reg': 'headcta', 'xr': False},
    {'id': 's0021', 'reg': 'neck', 'xr': True},
    {'id': 's1278', 'reg': 'chest', 'xr': True},
    {'id': 's0788', 'reg': 'chest', 'xr': True},
    {'id': 's0115', 'reg': 'chestcta', 'xr': True},
    {'id': 's0977', 'reg': 'heart', 'xr': False},
    {'id': 's1052', 'reg': 'aorta', 'xr': False},
    {'id': 's1338', 'reg': 'spine', 'xr': False},
    {'id': 's0030', 'reg': 'abdpel', 'xr': True},
    {'id': 's0119', 'reg': 'abdpel', 'xr': True},
    {'id': 's1121', 'reg': 'pelvleg', 'xr': True},
]
MR_CASES = [
    {'id': 's1036', 'reg': 'wb', 'seq': 't1'},
    {'id': 's1112', 'reg': 'wb', 'seq': 't1'},
    {'id': 's0682', 'reg': 'wb', 'seq': 't1', 'ped': True},
    {'id': 's0854', 'reg': 'abd', 'seq': 't1', 'ped': True},
    {'id': 's0055', 'reg': 'brain', 'seq': 't1_3d', 'plane': 'sag'},
    {'id': 's0761', 'reg': 'brain', 'seq': 't2', 'ped': True},
    {'id': 's0378', 'reg': 'neck', 'seq': 't2'},
    {'id': 's0428', 'reg': 'cspine', 'seq': 't2'},
    {'id': 's0593', 'reg': 'tspine', 'seq': 't2'},
    {'id': 's0607', 'reg': 'lumbar', 'seq': 't2'},
    {'id': 's0390', 'reg': 'sacrum', 'seq': 't1'},
    {'id': 's0146', 'reg': 'shoulder', 'seq': 't1'},
    {'id': 's0076', 'reg': 'elbow', 'seq': 't1'},
    {'id': 's0431', 'reg': 'wrist', 'seq': 't1'},
    {'id': 's0288', 'reg': 'chest', 'seq': 't1'},
    {'id': 's0118', 'reg': 'breast', 'seq': 't2'},
    {'id': 's0511', 'reg': 'trunk', 'seq': 'bssfp'},
    {'id': 's0219', 'reg': 'abd', 'seq': 't2'},
    {'id': 's0206', 'reg': 'pelvis', 'seq': 't2'},
    {'id': 's0557', 'reg': 'hip', 'seq': 't1'},
    {'id': 's0398', 'reg': 'thigh', 'seq': 't1'},
    {'id': 's0379', 'reg': 'knee', 'seq': 'stir'},
    {'id': 's0134', 'reg': 'ankle', 'seq': 't1'},
]
MAX_VOX = 40e6          # voxels per stored volume (about 15-20 MB gzipped)
MIN_SP = 0.7            # finest CT spacing kept, mm


def load(p):
    im = nib.as_closest_canonical(nib.load(p))
    return im, im.get_fdata(dtype=np.float32)


def to_store(d):  # RAS (i->R, j->A, k->S)  ->  [z(inf)][y(post)][x(left)]
    return np.ascontiguousarray(d[::-1, ::-1, ::-1].transpose(2, 1, 0))


def body_mask(v, thr):
    m = ndi.gaussian_filter(v, 1.0) > thr
    m = ndi.binary_opening(m, iterations=2)
    lab, n = ndi.label(m)
    if n > 1:
        sizes = ndi.sum(m, lab, range(1, n + 1))
        m = lab == (1 + int(np.argmax(sizes)))
    for z in range(m.shape[0]):
        m[z] = ndi.binary_fill_holes(m[z])
    return ndi.binary_dilation(m, iterations=2)


def crop_box(m, pad=4):
    idx = np.argwhere(m)
    lo = np.maximum(idx.min(0) - pad, 0)
    hi = np.minimum(idx.max(0) + pad + 1, m.shape)
    return tuple(slice(a, b) for a, b in zip(lo, hi))


def label_volume(case, shape, crop):
    lab = np.zeros(shape, np.uint8)
    keys = []
    for f in sorted(glob.glob(f'{case}/segmentations/*.nii.gz')):
        key = os.path.basename(f)[:-7]
        _, d = load(f)
        m = to_store(d > 0.5)[crop]
        if m.sum() < 20:
            continue
        keys.append(key)
        lab[m & (lab == 0)] = len(keys)
    return lab, keys


def label_info(lab, keys, sp):
    """sp: (sz, sy, sx). Structures that vanish after resampling are dropped and the ids compacted."""
    present = [i + 1 for i in range(len(keys)) if (lab == i + 1).sum() >= 8]
    remap = np.zeros(256, np.uint8)
    for new, old in enumerate(present, 1):
        remap[old] = new
    lab = remap[lab]
    vox = float(np.prod(sp))
    objs = ndi.find_objects(lab)
    info = []
    for new, old in enumerate(present, 1):
        sl = objs[new - 1]
        idx = np.argwhere(lab[sl] == new) + [s.start for s in sl]
        c = np.median(idx, 0)
        k = np.argmin(((idx - c) ** 2).sum(1))
        name, group = describe(keys[old - 1])
        info.append({'id': new, 'key': keys[old - 1], 'n': name, 'g': group, 'col': GROUP_COLOR[group],
                     'c': [int(v) for v in idx[k][::-1]],
                     'b': [int(s.start) for s in sl][::-1] + [int(s.stop - 1) for s in sl][::-1],
                     'ml': round(len(idx) * vox / 1000, 1)})
    return lab, info


def resample(v, lab, sp, target):
    """sp, target: (sz, sy, sx) in mm. Linear for intensities, nearest for labels."""
    z = [a / b for a, b in zip(sp, target)]
    if all(abs(f - 1) < 0.02 for f in z):
        return v, lab, list(sp)
    v2 = ndi.zoom(v, z, order=1, grid_mode=True, mode='nearest')
    l2 = ndi.zoom(lab, z, order=0, grid_mode=True, mode='nearest')
    real = [s * a / b for s, a, b in zip(sp, v.shape, v2.shape)]
    return v2, l2, real


def target_spacing(shape, sp, iso):
    sp = np.array(sp, float)
    if iso:      # CT: isotropic-ish, never finer than MIN_SP
        t = np.maximum(sp, MIN_SP)
        t[:] = t.max() if t.max() / t.min() < 1.6 else t
    else:        # MRI: keep the acquisition, in-plane no finer than 0.6 mm, coarsen if too big
        t = np.maximum(sp, 0.6)
    n = np.prod(np.array(shape) * sp / t)
    if n > MAX_VOX:
        t = t * (n / MAX_VOX) ** (1 / 3)
    return tuple(t)


def write_bin(out, name, arr):
    with gzip.GzipFile(f'{out}/{name}', 'wb', compresslevel=9, mtime=0) as f:
        f.write(np.ascontiguousarray(arr).tobytes())
    return os.path.getsize(f'{out}/{name}')


# CT intensities: 8-bit piecewise-linear companding of Hounsfield units, decoded in the browser with a 256-entry table.
CT_KNOTS = [(-1024, 0), (-150, 48), (260, 232), (2000, 255)]
ct_encode = lambda hu: np.clip(np.round(np.interp(hu, *zip(*CT_KNOTS))), 0, 255).astype(np.uint8)
ct_lut = lambda: [round(float(np.interp(i, [k[1] for k in CT_KNOTS], [k[0] for k in CT_KNOTS])), 1) for i in range(256)]
CT_WINDOWS = {'soft': [40, 400], 'lung': [-600, 1500], 'bone': [450, 1800], 'brain': [40, 80], 'liver': [70, 160]}


def clean(r):
    return {k: (None if (isinstance(v, float) and np.isnan(v)) else v) for k, v in r.items()}


def build_ct(out, case, cfg, meta):
    im, d = load(f'{case}/ct.nii.gz')
    sp = tuple(float(s) for s in im.header.get_zooms()[::-1])          # (sz, sy, sx) after to_store
    v = to_store(d)
    body = body_mask(v, -400)
    crop = crop_box(body)
    v, body = v[crop], body[crop]
    v[~body] = -1024                                    # table, head holder and outside air
    lab, keys = label_volume(case, v.shape, crop)
    v, lab, sp = resample(v, lab, sp, target_spacing(v.shape, sp, True))
    lab, info = label_info(lab, keys, sp)
    aorta = [e['id'] for e in info if e['key'] in ('aorta',)]
    contrast = bool(aorta) and float(np.median(v[lab == aorta[0]])) > 150
    nz, ny, nx = v.shape
    cid = cfg['id']
    b = {'img': write_bin(out, f'ct_{cid}.img.bin.gz', ct_encode(v)), 'lab': write_bin(out, f'ct_{cid}.lab.bin.gz', lab)}
    J = {'mod': 'ct', 'id': cid, 'dim': [nx, ny, nz], 'sp': sp[::-1], 'lut': ct_lut(), 'labels': info, 'case': meta,
         'windows': CT_WINDOWS, 'contrast': contrast if aorta else None, 'plane': 'ax', **{k: cfg[k] for k in cfg if k != 'id'}}
    json.dump(J, open(f'{out}/ct_{cid}.json', 'w'), separators=(',', ':'))
    print('CT', cid, v.shape, [round(s, 2) for s in sp], len(info), 'labels', 'contrast', J['contrast'], b, flush=True)
    if cfg.get('xr'):
        build_xr(out, cid, v, lab, info, sp, meta, cfg)
    return J, sum(b.values())


def build_mr(out, case, cfg, meta):
    im, d = load(f'{case}/mri.nii.gz')
    sp = tuple(float(s) for s in im.header.get_zooms()[::-1])
    v = to_store(d)
    thr = np.percentile(v[v > 0], 30) * 0.5
    body = body_mask(v, thr)
    crop = crop_box(body)
    v, body = v[crop].copy(), body[crop]
    stations = 1
    if v.shape[0] * sp[0] > 600:        # whole-body: even out the brightness steps between acquisition stations
        lev = np.array([np.percentile(v[z][body[z]], 85) if body[z].sum() > 500 else np.nan for z in range(v.shape[0])])
        dl = np.diff(np.log(np.where(lev > 0, lev, np.nan)))
        ok = np.isfinite(dl)
        mad = np.median(np.abs(dl[ok] - np.median(dl[ok])))
        cand = [z for z in range(len(dl)) if ok[z] and abs(dl[z]) > max(0.08, 8 * mad)
                and (z == 0 or abs(dl[z - 1]) < abs(dl[z]) / 2) and (z + 1 >= len(dl) or abs(dl[z + 1]) < abs(dl[z]) / 2)]
        steps = []
        for z in sorted(cand, key=lambda z: -abs(dl[z])):          # biggest jumps first, stations at least ~9 cm apart
            if all(abs(z - q) * sp[0] >= 90 for q in steps):
                steps.append(z)
        steps.sort()
        gain = np.zeros(v.shape[0])
        for z in steps:
            gain[z + 1:] -= dl[z]
        gain -= np.median(gain)
        v *= np.exp(gain)[:, None, None]
        stations = len(steps) + 1
    v[~body] = 0
    lo, hi = np.percentile(v[body], [0.5, 99.6])
    lab, keys = label_volume(case, v.shape, crop)
    v, lab, sp = resample(v, lab, sp, target_spacing(v.shape, sp, False))
    img = np.clip((v - lo) / (hi - lo) * 255, 0, 255).astype(np.uint8)
    lab, info = label_info(lab, keys, sp)
    nz, ny, nx = v.shape
    # acquisition plane: normal along the thickest spacing; for a near-isotropic 3D scan, along the axis with the fewest slices
    plane = ['ax', 'cor', 'sag'][int(np.argmax(sp)) if max(sp) / min(sp) > 1.2 else int(np.argmin(v.shape))]
    cid = cfg['id']
    b = {'img': write_bin(out, f'mr_{cid}.img.bin.gz', img), 'lab': write_bin(out, f'mr_{cid}.lab.bin.gz', lab)}
    J = {'mod': 'mr', 'id': cid, 'dim': [nx, ny, nz], 'sp': sp[::-1], 'labels': info, 'case': meta, 'stations': stations,
         'plane': plane, **{k: cfg[k] for k in cfg if k != 'id'}}         # a 'plane' in the case list overrides the guess
    json.dump(J, open(f'{out}/mr_{cid}.json', 'w'), separators=(',', ':'))
    print('MR', cid, v.shape, [round(s, 2) for s in sp], len(info), 'labels', 'stations', stations, 'plane', plane, b, flush=True)
    return J, sum(b.values())


def build_xr(out, cid, v, lab, info, sp, meta, cfg):
    """Simulated radiographs (digitally reconstructed radiographs): parallel projection through the CT
    after removing the intravenous contrast from soft-tissue structures. sp = (sz, sy, sx)."""
    hu = v.copy()
    soft = np.zeros(256, bool)
    for e in info:
        if e['g'] not in ('bone', 'cartilage'):
            soft[e['id']] = True
    sm = soft[lab]
    hu[sm] = np.minimum(hu[sm], 55)                   # unenhanced blood and parenchyma are about 30-55 HU
    mu = np.clip(hu + 1000, 0, None) / 1000.0         # relative to water
    mu = np.where(hu > 100, 1 + (mu - 1) * 1.6, mu)   # bone attenuates relatively more at diagnostic energies than HU alone suggests
    muw = 0.2                                         # water, per cm, about 60-70 keV
    nz, ny, nx = v.shape
    J = {'mod': 'xr', 'id': cid, 'case': meta, 'labels': info, 'views': {}, **{k: cfg[k] for k in cfg if k not in ('id', 'xr')}}
    total = 0
    for view, axis, ray, pw in (('ap', 1, sp[1], sp[2]), ('lat', 2, sp[2], sp[1])):
        A = mu.sum(axis) * ray / 10 * muw
        air = A < 0.05
        k = 22 * 1.5 / pw                              # 33 mm kernel whatever the pixel size
        wgt = ndi.gaussian_filter((~air).astype(float), k) + 1e-6
        big = ndi.gaussian_filter(np.where(air, 0, A), k) / wgt
        img = A - 0.62 * np.where(air, 0, big)
        img = img + 0.8 * (img - ndi.gaussian_filter(img, 2.5 * 1.5 / pw))
        lo, hi = np.percentile(img[~air], [0.5, 99.7])
        img = np.clip((img - lo) / (hi - lo), 0, 1) ** 1.15
        img[air] = 0
        Image.fromarray((img * 255).astype(np.uint8)).save(f'{out}/xr_{cid}_{view}.png')
        W = nx if axis == 1 else ny
        if axis == 1:
            pix = np.broadcast_to(np.arange(nz)[:, None, None] * nx + np.arange(nx)[None, None, :], v.shape)
        else:
            pix = np.broadcast_to(np.arange(nz)[:, None, None] * ny + np.arange(ny)[None, :, None], v.shape)
        sel = lab > 0
        key = pix[sel].astype(np.int64) * 256 + lab[sel]
        acc = np.bincount(key, weights=mu[sel], minlength=nz * W * 256).reshape(nz * W, 256) * ray
        order = np.argsort(-acc, 1)[:, :2]
        a = np.take_along_axis(acc, order, 1)
        top = np.where(a > 4, order, 0).astype(np.uint8)          # at least ~4 mm water-equivalent along the ray
        two = np.stack([top[:, 0].reshape(nz, W), top[:, 1].reshape(nz, W)])
        J['views'][view] = {'w': int(W), 'h': int(nz), 'sp': [pw, sp[0]], 'bytes': write_bin(out, f'xr_{cid}_{view}.lab.bin.gz', two)}
        total += os.path.getsize(f'{out}/xr_{cid}_{view}.png') + J['views'][view]['bytes']
    json.dump(J, open(f'{out}/xr_{cid}.json', 'w'), separators=(',', ':'))
    print('  XR', cid, total, flush=True)


def summary(J, mb):
    m = J['case']
    return {'id': J['id'], 'reg': J['reg'], 'sex': m.get('gender'), 'age': m.get('age'), 'mb': round(mb / 1e6, 1),
            **({'seq': J['seq']} if 'seq' in J else {}), **({'ped': True} if J.get('ped') else {})}


if __name__ == '__main__':
    OUT, WORK = sys.argv[1], sys.argv[2]
    os.makedirs(OUT, exist_ok=True)
    only = set(sys.argv[3:])
    metas = {}
    for k in ('ct', 'mr'):
        df = pd.read_csv(os.path.join(WORK, f'{k}_meta.csv'), sep=';')
        df.columns = [c.strip('\ufeff') for c in df.columns]
        metas[k] = {r['image_id']: clean(r) for r in df.to_dict('records')}
    idx = {'ct': [], 'mr': [], 'xr': []}
    old = json.load(open(f'{OUT}/cases.json')) if os.path.exists(f'{OUT}/cases.json') else None
    for k, cases, fn in (('ct', CT_CASES, build_ct), ('mr', MR_CASES, build_mr)):
        for cfg in cases:
            if only and cfg['id'] not in only and old:
                prev = next((x for x in old[k] if x['id'] == cfg['id']), None)
                if prev:
                    idx[k].append(prev)
                    if cfg.get('xr'):
                        idx['xr'].append(next(x for x in old['xr'] if x['id'] == cfg['id']))
                    continue
            J, b = fn(OUT, os.path.join(WORK, f'{k}_{cfg["id"]}'), cfg, metas[k][cfg['id']])
            idx[k].append(summary(J, b))
            if cfg.get('xr'):
                s = summary(J, sum(os.path.getsize(f'{OUT}/xr_{cfg["id"]}_{v}{e}') for v in ('ap', 'lat') for e in ('.png', '.lab.bin.gz')))
                idx['xr'].append(s)
    json.dump(idx, open(f'{OUT}/cases.json', 'w'), indent=1)
