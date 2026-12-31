// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Movements: the bones turn about their joints and the muscles bend with them. Every vertex carries the share that each joint has in it
   (from its distance to the bones on both sides of the joint); the turning itself is done on the graphics card. */
import * as THREE from 'three';
import { t, dn, tb } from './i18n.js?v=ui135';
let C, on = false, cur = null, side = 'r', k = 0, play = true, last = 0, phase = 0, U = null, el = null, NERVE = null, only = null, run = 0, hot = null, view = new Set();
const $ = (s) => document.querySelector(s), D2R = Math.PI / 180, X = [1, 0, 0], Y = [0, 1, 0], Z = [0, 0, 1], neg = (a) => a.map((v) => -v);
const h = (tag, a = {}, ...kids) => { const e = document.createElement(tag); for (const q in a) if (q === 'cls') e.className = a[q]; else if (q.startsWith('on')) e[q] = a[q]; else e.setAttribute(q, a[q]); e.append(...kids); return e; };
// joints of the right side (male body, metres). Order inside a limb: from the trunk outwards. The left side is the mirror image.
const J = { sc: [-0.020, 1.392, 0.038], ac: [-0.145, 1.426, -0.034], gh: [-0.158, 1.392, -0.022], el: [-0.208, 1.123, -0.029], pr: [-0.2285, 1.106, -0.0255], wr: [-0.256, 0.882, 0.018],
  hip: [-0.082, 0.888, -0.020], kn: [-0.073, 0.466, -0.024], an: [-0.073, 0.074, -0.030], st: [-0.076, 0.050, -0.030], jaw: [0, 1.576, -0.002], eye: [-0.0305, 1.596, 0.0515] };
const LIMB = { arm: ['sc', 'ac', 'gh', 'el', 'pr', 'wr'], leg: ['hip', 'kn', 'an', 'st'], jaw: ['jaw'], eye: ['eye'] };
const HAND = /sesamoid bones? of (left |right )?hand|scaphoid|lunate|triquetr|pisiform bone|pisiform|trapezi|trapezoid|capitate|hamate|metacarpal|phalanx.*(finger|thumb)|bone of .*(hand|thumb)/i, FOOT = /sesamoid bones? of (left |right )?foot|calcaneus|navicular|cuboid|cuneiform|metatarsal|phalanx.*toe|bone of .*foot/i;
// bone -> how many joints of its limb move it
const BONES = { arm: [[/clavicle/i, 1], [/scapula/i, 2], [/humerus/i, 3], [/\bulna\b/i, 4], [/radius/i, 5], [HAND, 6]], leg: [[/femur/i, 1], [/patella/i, 1.62], [/tibia|fibula/i, 2], [/talus/i, 3], [FOOT, 4]] };
const ARM = /trapezius|latissimus|rhomboid|levator scapulae|serratus anterior|pectoralis|subclavius|deltoid|supraspinatus|infraspinatus|teres|subscapularis|biceps brachii|coracobrachialis|brachialis|triceps brachii|anconeus|brachioradialis|supinator|pronator|palmaris|carpi|digitorum (superficialis|profundus)|extensor (digitorum|digiti|indicis|pollicis)|pollicis|indicis|of hand/i;
const LEG = /iliacus|psoas|glute|tensor fasciae|piriformis|obturator|gemell|quadratus femoris|sartorius|rectus femoris|vastus|pectineus|adductor (longus|brevis|magnus|minimus|hallucis)|gracilis|biceps femoris|semi(tendin|membran)|popliteus|gastrocnemius|soleus|plantaris|tibialis|hallucis|fibularis|digitorum (longus|brevis)|quadratus plantae|flexor accessorius|of foot/i;
const NOTLEG = /of hand|pollicis|extensor digitorum$/i, JAW = /temporalis|masseter|pterygoid|digastric|mylohyoid|geniohyoid/i, EYE = /(superior|inferior|medial|lateral) rectus|(superior|inferior) oblique$/i;

