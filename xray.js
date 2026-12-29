// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Chest X-ray: two normal radiographs (Mikael Häggström, Wikimedia Commons, CC0) with names, borders and short texts written for this atlas.
   Places are in percent of the picture. a: [x, y]; l: a border that is drawn as a line. Only what can be told with certainty on these two films is named. */
import * as THREE from 'three';
import { t } from './i18n.js?v=ui121';
const A = '#ff7a6b', V = '#7fa8ff', H = '#ffb35c', L = '#7fe0d0', B = '#f4e2b0', D = '#9fe07a', G = '#d9a8ff';
const X = {
  pa: { key: 'xr_pa', f: 'cxr-pa', w: 1929, h: 2207, note: 'Normal chest, posteroanterior view, a woman standing. The film is read as if she faced you: Dx = her right, Sin = her left.', parts: {
    trachea: ['Trachea', L, [48.3, 15.4], 'Dark band of air in the midline. A shift to one side means that something pushes or pulls it.'],
    clavR: ['Right clavicle', B, [23, 17]], clavL: ['Left clavicle', B, [77, 16.4], 'If the inner ends of both clavicles lie equally far from the spinous processes, the chest is not turned.'],
    corR: ['Right coracoid process', B, [7, 17.6], 'Seen end-on as a rounded shadow below the clavicle.'], scap: ['Superior angle of the right scapula', B, [22.7, 12.2], 'The scapulae are turned outwards for the film, so that they do not cover the lungs.'],
    spin: ['Spinous process', B, [48.5, 12.6], 'Drop-shaped shadow in the midline.'], ped: ['Pedicle of a thoracic vertebra', B, [45.9, 37], 'Rounded ring at each side of the vertebral body. A missing one suggests destruction by a metastasis.'], disc: ['Intervertebral disc space', B, [49.2, 50.6]],
    ribP: ['Posterior part of a rib', B, [20, 34.6], 'The hind parts run nearly level and are easier to see; count the ribs on them.'], ribA: ['Anterior part of a rib', B, [77.4, 28.4], 'The front parts slope down towards the sternum and fade where the costal cartilage begins.'], ics: ['Intercostal space', L, [20, 39]],
    apR: ['Apex of the right lung', L, [34, 15.5]], apL: ['Apex of the left lung', L, [65, 15], 'Rises above the clavicle. A tumour can hide here behind the bones.'],
    svc: ['Superior vena cava', V, [40.4, 47], 'Forms the upper part of the right border of the mediastinum.', [[40.1, 37], [40.2, 42], [40.5, 47], [40.5, 51], [40.1, 54]]],
    ra: ['Right atrium', H, [34.5, 67], 'Forms the right border of the heart. The right ventricle lies in front and forms no border on this view.', [[40, 54.5], [37.5, 58], [35.4, 61.5], [34.5, 66], [34.4, 71], [34.8, 78.5]]],
    knob: ['Arch of the aorta (aortic knob)', A, [58.6, 35.4], 'Uppermost bulge of the left border. It grows with age and high blood pressure.', [[54, 32.4], [56.5, 33.2], [58.6, 35.2], [59.1, 37.2], [58.7, 39]]],
    apw: ['Aortopulmonary window', L, [59, 40.2], 'Notch between the arch and the left pulmonary artery. Enlarged lymph nodes fill it. The left recurrent laryngeal nerve passes here.'],
    pt: ['Pulmonary trunk', V, [61.1, 44.4], 'Second part of the left border.', [[58.7, 40.3], [60.3, 42.5], [61.4, 45], [62.2, 47.5]]],
    laa: ['Left auricle', H, [63.7, 51.2], 'Short, nearly straight part of the border. It bulges when the left atrium is enlarged.', [[62.2, 47.5], [63.5, 51], [65.2, 54.5]]],
    lv: ['Left ventricle', H, [72.9, 69], 'Forms most of the left border, down to the apex.', [[65.2, 54.5], [69.5, 61], [72, 66], [73.8, 72], [74.6, 78], [75.2, 81.8]]],
    dao: ['Descending thoracic aorta (left border)', A, [57, 60], 'Fine line seen through the heart. It is lost when the left lower lobe behind it is consolidated.', [[58.6, 41], [57.4, 46], [57, 55], [56.8, 66], [56.4, 78]]],
    hilR: ['Right pulmonary artery (interlobar part)', V, [35.8, 49.3], 'Chief shadow of the right hilum. The right hilum stands a little lower than the left.'], hilL: ['Left pulmonary artery', V, [64.6, 42.8], 'It arches over the left main bronchus, so the left hilum is higher.'],
    vend: ['Vessel seen end-on', V, [69.3, 39.7], 'A solid white dot, beside a bronchus of about the same width.'], bend: ['Bronchus seen end-on', L, [67.7, 42.2], 'A small ring with air inside.'], lmk: ['Lower lobe vessels', V, [29.5, 66], 'Standing up, more blood flows to the bases, so the lower vessels are wider than the upper ones.'],
    brst: ['Shadow of the right breast', G, [14, 70.5], 'The breast makes the base of the lung look whiter; its lower border ends the shadow.'],
    domR: ['Right dome of the diaphragm', D, [24, 80.6], 'Usually higher than the left, because of the liver.', [[13.5, 84.5], [17, 82.8], [22, 81], [27, 79.7], [32, 79.1], [36.5, 79.2]]],
    domL: ['Left dome of the diaphragm', D, [80, 82.4], 'Thin line between the lung and the gas below it.', [[67, 83.6], [72, 82.3], [77, 82.1], [83, 83], [87, 85], [90, 88.5], [92.5, 92]]],
    cpR: ['Right costophrenic angle', L, [9.2, 92], 'Sharp and dark. It becomes blunt when about 200 to 300 ml of fluid lie in the pleura.'], cpL: ['Left costophrenic angle', L, [93, 93.4]], car: ['Right cardiophrenic angle', L, [36, 78]],
    liv: ['Liver', G, [22, 91], 'Even white shadow under the right dome. Dark gas between the two means free air: a perforated bowel.'], gas: ['Gas in the stomach', G, [69, 92], 'Fundic gas bubble under the left dome. The smaller gas shadow beside it may belong to the stomach or to the left colic flexure.'] } },
  lat: { key: 'xr_lat', f: 'cxr-lat', w: 1769, h: 2453, note: 'Normal chest, lateral view. Front to the left; the arms are raised.', parts: {
    arm: ['Raised arm', B, [5, 22.5]], stern: ['Body of the sternum', B, [15.6, 50]], rss: ['Retrosternal space', L, [22, 45], 'Dark lung between the sternum and the great vessels. It is filled by a thymic tumour, a goitre, lymph nodes or a large right ventricle.'],
    trachea: ['Trachea', L, [43.3, 33], 'Slants down and backwards.', [[41.3, 29], [42, 33], [43.6, 37], [44.8, 37.4], [45.7, 35.5], [46, 31]]],
    lub: ['Left upper lobe bronchus', L, [49.4, 44], 'Round dark spot: the bronchus is seen end-on. The left pulmonary artery passes above and behind it.'], bi: ['Posterior wall of the bronchus intermedius', L, [50.4, 41], 'Thin white line with air on both sides. It thickens early in oedema or with a tumour.', [[49.3, 36.5], [49.8, 39], [50.8, 42], [51.6, 44.6]]],
    rpa: ['Right pulmonary artery', V, [44.6, 46.5], 'Oval shadow in front of the bronchi.'], arch: ['Arch of the aorta', A, [58, 33], 'Its upper and hind border.', [[54.5, 31], [57.5, 32.6], [60, 35.3], [61.5, 39], [62, 43]]],
    scap: ['Border of a scapula', B, [65.5, 35.5]], rv: ['Right ventricle', H, [23, 63], 'Front of the heart; it touches the lower third of the sternum.'], la: ['Left atrium', H, [44.6, 58], 'Upper part of the hind border. When enlarged it pushes the oesophagus and the left bronchus backwards.'],
    lv: ['Left ventricle', H, [42, 66.5], 'Lower part of the hind border.', [[45.6, 58.5], [44, 61.5], [42.3, 65.5], [41.3, 70], [41, 73.5]]], rcs: ['Retrocardiac space', L, [48.5, 68], 'Dark lung behind the heart. Going down, the vertebrae should look darker and darker; if not, look for disease of a lower lobe.'],
    obl: ['Oblique fissure', L, [57, 50.8], 'Parts the lower lobe, behind and below, from the lobes in front.', [[46, 56.5], [52, 53.3], [58, 50.3], [63, 47.8]]],
    vb: ['Body of a thoracic vertebra', B, [68, 57.6]], ivd: ['Intervertebral disc space', B, [67, 54.2]], ivf: ['Intervertebral foramen', B, [74.4, 58.4]], rib: ['Posterior part of the ribs', B, [88, 60]],
    domR: ['Right dome of the diaphragm', D, [23.6, 76], 'Can be followed to the front wall of the chest.', [[15.5, 79], [20, 77.3], [24, 75.8], [28, 74.8]]], domL: ['Left dome of the diaphragm', D, [45, 74.3], 'Has the stomach gas under it. Its front part is lost where the heart lies on it.', [[37, 75.2], [44, 74.2], [50, 75], [55, 76.7], [60, 79.3], [64, 83], [67, 88], [69.3, 92.5]]],
    gas: ['Gas in the stomach', G, [48, 76.8]], cp: ['Posterior costophrenic angle', L, [68.6, 88.5], 'Lowest part of the pleura: 50 to 75 ml of fluid can already be seen here, before the angle on the front view is lost.'] } },
};
const cache = {};
async function load(id) {
  const q = X[id], S = 10, W = S * q.w / q.h, P = (x, y, z = 0.02) => new THREE.Vector3((x / 100 - 0.5) * W, (0.5 - y / 100) * S, z), root = new THREE.Group(), lines = {}, dots = {}, parts = [];
  const tx = await new THREE.TextureLoader().loadAsync(`data-les/img/${q.f}.webp?v=x1`); tx.colorSpace = THREE.SRGBColorSpace; tx.anisotropy = 8; const film = new THREE.Mesh(new THREE.PlaneGeometry(W, S), new THREE.MeshBasicMaterial({ map: tx, toneMapped: false })); root.add(film);
  for (const k in q.parts) {
    const [n, c, a, d, l] = q.parts[k]; parts.push({ id: k, n, c, d, at: P(...a, 0.05).toArray() });
    if (l) { const m = new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(l.map((p) => P(...p))), 60, 0.022, 6), new THREE.MeshBasicMaterial({ color: c, toneMapped: false, transparent: true, opacity: 0.75 })); m.raycast = () => {}; lines[k] = m; root.add(m); }
    const r = new THREE.Mesh(new THREE.RingGeometry(0.11, 0.15, 32), new THREE.MeshBasicMaterial({ color: c, toneMapped: false })); r.position.copy(P(...a, 0.03)); r.raycast = () => {}; r.visible = false; dots[k] = r; root.add(r);
  }
  let gone = new Set(); const seg = (x, y, a, b) => { const dx = b[0] - a[0], dy = b[1] - a[1], u = Math.max(0, Math.min(1, ((x - a[0]) * dx + (y - a[1]) * dy) / (dx * dx + dy * dy || 1))); return Math.hypot(x - a[0] - u * dx, y - a[1] - u * dy); };
  const hit = (k) => { const x = k.uv.x * 100 * q.w / q.h, y = (1 - k.uv.y) * 100, s = q.w / q.h; let b = null, e = 3.4; for (const i in q.parts) { if (gone.has(i)) continue; const [, , a, , l] = q.parts[i], sc = (p) => [p[0] * s, p[1]], A2 = sc(a); let d = Math.hypot(x - A2[0], y - A2[1]); if (l) for (let j = 1; j < l.length; j++) d = Math.min(d, seg(x, y, sc(l[j - 1]), sc(l[j])) + 0.5); if (d < e) { e = d; b = i; } } return b; };
  return { title: '', note: q.note, root, parts, flat: W, views: { v_front: [0, 0, 18.4, 0, 0, 0] }, credit: 'Radiographs: Mikael Häggström, M.D., Wikimedia Commons, CC0. Names, borders and texts: this atlas.', hit,
    paint: (lit, off) => { gone = off; for (const k in q.parts) { const on = lit.has(k); if (lines[k]) { lines[k].visible = !off.has(k) && (on || !document.querySelector('#stView.hush')); lines[k].material.opacity = on ? 1 : 0.62; } dots[k].visible = on && !off.has(k); } } };
}
export const menu = () => ({ key: 'xray', title: () => t('xr_title'), items: Object.keys(X).map((id) => ({ id, label: () => t(X[id].key), hash: `xray=${id}`, load: async () => cache[id] ||= await load(id) })) });
export const FILMS = X;