/* the movements. a: [joint, axis, degrees] at the end of the movement; m: chief muscles, s: helpers; r: normal range */
const wristAx = [0.99, 0.05, -0.15], palm = [0.14, 0.1, 0.985], fore = [0.012, 0.98, -0.187], subt = [0.36, 0.49, 0.79];
const G = [
  { id: 'shoulder', limb: 'arm', v: [-0.7, 0.12, 0.9], box: [[-0.5, 0.95, -0.3], [0.1, 1.68, 0.35]], l: [
    { id: 'flex', r: '180°', box: [[-0.4, 0.95, -0.3], [0.1, 2.02, 0.4]], a: [['gh', neg(X), 118], ['sc', neg(Z), 24], ['ac', neg(X), 38]], v: [-1, 0.1, 0.35], m: ['clavicular part of deltoid', 'clavicular part of pectoralis major'], s: ['coracobrachialis', 'biceps brachii', 'serratus anterior', 'trapezius'] },
    { id: 'ext', r: '50–60°', a: [['gh', X, 45], ['ac', X, 8]], v: [-1, 0.1, 0.2], m: ['spinal part of deltoid', 'latissimus dorsi'], s: ['teres major', 'long head of triceps brachii', 'sternocostal part of pectoralis major'] },
    { id: 'abd', r: '180°', a: [['gh', neg(Z), 100], ['sc', neg(Z), 24], ['ac', neg(Z), 34], ['gh2', neg(Y), 40]], box: [[-0.6, 0.95, -0.3], [0.15, 2.02, 0.3]], v: [0, 0.05, -1], m: ['supraspinatus', 'acromial part of deltoid'], s: ['serratus anterior', 'trapezius'], n: 'mo_rhythm' },
    { id: 'add', r: '0–45°', a: [['gh', neg(Z), 70, 0]], v: [0, 0.05, 1], from: 1, m: ['pectoralis major', 'latissimus dorsi'], s: ['teres major', 'coracobrachialis', 'long head of triceps brachii'] },
    { id: 'mrot', r: '70–90°', a: [['gh', Y, 65], ['el', neg(X), 90, 90]], v: [-0.55, 0.5, 0.9], m: ['subscapularis'], s: ['pectoralis major', 'latissimus dorsi', 'teres major', 'clavicular part of deltoid'] },
    { id: 'lrot', r: '80–90°', a: [['gh', neg(Y), 65], ['el', neg(X), 90, 90]], v: [-0.3, 0.45, 1], back: 1, m: ['infraspinatus', 'teres minor'], s: ['spinal part of deltoid'] }] },
  { id: 'elbow', limb: 'arm', v: [-0.9, 0.1, 0.6], box: [[-0.42, 0.72, -0.2], [-0.08, 1.48, 0.34]], l: [
    { id: 'flex', r: '145°', a: [['el', neg(X), 135]], m: ['brachialis', 'biceps brachii'], s: ['brachioradialis', 'pronator teres'] },
    { id: 'ext', r: '0°', a: [['el', neg(X), 120, 0]], from: 1, v: [-1, 0.1, -0.45], m: ['triceps brachii'], s: ['anconeus'] },
    { id: 'pron', r: '80–90°', a: [['el', neg(X), 90, 90], ['pr', fore, 150]], v: [-1, 0.45, 0.75], m: ['pronator quadratus', 'pronator teres'], s: ['flexor carpi radialis', 'palmaris longus'] },
    { id: 'sup', r: '80–90°', a: [['el', neg(X), 90, 90], ['pr', fore, 150, 0]], from: 1, v: [-1, 0.45, 0.75], m: ['supinator', 'biceps brachii'], s: ['extensor pollicis longus', 'extensor carpi radialis longus'] }] },
  { id: 'wrist', limb: 'arm', v: [-0.6, 0.05, 0.9], box: [[-0.36, 0.66, -0.1], [-0.15, 1.15, 0.16]], l: [
    { id: 'flex', r: '80°', a: [['wr', neg(wristAx), 75]], v: [-1, 0.05, 0.35], m: ['flexor carpi radialis', 'flexor carpi ulnaris'], s: ['palmaris longus', 'flexor digitorum superficialis', 'flexor digitorum profundus'] },
    { id: 'ext', r: '70°', a: [['wr', wristAx, 65]], v: [-1, 0.05, -0.35], m: ['extensor carpi radialis longus', 'extensor carpi radialis brevis', 'extensor carpi ulnaris'], s: ['extensor digitorum'] },
    { id: 'rad', r: '20°', a: [['wr', neg(palm), 20]], v: [0.1, 0.05, 1], m: ['flexor carpi radialis', 'extensor carpi radialis longus', 'extensor carpi radialis brevis'], s: ['abductor pollicis longus', 'extensor pollicis brevis'] },
    { id: 'uln', r: '30–45°', a: [['wr', palm, 35]], v: [0.1, 0.05, 1], m: ['flexor carpi ulnaris', 'extensor carpi ulnaris'], s: [] }] },
  { id: 'hip', limb: 'leg', v: [-0.8, 0.1, 0.8], box: [[-0.36, 0.28, -0.35], [0.2, 1.2, 0.42]], l: [
    { id: 'flex', r: '120–140°', a: [['hip', neg(X), 100], ['kn', X, 90]], v: [-1, 0.1, 0.4], m: ['iliacus', 'psoas major'], s: ['rectus femoris', 'sartorius', 'tensor fasciae latae', 'pectineus'] },
    { id: 'ext', r: '20–30°', a: [['hip', X, 22]], v: [-1, 0.08, -0.45], m: ['gluteus maximus'], s: ['long head of biceps femoris', 'semitendinosus', 'semimembranosus', 'adductor magnus'] },
    { id: 'abd', r: '45°', a: [['hip', neg(Z), 40]], v: [-0.35, 0.05, -1], m: ['gluteus medius', 'gluteus minimus'], s: ['tensor fasciae latae', 'gluteus maximus'] },
    { id: 'add', r: '20–30°', a: [['hip', neg(Z), 36, -8]], from: 1, v: [0, 0.05, 1], m: ['adductor longus', 'adductor brevis', 'adductor magnus'], s: ['gracilis', 'pectineus'] },
    { id: 'mrot', r: '35–45°', a: [['hip', neg(X), 90, 90], ['kn', X, 90, 90], ['hip2', Y, 35]], v: [-0.25, 0.25, 1], m: ['gluteus medius', 'gluteus minimus'], s: ['tensor fasciae latae'] },
    { id: 'lrot', r: '45–60°', a: [['hip', neg(Y), 42]], v: [-0.5, 0.05, -1], m: ['obturator internus', 'obturator externus', 'piriformis', 'gemellus', 'quadratus femoris'], s: ['gluteus maximus', 'sartorius'] }] },
  { id: 'knee', limb: 'leg', v: [-1, 0.05, 0.4], box: [[-0.26, 0.02, -0.42], [0.04, 1.02, 0.2]], l: [
    { id: 'flex', r: '140–150°', a: [['kn', X, 125]], v: [-1, 0.05, -0.35], m: ['biceps femoris', 'semitendinosus', 'semimembranosus'], s: ['gastrocnemius', 'sartorius', 'gracilis', 'popliteus'] },
    { id: 'ext', r: '0°', a: [['hip', neg(X), 80, 80], ['kn', X, 85, 0]], from: 1, v: [-1, 0.1, 0.55], m: ['rectus femoris', 'vastus lateralis', 'vastus medialis', 'vastus intermedius'], s: ['tensor fasciae latae'], tall: 1 }] },
  { id: 'ankle', limb: 'leg', v: [-1, 0.1, 0.35], box: [[-0.2, -0.06, -0.16], [0.02, 0.5, 0.2]], l: [
    { id: 'dors', r: '20°', a: [['an', neg(X), 20]], v: [-0.8, 0.1, 0.7], m: ['tibialis anterior'], s: ['extensor hallucis longus', 'extensor digitorum longus', 'fibularis tertius'] },
    { id: 'plan', r: '50°', a: [['an', X, 45]], v: [-1, 0.1, -0.4], m: ['gastrocnemius', 'soleus'], s: ['plantaris', 'tibialis posterior', 'flexor hallucis longus', 'flexor digitorum longus', 'fibularis longus'] },
    { id: 'inv', r: '30–35°', a: [['st', subt, 28]], v: [0.5, 0.1, 1], m: ['tibialis anterior', 'tibialis posterior'], s: ['flexor hallucis longus', 'flexor digitorum longus'] },
    { id: 'eve', r: '15–20°', a: [['st', neg(subt), 17]], v: [-0.7, 0.1, 0.9], m: ['fibularis longus', 'fibularis brevis'], s: ['fibularis tertius', 'extensor digitorum longus'] }] },
  { id: 'jaw', limb: 'jaw', v: [-0.9, 0.05, 0.6], box: [[-0.1, 1.46, -0.1], [0.08, 1.72, 0.12]], l: [
    { id: 'open', r: '35–50 mm', a: [['jaw', X, 24]], slide: 0.008, m: ['inferior head of lateral pterygoid'], s: ['digastric', 'geniohyoid', 'mylohyoid'], n: 'mo_jaw' },
    { id: 'close', r: '', a: [['jaw', X, 24, 0]], from: 1, slide: 0.008, m: ['masseter', 'temporalis', 'medial pterygoid'], s: ['superior head of lateral pterygoid'] }] },
  { id: 'gaze', limb: 'eye', v: [0.05, 0.75, 0.75], box: [[-0.062, 1.572, 0], [0.002, 1.622, 0.07]], l: [
    { id: 'gmed', r: '45–50°', a: [['eye', Y, 35]], v: [0, 1, 0.35], m: ['medial rectus'], s: ['superior rectus', 'inferior rectus'] },
    { id: 'glat', r: '45–50°', a: [['eye', neg(Y), 35]], v: [0, 1, 0.35], m: ['lateral rectus'], s: ['superior oblique', 'inferior oblique'] },
    { id: 'gup', r: '30–45°', a: [['eye', neg(X), 28]], v: [-1, 0.15, 0.5], m: ['superior rectus', 'inferior oblique'], s: [] },
    { id: 'gdown', r: '45–50°', a: [['eye', X, 32]], v: [-1, 0.15, 0.5], m: ['inferior rectus', 'superior oblique'], s: [] },
    { id: 'gso', r: '', a: [['eye', Y, 32, 32], ['eye2', X, 28]], v: [-0.6, 0.6, 0.8], m: ['superior oblique'], s: [], n: 'mo_so' },
    { id: 'gio', r: '', a: [['eye', Y, 32, 32], ['eye2', neg(X), 26]], v: [-0.6, 0.2, 0.9], m: ['inferior oblique'], s: [], n: 'mo_io' }] },
  { id: 'gait', limb: 'leg', both: 1, v: [-1, 0.06, 0.32], box: [[-0.4, 0, -0.55], [0.4, 1.75, 0.55]], l: [{ id: 'walk', gait: 1, r: '', m: [], s: [] }] },
  { id: 'gym', limb: 'leg', both: 1, v: [-0.9, 0.08, 0.6], box: [[-0.45, 0, -0.5], [0.45, 1.75, 0.55]], l: [
    { id: 'squat', r: '', a: [['hip', neg(X), 105], ['kn', X, 112], ['an', neg(X), 26], ['arm', neg(X), 80]], stand: 1, m: ['rectus femoris', 'vastus', 'gluteus maximus'], s: ['adductor magnus', 'semitendinosus', 'semimembranosus', 'long head of biceps femoris', 'soleus'] },
    { id: 'hinge', r: '', a: [['hip', neg(X), 82], ['kn', X, 16], ['an', neg(X), 2], ['arm', neg(X), 66]], stand: 1, m: ['gluteus maximus', 'semitendinosus', 'semimembranosus', 'long head of biceps femoris'], s: ['adductor magnus', 'gluteus medius'] },
    { id: 'calf', r: '', a: [['an', X, 38]], tip: 1, v: [-0.9, 0.06, -0.55], m: ['gastrocnemius', 'soleus'], s: ['tibialis posterior', 'flexor hallucis longus', 'fibularis longus', 'fibularis brevis'] },
    { id: 'curl', limb: 'arm', r: '', a: [['el', neg(X), 128], ['gh', neg(X), 10]], v: [-0.45, 0.1, 1], box: [[-0.42, 0.7, -0.2], [0.42, 1.62, 0.4]], m: ['biceps brachii', 'brachialis'], s: ['brachioradialis'] },
    { id: 'press', limb: 'arm', r: '', a: [['gh', neg(Z), 108, 62], ['sc', neg(Z), 24, 8], ['ac', neg(Z), 32, 12], ['gh2', neg(Y), 75, 70], ['el', neg(X), 18, 112]], v: [-0.25, 0.08, -1], box: [[-0.55, 0.85, -0.25], [0.55, 2.0, 0.3]], m: ['deltoid', 'triceps brachii'], s: ['supraspinatus', 'serratus anterior', 'trapezius'] },
    { id: 'raise', limb: 'arm', r: '', a: [['gh', neg(Z), 68], ['sc', neg(Z), 12], ['ac', neg(Z), 14]], v: [0.2, 0.08, -1], box: [[-0.8, 0.8, -0.25], [0.8, 1.7, 0.3]], m: ['acromial part of deltoid', 'supraspinatus'], s: ['trapezius', 'serratus anterior'] }] },
];
// one walking step cycle: hip, knee and ankle in degrees at tenths of the cycle, starting at heel strike; muscles that work in each part
const GA = { hip: [30, 27, 18, 8, -3, -10, -2, 14, 27, 32], kn: [4, 16, 15, 8, 5, 12, 38, 60, 46, 14], an: [0, -6, 3, 7, 10, 2, -17, -4, 1, 1] };
const GP = [[0, 0.02, 'gp1', ['tibialis anterior', 'gluteus maximus', 'semitendinosus', 'semimembranosus', 'biceps femoris']], [0.02, 0.12, 'gp2', ['vastus', 'gluteus maximus', 'gluteus medius', 'gluteus minimus', 'tibialis anterior']], [0.12, 0.31, 'gp3', ['soleus', 'gastrocnemius', 'gluteus medius', 'gluteus minimus']], [0.31, 0.5, 'gp4', ['gastrocnemius', 'soleus', 'tibialis posterior', 'fibularis longus']], [0.5, 0.62, 'gp5', ['gastrocnemius', 'soleus', 'iliacus', 'psoas major', 'adductor longus']], [0.62, 0.75, 'gp6', ['iliacus', 'psoas major', 'rectus femoris', 'tibialis anterior', 'short head of biceps femoris']], [0.75, 0.87, 'gp7', ['tibialis anterior', 'iliacus', 'psoas major']], [0.87, 1.01, 'gp8', ['semitendinosus', 'semimembranosus', 'biceps femoris', 'vastus', 'tibialis anterior']]];
const curve = (P, x) => { const n = P.length, u = ((x % 1) + 1) % 1 * n, i = Math.floor(u), f = u - i, p = (q) => P[(i + q + n) % n]; return p(0) + 0.5 * f * (p(1) - p(-1) + f * (2 * p(-1) - 5 * p(0) + 4 * p(1) - p(2) + f * (3 * (p(0) - p(1)) + p(2) - p(-1)))); };

/* ------------------------------------------------------------------ shader: up to six joints in a row, the outermost first */
const SETS = {}, setOf = (limb, sd) => (SETS[limb + sd] ||= { uC: { value: Array.from({ length: 6 }, () => new THREE.Vector3()) }, uA: { value: Array.from({ length: 6 }, () => new THREE.Vector4(1, 0, 0, 0)) }, uS: { value: new THREE.Vector3() } });
const PICK = { value: 0 }, MID = { value: new THREE.Vector3() }, mats = new Map();
const VERT = `attribute vec3 mwA; attribute vec3 mwB; uniform vec3 uC[6]; uniform vec4 uA[6]; uniform vec3 uS;
vec3 rot(vec3 v, vec3 a, float t){ float c = cos(t), s = sin(t); return v * c + cross(a, v) * s + a * dot(a, v) * (1. - c); }`;
function material(col, limb, sd, look) {
  const key = [col, limb, sd, look].join('|'); if (mats.has(key)) return mats.get(key);
  const m = new THREE.MeshStandardMaterial({ color: col, roughness: look === 'bone' ? 0.62 : 0.4, metalness: 0, ...(look === 'glass' ? { transparent: true, opacity: 0.16, depthWrite: false } : {}) }), S = limb && setOf(limb, sd);
  m.onBeforeCompile = (s) => {
    s.uniforms.uPick = PICK; s.uniforms.uMid = MID; s.fragmentShader = s.fragmentShader.replace('void main() {', 'uniform float uPick; uniform vec3 uMid;\nvoid main() {').replace('#include <dithering_fragment>', '#include <dithering_fragment>\n if (uPick > .5) gl_FragColor = vec4(uMid, 1.);');
    if (!S) return; Object.assign(s.uniforms, S); s.vertexShader = s.vertexShader.replace('void main() {', VERT + '\nvoid main() {')
      .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>\n vec3 mp = position; float W[6]; W[0]=mwA.x;W[1]=mwA.y;W[2]=mwA.z;W[3]=mwB.x;W[4]=mwB.y;W[5]=mwB.z;
      for (int i = 5; i >= 0; i--) { float a = uA[i].w * W[i]; if (a != 0.) { mp = uC[i] + rot(mp - uC[i], uA[i].xyz, a); objectNormal = rot(objectNormal, uA[i].xyz, a); } } mp += uS * W[0];`)
      .replace('#include <begin_vertex>', 'vec3 transformed = mp;');
  }; m.customProgramCacheKey = () => 'mot' + (S ? 1 : 0); mats.set(key, m); return m;
}

/* ------------------------------------------------------------------ which joints move which vertex */
const info = new Map();                                                    // id -> { limb, sd, bone }
const mid = (p) => (p.b[0] + p.b[3]) / 2, sideOf = (p) => /\bleft\b/i.test(p.n) ? 'l' : /\bright\b/i.test(p.n) ? 'r' : mid(p) > 0 ? 'l' : 'r';
function sortOut() {
  if (info.size) return;
  for (const p of C.parts()) {
    const n = p.n;
    if (p.s === 'skeletal' || p.s === 'skeletal_d') { let f = null; for (const l in BONES) for (const [re, q] of BONES[l]) if (!f && re.test(n) && !(l === 'leg' && /finger|thumb|hand/i.test(n)) && !(l === 'arm' && /toe|foot/i.test(n))) f = { limb: l, q }; if (/mandible|^(left|right) lower .*tooth/i.test(n)) f = { limb: 'jaw', q: 1 }; info.set(p.id, f ? { limb: f.limb, sd: f.limb === 'jaw' ? '' : sideOf(p), bone: f.q } : { bone: 0 }); }
    else if (/^muscular/.test(p.s)) { if (/bursa|papillary/i.test(n)) continue; const l = JAW.test(n) ? 'jaw' : EYE.test(n) ? 'eye' : ARM.test(n) && p.b[1] > 0.45 && !/hallucis|of (left |right )?foot|longus$.*toe/i.test(n) && !/flexor digitorum brevis|digitorum longus/i.test(n) ? 'arm' : (p.b[4] < 0.2 || (LEG.test(n) && !NOTLEG.test(n))) && !/of (left |right )?hand/i.test(n) ? 'leg' : ''; if (l) info.set(p.id, { limb: l, sd: l === 'jaw' ? '' : sideOf(p) }); }
    else if (p.s === 'sensory' && /cornea|sclera|iris|lens|retina|choroid|pupil|vitreous|ciliary|optic nerve|aqueous/i.test(n) || (p.s === 'nervous' && /optic nerve$/i.test(n))) info.set(p.id, { limb: 'eye', sd: sideOf(p), globe: 1 });
  }
}
function field(ids, lo, n, hh) {                                             // distance to the bones on a coarse grid
  const P = []; for (const id of ids) { const m = C.mesh(id); if (!m) continue; const a = m.geometry.attributes.position, st = Math.max(1, Math.floor(a.count / 420)); for (let i = 0; i < a.count; i += st) P.push(a.getX(i), a.getY(i), a.getZ(i)); }
  const F = new Float32Array(n[0] * n[1] * n[2]).fill(1), L = P.length; let o = 0; if (!L) return F;
  for (let z = 0; z < n[2]; z++) for (let y = 0; y < n[1]; y++) for (let x = 0; x < n[0]; x++, o++) { const a = lo[0] + x * hh, b = lo[1] + y * hh, c = lo[2] + z * hh; let d = 1; for (let i = 0; i < L; i += 3) { const u = P[i] - a, v = P[i + 1] - b, w = P[i + 2] - c, e = u * u + v * v + w * w; if (e < d) d = e; } F[o] = Math.sqrt(d); }
  return F;
}
function weigh(limb, sd) {
  const list = [...info].filter(([id, f]) => f.limb === limb && f.sd === sd && C.mesh(id) && !C.mesh(id).geometry.attributes.mwA); if (!list.length) return;
  const put = (id, fn) => { const g = C.mesh(id).geometry, a = g.attributes.position, A = new Uint8Array(a.count * 3), B = new Uint8Array(a.count * 3), w = new Float32Array(6); for (let i = 0; i < a.count; i++) { w.fill(0); fn(a.getX(i), a.getY(i), a.getZ(i), w); for (let j = 0; j < 3; j++) { A[i * 3 + j] = Math.round(255 * w[j]); B[i * 3 + j] = Math.round(255 * w[j + 3]); } } g.setAttribute('mwA', new THREE.BufferAttribute(A, 3, true)); g.setAttribute('mwB', new THREE.BufferAttribute(B, 3, true)); };
  for (const [id, f] of list) if (f.bone) put(id, (x, y, z, w) => { for (let j = 0; j < 6; j++) w[j] = Math.max(0, Math.min(1, f.bone - j)); });
  const soft = list.filter(([, f]) => !f.bone); if (!soft.length) return;
  if (limb === 'eye') { const c = J.eye, cx = sd === 'l' ? -c[0] : c[0]; for (const [id, f] of soft) put(id, (x, y, z, w) => { const r = Math.hypot(x - cx, y - c[1], z - c[2]), u = Math.max(0, Math.min(1, (0.030 - r) / 0.0165)); w[0] = f.globe && z > c[2] - 0.009 ? 1 : u * u * (3 - 2 * u); }); return; }
  const box = new THREE.Box3(); for (const [id] of soft) box.union(C.partBox(C.part(id))); const hh = limb === 'jaw' ? 0.004 : 0.0085, lo = box.min.clone().subScalar(hh).toArray(), n = box.max.clone().sub(box.min).toArray().map((v) => Math.ceil(v / hh) + 4);
  const seg = limb === 'jaw' ? [[], []] : Array.from({ length: LIMB[limb].length + 1 }, () => []);
  for (const [id, f] of info) if (f.bone !== undefined && C.mesh(id)) { const p = C.part(id); if (f.limb === limb && f.sd === sd) seg[Math.min(seg.length - 1, Math.floor(f.bone))].push(id); else if (!f.limb && (limb === 'jaw' ? /temporal|sphenoid|maxilla|zygoma|parietal|frontal|occipital|hyoid/i.test(p.n) : limb === 'arm' ? /rib|costal|vertebra|atlas|axis|sternum|manubrium|sacrum|hip bone|occipital/i.test(p.n) : /hip bone|sacrum|lumbar vertebra|twelfth thoracic/i.test(p.n))) seg[0].push(id); else if (!f.limb && 0) seg[0].push(id); }
  if (limb === 'jaw') for (const [id, f] of info) if (/hyoid bone/i.test(C.part(id).n) && C.mesh(id)) seg[0].push(id);
  if (limb === 'arm') for (const p of C.parts()) if (p.s === 'skeletal' && /hip bone/i.test(p.n)) seg[0].push(p.id);
  const F = seg.map((s) => field(s, lo, n, hh)), N = seg.length, d = new Float32Array(N);
  for (const [id] of soft) { const free = limb === 'arm' && !/trapezius|latissimus|rhomboid|levator scapulae|serratus|pectoralis|subclavius/i.test(C.part(id).n); put(id, (x, y, z, w) => {
    const u = (x - lo[0]) / hh, v = (y - lo[1]) / hh, s = (z - lo[2]) / hh, i = Math.max(0, Math.min(n[0] - 2, u | 0)), j = Math.max(0, Math.min(n[1] - 2, v | 0)), q = Math.max(0, Math.min(n[2] - 2, s | 0)), a = u - i, b = v - j, c = s - q, o = i + n[0] * (j + n[1] * q), ox = 1, oy = n[0], oz = n[0] * n[1];
    for (let e = 0; e < N; e++) { const f = F[e]; d[e] = (1 - c) * ((1 - b) * ((1 - a) * f[o] + a * f[o + ox]) + b * ((1 - a) * f[o + oy] + a * f[o + oy + ox])) + c * ((1 - b) * ((1 - a) * f[o + oz] + a * f[o + oz + ox]) + b * ((1 - a) * f[o + oz + oy] + a * f[o + oz + oy + ox])); }
    if (free) d[0] = 9;
    for (let e = 0; e < N - 1; e++) { let P = 9, D = 9; if (limb === 'arm' && e === 4) { P = Math.min(d[4]); D = Math.min(d[5], d[6]); } else { for (let g = 0; g <= e; g++) P = Math.min(P, d[g]); for (let g = e + 1; g < N; g++) D = Math.min(D, d[g]); } P = P * P * P; D = D * D * D; w[e] = P / (P + D + 1e-12); }
    for (let e = 1; e < N - 1; e++) w[e] = Math.min(w[e], w[e - 1]);
  }); }
}

/* ------------------------------------------------------------------ pose */
const mirror = (a) => [a[0], -a[1], -a[2]], q0 = new THREE.Quaternion(), q1 = new THREE.Quaternion(), v3 = new THREE.Vector3();
function setPose(A, limb, sd, slide = 0) {                                  // A: { joint: [[axis, degrees], …] }
  const S = setOf(limb, sd); LIMB[limb].forEach((j, i) => {
    const c = J[j]; S.uC.value[i].set(sd === 'l' ? -c[0] : c[0], c[1], c[2]); q0.identity(); for (const [ax, deg] of A[j] || []) { const a = sd === 'l' ? mirror(ax) : ax; q1.setFromAxisAngle(v3.set(...a).normalize(), deg * D2R); q0.multiply(q1); }
    if (q0.w < 0) q0.set(-q0.x, -q0.y, -q0.z, -q0.w); const an = 2 * Math.acos(Math.min(1, q0.w)), s = Math.sqrt(Math.max(1e-12, 1 - q0.w * q0.w)); S.uA.value[i].set(...(an < 1e-5 ? [1, 0, 0, 0] : [q0.x / s, q0.y / s, q0.z / s, an]));
  }); S.uS.value.set(0, -slide * 0.4, slide);
}
function follow(p, limb, sd, upto = 9) { const S = setOf(limb, sd), v = new THREE.Vector3(...p); if (sd === 'l') v.x = -v.x; for (let i = Math.min(LIMB[limb].length, upto) - 1; i >= 0; i--) { const a = S.uA.value[i]; if (a.w) v.sub(S.uC.value[i]).applyAxisAngle(v3.set(a.x, a.y, a.z), a.w).add(S.uC.value[i]); } return v; }
const HEEL = [-0.078, 0.012, -0.07], TOE = [-0.09, 0.012, 0.125], BALL = [-0.085, 0.012, 0.085];
function pose() {
  const M = cur.m, root = C.body, S = cur.g.both ? ['r', 'l'] : [side]; let rx = 0, dy = 0, dz = 0;
  if (M.gait) {
    for (const s of ['r', 'l']) { const x = phase + (s === 'l' ? 0.5 : 0); setPose({ hip: [[neg(X), curve(GA.hip, x)]], kn: [[X, curve(GA.kn, x)]], an: [[neg(X), curve(GA.an, x)]] }, 'leg', s); setPose({ gh: [[neg(X), -curve(GA.hip, x) * 0.7 + 6]], el: [[neg(X), 18 - curve(GA.hip, x) * 0.25]] }, 'arm', s); }
    let low = 1; for (const s of ['r', 'l']) for (const q of [HEEL, TOE]) low = Math.min(low, follow(q, 'leg', s).y); dy = 0.012 - low;
  } else {
    const A = {}, e = k; let armDeg = null; for (const [j, ax, to, fr = 0] of M.a) { const deg = fr + (to - fr) * e; if (j === 'arm') armDeg = [ax, deg]; else (A[j.replace('2', '')] ||= []).push([ax, deg]); }
    const limb = M.limb || cur.g.limb; for (const s of S) setPose(A, limb, limb === 'jaw' ? '' : s, (M.slide || 0) * e);
    if (cur.g.both && limb === 'leg') { for (const s of S) setPose(armDeg ? { gh: [armDeg] } : {}, 'arm', s); }
    if (M.stand) { rx = (M.a[0][2] - M.a[1][2] + M.a[2][2]) * e * D2R; } else if (M.tip) rx = 0;
    if (M.stand || M.tip) { const q = M.tip ? BALL : HEEL, w = follow(q, 'leg', 'r').applyAxisAngle(v3.set(1, 0, 0), rx); if (M.tip) { dy = q[1] - w.y; dz = q[2] - w.z; } else { dy = q[1] - w.y; dz = q[2] - w.z; } }
  }
  root.matrixAutoUpdate = true; root.rotation.set(rx, 0, 0); root.position.set(0, dy, dz); root.updateMatrixWorld(true); C.markDirty();
}

/* ------------------------------------------------------------------ colours, what is on show */
const has = (list, n) => list.some((q) => n.includes(q)), low = (p) => p.n.toLowerCase().replace(/\b(left|right)\b ?/g, '').trim();
const working = () => cur.m.gait ? gaitAt(phase) : null, gaitAt = (x) => GP.find((g) => x >= g[0] && x < g[1]) || GP[0];
export const active = () => on;
const limbNow = () => cur.m.limb || cur.g.limb;
export function shows(p) {
  const f = info.get(p.id); if (!f) return false; const L = limbNow();
  if (f.bone !== undefined) return /alar cartilage/i.test(p.n) ? false : L === 'eye' ? !f.limb && /frontal|maxilla|zygomatic|ethmoid|sphenoid|lacrimal bone|nasal bone|palatine/i.test(p.n) : L !== 'jaw' || p.b[1] > 1.2;
  if (f.limb !== L) return false; if (cur.g.both || L === 'jaw') return true; return f.sd === side;
}
export function look(m, p) {
  const f = info.get(p.id) || {}, L = limbNow(), n = low(p); let c = '#8d5a55', lk = 'soft', l = f.limb, sd = f.sd;
  if (!m.geometry.attributes.mwA) l = null;
  if (f.bone !== undefined) { c = '#d6cab0'; lk = L === 'eye' ? 'glass' : 'bone'; if (L === 'jaw' && /tooth/i.test(p.n)) c = '#f3efe4'; }
  else if (f.globe) { c = /cornea/i.test(p.n) ? '#bfe0ee' : /iris/i.test(p.n) ? '#4f7fa8' : /nerve/i.test(p.n) ? '#f0d878' : '#f1ede2'; }
  else {
    const g = working(), act = g ? (sd === 'r' ? g : gaitAt((phase + 0.5) % 1))[3] : null, chief = g ? has(act, n) : has(cur.m.m, n), help = !g && has(cur.m.s, n); c = chief ? '#e2382c' : help ? '#f2a03a' : '#a77f78';
    if (only) { const q = n.includes(only); c = q ? '#ffd23f' : '#a77f78'; if (!q) lk = 'glass'; } else if (!chief && !help) lk = cur.g.both ? 'soft' : 'glass';
  }
  if (p.id === hot && lk !== 'glass') c = '#' + new THREE.Color(c).lerp(new THREE.Color('#ffffff'), 0.35).getHexString();
  return material(c, l, sd, lk);
}

/* ------------------------------------------------------------------ panel */
const LAY = { arm: ['skeletal', 'muscular', 'muscular_z'], leg: ['skeletal', 'muscular', 'muscular_z'], jaw: ['skeletal', 'skeletal_d', 'muscular', 'muscular_z'], eye: ['skeletal', 'muscular', 'sensory'] };
export function init(ctx) { C = ctx; }
function build() {
  U = {}; U.g = h('div', { cls: 'moG' }); U.l = h('div', { cls: 'moL' }); U.play = h('button', { type: 'button', cls: 'moP', onclick: () => { play = !play; ui(); } }); U.pos = h('input', { type: 'range', min: 0, max: 1000, 'aria-label': t('mo_pos'), oninput: () => { play = false; const v = +U.pos.value / 1000; if (cur.m.gait) phase = v * 0.9999; else k = cur.m.from ? 1 - v : v; tickMarks(); pose(); ui(); } });
  U.spd = h('select', { cls: 'moV', 'aria-label': t('fl_speed'), title: t('fl_speed'), onchange: () => { speed = +U.spd.value; } }, ...[0.25, 0.5, 1, 1.5, 2].map((v) => h('option', { value: v }, `${v}×`))); U.spd.value = String(speed);
  U.side = h('button', { type: 'button', cls: 'moS', onclick: () => { side = side === 'r' ? 'l' : 'r'; open(cur.g.id, cur.m.id); } }); U.deg = h('b', { cls: 'moD', dir: 'ltr' }); U.card = h('aside', { id: 'moCard' });
  el = h('section', { id: 'moBar' }, h('header', {}, h('b', {}, t('mo_title')), U.g, h('button', { type: 'button', cls: 'moX', 'aria-label': t('close'), onclick: () => close() }, '×')), U.l, h('footer', {}, U.play, U.pos, U.deg, U.spd, U.side)); document.body.append(el, U.card);
}
function ui() {
  U.g.replaceChildren(...G.map((g) => h('button', { type: 'button', cls: g === cur.g ? 'on' : '', onclick: () => open(g.id) }, gname(g)))); U.l.hidden = cur.g.l.length < 2; U.l.replaceChildren(...cur.g.l.map((m) => h('button', { type: 'button', cls: m === cur.m ? 'on' : '', onclick: () => open(cur.g.id, m.id) }, t('mv_' + m.id))));
  U.play.textContent = play ? '❚❚' : '▶'; U.play.title = t(play ? 'mo_pause' : 'mo_play'); U.side.hidden = !!cur.g.both || limbNow() === 'jaw'; U.side.textContent = t(side === 'r' ? 'right_side' : 'left_side');
}
const gname = (g) => t(g.id === 'jaw' ? 'mo_jaw_' : 'mo_' + g.id), cap = (s) => s.charAt(0).toUpperCase() + s.slice(1);
function nerveOf(n) { const q = NERVE?.[n] || NERVE?.[n.replace(/^.*? (?:head|part|belly) of (lateral |medial )?/, '$1')] || (n === 'vastus' && NERVE?.['vastus lateralis']) || (n === 'gemellus' && NERVE?.['gemellus superior']); return q ? tb(q[2]) : ''; }
function cardUI() {
  const M = cur.m, g = working(), row = (n, c) => h('li', {}, h('button', { type: 'button', cls: only === n ? 'on' : '', onclick: () => { only = only === n ? null : n; cardUI(); C.refresh(); } }, h('i', { style: `background:${c}` }), h('span', {}, h('b', {}, dn(cap(n)) === cap(n) ? tb(cap(n)) : dn(cap(n))), h('small', {}, nerveOf(n)))));
  const list = g ? [h('h4', {}, `${t('mo_now')}: ${t('mo_' + g[2])}`), h('ul', {}, ...g[3].map((n) => row(n, '#e2382c')))] : [h('h4', {}, t('mo_chief')), h('ul', {}, ...M.m.map((n) => row(n, '#e2382c'))), ...(M.s.length ? [h('h4', {}, t('mo_help')), h('ul', {}, ...M.s.map((n) => row(n, '#f2a03a')))] : [])];
  U.card.replaceChildren(h('h3', {}, cur.g.l.length > 1 ? `${gname(cur.g)}: ${t('mv_' + M.id)}` : gname(cur.g)), ...(M.r ? [h('p', { cls: 'moR' }, `${t('mo_range')}: `, h('b', { dir: 'ltr' }, M.r))] : []), ...(M.n ? [h('p', {}, t(M.n))] : []), ...(cur.g.both && !M.gait && !M.limb ? [h('p', {}, t('mo_ecc'))] : []), ...list, h('p', { cls: 'moN' }, t('mo_note')));
}
let part = null;
function tickMarks() { if (cur.m.gait) { U.pos.value = phase * 1000; const g = gaitAt(phase); if (g !== part) { part = g; cardUI(); C.refresh(); } U.deg.textContent = `${Math.round(phase * 100)} %`; } else { U.pos.value = (cur.m.from ? 1 - k : k) * 1000; const a = cur.m.a.find((q) => (q[3] ?? 0) !== q[2]), tot = cur.m.a.filter((q) => (q[3] ?? 0) !== q[2] && (cur.g.id !== 'shoulder' || /gh$|sc|ac/.test(q[0])) && (cur.g.id !== 'hip' || /hip/.test(q[0]))).reduce((s, q) => s + (q[3] ?? 0) + (q[2] - (q[3] ?? 0)) * k, 0); U.deg.textContent = cur.g.both || limbNow() === 'jaw' ? `${Math.round(k * 100)} %` : `${Math.round(Math.abs(cur.g.id === 'shoulder' || cur.g.id === 'hip' ? tot : (a[3] ?? 0) + (a[2] - (a[3] ?? 0)) * k))}°`; } }
export async function open(gid, mid2) {
  const my = ++run, g = G.find((q) => q.id === gid) || G[0], m = g.l.find((q) => q.id === mid2) || g.l[0], was = cur; if (!await C.male()) return; if (my !== run) return;
  if (!el) build(); cur = { g, m }; only = null; hot = null; part = null; el.hidden = U.card.hidden = false; document.body.classList.add('mot'); if (!on) C.enter(); on = true; play = !matchMedia('(prefers-reduced-motion: reduce)').matches; k = m.from || 0; phase = 0; dirn = m.from ? -1 : 1; wait = 500; NERVE ||= await C.nerves().catch(() => ({})); ui(); cardUI(); try { history.replaceState(null, '', `#move=${g.id}.${m.id}`); } catch { /* framed page */ }
  await C.setLayers(LAY[limbNow()]); if (my !== run || !on) return; sortOut(); const L = limbNow(); for (const s of L === 'jaw' ? [''] : g.both || L === 'eye' ? ['r', 'l'] : [side]) weigh(L, s); if (g.both) for (const l of ['arm', 'leg']) for (const s of ['r', 'l']) bonesOnly(l, s); else if (L !== 'jaw' && L !== 'eye') bonesOnly(L, side); reset(); pose(); tickMarks(); C.refresh();
  const b = m.box || g.box, B = new THREE.Box3(new THREE.Vector3(...b[0]), new THREE.Vector3(...b[1])), v = m.v || g.v, f = !g.both && side === 'l' ? -1 : 1; B.min.y -= (B.max.y - B.min.y) * 0.02; if (f < 0) { const a = B.min.x; B.min.x = -B.max.x; B.max.x = -a; } C.fit(B, new THREE.Vector3(v[0] * f, v[1], v[2]), !!was && was.g === g && !m.v && !was.m.v, ...(innerWidth <= 760 ? [6, phoneArea()] : [16, wideArea()]));

}
/* on a phone: the free part of the screen between the search row and the card */
function phoneArea() { const t = document.querySelector('#q')?.getBoundingClientRect().bottom || 120; return { l: 6, r: innerWidth - 6, tl: Math.min(t, innerHeight * 0.3) + 8, tr: 0, b: U.card.getBoundingClientRect().top - 6 }; }
/* on a wide screen: between the head bars, the card, the bar of the movements (below, or at the side when the screen is low) and the open panel */
function wideArea() { const c = U.card.getBoundingClientRect(), b = el.getBoundingClientRect(), s = document.querySelector('#side'), p = s.classList.contains('closed') ? null : s.getBoundingClientRect(), t = document.querySelector('#top').getBoundingClientRect().bottom + 12, a = { l: 14, r: innerWidth - 14, tl: t, tr: t, b: innerHeight - 14 }, mid = innerWidth / 2, aside = b.right < mid || b.left > mid; if (!aside) a.b = Math.max(t + 160, b.top - 12); for (const q of [c, p, aside ? b : null]) if (q && q.width) { if (q.left > innerWidth / 2) a.r = Math.min(a.r, q.left - 12); else a.l = Math.max(a.l, q.right + 12); } return a; }
function bonesOnly(l, s) { const keep = [...info].filter(([id, f]) => f.limb === l && f.sd === s && f.bone && C.mesh(id) && !C.mesh(id).geometry.attributes.mwA); for (const [id, f] of keep) { const g = C.mesh(id).geometry, n = g.attributes.position.count, A = new Uint8Array(n * 3), B = new Uint8Array(n * 3); for (let i = 0; i < n; i++) for (let j = 0; j < 3; j++) { A[i * 3 + j] = 255 * Math.max(0, Math.min(1, f.bone - j)); B[i * 3 + j] = 255 * Math.max(0, Math.min(1, f.bone - j - 3)); } g.setAttribute('mwA', new THREE.BufferAttribute(A, 3, true)); g.setAttribute('mwB', new THREE.BufferAttribute(B, 3, true)); } }
function reset() { for (const q in SETS) { for (const a of SETS[q].uA.value) a.set(1, 0, 0, 0); SETS[q].uS.value.set(0, 0, 0); } }
export function close(quiet) { if (!on) return; on = false; run++; reset(); C.body.rotation.set(0, 0, 0); C.body.position.set(0, 0, 0); C.body.updateMatrixWorld(true); el.hidden = U.card.hidden = true; document.body.classList.remove('mot'); for (const m of mats.values()) m.dispose(); mats.clear(); cur = null; if (/^#move=/.test(location.hash)) history.replaceState(null, '', location.pathname + location.search); C.leave(quiet); }
export function forget() { info.clear(); }
export function langChanged() { if (!el) return; const c = on && cur; el.remove(); U.card.remove(); el = null; if (c) { build(); ui(); cardUI(); tickMarks(); } }
let dirn = 1, wait = 0, speed = 1;
export function tick(now) {
  if (!on || !cur) return; const dt = Math.min(60, now - last); last = now; if (!play) return;
  if (cur.m.gait) phase = (phase + dt * speed / 1700) % 1; else { if (wait > 0) { wait -= dt; return; } k += dirn * dt * speed / 1500; if (k >= 1 || k <= 0) { k = Math.max(0, Math.min(1, k)); dirn = -dirn; wait = 550; } }
  const raw = k; if (!cur.m.gait) k = raw * raw * (3 - 2 * raw); pose(); tickMarks(); k = raw;
}
/* the name under the pointer: the moved shapes are drawn once into a single pixel */
let rt = null; const px = new Uint8Array(4);
export function pick(x, y, renderer, scene, camera, meshes) {
  rt ||= new THREE.WebGLRenderTarget(1, 1); const w = renderer.domElement.clientWidth, hh = renderer.domElement.clientHeight, bg = scene.background, tm = renderer.toneMapping; const vw = { ...camera.view }; camera.setViewOffset(w, hh, vw.offsetX + x, vw.offsetY + y, 1, 1); PICK.value = 1; const old = []; meshes.forEach((m, i) => { old.push(m.onBeforeRender); m.onBeforeRender = (r, s, c, g, mat) => { MID.value.set(((i + 1) & 255) / 255, ((i + 1) >> 8 & 255) / 255, 0); mat.uniformsNeedUpdate = true; }; });
  const cc = renderer.getClearColor(new THREE.Color()).clone(), ca = renderer.getClearAlpha(); renderer.setClearColor(0, 0); scene.background = null; renderer.toneMapping = THREE.NoToneMapping; renderer.setRenderTarget(rt); renderer.clear(); renderer.render(scene, camera); renderer.readRenderTargetPixels(rt, 0, 0, 1, 1, px); renderer.setRenderTarget(null); renderer.setClearColor(cc, ca); renderer.toneMapping = tm; scene.background = bg; PICK.value = 0; camera.setViewOffset(vw.fullWidth, vw.fullHeight, vw.offsetX, vw.offsetY, vw.width, vw.height); meshes.forEach((m, i) => { m.onBeforeRender = old[i]; });
  const m = meshes[px[0] + (px[1] << 8) - 1]; return m ? m.userData.id : null;
}
export function hover(id) { if (id !== hot) { hot = id; return true; } return false; }
