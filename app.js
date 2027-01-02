import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { GTAOPass } from 'three/addons/postprocessing/GTAOPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { LANGS, t, dn, latinOf, allNames, loadNames, loadTexts, initialLang, setLangCode, lang, applyStatic, tb } from './i18n.js?v=ui136';
import * as sec from './brainsec.js?v=ui136';
import { TRACTS, card } from './tracts.js?v=ui136';
import * as xsec from './cordsec.js?v=ui136';
import * as bones from './bones.js?v=ui136';
import { pad } from './panel.js?v=ui136';
import * as figs from './neurofig.js?v=ui136d3';
import * as net from './net.js?v=ui136';
import * as names3 from './names3d.js?v=ui136';
import * as les from './lessons.js?v=ui136d3';
import * as nm from './namemode.js?v=ui136';
import * as ext from './ext.js?v=ui136d3';
import * as study from './study.js?v=ui136';
import { unpack } from './meshz.js?v=ui136';

/* ---------------------------------------------------------------- config */
const SYSTEMS = [
  { id: 'skeletal',      label: 'Bones',                labelF: 'Bones: HRA female data', color: '#d8bb86', on: true },
  { id: 'skeletal_h',    label: 'Bones: adapted from male',       color: '#d8bb86', femaleOnly: true, on: true },
  { id: 'skeletal_d',    label: 'Bones: third molars & cartilages of ribs 8–10', color: '#d8bb86', on: true },
  { id: 'connective',    label: 'Cartilage & ligaments', color: '#7fc7a4' },
  { id: 'connective_h', label: 'Cartilage & ligaments: adapted from male', color: '#7fc7a4', femaleOnly: true },
  { id: 'muscular_h',    label: 'Muscles: adapted from male', color: '#b9473d', femaleOnly: true },
  { id: 'muscular',      label: 'Muscles',              labelF: 'Muscles: HRA female data', color: '#b9473d' },
  // Muscles missing from BodyParts3D (abdominal wall, mastication, facial expression, latissimus dorsi...): Z-Anatomy, CC BY-SA 4.0, kept in its own file.
  { id: 'muscular_z',    label: 'Muscles: Z-Anatomy',    color: '#b9473d' },
  { id: 'arterial',      label: 'Arteries',             color: '#e03a3a' },
  { id: 'arterial_z',    label: 'Arteries: Z-Anatomy',  color: '#e03a3a' },
  { id: 'arterial_d',    label: 'Arteries: finer branches', color: '#e03a3a' },   // *_d: drawn for this atlas on the model's own bones, tendons and vessels (tools/fine)
  { id: 'arterial_h',    label: 'Arteries: adapted from male', color: '#e03a3a', femaleOnly: true },
  { id: 'venous',        label: 'Veins',                color: '#3f72dc' },
  { id: 'venous_z',      label: 'Veins: Z-Anatomy',     color: '#3f72dc' },
  { id: 'venous_d',      label: 'Veins: finer branches', color: '#3f72dc' },
  { id: 'venous_h',      label: 'Veins: adapted from male', color: '#3f72dc', femaleOnly: true },
  { id: 'nervous',       label: 'Brain & nerves',       color: '#f0cf55' },
  // Peripheral nerves, joints and ligaments, lymph nodes, fasciae, bursae, tendon sheaths, muscle attachments: Z-Anatomy, CC BY-SA 4.0, fitted to each body.
  { id: 'nerves_z',      label: 'Peripheral nerves',    color: '#f0cf55' },
  { id: 'joints_z',      label: 'Joints & ligaments',   color: '#d8cfa4' },
  { id: 'fascia_z',      label: 'Fascia, bursae & tendon sheaths', color: '#c9b7d8' },
  { id: 'joints_d',      label: 'Joints & ligaments: finer parts', color: '#d8cfa4' },
  { id: 'fascia_d',      label: 'Pulleys, digital sheaths & extensor expansions', color: '#e9dcc0' },
  { id: 'attach_z',      label: 'Muscle attachments (red origin, blue insertion)', color: '#e0483e' },
  { id: 'nodes_z',       label: 'Lymph nodes',          color: '#74cf86' },
  { id: 'organs_z',      label: 'Pleura, omenta, sinuses, pharynx, tonsils, parathyroids & conducting system', labelF: 'Pleura, lesser omentum, sinuses, pharynx, tonsils, parathyroids & conducting system', color: '#e6c267' },
  { id: 'cardiac',       label: 'Heart',                color: '#c75b59' },
  { id: 'respiratory',   label: 'Respiratory',          color: '#86c6d8' },
  { id: 'digestive',     label: 'Digestive',            color: '#dc9a62' },
  { id: 'urinary',       label: 'Urinary',              color: '#d9b95e' },
  { id: 'reproductive',  label: 'Reproductive',         color: '#d98fae' },
  // Optional detail: prostate zones and ducts from the Human Reference Atlas (Visible Human Male), fitted into this body.
  // While it is shown, the simpler BodyParts3D prostate is hidden so the two never overlap.
  { id: 'prostate_hra',  label: 'Prostate zones & ducts (detailed)', color: '#c45a7c', replaces: ['Prostate'] },
  // Optional detail: 141 brain regions per side from the Human Reference Atlas brain (Allen Human Reference Atlas 3D, 2020; CC BY 4.0), fitted to this body's brain.
  // While it is shown, the BodyParts3D brain parts it covers are hidden so the two never overlap.
  { id: 'brain_hra',     label: 'Brain regions (detailed atlas)', color: '#e6b84f', replaces: ["Anterior commissure", "Anterior part of left superior temporal gyrus", "Anterior part of right superior temporal gyrus", "Brachium of left inferior colliculus", "Brachium of left superior colliculus", "Brachium of right inferior colliculus", "Brachium of right superior colliculus", "Cerebellum", "Cerebral aqueduct", "Cerebral peduncle", "Corpus callosum", "Fourth ventricle", "Habenula", "Hippocampal commissure (commissure of fornix)", "Hypothalamus", "Interpeduncular fossa", "Interventricular foramen", "Lamina terminalis", "Left amygdala", "Left angular gyrus", "Left caudate nucleus", "Left cingulate gyrus", "Left fornix of forebrain", "Left fusiform gyrus", "Left globus pallidus", "Left hippocampus", "Left inferior colliculus", "Left inferior frontal gyrus", "Left inferior temporal gyrus", "Left insula", "Left internal capsule", "Left lateral geniculate body", "Left lateral ventricle", "Left medial geniculate body", "Left middle frontal gyrus", "Left middle temporal gyrus", "Left occipital lobe", "Left parahippocampal gyrus", "Left postcentral gyrus", "Left precentral gyrus", "Left putamen", "Left stria medullaris of thalamus", "Left stria terminalis", "Left superior colliculus", "Left superior frontal gyrus", "Left superior parietal lobule", "Left supramarginal gyrus", "Left thalamus", "Mammillary body", "Midbrain", "Orbital gyrus", "Pons", "Posterior commissure", "Posterior part of left superior temporal gyrus", "Posterior part of right superior temporal gyrus", "Right amygdala", "Right angular gyrus", "Right caudate nucleus", "Right cingulate gyrus", "Right fornix of forebrain", "Right fusiform gyrus", "Right globus pallidus", "Right hippocampus", "Right inferior colliculus", "Right inferior frontal gyrus", "Right inferior temporal gyrus", "Right insula", "Right internal capsule", "Right lateral geniculate body", "Right lateral ventricle", "Right medial geniculate body", "Right middle frontal gyrus", "Right middle temporal gyrus", "Right occipital lobe", "Right parahippocampal gyrus", "Right postcentral gyrus", "Right precentral gyrus", "Right putamen", "Right stria medullaris of thalamus", "Right stria terminalis", "Right superior colliculus", "Right superior frontal gyrus", "Right superior parietal lobule", "Right supramarginal gyrus", "Right thalamus", "Septum of telencephalon", "Third ventricle", "Tuber cinereum", "White matter of left cerebral hemisphere", "White matter of right cerebral hemisphere"] },
  // Spinal cord, spinal and cranial nerve roots, cranial nerve nuclei and tracts: drawn for this atlas (tools/build_cord.py) along each model's own canal and brain.
  { id: 'cord',          label: 'Spinal cord & nerve roots', color: '#e8c46a' },
  // Sections and dissections of the reproductive system for the study view (tools/repro); never shown inside the whole body.
  { id: 'repro_s',       label: 'Reproductive: sections & dissections', color: '#d98fae' },
  // Pelvis of a living woman from MRI (audreybyrd, Oklahoma State University 2022, CC BY 4.0): its own mode in the female study view.
  { id: 'pelvis_mri',    label: 'Real pelvis from MRI', color: '#d98fae', femaleOnly: true },
  // Arteries, meninges, fibre bundles, special senses, cerebellum: drawn for this atlas (tools/build_neuro.py); part of the brain study view only.
  { id: 'neuro',         label: 'Neuroanatomy pathways', color: '#e8c46a' },
  // Anatomical variations: drawn for this atlas on the male body; shown only by the lecture "Anatomical variations in 3D".
  { id: 'variants_z',    label: 'Anatomical variations', color: '#ffd23f' },
  { id: 'endocrine',     label: 'Endocrine',            color: '#d68ad9' },
  { id: 'endocrine_z',   label: 'Endocrine: thyroid, suprarenals', color: '#d68ad9' },
  { id: 'lymphatic',     label: 'Lymphatic',            color: '#8fd68f' },
  { id: 'sensory',       label: 'Eyes & ears',          color: '#b4ccd3' },
  { id: 'integumentary', label: 'Skin & hair',          labelF: 'Skin & breast', color: '#7d9ab8', opacity: 1 },
  { id: 'pregnancy',     label: 'Pregnancy reference',  color: '#e7b3c2' },
];
for (const s of SYSTEMS) s.labelM = s.label;
const BODIES = {
  male:   { dir: 'data/',        sub: 'Adult male reference',                        note: '' },
  female: { dir: 'data-female/', sub: 'Adult female reference (partial)',           note: 'Skull, ribs, limbs, most muscles and ligaments are adapted from the male model: sex differences in their shape are not shown.' },
};
let sex = 'male';
const SYS = Object.fromEntries(SYSTEMS.map(s => [s.id, s]));
let PRESETS = {
  overview: ['integumentary', 'skeletal', 'skeletal_h', 'skeletal_d', 'cardiac', 'respiratory', 'digestive', 'urinary', 'reproductive'],
  inside:   ['integumentary', 'cardiac', 'respiratory', 'digestive', 'urinary', 'reproductive', 'arterial', 'venous', 'nervous'],
  skeleton: ['skeletal', 'skeletal_h', 'skeletal_d'],
  muscles:  ['skeletal', 'skeletal_h', 'skeletal_d', 'muscular', 'muscular_h', 'muscular_z'],
  vessels:  ['skeletal', 'skeletal_h', 'skeletal_d', 'arterial', 'arterial_h', 'arterial_z', 'arterial_d', 'venous', 'venous_h', 'venous_z', 'venous_d', 'cardiac'],
  nerves:   ['skeletal', 'skeletal_h', 'skeletal_d', 'nervous', 'cord', 'nerves_z'],
  attach:   ['skeletal', 'skeletal_h', 'skeletal_d', 'attach_z'],
  joints:   ['skeletal', 'skeletal_h', 'skeletal_d', 'joints_z', 'joints_d'],
  lymph:    ['skeletal', 'skeletal_h', 'skeletal_d', 'nodes_z', 'lymphatic'],
  organs:   ['skeletal', 'skeletal_h', 'skeletal_d', 'cardiac', 'respiratory', 'digestive', 'urinary', 'reproductive', 'endocrine', 'endocrine_z'],
  resp:     ['skeletal', 'skeletal_h', 'skeletal_d', 'respiratory'],
  dig:      ['skeletal', 'skeletal_h', 'skeletal_d', 'digestive'],
  uro:      ['skeletal', 'skeletal_h', 'skeletal_d', 'urinary', 'reproductive'],
  endo:     ['skeletal', 'skeletal_h', 'skeletal_d', 'endocrine', 'endocrine_z'],
  brain:    ['brain_hra', 'cord'],
  repro:    ['reproductive', 'repro_s'],
  all:      ['skeletal', 'skeletal_h', 'skeletal_d', 'connective', 'connective_h', 'muscular', 'muscular_h', 'muscular_z', 'arterial', 'arterial_h', 'arterial_z', 'arterial_d', 'venous', 'venous_h', 'venous_z', 'venous_d', 'nervous', 'cord', 'nerves_z', 'joints_z', 'cardiac', 'respiratory', 'digestive', 'urinary', 'reproductive', 'endocrine', 'endocrine_z', 'lymphatic', 'nodes_z', 'sensory'],
};
// Alternative terminology shown next to the official (Terminologia Anatomica) name.
const ALIASES = [[/fibularis/gi, 'peroneus'], [/fibular/gi, 'peroneal']];
const alias = (n) => { let o = n; for (const [re, r] of ALIASES) o = o.replace(re, m => (m[0] === m[0].toUpperCase() ? r[0].toUpperCase() + r.slice(1) : r)); return o === n ? '' : o; };

const PRESETS_FULL = JSON.parse(JSON.stringify(PRESETS));
/* ---------------------------------------------------------------- state */
const $ = (s) => document.querySelector(s);
const canvas = $('#gl');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance', preserveDrawingBuffer: false });
renderer.setClearColor(0x000000, 0);
renderer.setPixelRatio(Math.min(Math.max(devicePixelRatio, 1.5), 2));   // at least 1.5x supersampling so thin structures stay crisp
renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.toneMappingExposure = 0.9;
renderer.outputColorSpace = THREE.SRGBColorSpace;
renderer.localClippingEnabled = true;
const scene = new THREE.Scene();
const pmrem = new THREE.PMREMGenerator(renderer);
scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.42;
// Bump DATA_VER whenever any data-*/ file changes: it stops browsers from mixing a cached old manifest with new data files.
const DATA_VER = '20261229ui136';
const camera = new THREE.PerspectiveCamera(32, 1, 0.02, 30);
camera.position.set(0, 1.0, 3.6);
scene.add(camera);
const head = new THREE.DirectionalLight(0xffffff, 1.75); head.position.set(0.18, 0.75, 1); camera.add(head);   // near-frontal key: left and right halves of the body are lit alike, so paired structures keep the same colour
const rim = new THREE.DirectionalLight(0xdfeaff, 0.9); rim.position.set(-0.7, 0.5, -1); camera.add(rim);   // back light: separates each structure from its neighbour
const fill = new THREE.DirectionalLight(0xdfe8ff, 0.55); fill.position.set(-0.45, -0.25, 0.8); camera.add(fill);
scene.add(new THREE.HemisphereLight(0xffffff, 0x445066, 0.45));
// Soft shadows: one fixed light; its shadow map is redrawn only when what is visible changes (not while orbiting), so rotation stays cheap.
renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
const sun = new THREE.DirectionalLight(0xffffff, 0.8); sun.position.set(1.2, 2.5, 2.2); sun.target.position.set(0, 0.9, 0);
sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.bias = -0.0004; sun.shadow.normalBias = 0.004; sun.shadow.radius = 3;
Object.assign(sun.shadow.camera, { left: -1.1, right: 1.1, top: 1.35, bottom: -1.35, near: 0.5, far: 7 });
scene.add(sun, sun.target);
let shadowStale = true;
/* Depth shading (ground-truth ambient occlusion): darkens creases, foramina and the contact lines between neighbouring structures.
   It is drawn once the view stops moving, so orbiting stays fast. See-through layers (skin, faded parts) do not cast it. */
const composer = new EffectComposer(renderer);
composer.addPass(new RenderPass(scene, camera));
const gtao = new GTAOPass(scene, camera, 16, 16);
gtao.output = GTAOPass.OUTPUT.Default; gtao.blendIntensity = 1.0;
gtao.updatePdMaterial({ lumaPhi: 10, depthPhi: 2, normalPhi: 3, radius: 5, rings: 2, samples: 16 });
gtao.normalMaterial.clippingPlanes = null;   // set after the section plane exists
gtao.overrideVisibility = function () {
  const cache = this._visibilityCache;
  this.scene.traverse((o) => { cache.set(o, o.visible); if (o.isPoints || o.isLine || (o.isMesh && o.material && (o.material.transparent || o.userData.sys === 'attach_z'))) o.visible = false; });
};
composer.addPass(gtao);
composer.addPass(new OutputPass());
let aoOn = true, aoDone = false, idleAt = 0;
function aoRadiusFor() { return Math.min(0.06, Math.max(0.004, 0.011 * camera.position.distanceTo(controls.target))); }
function drawAO() {
  gtao.updateGtaoMaterial({ radius: aoRadiusFor(), distanceExponent: 1.6, thickness: 1.2, scale: 1.15, samples: 16, distanceFallOff: 1 });
  composer.render();
}
const controls = new OrbitControls(camera, canvas);
controls.target.set(0, 0.88, 0);
controls.enableDamping = true; controls.dampingFactor = 0.09;
controls.minDistance = 0.04; controls.maxDistance = 8; controls.zoomToCursor = false; controls.screenSpacePanning = true;
controls.update();

const body = new THREE.Group(); scene.add(body);
let mot = null, motOwn = false;                                       // movements (motion.js), loaded on first use
const plane = new THREE.Plane(new THREE.Vector3(1, 0, 0), 1e4);
const clipPlanes = [plane];
gtao.normalMaterial.clippingPlanes = clipPlanes;

let manifest = null, epoch = 0, swapping = false;      // swapping: the other body was asked for and its list has not arrived yet
const partById = new Map();            // id -> part record
const nameGroups = new Map();          // lower-case name -> [part ids] (one structure may be several meshes)
const meshOf = new Map();              // id -> THREE.Mesh
const sysState = {};                   // id -> {loaded, loading, visible, opacity, meshes[], mats[]}
for (const s of SYSTEMS) sysState[s.id] = { loaded: false, loading: null, visible: false, opacity: s.opacity ?? 1, meshes: [], mats: [] };

const hidden = new Set();              // individually hidden part ids
let selected = null;                   // part id
let focusMode = false, isoMode = false, focusSet = null;   // focusSet: parts that stay solid together (a structure opened from the real sections)
let hoverId = null;
const pins = new Map();                // id -> element
const quiz = { active: false, mode: 'find', topics: new Set(['skeletal']), len: 10, list: [], i: 0, score: 0, missed: [], answered: false, saved: null };
let dirty = true;
const markDirty = () => { dirty = true; };
const markScene = () => { shadowStale = true; dirty = true; };

/* ---------------------------------------------------------------- materials */
const allMats = new Set();
/* Surface look. cav: the mesh carries a baked per-vertex cavity value (grooves, sutures and foramina darker, ridges lighter).
   surf 'bone': fine procedural pores (bump + speckle) computed on the GPU from the position, no texture files. */
const NOISE_GLSL = `
float hash3(vec3 p){ return fract(sin(dot(p, vec3(127.1, 311.7, 74.7))) * 43758.5453); }
float vnoise(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f);
  return mix(mix(mix(hash3(i), hash3(i + vec3(1,0,0)), f.x), mix(hash3(i + vec3(0,1,0)), hash3(i + vec3(1,1,0)), f.x), f.y),
             mix(mix(hash3(i + vec3(0,0,1)), hash3(i + vec3(1,0,1)), f.x), mix(hash3(i + vec3(0,1,1)), hash3(i + vec3(1,1,1)), f.x), f.y), f.z); }
// octave fades out where it is finer than a pixel, so the grain never shimmers or turns into blocks
float oct(vec3 p, float fr){ float w = clamp(1.6 - length(fwidth(p * fr)) * 2.2, 0.0, 1.0); return w * (vnoise(p * fr) - 0.5); }
float poreH(vec3 p){ return 0.5 * oct(p, 420.0) + 0.32 * oct(p, 160.0) + 0.18 * oct(p, 55.0); }
// relief in metres: each octave's height is proportional to its wavelength, so the surface slope stays small (fine grain, not bumps)
float poreZ(vec3 p){ return 0.42 * (0.5 * oct(p, 420.0) / 420.0 + 0.25 * oct(p, 160.0) / 160.0 + 0.08 * oct(p, 55.0) / 55.0); }`;
const SKIN = { value: 1 };                                              // the glass skin melts away while the camera comes closer
let skinGone = false;
const PULSE = { value: new THREE.Vector2(0, 0.35) };                     // time and wave length (metres) of the light in a chosen nerve
let fatK = 1, densK = 1, lightK = 1; const expo = () => (document.documentElement.dataset.theme === 'light' ? 0.8 : 0.96) * lightK; const FAT = { value: 0.0008 };                                          // thin nerves are drawn a little thicker when the picture is far away
const WET_GLSL = `
float wH(vec3 p){ p = fract(p * 0.3183099 + 0.1); p *= 17.0; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float wN(vec3 x){ vec3 i = floor(x), f = fract(x); f = f * f * (3.0 - 2.0 * f);
 return mix(mix(mix(wH(i), wH(i + vec3(1,0,0)), f.x), mix(wH(i + vec3(0,1,0)), wH(i + vec3(1,1,0)), f.x), f.y), mix(mix(wH(i + vec3(0,0,1)), wH(i + vec3(1,0,1)), f.x), mix(wH(i + vec3(0,1,1)), wH(i + vec3(1,1,1)), f.x), f.y), f.z); }
float wFbm(vec3 p){ return 0.55 * wN(p) + 0.3 * wN(p * 2.03 + 3.1) + 0.15 * wN(p * 4.1 + 9.7); }
float wFib(vec3 p){ vec3 q = p * 60.0; float w = wFbm(q) * 5.0; return 1.6 * wN(vec3(p.x * 160.0 + w, p.y * 1150.0 + w * 3.0, p.z * 160.0)) + 0.7 * wN(p * 900.0); }
`;
function mkMat(color, extra = {}, look = {}) {
  const wet = look.surf === 'wet', m = new (wet ? THREE.MeshPhysicalMaterial : THREE.MeshStandardMaterial)({ ...(wet ? { clearcoat: 0.55, clearcoatRoughness: 0.24 } : {}), color, roughness: 0.48, metalness: 0.03, clippingPlanes: clipPlanes, clipShadows: true, side: THREE.FrontSide, ...extra });
  const cav = !!look.cav, bone = look.surf === 'bone', mus = look.surf === 'muscle', gloss = look.surf === 'gloss', glass = !!look.glass, light = !!look.pulse;
  m.onBeforeCompile = (sh) => {
    if (glass) { sh.uniforms.uSkin = SKIN; sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uSkin;'); }
    if (look.fat) { sh.uniforms.uFat = FAT; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nuniform float uFat;').replace('#include <project_vertex>', `transformed += normalize(normal) * uFat * ${(+look.fat).toFixed(2)};\n#include <project_vertex>`); }
    if (look.bias) sh.vertexShader = sh.vertexShader.replace('#include <project_vertex>', `#include <project_vertex>\n { vec4 qb = projectionMatrix * vec4(mvPosition.xy, mvPosition.z + ${look.bias.toFixed(4)}, 1.0); gl_Position.z = qb.z / qb.w * gl_Position.w; }`);   // thin ligaments stay visible on the bone they lie on
    if (look.turn) sh.fragmentShader = sh.fragmentShader.replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n if (dot(normal, normalize(vViewPosition)) < -0.12) normal = -normal;');   // some thin coloured areas have normals that point into the bone
    if (look.near) { sh.uniforms.uNear = look.near; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vWP;').replace('#include <project_vertex>', '#include <project_vertex>\nvWP = (modelMatrix * vec4(transformed, 1.0)).xyz;'); sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec4 uNear;\nvarying vec3 vWP;').replace('#include <dithering_fragment>', '#include <dithering_fragment>\n gl_FragColor.a *= 1.0 - smoothstep(uNear.w * 1.5 + 0.12, uNear.w * 2.5 + 0.28, distance(vWP, uNear.xyz));'); }
    if (cav || bone || wet || mus || gloss) {
      sh.vertexShader = sh.vertexShader.replace('#include <common>', `#include <common>\nvarying vec3 vObjPos;${cav ? '\nattribute float cav;\nvarying float vCav;' : ''}${mus ? '\nattribute vec3 fib;\nattribute float ten;\nvarying vec3 vFib;\nvarying float vTen;' : ''}`)
        .replace('#include <begin_vertex>', `#include <begin_vertex>\nvObjPos = position;${cav ? '\nvCav = cav;' : ''}${mus ? '\nvFib = fib; vTen = ten;' : ''}`);
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', `#include <common>\nvarying vec3 vObjPos;${cav ? '\nvarying float vCav;' : ''}${mus ? '\nvarying vec3 vFib;\nvarying float vTen;' : ''}${bone || mus || gloss ? NOISE_GLSL : wet ? WET_GLSL : ''}${mus ? FIB_GLSL : ''}${bone ? PIT_GLSL : ''}`);
    }
    if (cav) sh.fragmentShader = sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n diffuseColor.rgb *= mix(0.38, 1.12, smoothstep(0.05, 0.95, vCav));');
    if (bone) sh.fragmentShader = sh.fragmentShader
      .replace('#include <color_fragment>', '#include <color_fragment>\n float pH = poreH(vObjPos), pT = pits(vObjPos), pM = vnoise(vObjPos * 17.0) * 0.6 + vnoise(vObjPos * 45.0) * 0.4; diffuseColor.rgb *= 1.0 + 0.15 * pH; diffuseColor.rgb *= mix(vec3(0.93, 0.87, 0.78), vec3(1.05, 1.04, 1.02), smoothstep(0.25, 0.7, pM)); diffuseColor.rgb *= 1.0 - 0.36 * pT;')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 { vec3 dpx = dFdx(-vViewPosition), dpy = dFdy(-vViewPosition); float pZ = poreZ(vObjPos) - 0.0006 * pits(vObjPos); float hx = dFdx(pZ), hy = dFdy(pZ);
   vec3 r1 = cross(dpy, normal), r2 = cross(normal, dpx); float det = dot(dpx, r1);
   vec3 g = sign(det) * (hx * r1 + hy * r2); normal = normalize(abs(det) * normal - g); }`);
    if (mus) sh.fragmentShader = sh.fragmentShader
      .replace('#include <color_fragment>', `#include <color_fragment>
 float fK = fB(vFib), fT = smoothstep(0.34, 0.66, vTen + 0.42 * (oct(vFib + 1.3, 420.0) + oct(vFib, 150.0)) * step(0.02, vTen));
 diffuseColor.rgb *= (1.0 + 0.56 * fK) * (1.0 + 0.22 * (vnoise(vObjPos * 24.0) - 0.5));
 diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.86, 0.62, 0.56), 0.30 * smoothstep(0.24, 0.5, oct(vFib + 5.1, 1150.0)) * (1.0 - fT));      // thin pale septa between the bundles
 diffuseColor.rgb = mix(diffuseColor.rgb, vec3(0.80, 0.76, 0.66) * (1.0 + 0.16 * fK), fT);`)
      .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n roughnessFactor = mix(roughnessFactor, 0.34, fT);')
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 { vec3 dpx = dFdx(-vViewPosition), dpy = dFdy(-vViewPosition); float pZ = fZ(vFib) * 0.55; float hx = dFdx(pZ), hy = dFdy(pZ);
   vec3 r1 = cross(dpy, normal), r2 = cross(normal, dpx); float det = dot(dpx, r1);
   vec3 g = sign(det) * (hx * r1 + hy * r2); normal = normalize(abs(det) * normal - g); }`);
    if (gloss) sh.fragmentShader = sh.fragmentShader.replace('#include <color_fragment>', '#include <color_fragment>\n diffuseColor.rgb *= 1.0 + 0.16 * oct(vObjPos, 210.0) + 0.12 * (vnoise(vObjPos * 40.0) - 0.5);');
    // a chosen nerve: light runs along it from its beginning to its end
    if (light) { sh.uniforms.uTime = PULSE; sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nattribute float path;\nvarying float vPath;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPath = path;');
      sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec2 uTime;\nvarying float vPath;').replace('#include <opaque_fragment>', `{ float q = fract(vPath / uTime.y - uTime.x), h = pow(q, 7.0) + 0.9 * smoothstep(0.06, 0.0, q); outgoingLight += vec3(1.0, 0.34, 0.06) * (0.35 + 1.1 * h) + vec3(1.0, 0.86, 0.6) * h * h * 1.2; }\n#include <opaque_fragment>`); }
    // Moist living tissue: uneven blood colour, fine relief or muscle fibres, and light that glows through the thin edges.
    if (wet) sh.fragmentShader = sh.fragmentShader
      .replace('#include <color_fragment>', `#include <color_fragment>
 vec3 wC = diffuseColor.rgb; float wM = wFbm(vObjPos * 130.0) - 0.5, wV = 1.0 - smoothstep(0.0, 0.055, abs(wFbm(vObjPos * vec3(210.0, 180.0, 210.0) + 7.3) - 0.5));
 diffuseColor.rgb *= 1.0 + 0.34 * wM; diffuseColor.rgb = mix(diffuseColor.rgb, wC * vec3(0.92, 0.45, 0.47), wV * ${(look.vein ?? 0.16).toFixed(2)});`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
 { vec3 dpx = dFdx(-vViewPosition), dpy = dFdy(-vViewPosition); float pZ = ${look.fib ? '0.00016 * wFib(vObjPos)' : '0.00016 * wFbm(vObjPos * 620.0) + 0.0003 * wFbm(vObjPos * 210.0)'};
   float px = length(dpx) + length(dpy), kF = 1.0 - smoothstep(0.0007, 0.0022, px), hx = dFdx(pZ) * kF, hy = dFdy(pZ) * kF;
   vec3 r1 = cross(dpy, normal), r2 = cross(normal, dpx); float det = dot(dpx, r1);
   vec3 g = sign(det) * (hx * r1 + hy * r2); normal = normalize(abs(det) * normal - g); }`)
      .replace('#include <opaque_fragment>', `{ float wf = pow(1.0 - clamp(abs(dot(normal, normalize(vViewPosition))), 0.0, 1.0), 2.4); outgoingLight += mix(wC, vec3(1.0, 0.62, 0.56), 0.45) * wf * 0.34; }\n#include <opaque_fragment>`);
    // Darker silhouettes: surfaces seen edge-on shade down, so touching organs and muscles read as separate objects.
    if (!wet) sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', 'float ndv = clamp(abs(dot(normal, normalize(vViewPosition))), 0.0, 1.0);\n outgoingLight *= mix(0.6, 1.0, smoothstep(0.0, 0.5, ndv));\n#include <opaque_fragment>');
    // Glass skin: see-through in the middle, glowing at the silhouette, so the organs inside stay visible.
    if (glass) sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>', `float gf = pow(1.0 - clamp(abs(dot(normal, normalize(vViewPosition))), 0.0, 1.0), 2.2);
 outgoingLight = mix(outgoingLight * 0.5, vec3(0.60, 0.76, 0.95), gf * 0.8);
 diffuseColor.a *= mix(0.04, 0.78, gf) * uSkin;
#include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'edge3' + (cav ? 'c' : '') + (bone ? 'b' : '') + (mus ? 'm' : '') + (gloss ? 'o' : '') + (light ? 'p' : '') + (wet ? 'w' + (look.fib ? 'f' : '') + (look.vein ?? '') : '') + (glass ? 'g' : '') + (look.fat ? 'f' + (+look.fat).toFixed(2) : '') + (look.bias ? 'z' + look.bias : '') + (look.near ? 'n' : '') + (look.turn ? 't' : '');
  m.userData.fat = +look.fat || 0; m.userData.bias = look.bias || 0; allMats.add(m); return m;
}
const PIT_GLSL = `
// small nutrient holes: crowded in some areas, absent in others
float pits(vec3 p){ float w = clamp(1.5 - length(fwidth(p * 300.0)) * 1.9, 0.0, 1.0); return w * smoothstep(0.80, 0.90, vnoise(p * 300.0)) * smoothstep(0.52, 0.80, vnoise(p * 26.0)); }`;
// Muscle: every fibre keeps its own "address" (attribute fib, from data*/fib.bin.gz), so the stripes run from origin to insertion; ten = share of tendon.
const FIB_GLSL = `
float fB(vec3 p){ return oct(p, 330.0) + 0.6 * oct(p + 3.7, 760.0); }
float fZ(vec3 p){ return 0.30 * oct(p, 330.0) / 330.0 + 0.34 * oct(p + 3.7, 760.0) / 760.0 + 0.3 * oct(p + 9.1, 1900.0) / 1900.0; }`;
const WETS = /^(reproductive|repro_s)$/, DRY = /^(RM_(fat|pt|sy|pu|sa|co)|R[ID]_ra|RI_pm|RV_sk|RV_mon|RV_lma|RP_sk)/, WFIB = /^R[OM]_(myo|ist|vwa|csu)|^RI_(bs|ic|st|ea|us)/, VESS = /^R\w_(ua|uv|oa|vn|ii|ur|dn|da|dv|gd|sl|ol|rl|ul)(_|$)/;      // the reproductive organs are drawn as moist tissue
const CARTILAGE = /cartilage|intervertebral disc|meniscus|articular dis[ck]|symphysis|nucleus pulposus|annulus fibrosus|labrum|epiglottis/i;
const TOOTH = /\btooth\b|teeth/i;
const MAT = {
  nerve: mkMat('#ff9d33', { roughness: 0.3 }, { surf: 'gloss', pulse: true, fat: 1.8 }),
  quiet: mkMat('#b9a46a', { transparent: true, opacity: 0.22, depthWrite: false }),
  under: mkMat('#c8574c', { transparent: true, opacity: 0.2, depthWrite: false }),
  sel:   mkMat('#ffb347', { emissive: '#ff8a1f', emissiveIntensity: 0.55 }),
  ok:    mkMat('#3ecf8e', { emissive: '#12a366', emissiveIntensity: 0.5 }),
  bad:   mkMat('#ff5d6c', { emissive: '#d9213a', emissiveIntensity: 0.5 }),
  cmpA:  mkMat('#f1c75b', { emissive: '#c98f12', emissiveIntensity: 0.6 }),
  cmpB:  mkMat('#4fd3e6', { emissive: '#1597b0', emissiveIntensity: 0.6 }),
};
// Small per-structure colour variation so neighbours can be told apart. Keyed by the name WITHOUT its side,
// so a left structure and its right partner always get exactly the same colour (>>> keeps the hash unsigned).
const pairKey = (p) => p.n.toLowerCase().replace(/\b(left|right)\b/g, '').replace(/\((left|right) half\)/g, '').replace(/\s+/g, ' ').trim();
function jitter(hex, key) {
  let h = 0; for (let i = 0; i < key.length; i++) h = (h * 31 + key.charCodeAt(i)) >>> 0;
  const c = new THREE.Color(hex), hsl = {}; c.getHSL(hsl);
  hsl.l = Math.min(0.9, Math.max(0.12, hsl.l + (((h % 1000) / 1000) - 0.5) * 0.14));
  hsl.h = (hsl.h + (((h >>> 10) % 100) / 100 - 0.5) * 0.02 + 1) % 1;
  return c.setHSL(hsl.h, hsl.s, hsl.l);
}

const COLOR_OVERRIDE = { BP3D30_FMA7197: '#9b4b36', BP3D30_FMA7333: '#e2a8a3', BP3D30_FMA7383: '#e2a8a3', BP3D30_FMA7337: '#e2a8a3', BP3D30_FMA7370: '#e2a8a3', BP3D30_FMA7371: '#e2a8a3' };

/* Female body: one colour per organ (the source files give only one colour per system), so neighbouring structures can be told apart. */
const COLOR_RULES = [
  [/vertebra/i, '#d8bb86'],
  [/mamma|adipose|breast/i, '#e7c36a'],
  [/impression|surface of liver|bare area|porta hepatis/i, '#b0624a'],
  [/liver|hepatic(?! duct| artery| vein)/i, '#8d4132'],
  [/gall ?bladder|cystic duct|bile duct|hepatic duct|ampulla/i, '#5f9b52'],
  [/stomach|gastric(?! impression)|pylor|fundus of stomach/i, '#dc8f8f'],
  [/duoden/i, '#e3aa52'], [/jejun/i, '#d98462'], [/ileo|ileum/i, '#d99a72'],
  [/colon|caecum|cecum|rectum|appendix|anal|sigmoid/i, '#c78a58'],
  [/pancrea/i, '#e8c77f'], [/spleen|splenic/i, '#7c3c58'], [/esophag|oesophag/i, '#d99090'], [/tonsil/i, '#d9a0a0'],
  [/bronchopulmonary|lung|lobe/i, '#e3a8a3'], [/cartilage|epiglott|arytenoid|corniculate/i, '#cfe6f0'],
  [/trachea|bronch|carina/i, '#9fd0e8'],
  [/kidney.*capsule|renal capsule/i, '#b8705a'], [/cortex of kidney|renal column/i, '#a9492f'], [/renal pyramid/i, '#7e2f27'],
  [/renal papilla|calyx|calyces|pelvis of kidney/i, '#e0a883'], [/ureter/i, '#e3bb55'], [/bladder|urethra/i, '#e8cb62'], [/kidney|renal|hilum/i, '#b0553f'],
  [/papillary|chordae/i, '#9d3b3b'], [/valve/i, '#e9dcab'], [/ventricle|septum/i, '#b2403f'], [/atri/i, '#cb5d5a'],
  [/pulmonary (trunk|artery)/i, '#6e8fd6'], [/coronary|marginal|descending branch|circumflex|diagonal/i, '#d63a3a'], [/aorta|carotid|subclavian|brachiocephalic/i, '#da5a55'],
  [/ovar/i, '#e8a5b8'], [/uterine tub|fimbria|infundibul|isthmus|salping|mesosalpinx|ostium/i, '#e28bab'], [/uter|cornua|cervi|fundus/i, '#d97a9c'],
  [/vagina/i, '#c85a7b'], [/ligament|mesovarium|cardinal|uterosacral|pouch/i, '#d8c4a6'],
  [/articular cartilage|disk of knee|meniscus|perichond/i, '#bfe3e6'], [/ligament|enthesis|tendon/i, '#d9d3a6'],
  [/trabecular/i, '#d6bd8c'], [/compact bone|sacrum|coccyx|femur|tibia|fibula|patella|condyle|bone/i, '#d8bb86'],
];
function colorFor(p, base, sx = sex) {
  if (sx !== 'female') return base;
  if (p.s === 'nervous') {                                            // brain parcellation: one hue per structure, same hue for left and right
    const core = p.n.replace(/^(Left|Right) /i, '').toLowerCase(); let h = 0;
    for (let i = 0; i < core.length; i++) h = (h * 33 + core.charCodeAt(i)) >>> 0;
    return '#' + new THREE.Color().setHSL((h % 360) / 360, 0.5, 0.62).getHexString();
  }
  // the rules below read organ names: a muscle, vessel or gland keeps the colour of its own system ("tibialis" is no bone, "profundus" no uterus)
  if (/^(muscular|connective)/.test(p.s)) return /tendon|ligament/i.test(p.n) ? '#d9d3a6' : base;
  if (/^(arterial|venous|endocrine|fascia|joints|nodes|nerves)/.test(p.s) || (p.s === 'sensory' && /lacrimal/i.test(p.n))) return base;
  for (const [re, c] of COLOR_RULES) if (re.test(p.n)) return c;
  return base;
}

/* ---------------------------------------------------------------- loading */
async function inflate(buf) {
  const u8 = buf instanceof Uint8Array ? buf : new Uint8Array(buf);
  if (u8[0] === 0x1f && u8[1] === 0x8b) {
    if (typeof DecompressionStream === 'undefined') throw new Error('This browser cannot unpack the model files (needs DecompressionStream). Please use a current Chrome, Edge, Firefox or Safari.');
    const ds = new Response(new Blob([buf]).stream().pipeThrough(new DecompressionStream('gzip')));
    return await ds.arrayBuffer();
  }
  return u8.byteOffset || u8.byteLength !== u8.buffer.byteLength ? u8.slice().buffer : u8.buffer;   // server already decompressed it
}
const loadingEl = $('#loading'), loadText = $('#loadText');
let loadingCount = 0;
const dl = { all: 0, got: 0 };                                       // bytes asked for and received, for the progress line
function setLoading(on, text) { loadingCount += on ? 1 : -1; if (loadingCount <= 0) dl.all = dl.got = 0; if (text && !dl.all) loadText.textContent = text; loadingEl.classList.toggle('off', loadingCount <= 0); }
function progress(n) { dl.got += n; if (dl.all) loadText.textContent = `${t('loading')} ${(Math.max(0, Math.min(dl.got, dl.all)) / 1e6).toFixed(0)} / ${(dl.all / 1e6).toFixed(0)} MB`; }
// a lost connection: say so, keep what is already on the screen, and offer another try (also done by itself when the connection returns)
let again = null;
function netMsg(f) { again = f; $('#netText').textContent = t('net_err'); $('#netTry').textContent = t('net_try'); $('#netMsg').hidden = false; }
function netRetry() { const f = again; again = null; $('#netMsg').hidden = true; if (f) f(); }
$('#netTry').onclick = netRetry; addEventListener('online', () => again && netRetry());

async function ensureSystem(id) {
  const st = sysState[id], my = epoch;
  if (st.loaded) return;
  if (st.loading) return st.loading;
  const mf = manifest, info = mf.systems[id]; let stale = false;
  if (!info) return;
  const cell = document.querySelector(`#layers li[data-ids~="${id}"] .busy`);
  st.loading = (async () => {
    setLoading(true, t('loading_x', sysLabel(id), (info.gz / 1e6).toFixed(1))); dl.all += info.gz; progress(0);
    if (cell) cell.textContent = 'loading…';
    try {
      // large systems are stored as several pieces (GitHub web upload limit); join them back
      const urls = info.parts ? Array.from({ length: info.parts }, (_, i) => `${info.file}.${i}`) : [info.file];
      const read = async (fresh) => {
        const chunks = await Promise.all(urls.map(u => net.bytes(`${u}?v=${info.h || DATA_VER}`, { keep: true, fresh, onBytes: my === epoch ? progress : null })));
        if (chunks.length < 2) return inflate(chunks[0]);
        const all = new Uint8Array(chunks.reduce((n, c) => n + c.length, 0));
        let o = 0; for (const c of chunks) { all.set(c, o); o += c.length; }
        return inflate(all);
      };
      const buf = await read(false).catch((e) => { if (e.net || e.gone) throw e; return read(true); });   // a damaged copy is fetched again
      if (my !== epoch) return;                 // the body was switched while this file was downloading
      if (mf !== manifest) { stale = true; return; }      // asked for just before the list of the new body arrived: read the file of that body
      if (info.z) { const r = unpack(buf, manifest.parts.filter(p => p.s === id), info.raw); buildSystem(id, r.buf, r.fibs); } else buildSystem(id, buf);
      st.loaded = true;
    } finally {
      setLoading(false);
      if (cell) cell.textContent = '';
      st.loading = null;
    }
    if (stale) return ensureSystem(id);
  })();
  return st.loading;
}

function geoOf(p, buf) {
  const g = new THREE.BufferGeometry();
  if (p.q) {
    // compact format: positions quantised to 16 bits inside the part's own box, 8-bit normals, 16-bit indices when possible
    const q = new Uint16Array(buf, p.po, p.vc * 3), pos = new Float32Array(p.vc * 3), [x0, y0, z0, x1, y1, z1] = p.qb;
    const sx = (x1 - x0) / 65535, sy = (y1 - y0) / 65535, sz = (z1 - z0) / 65535;
    for (let i = 0; i < q.length; i += 3) { pos[i] = x0 + q[i] * sx; pos[i + 1] = y0 + q[i + 1] * sy; pos[i + 2] = z0 + q[i + 2] * sz; }
    g.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    g.setAttribute('normal', new THREE.BufferAttribute(new Int8Array(buf, p.no, p.vc * 3), 3, true));
    g.setIndex(new THREE.BufferAttribute(p.i2 ? new Uint16Array(buf, p.io, p.ic) : new Uint32Array(buf, p.io, p.ic), 1));
    if (p.co) g.setAttribute('cav', new THREE.BufferAttribute(new Uint8Array(buf, p.co, p.vc), 1, true));
    if (p.fa) g.setAttribute('fa', new THREE.BufferAttribute(new Uint8Array(buf, p.fa, p.vc), 1));
  } else {
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(buf, p.po, p.vc * 3), 3));
    g.setAttribute('normal', new THREE.BufferAttribute(new Int16Array(buf, p.no, p.vc * 3), 3, true));
    g.setIndex(new THREE.BufferAttribute(new Uint32Array(buf, p.io, p.ic), 1));
  }
  g.computeBoundingSphere(); return g;
}
function lookOf(p, id, base, sex) {
  const pc = COLOR_OVERRIDE[p.id] ?? p.col ?? colorFor(p, base, sex);
  // Surface-landmark meshes (e.g. the liver's gastric / renal / colic impressions and capsule) lie exactly on top of the organ's own mesh;
  // without an offset the two surfaces flicker against each other (z-fighting), which showed up as dark patches on the liver.
  const onSurface = sex === 'female' && /impression|surface of liver|bare area|capsule of the liver|porta hepatis/i.test(p.n);
  // The greater omentum is a large sheet that would otherwise hide the whole bowel: draw it see-through.
  // The mouth lining (buccal mucosa) is an opaque sleeve around the jaw and teeth that would hide the mandible: draw it see-through too.
  const k = sex === 'female' ? (/omentum|epiploic/i.test(p.n) ? 0.35 : /^buccal mucosa$/i.test(p.n) ? 0.2 : 1) : 1;
  const isSkel = /^skeletal/.test(id), cart = CARTILAGE.test(p.n), tooth = isSkel && TOOTH.test(p.n);
  const glass = id === 'integumentary';
  const look = { fat: id === 'nerves_z' || id === 'nodes_z' ? 1 : /^(arterial|venous)/.test(id) && Math.max(p.b[3] - p.b[0], p.b[4] - p.b[1], p.b[5] - p.b[2]) < 0.3 ? 0.4 : 0, bias: id === 'joints_z' ? 0.003 : id === 'attach_z' ? 0.0008 : 0, turn: id === 'attach_z', cav: !!p.co && !glass, surf: isSkel && !cart && !tooth ? 'bone' : WETS.test(id) && !DRY.test(p.id) && !cart ? 'wet' : /^muscular/.test(id) ? 'muscle' : /^(arterial|venous|nerves_z|digestive|cardiac|lymphatic|endocrine|urinary)/.test(id) || (id !== 'integumentary' && isNerve(p)) ? 'gloss' : null, glass, fib: WFIB.test(p.id), vein: VESS.test(p.id) ? 0 : 0.16 };
  const pcol = glass ? '#5f7894' : cart && (isSkel || id === 'connective' || id === 'connective_h') ? '#bccfdc' : tooth ? '#efe9da' : pc;
  const finish = cart ? { roughness: 0.42 } : tooth ? { roughness: 0.28 } : isSkel ? { roughness: 0.6 } : look.surf === 'gloss' ? { roughness: 0.3 } : look.surf === 'muscle' ? { roughness: 0.42 } : {};
  const fin0 = { ...finish, ...(onSurface ? { polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 } : {}) };
  return { k, glass, look, pcol, finish, fin0, onSurface };
}
function buildSystem(id, buf, fibs) {
  const st = sysState[id], base = SYS[id].color;
  for (const p of manifest.parts) {
    if (p.s !== id) continue;
    const g = geoOf(p, buf);
    const { k, glass, look, pcol, finish, fin0, onSurface } = lookOf(p, id, base, sex);
    const mat = mkMat(glass ? new THREE.Color(pcol) : jitter(pcol, pairKey(p)), { ...finish, ...(glass ? { roughness: 0.35, metalness: 0.1 } : {}), transparent: glass || st.opacity * k < 1, opacity: st.opacity * k, depthWrite: !glass && st.opacity * k >= 1,
      ...(onSurface ? { polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 } : {}) }, look);
    mat.userData.k = k; mat.userData.glass = glass;
    const ghost = mkMat(jitter(pcol, pairKey(p)), { transparent: true, opacity: 0.07, depthWrite: false });
    const m = new THREE.Mesh(g, mat);
    m.userData = { id: p.id, sys: id, base: mat, ghost, look, fin: fin0, col0: mat.color.clone() };
    m.castShadow = !glass && st.opacity * k >= 1; m.receiveShadow = !glass;
    m.visible = false; m.matrixAutoUpdate = false; m.updateMatrix();
    body.add(m);
    st.meshes.push(m); st.mats.push(mat); meshOf.set(p.id, m);
  }
  if (fibs) { for (const [i, [f, w]] of fibs) { const g = meshOf.get(i).geometry; g.setAttribute('fib', new THREE.BufferAttribute(f, 3)); g.setAttribute('ten', new THREE.BufferAttribute(w, 1, true)); } } else if (/^muscular/.test(id)) addFibres(id);
  refreshAll();
}
// the skin steps aside as the camera comes closer, so zooming in leads to the organs
function skinFade() {
  const d = camera.position.distanceTo(controls.target) / camera.zoom, v = les.active() ? 1 : Math.min(1, Math.max(0, d / (0.95 * bodyScale) - 1)); if (v !== SKIN.value) { SKIN.value = v; markDirty(); }
  const g = v < 0.03 && !quiz.active && !les.active() && SYSTEMS.some(s => s.id !== 'integumentary' && sysState[s.id].visible); if (g !== skinGone) { skinGone = g; refreshAll(); }
}
// the parts of one system of either body, for the view "the body apart": the body on the screen shares its shapes, the other one is read beside it
const ASIDE = {}; const asideMf = (sx) => (ASIDE[sx] ??= { sys: {}, mf: null, get: net.json(`${BODIES[sx].dir}manifest.json?v=${DATA_VER}`).then((m) => { ASIDE[sx].mf = m; }) }).get;
async function partsOf(sx, id) {
  if (sx === sex) { await ensureSystem(id); return sysState[id].meshes.map((m) => ({ p: partById.get(m.userData.id), g: m.geometry, col: m.userData.col0, fin: m.userData.fin, look: m.userData.look })); }
  await asideMf(sx); const S = ASIDE[sx], mf = S.mf; if (S.sys[id]) return S.sys[id]; const info = mf.systems[id], L = mf.parts.filter((p) => p.s === id);
  const ch = await Promise.all((info.parts ? Array.from({ length: info.parts }, (_, i) => `${info.file}.${i}`) : [info.file]).map((u) => net.bytes(`${u}?v=${info.h || DATA_VER}`, { keep: true }))); let all = ch[0]; if (ch.length > 1) { all = new Uint8Array(ch.reduce((n, c) => n + c.length, 0)); let o = 0; for (const c of ch) { all.set(c, o); o += c.length; } }
  let buf = await inflate(all); if (info.z) buf = unpack(buf, L, info.raw).buf;
  return (S.sys[id] = L.map((p) => { const q = lookOf(p, id, SYS[id].color, sx), g = geoOf(p, buf); if (/^muscular/.test(id)) { g.setAttribute('fib', new THREE.BufferAttribute(new Float32Array(p.vc * 3), 3)); g.setAttribute('ten', new THREE.BufferAttribute(new Uint8Array(p.vc), 1, true)); } return { p, g, col: jitter(q.pcol, pairKey(p)), fin: q.fin0, look: q.look }; }));
}
function asideDrop() { for (const sx in ASIDE) { for (const id in ASIDE[sx].sys) for (const e of ASIDE[sx].sys[id]) e.g.dispose(); ASIDE[sx].sys = {}; } }
// The fibre file of this body: read once, after the muscles are already on the screen; without it the muscles are simply smooth.
let fibData = null;
function addFibres(id) {
  const my = epoch, dir = sex === 'female' ? 'data-female' : 'data';
  if (!fibData || fibData.sex !== sex) fibData = { sex, p: (async () => { const ix = await net.json(`${dir}/fib.json?v=${DATA_VER}`); return { ix, buf: new Uint8Array(await inflate(await net.bytes(`${dir}/fib.bin.gz?v=${DATA_VER}`, { keep: true }))) }; })() };
  fibData.p.then(({ ix, buf }) => {
    if (my !== epoch) return;
    for (const m of sysState[id].meshes) {
      const e = ix[m.userData.id], g = m.geometry; if (!e || g.attributes.fib || g.attributes.position.count !== e[1]) continue;
      const [o, n, x0, y0, z0] = e, b = o * 7, F = new Float32Array(n * 3), a = [x0, y0, z0];
      for (let k = 0; k < 3; k++) { let q = 0; const lo = b + k * n, hi = lo + 3 * n; for (let i = 0; i < n; i++) { q = (q + buf[lo + i] + (buf[hi + i] << 8)) & 65535; F[i * 3 + k] = a[k] + q * 1e-4; } }
      g.setAttribute('fib', new THREE.BufferAttribute(F, 3)); g.setAttribute('ten', new THREE.BufferAttribute(buf.slice(b + 6 * n, b + 7 * n), 1, true));
    }
    markDirty();
  }).catch(() => { if (fibData?.sex === sex) fibData = null; });
}
const isNerve = (p) => !!p && (p.s === 'nerves_z' || (/^(nervous|cord)$/.test(p.s) && /\bnerve|\bplexus|\broot|\btrunk|\bcord of|chorda tympani|\brami?\b/i.test(p.n) && !/nucle|segment|white|grey|gyrus|lobule|corpus|callosum/i.test(p.n)));
// distance along a nerve from its beginning (its point nearest to the brain or spinal cord), in metres, for the running light
function nervePath(m) {
  const g = m.geometry; if (g.attributes.path) return true; const P = g.attributes.position, n = P.count, I = g.index?.array; if (!I || n > 60000) return false;
  const id = new Int32Array(n), key = new Map(), X = []; for (let i = 0; i < n; i++) { const k = `${Math.round(P.getX(i) * 5e4)},${Math.round(P.getY(i) * 5e4)},${Math.round(P.getZ(i) * 5e4)}`; let j = key.get(k); if (j === undefined) { j = X.length / 3; key.set(k, j); X.push(P.getX(i), P.getY(i), P.getZ(i)); } id[i] = j; }
  const N = X.length / 3, nb = Array.from({ length: N }, () => new Set()); for (let i = 0; i < I.length; i += 3) for (let a = 0; a < 3; a++) { const u = id[I[i + a]], v = id[I[i + (a + 1) % 3]]; if (u !== v) { nb[u].add(v); nb[v].add(u); } }
  const mid = sex === 'female' ? -0.0105 : 0, D = new Float32Array(N).fill(Infinity), H = [], dist = (a, b) => Math.hypot(X[a * 3] - X[b * 3], X[a * 3 + 1] - X[b * 3 + 1], X[a * 3 + 2] - X[b * 3 + 2]);
  const push = (d, v) => { let i = H.length; H.push([d, v]); while (i) { const p = (i - 1) >> 1; if (H[p][0] <= H[i][0]) break; [H[p], H[i]] = [H[i], H[p]]; i = p; } };
  const pop = () => { const r = H[0], l = H.pop(); if (H.length) { H[0] = l; let i = 0; for (;;) { let c = 2 * i + 1; if (c >= H.length) break; if (c + 1 < H.length && H[c + 1][0] < H[c][0]) c++; if (H[i][0] <= H[c][0]) break; [H[i], H[c]] = [H[c], H[i]]; i = c; } } return r; };
  const run = () => { while (H.length) { const [d, u] = pop(); if (d > D[u]) continue; for (const v of nb[u]) { const e = Math.fround(d + dist(u, v)); if (e < D[v]) { D[v] = e; push(e, v); } } } };
  let s = 0, best = Infinity; for (let i = 0; i < N; i++) { const q = Math.abs(X[i * 3] - mid) - 0.15 * X[i * 3 + 1]; if (q < best) { best = q; s = i; } } D[s] = 0; push(0, s); run();
  for (let c = 0; c < 60; c++) {                                       // separate pieces go on from the piece beside them
    const un = []; for (let i = 0; i < N; i++) if (D[i] === Infinity) un.push(i); if (!un.length) break; const st = Math.max(1, (N / 700) | 0), us = Math.max(1, (un.length / 500) | 0); let B = [Infinity]; for (let a = 0; a < un.length; a += us) for (let b = 0; b < N; b += st) if (D[b] < Infinity) { const d = dist(un[a], b); if (d < B[0]) B = [d, un[a], b]; } if (B[0] === Infinity) break; D[B[1]] = D[B[2]] + B[0]; push(D[B[1]], B[1]); run();
  }
  const F = new Float32Array(n); for (let i = 0; i < n; i++) F[i] = D[id[i]] < Infinity ? D[id[i]] : 0; g.setAttribute('path', new THREE.BufferAttribute(F, 1)); return true;
}
const CALM = matchMedia('(prefers-reduced-motion: reduce)'); let pulseId = null, pulseT = 0;
function pulse(now) {                                                   // the light runs for some seconds after a nerve is chosen, then stays still
  if (selected !== pulseId) { pulseId = selected; pulseT = now; const m = selected && meshOf.get(selected); if (m?.material === MAT.nerve) { let x = 0; const a = m.geometry.attributes.path.array; for (let i = 0; i < a.length; i++) if (a[i] > x) x = a[i]; PULSE.value.y = Math.max(0.03, x * 0.6); } }
  if (!selected || CALM.matches || now - pulseT > 12000 || meshOf.get(selected)?.material !== MAT.nerve) return; PULSE.value.x = (now - pulseT) / 1900; markDirty();
}

/* ---------------------------------------------------------------- appearance */
// under the pointer a structure keeps its own colour and look, with a soft light on it
let lit = null;
function glow(o) {
  const c = o.clone(); c.onBeforeCompile = o.onBeforeCompile; c.customProgramCacheKey = o.customProgramCacheKey; c.userData = o.userData;
  c.emissive = o.color.clone().lerp(new THREE.Color('#ffffff'), 0.1); c.emissiveIntensity = o.vertexColors ? 0.1 : 0.2; if (c.transparent && c.opacity < 0.75) c.opacity += 0.25;
  lit?.dispose(); return (lit = c);
}
function stateMat(m) {
  const id = m.userData.id, o = plainMat(m); return id === hoverId && !quiz.active && id !== selected && !m.userData.base.userData.glass && !cmpIds.a?.has(id) && !cmpIds.b?.has(id) ? glow(o) : o;   // the skin stays see-through under the pointer
}
function plainMat(m) {
  const id = m.userData.id; if (mot?.active()) return mot.look(m, partById.get(id));
  if (quiz.active && quiz.fb && quiz.fb.has(id)) return quiz.fb.get(id) === 'ok' ? MAT.ok : MAT.bad;
  if (quiz.active && quiz.hi && quiz.hi.has(id)) return MAT.sel;
  if (quiz.active && quiz.mode === 'name' && quiz.hi) return m.userData.ghost;   // everything else fades so the target is visible
  if (!quiz.active) {
    if (cmp.a && cmpIds.a.has(id)) return MAT.cmpA;
    if (cmp.b && cmpIds.b.has(id)) return MAT.cmpB;
    if (study.view()) { if (id === study.view().muscle) return MAT.under; if (id !== selected) return m.userData.base; }
    if (study.only()) return m.userData.base;                          // the named bone keeps its own colour
    if (id === selected) return isNerve(partById.get(id)) && nervePath(m) ? MAT.nerve : MAT.sel;
    if (focusMode && selected) return focusSet?.has(id) ? m.userData.base : m.userData.ghost;
    if (selected && !brainOn && !les.active() && /^(nerves_z|nervous|cord)$/.test(m.userData.sys) && id !== selected && meshOf.get(selected) && isNerve(partById.get(selected))) return MAT.quiet;   // the other nerves step back while the light runs in the chosen one
  }
  if (les.active() && !quiz.active) return les.material(id, m.userData.base);
  return (brainOn && !st0(m) && sec.material(m, partById.get(id))) || m.userData.base;
}
const st0 = (m) => sysState[m.userData.sys].opacity < 1;
const big0 = () => document.body.classList.contains('bigView');
let brainOn = false;                                                  // the brain study view: only the detailed brain is on screen
const studySys = () => sec.getKind() === 'repro' ? ['reproductive', 'repro_s', 'pelvis_mri'] : [sex === 'male' ? 'brain_hra' : 'nervous', 'cord', 'neuro'];
function brainOnly() {
  const all = SYSTEMS.filter(s => sysState[s.id]?.visible).map(s => s.id); if (quiz.active || les.active() || mot?.active()) return false;
  if (all.includes('repro_s') && all.every(s => /^(repro|pelvis_mri)/.test(s))) { sec.setKind('repro'); return true; }
  const v = all.filter(s => s !== 'cord' && s !== 'neuro' && !(s === 'skeletal' && sec.getBones())), b = v.length === 1 && v[0] === (sex === 'male' ? 'brain_hra' : 'nervous'); if (b) sec.setKind('brain'); return b;
}
function replacedNames() {
  const out = new Map();                                              // name -> the detailed layer that takes its place
  for (const s of SYSTEMS) if (s.replaces && sysState[s.id].visible) for (const n of s.replaces) out.set(n, s.id);
  return out;
}
function refreshAll() {
  const was = brainOn, wk = sec.getKind(); brainOn = brainOnly(); if (was !== brainOn || (brainOn && wk !== sec.getKind())) brainMode();
  const repl = replacedNames(), ov = !quiz.active && !les.active() && !brainOn ? study.view() : null;
  for (const s of SYSTEMS) {
    const st = sysState[s.id];
    for (const m of st.meshes) {
      const id = m.userData.id;
      m.visible = mot?.active() ? st.visible && mot.shows(partById.get(id)) : ov ? /^skeletal/.test(s.id) || ov.ids.has(id) || id === ov.muscle : les.active() ? st.visible && les.level(id) > 0 && !hidden.has(id) && !(isoMode && selected && id !== selected) : st.visible && !hidden.has(id) && !(repl.has(partById.get(id).n) && repl.get(partById.get(id).n) !== s.id) && !(quiz.active && quiz.only && id !== quiz.only) && !(isoMode && selected && !quiz.active && id !== selected) && !(!quiz.active && !brainOn && study.isolates(partById.get(id))) && !(brainOn ? sec.hides(partById.get(id)) : s.id === 'repro_s' || s.id === 'pelvis_mri' || s.id === 'neuro' || (s.id === 'cord' && sec.inner(partById.get(id))));
      m.material = stateMat(m);
    }
  }
  if (brainOn) sec.invalidate(); else names3.invalidate();
  if (skinGone) for (const m of sysState.integumentary?.meshes || []) if (m.userData.id !== selected) m.visible = false;
  updateLayerUI(); if (typeof splitK !== 'undefined' && splitK) applySplit(); markScene();
}
function refreshMesh(id) { const m = meshOf.get(id); if (m) m.material = stateMat(m); markDirty(); }

async function setSystemVisible(id, on) {
  if (on) await ensureSystem(id).catch(e => net.isNet(e) ? netMsg(() => setSystemVisible(id, true)) : showError(e));
  sysState[id].visible = on && sysState[id].loaded;
  refreshAll();
  if (id === 'brain_hra' && sysState[id].visible) frameBrain();
}
let layerRun = 0;
async function setLayers(ids) {
  if (mot?.active() && !motOwn) mot.close(true);
  study.off(true); const run = ++layerRun, my = epoch, want = new Set(ids), now = () => run === layerRun && my === epoch, bad = [];
  const first = ids.filter(i => /^(skeletal|integ)/.test(i)), rest = ids.filter(i => !first.includes(i)); first.sort((a, b) => /^integ/.test(a) - /^integ/.test(b));
  const get = (i) => ensureSystem(i).catch(e => { if (net.isNet(e)) bad.push(i); else showError(e); });
  let open = !first.length && null;                                    // null: a picture that needs all its parts at once
  const show = (i) => { if (open === null || !now()) return;            // bones and skin first; every other system appears as soon as it has arrived
    if (!open) { if (!first.includes(i) || !sysState[i].loaded || (/_/.test(i) && first.some((s) => !/_/.test(s)))) return; open = true; for (const s of SYSTEMS) sysState[s.id].visible = want.has(s.id) && sysState[s.id].loaded; }
    else sysState[i].visible = sysState[i].loaded;
    refreshAll(); };
  const lead = first[0] && /^integ/.test(first[0]) && !sysState[first[0]].loaded ? get(first[0]) : Promise.resolve();   // the light outline of the body does not share the line with the large files
  // the large bone file has the whole line for itself; everything else starts when the bones are there
  const big = first.find((i) => i === 'skeletal' && !sysState[i].loaded), bone = big ? lead.then(() => get(big)) : lead;
  const q = [...first, ...rest].map(i => (i === big ? bone : bone.then(() => get(i))).then(() => show(i)));
  await Promise.all(q); if (!now()) return;
  for (const s of SYSTEMS) if (!open || !want.has(s.id)) sysState[s.id].visible = want.has(s.id) && sysState[s.id].loaded;
  refreshAll();
  if (bad.length) netMsg(() => setLayers(ids));
}
function setOpacity(id, v) {
  const st = sysState[id]; st.opacity = v;
  for (const m of st.mats) { const e = v * (m.userData.k ?? 1), g = !!m.userData.glass; m.opacity = e; m.transparent = g || e < 1; m.depthWrite = !g && e >= 1; m.needsUpdate = true; }
  for (const mesh of st.meshes) mesh.castShadow = !mesh.userData.base.userData.glass && v * (mesh.userData.base.userData.k ?? 1) >= 1;
  if (/^skeletal/.test(id)) paleBones();
  markScene();
}
// see-through bones are drawn darker on the light page, where they would melt into the white ground
function paleBones() { const L = document.documentElement.dataset.theme === 'light'; for (const i of ['skeletal', 'skeletal_h', 'skeletal_d']) for (const m of sysState[i]?.mats || []) { const on = L && m.opacity < 1; if (on && !m.userData.c0) { m.userData.c0 = m.color.clone(); m.color.multiplyScalar(0.3); } else if (!on && m.userData.c0) { m.color.copy(m.userData.c0); m.userData.c0 = null; } } }

/* ---------------------------------------------------------------- picking */
const ray = new THREE.Raycaster();
const ndc = new THREE.Vector2();
function visibleMeshes() { const o = []; for (const s of SYSTEMS) { if (quiz.active && quiz.pickSys && !quiz.pickSys.has(s.id)) continue; const st = sysState[s.id]; if (st.visible || study.view()) for (const m of st.meshes) if (m.visible && m.material !== m.userData.ghost && !m.material.userData.sg) o.push(m); } return o; }
let secHit = null;
function pick(cx, cy) {
  const r = canvas.getBoundingClientRect(); if (mot?.active()) return mot.pick(cx - r.left, cy - r.top, renderer, scene, camera, SYSTEMS.flatMap((s) => sysState[s.id].visible ? sysState[s.id].meshes.filter((m) => m.visible) : []));
  ndc.set(((cx - r.left) / r.width) * 2 - 1, -((cy - r.top) / r.height) * 2 + 1);
  ray.setFromCamera(ndc, camera);
  if (brainOn && sec.active()) { const q = sec.pick(ray); secHit = q; sec.highlight(q ? q.label : 0); return q ? q.id : null; }
  secHit = null;
  const hits = ray.intersectObjects(visibleMeshes(), false);
  let faint = null;                                                    // a faint layer does not get in the way of what lies behind it
  for (const h of hits) if (plane.distanceToPoint(h.point) >= 0 || cutAxis === 'off') { if (h.object.userData.sys === 'integumentary' || (h.object.material.transparent && h.object.material.opacity < 0.3)) { faint ??= h.object.userData.id; continue; } return h.object.userData.id; }
  return faint;
}

/* ---------------------------------------------------------------- camera helpers */
let tween = null;
function flyTo(target, pos, ms = 650) {
  tween = { t0: performance.now(), ms, a: controls.target.clone(), b: target.clone(), pa: camera.position.clone(), pb: pos.clone() };
}
function frameBox(box, k = 2.3) {
  const c = box.getCenter(new THREE.Vector3()), s = box.getSize(new THREE.Vector3());
  const d = Math.max(0.25, Math.max(s.x, s.y, s.z) * k);
  const dir = camera.position.clone().sub(controls.target).normalize();
  flyTo(c, c.clone().add(dir.multiplyScalar(d)));
}
// Zooming in: the chosen structure (or the only organ that is switched on) comes to the middle of the screen and stays there;
// in a full picture the point under the mouse stays under the mouse.
const ownZoom = () => !brainOn && !les.active() && !!manifest;
// (the long descending aorta belongs to the heart files; the heart itself is the middle)
function shownBox(core) { const b = new THREE.Box3(); for (const s of SYSTEMS) if (s.id !== 'integumentary' && sysState[s.id].visible) for (const m of sysState[s.id].meshes) if (m.visible && m.material !== m.userData.ghost && !(core ? /descending_aorta|aortic_arch|brachiocephalic|pulmonary_a/ : /descending_aorta/).test(m.userData.id)) b.union(partBox(partById.get(m.userData.id))); return b; }
const small = (b) => !b.isEmpty() && b.getSize(_zv).length() < 0.62 * bodyScale;
const _zv = new THREE.Vector3();
function zoomGoal(cx, cy) {
  const [t, d] = aim(), take = (b) => { const r = b.getSize(new THREE.Vector3()).length() / 2; return d > 1.6 * r || b.distanceToPoint(t) > 0.15 * r ? { p: b.getCenter(new THREE.Vector3()), mid: true } : null; };
  const m = selected && meshOf.get(selected), r = canvas.getBoundingClientRect();
  if (m?.visible && sysState[m.userData.sys].visible && m.userData.sys !== 'integumentary') { const b = partBox(partById.get(selected)), q = b.getCenter(new THREE.Vector3()).project(camera); if (Math.abs(q.x) < 1.05 && Math.abs(q.y) < 1.05) { const g = take(b); if (g) return g; } }
  const all = shownBox(true); if (small(all)) { const g = take(all); if (g) return g; }
  if (cx === undefined) return null;
  ndc.set(((cx - r.left) / r.width) * 2 - 1, -((cy - r.top) / r.height) * 2 + 1); ray.setFromCamera(ndc, camera);
  const h = ray.intersectObjects(visibleMeshes().filter(o => o.userData.sys !== 'integumentary' || !skinGone && SKIN.value > 0.5), false).find(x => cutAxis === 'off' || plane.distanceToPoint(x.point) >= 0); if (!h) return null;
  const zx = camera.getWorldDirection(new THREE.Vector3()), k = zx.dot(_zv.copy(t).sub(ray.ray.origin)) / zx.dot(ray.ray.direction), deep = Math.max(k, h.distance);   // not nearer than now, so that the way to the inner organs stays open
  return { p: ray.ray.at(deep, new THREE.Vector3()), mid: false };
}
let zg = null, zx0 = 0, zy0 = 0, zt = 0;
function pullTo(cx, cy, s) {                                            // s: the zoom step that is about to happen (less than 1 = nearer)
  if (s >= 1 || !ownZoom()) return; const now = performance.now(); if (now - zt > 450 || Math.hypot(cx - zx0, cy - zy0) > 14) { zg = zoomGoal(cx, cy); zx0 = cx; zy0 = cy; } zt = now;
  if (!zg) return; const v = zg.p.clone().sub(controls.target).multiplyScalar(1 - (zg.mid ? s ** 4 : s)); controls.target.add(v); camera.position.add(v);
}
canvas.addEventListener('wheel', (e) => { if (tween) { controls.target.copy(tween.b); camera.position.copy(tween.pb); tween = null; } if (e.deltaY < 0) pullTo(e.clientX, e.clientY, Math.pow(0.95, controls.zoomSpeed * Math.abs(e.deltaY * (e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? 100 : 1) * (e.ctrlKey ? 10 : 1) * 0.01))); }, { capture: true, passive: true });
let pinch = null;
canvas.addEventListener('touchstart', (e) => { pinch = e.touches.length === 2 ? { x: (e.touches[0].clientX + e.touches[1].clientX) / 2, y: (e.touches[0].clientY + e.touches[1].clientY) / 2, d: camera.position.distanceTo(controls.target) } : null; zt = 0; }, { passive: true });
for (const n of ['touchend', 'touchcancel']) canvas.addEventListener(n, () => { pinch = null; }, { passive: true });
controls.addEventListener('change', () => { if (!pinch || tween) return; const d = camera.position.distanceTo(controls.target), s = d / pinch.d; pinch.d = d; if (s < 1) { zt = zt && performance.now(); pullTo(pinch.x, pinch.y, s); } });
// only a small organ is switched on: it fills the picture
function frameSmall() {
  if (!ownZoom() || quiz.active) return; const b = shownBox(); if (!small(b)) return; const [t, d] = aim(), r = b.getSize(new THREE.Vector3()).length() / 2;
  if (d > 6 * r || b.distanceToPoint(t) > 0.3 * r) fitBox(b, camera.position.clone().sub(controls.target));
}
const partBox = (p) => new THREE.Box3(new THREE.Vector3(p.b[0], p.b[1], p.b[2]), new THREE.Vector3(p.b[3], p.b[4], p.b[5]));
const groupBox = (p) => { const b = new THREE.Box3(); for (const i of groupIds(p.n)) b.union(partBox(partById.get(i))); return b; };
const REGIONS_M = {
  whole:   [[0, 0.88, 0], 3.6],
  head:    [[0, 1.55, 0.02], 0.95],
  thorax:  [[0, 1.30, 0], 1.35],
  abdomen: [[0, 1.08, 0], 1.25],
  pelvis:  [[0, 0.90, 0], 1.25],
  rarm:    [[-0.30, 1.12, 0], 1.45],
  larm:    [[0.30, 1.12, 0], 1.45],
  rleg:    [[-0.10, 0.50, 0], 1.9],
  lleg:    [[0.10, 0.50, 0], 1.9],
};
let REGIONS = REGIONS_M, bodyScale = 1;
function goRegion(k) {
  const [t, d0] = REGIONS[k] || REGIONS.whole, d = d0 * (innerWidth > 760 ? { whole: 1, rarm: 0.75, larm: 0.75, rleg: 0.7, lleg: 0.7 }[k] || 0.78 : 1), q = bodyScale; const tv = new THREE.Vector3(...t);
  const dir = camera.position.clone().sub(controls.target).normalize();
  const mx = (p) => (p.b[0] + p.b[3]) / 2, my = (p) => (p.b[1] + p.b[4]) / 2;
  const zone = { rarm: (p) => mx(p) < -0.16 * q && my(p) > 0.6 * q, larm: (p) => mx(p) > 0.16 * q && my(p) > 0.6 * q, rleg: (p) => mx(p) < -0.02 * q && my(p) < 0.92 * q && mx(p) > -0.2 * q, lleg: (p) => mx(p) > 0.02 * q && my(p) < 0.92 * q && mx(p) < 0.2 * q }[k] || null;
  names3.focus(zone); sysFocus = null;
  if (zone) { const b = new THREE.Box3(); for (const p of manifest.parts) if (/^skeletal/.test(p.s) && zone(p)) b.union(partBox(p)); if (!b.isEmpty()) return fitBox(b, dir); }   // the whole limb fills the picture
  if (k === 'whole' || k === 'open') { const b = new THREE.Box3(); for (const p of manifest.parts) if (/^(skeletal|integ)/.test(p.s)) b.union(partBox(p)); if (!b.isEmpty()) return fitBox(b, k === 'open' ? new THREE.Vector3(0, 0.03, 1) : dir, nm.on() ? undefined : innerWidth > 760 ? 40 : 0); }   // the whole body, from the crown to the soles, stands free between the bars
  const rx = REG_RX[k];
  if (rx) { const b = new THREE.Box3(); for (const p of manifest.parts) if (p.s.startsWith('skeletal') && rx.test(p.n)) b.union(partBox(p)); if (!b.isEmpty()) return fitBox(b, dir, nm.on() ? undefined : innerWidth > 760 ? 40 : 0); }   // a region fills the free part of the screen between the bars and beside the panel
  flyTo(tv, tv.clone().add(dir.multiplyScalar(d)));
}
const REG_RX = { head: /frontal bone|parietal|mandible|occipital bone|hyoid|cervical vert/i, thorax: /\brib\b|costal|sternum|manubrium|clavicle|scapula/i, abdomen: /lumbar vert|(tenth|ninth) rib|hip bone|ilium/i, pelvis: /hip bone|ilium|sacrum|coccyx|ischium|pubis/i };
// where the camera is going (a second button may be pressed while it is still on its way)
const aim = () => tween ? [tween.b.clone(), tween.pb.distanceTo(tween.b)] : [controls.target.clone(), camera.position.distanceTo(controls.target)];
function goDir(k) {
  const [t, d] = aim();
  const v = { front: [0, 0.05, 1], back: [0, 0.05, -1], right: [-1, 0.05, 0], left: [1, 0.05, 0], top: [0, 1, 0.001], bottom: [0, -1, 0.001], q34: [-0.75, 0.1, 0.75], side: [-1, 0.05, 0] }[k];
  if (study.only() && !brainOn) return fitBox(partBox(study.only()), new THREE.Vector3(...v));
  flyTo(t, t.clone().add(new THREE.Vector3(...v).normalize().multiplyScalar(d)));
}

/* ---------------------------------------------------------------- section plane */
let cutAxis = 'off';
const AX = { sag: [new THREE.Vector3(1, 0, 0), -0.34, 0.34], cor: [new THREE.Vector3(0, 0, 1), -0.16, 0.16], tra: [new THREE.Vector3(0, 1, 0), 0, 1.74] };
function setBodyScale(k) { bodyScale = k; REGIONS = Object.fromEntries(Object.entries(REGIONS_M).map(([n, [t, d]]) => [n, [t.map(v => v * k), d * k]])); AX.tra[2] = 1.74 * k; }
function applyCut() {
  if (brainOn && cutAxis !== 'off' && sec.ready()) return brainCut();
  sec.hide();
  const flip = $('#cutFlip').checked, v = +$('#cutPos').value / 1000;
  if (cutAxis === 'off') { plane.normal.set(1, 0, 0); plane.constant = 1e4; }
  else {
    const [n, lo, hi] = AX[cutAxis]; const pos = lo + (hi - lo) * v;
    plane.normal.copy(n).multiplyScalar(flip ? -1 : 1);
    plane.constant = flip ? pos : -pos;            // keeps points with n·x >= pos  (or <= when flipped)
  }
  const side = cutAxis === 'off' ? THREE.FrontSide : THREE.DoubleSide;
  names3.invalidate();
  for (const m of [...allMats, gtao.normalMaterial]) { if (m.side !== side) { m.side = side; m.needsUpdate = true; } }
  markScene();
}

const refLabel = (c) => /^FMA\d+/.test(c) ? `FMA ID: ${c}` : /^UBERON:/.test(c) ? `UBERON: ${c.slice(7)}` : '';
/* ---------------------------------------------------------------- selection + info */
const infoEl = $('#info');
function select(id, { zoom = false } = {}) {
  if (id && mot?.active()) mot.close(true);
  const prev = selected; selected = id;
  focusSet = null; if (!id) { focusMode = false; isoMode = false; }
  infoEl.hidden = !id; document.body.classList.toggle('hasInfo', !!id);
  if (id) {
    const p = partById.get(id), s = SYS[p.s];
    $('#infoSys').textContent = sysLabel(p.ds || p.s); $('#infoSys').style.background = s.color;
    const shown = dn(p.n); $('#infoName').textContent = shown;
    const la = latinOf(p.n); $('#infoLa').textContent = la && lang() !== 'la' ? `TA: ${la}` : '';
    const a = [shown !== p.n ? `${t('en_name')}: ${p.n}` : '', [p.a, alias(p.n)].filter(Boolean).length ? `${t('also_called')}: ${[p.a, alias(p.n)].filter(Boolean).join('; ')}` : ''].filter(Boolean).join('  \u00b7  ');
    $('#infoAlt').textContent = a;
    const side = /\bleft\b/i.test(p.n) ? t('left_side') : /\bright\b/i.test(p.n) ? t('right_side') : '';
    { const b = groupBox(p), z = b.getSize(new THREE.Vector3()); const cm = (v) => (v * 100).toFixed(1);
      $('#infoDim').innerHTML = `${escapeHtml(t('dims'))}: <b>${cm(z.x)} × ${cm(z.z)} × ${cm(z.y)} cm</b>`; }
    $('#infoMeta').textContent = [side, refLabel(p.c), p.src ? `${t('source')}: ${p.src}` : ''].filter(Boolean).join('  \u00b7  ');
    $('#bFocus').classList.toggle('on', focusMode); $('#bIso').classList.toggle('on', isoMode);
    if (zoom) frameBox(partBox(p), innerWidth > 760 && !brainOn ? 3.4 : 2.3);
  }
  study.fill(id); goLinks(id); { const p = id && partById.get(id), ok = p && !zoom && !les.active() && !brainOn && !quiz.active && !dissecting && !nm.test() && !mot?.active() && $('#cmp').hidden && $('#quizPanel').hidden; ok ? bones.ask(p) : bones.hide(); }
  if (prev && prev !== id) refreshMesh(prev);
  refreshAll();
}
// from the structure straight to its photographs and to its place in the other atlases (data-les/go.json, tools/golinks.py)
let goTab = null;
async function goLinks(id) {
  const el = $('#infoGo'), p = id && partById.get(id); el.hidden = true; el.replaceChildren(); if (!p) return;
  goTab ??= net.json(`data-les/go.json?v=${DATA_VER}`).catch(() => { goTab = null; return null; }); const T = await goTab, r = T && T.rows[T.ix[p.n]]; if (!r || selected !== id) return;
  const A = 'https://hesham977.github.io/Virtual-', add = (txt, sub, href, fn) => { const e = document.createElement('a'); e.href = href; e.textContent = txt; if (sub) { const s = document.createElement('small'); s.textContent = sub; e.append(s); } if (fn) e.onclick = (v) => { v.preventDefault(); Promise.resolve(fn()).catch(showError); }; el.append(e); };
  if (r[1]) add(t('gal'), String(r[1]), r[1] > 1 ? '#library=' + encodeURIComponent(r[0]) : '#photo=' + r[2], r[1] > 1 ? async () => (await libLoad()).open(r[0], true) : null);
  if (ext.WEB) { if (r[3]) add(t('histo') + ' ↗', '', `${A}Histology-Atlas/#${r[3]}`); if (r[4]) add(t('embryo') + ' ↗', '', `${A}Embryology-Atlas/#structure=${r[4]}`); if (r[5]) add(t('rad_nav') + ' ↗', r[6], `${A}Radiology-Atlas/#scene=${r[5]}`); }
  el.hidden = !el.children.length; el.setAttribute('aria-label', t('lib_title')); resize();
}
$('#infoClose').onclick = () => select(null);
$('#bZoom').onclick = () => selected && frameBox(partBox(partById.get(selected)));
$('#bFocus').onclick = () => { focusMode = !focusMode; if (focusMode) isoMode = false; $('#bFocus').classList.toggle('on', focusMode); $('#bIso').classList.toggle('on', isoMode); refreshAll(); };
$('#bIso').onclick = () => { isoMode = !isoMode; if (isoMode) focusMode = false; $('#bIso').classList.toggle('on', isoMode); $('#bFocus').classList.toggle('on', focusMode); refreshAll(); };
$('#bHide').onclick = () => { if (!selected) return; hidden.add(selected); select(null); };
$('#bLabel').onclick = () => selected && addPin(selected);
$('#restoreBtn').onclick = () => { hidden.clear(); refreshAll(); if (dissecting) disShow(); };
// Dissection: every click takes one structure away; the last one, or all, can be put back
let dissecting = false; const taken = [];
function disShow() { $('#disBar').hidden = !dissecting; $('#disBtn').classList.toggle('on', dissecting); while (taken.length && !hidden.has(taken.at(-1))) taken.pop(); const p = taken.length && partById.get(taken.at(-1)); $('#disMsg').textContent = p ? `${taken.length}  ·  ${dn(p.n)}` : t('dis_tip'); $('#disUndo').disabled = $('#disAll').disabled = !taken.length; }
function disTake(id) { if (!id) return; hidden.add(id); taken.push(id); hoverId = null; tipEl.hidden = true; refreshAll(); disShow(); }
function disBack() { const id = taken.pop(); if (id) { hidden.delete(id); refreshAll(); } disShow(); }
$('#disBtn').onclick = () => { dissecting = !dissecting; if (dissecting) { select(null); if (nm.test()) nm.toggleTest(); } disShow(); };
$('#disUndo').onclick = disBack; $('#disAll').onclick = () => { for (const id of taken) hidden.delete(id); taken.length = 0; refreshAll(); disShow(); }; $('#disEnd').onclick = () => { dissecting = false; disShow(); };
addEventListener('keydown', (e) => { if (dissecting && (e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'z') { e.preventDefault(); disBack(); } });

/* ---------------------------------------------------------------- pinned labels */
const labelsEl = $('#labels');
function addPin(id) {
  if (pins.has(id) || quiz.active) return;
  const p = partById.get(id);
  const el = document.createElement('div'); el.className = 'lb';
  el.innerHTML = '<u></u><i></i><span></span>'; el.lastChild.textContent = dn(p.n); el.dataset.n = p.n;
  el.lastChild.title = 'Click to remove'; el.lastChild.onclick = () => { el.remove(); pins.delete(id); markDirty(); };
  labelsEl.appendChild(el); pins.set(id, el); markDirty();
}
$('#clearLabels').onclick = () => { for (const el of pins.values()) el.remove(); pins.clear(); markDirty(); };
const _v = new THREE.Vector3();
function updatePins() {
  const w = canvas.clientWidth, h = canvas.clientHeight; let k = 0;
  for (const [id, el] of pins) {
    const b = partBox(partById.get(id)); b.getCenter(_v).project(camera);
    const vis = _v.z < 1 && Math.abs(_v.x) < 1.05 && Math.abs(_v.y) < 1.05 && meshOf.get(id)?.visible;
    el.style.display = vis ? '' : 'none'; if (!vis) continue;
    const x = (_v.x * 0.5 + 0.5) * w, y = (-_v.y * 0.5 + 0.5) * h;
    const dx = 34, dy = -26 - (k++ % 3) * 14, len = Math.hypot(dx, dy);
    el.style.transform = `translate(${x}px,${y}px)`;
    const u = el.children[0]; u.style.width = len + 'px'; u.style.transform = `rotate(${Math.atan2(dy, dx)}rad)`;
    const sp = el.children[2]; sp.style.left = dx + 'px'; sp.style.top = (dy - 12) + 'px';
  }
}

/* ---------------------------------------------------------------- screenshot */
$('#shotBtn').onclick = () => {
  // Render off-screen at up to 4x the screen resolution (bounded by the GPU limits and ~24 megapixels), then draw the labels on top.
  const w = innerWidth, h = innerHeight, pr0 = renderer.getPixelRatio(), gl = renderer.getContext();
  const maxSide = Math.min(gl.getParameter(gl.MAX_RENDERBUFFER_SIZE), gl.getParameter(gl.MAX_TEXTURE_SIZE), 8192);
  let k = Math.min(4, maxSide / Math.max(w, h), Math.sqrt(24e6 / (w * h))); k = Math.max(pr0, Math.floor(k * 4) / 4);
  const white = $('#shotWhite').checked;
  try {
    renderer.setPixelRatio(k); renderer.setSize(w, h, false); composer.setPixelRatio(k); composer.setSize(w, h);
    renderer.shadowMap.needsUpdate = true;
    if (aoOn && !sec.active() && !mot?.active()) drawAO(); else renderer.render(scene, camera);
    const c = document.createElement('canvas'); c.width = canvas.width; c.height = canvas.height;
    const g = c.getContext('2d'); g.fillStyle = white ? '#ffffff' : '#0f1722'; g.fillRect(0, 0, c.width, c.height); g.drawImage(canvas, 0, 0);
    const sx = c.width / canvas.clientWidth; g.font = `600 ${13 * sx}px system-ui,sans-serif`; g.textBaseline = 'middle';
    for (const [, el] of pins) {
      if (el.style.display === 'none') continue;
      const m = /translate\(([-\d.]+)px,\s*([-\d.]+)px\)/.exec(el.style.transform); if (!m) continue;
      const x = +m[1] * sx, y = +m[2] * sx, sp = el.children[2], dx = parseFloat(sp.style.left) * sx, dy = (parseFloat(sp.style.top) + 12) * sx;
      g.strokeStyle = white ? '#1b2430' : '#fff'; g.lineWidth = 1.2 * sx; g.beginPath(); g.moveTo(x, y); g.lineTo(x + dx, y + dy); g.stroke();
      g.fillStyle = '#ffb347'; g.beginPath(); g.arc(x, y, 4 * sx, 0, 7); g.fill();
      const t = sp.textContent, tw = g.measureText(t).width + 14 * sx;
      g.fillStyle = 'rgba(8,12,18,.9)'; g.fillRect(x + dx, y + dy - 11 * sx, tw, 22 * sx);
      g.fillStyle = '#fff'; g.fillText(t, x + dx + 7 * sx, y + dy);
    }
    if (brainOn) sec.drawOn(g, sx, white); else names3.drawOn(g, sx, white);
    c.toBlob(b => { const a = document.createElement('a'); a.href = URL.createObjectURL(b); a.download = `anatomy-atlas-${c.width}x${c.height}.png`; a.click(); setTimeout(() => URL.revokeObjectURL(a.href), 4000); });
  } catch (e) { showError(e); }
  finally { renderer.setPixelRatio(pr0); renderer.setSize(w, h, false); composer.setPixelRatio(pr0); composer.setSize(w, h); markScene(); }
};
$('#aoOn').onchange = (e) => { aoOn = e.target.checked; markDirty(); };

/* ---------------------------------------------------------------- UI: layers, presets, search */
/* One row per kind of structure. In the female body a row can drive two data layers (real HRA female data + parts adapted from the male reference); the tooltip says which is which. */
const LAYER_GROUPS = [
  { label: 'Bones', ids: ['skeletal', 'skeletal_h', 'skeletal_d'] },
  { label: 'Cartilage & ligaments', ids: ['connective', 'connective_h'] },
  { label: 'Muscles', ids: ['muscular', 'muscular_h', 'muscular_z'] },
  { label: 'Arteries', ids: ['arterial', 'arterial_h', 'arterial_z', 'arterial_d'] }, { label: 'Veins', ids: ['venous', 'venous_h', 'venous_z', 'venous_d'] }, { label: 'Joints & ligaments', ids: ['joints_z', 'joints_d'] }, { label: 'Fascia, bursae & tendon sheaths', ids: ['fascia_z', 'fascia_d'] }, { label: 'Lymphatic', ids: ['lymphatic', 'nodes_z'] }, { label: 'Endocrine', ids: ['endocrine', 'endocrine_z'] },
];
function layerRows() {
  const rows = [], done = new Set();
  for (const s of SYSTEMS) {
    if (done.has(s.id) || !manifest.systems[s.id] || s.id === 'repro_s' || s.id === 'pelvis_mri' || s.id === 'neuro' || s.id === 'variants_z') continue;   // the last ones belong to the study view
    const g = LAYER_GROUPS.find(g => g.ids.includes(s.id));
    const ids = (g ? g.ids : [s.id]).filter(i => manifest.systems[i]);
    ids.forEach(i => done.add(i));
    let tip = '';
    if (sex === 'female' && ids.length > 1 && !/^(joints|fascia)/.test(ids[0])) tip = ids.map(i => `${manifest.systems[i].count} ${SYS[i].label.split(': ')[1] || ''}`).join(' + ') + '. Parts adapted from the male reference are an approximation.';
    else if (sex === 'female' && g && ids[0].endsWith('_h')) tip = 'Adapted from the male reference: an approximation.';
    rows.push({ ids, label: sysLabel(g ? (SYS[g.ids[0].replace(/_[hz]$/, '')] ? g.ids[0].replace(/_[hz]$/, '') : g.ids[0]) : s.id), color: s.color, opacity: s.opacity ?? 1, count: ids.reduce((n, i) => n + manifest.systems[i].count, 0), tip });
  }
  return rows;
}
function buildLayerUI() {
  const ul = $('#layers'); ul.innerHTML = '';
  for (const r of layerRows()) {
    const li = document.createElement('li'); li.dataset.ids = r.ids.join(' ');
    if (r.tip) li.title = r.tip;
    const icoId = r.ids[0].replace(/_[hz]$/, ''); const hasIco = ICONS.has(icoId);
    li.innerHTML = `<div class="lr">${hasIco ? `<img class="ico" src="icons/${icoId}.png" alt="" loading="lazy">` : `<i class="dot" style="background:${r.color}"></i>`}<span class="nm"></span><input type="checkbox" class="sw"><button class="more" aria-label="${t('opacity')}"><svg viewBox="0 0 24 24"><path d="m9 6 6 6-6 6"/></svg></button></div>
      <div class="op"><span>${t('opacity')}</span><input type="range" min="5" max="100" value="${Math.round(r.opacity * 100)}"></div>`;
    li.querySelector('.nm').innerHTML = `${escapeHtml(r.label)}<small>${r.count}</small><span class="busy"></span>`;
    const cb = li.querySelector('.sw'); cb.setAttribute('aria-label', r.label);
    cb.onchange = () => { const on = cb.checked; return Promise.all(r.ids.map(i => setSystemVisible(i, on))).then(frameSmall); };
    li.querySelector('.nm').onclick = () => { cb.checked = !cb.checked; cb.onchange(); };
    li.querySelector('.more').onclick = () => li.classList.toggle('open');
    li.querySelector('.op input').oninput = (e) => r.ids.forEach(i => setOpacity(i, +e.target.value / 100));
    ul.appendChild(li);
  }
  buildSceneChips();
}
const ICONS = new Set(['arterial', 'cardiac', 'connective', 'digestive', 'endocrine', 'integumentary', 'lymphatic', 'muscular', 'nervous', 'prostate_hra', 'reproductive', 'respiratory', 'sensory', 'skeletal', 'urinary', 'venous']);
function escapeHtml(x) { return String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c])); }
function sysLabel(id) {
  if (id === 'integumentary' && sex === 'female') return t('L_integumentary_f');
  const k = 'L_' + id.replace(/_[hz]$/, ''); const v = t(k); return v === k ? SYS[id].label : v;
}
function updateLayerUI() {
  for (const li of document.querySelectorAll('#layers li')) { const ids = li.dataset.ids.split(' '); li.querySelector('.sw').checked = ids.some(i => sysState[i].visible || !!sysState[i].loading); }
  updateScene();
}
/* Scene bar: the current view's name and one-tap extra layers, as on the best atlases. */
const SCENE_ADD = ['muscular', 'arterial', 'venous', 'nervous', 'lymphatic', 'connective'];
function buildSceneChips() {
  const box = $('#sceneChips'); box.innerHTML = '';
  for (const id of SCENE_ADD) {
    const ids = (id === 'nervous' ? ['nervous', 'nerves_z'] : id === 'connective' ? ['connective', 'connective_h', 'joints_z', 'joints_d'] : LAYER_GROUPS.find(g => g.ids.includes(id))?.ids || [id]).filter(i => manifest.systems[i]); if (!ids.length) continue;
    const b = document.createElement('button'); b.dataset.ids = ids.join(' ');
    b.innerHTML = `<i style="background:${SYS[id].color}"></i><span></span>`;
    b.onclick = () => { const on = !ids.some(i => sysState[i].visible); Promise.all(ids.map(i => setSystemVisible(i, on))); };
    box.appendChild(b);
  }
  updateScene();
}
function updateScene() {
  for (const b of document.querySelectorAll('#sceneChips button')) {
    const ids = b.dataset.ids.split(' '), on = ids.some(i => sysState[i] && (sysState[i].visible || sysState[i].loading));
    b.classList.toggle('on', on); b.lastChild.textContent = (on ? '' : '+ ') + sysLabel(ids[0]);
  }
  const vis = new Set(SYSTEMS.filter(s => sysState[s.id] && (sysState[s.id].visible || sysState[s.id].loading)).map(s => s.id));
  let name = t('custom'), best = null;
  for (const [k, v] of Object.entries(PRESETS)) { if (k === 'organs') continue; if (v.length && v.length === vis.size && v.every(i => vis.has(i))) best = k; }
  if (best) name = t('p_' + (best));
  $('#sceneName').textContent = name;
  for (const b of $('#presets').children) b.classList.toggle('on', b.dataset.p === best);
}
// Brain view: only the detailed brain, framed close, with the orbit centre on the brain so it turns around itself.
function brainBox() { const b = new THREE.Box3(); for (const p of manifest.parts) if (p.s === 'brain_hra' || p.id.startsWith('Allen_')) b.union(partBox(p)); return b; }
function frameBrain() { if (!brainOn) { const b = brainBox(); if (!b.isEmpty()) frameBox(b, 1.7); return; } brainLook(sec.getMode() === 'sec' ? null : brainDir); }
async function reproView(m) { sec.setBones(false); sec.setKind('repro'); await setLayers(['reproductive', 'repro_s']); select(null); if (cutAxis !== 'off') { $('#cutFlip').checked = false; setCut('off'); } brainDir = 'ant'; brainSet(m || (sec.modes().some((e) => e[0] === 'r_ute') ? 'r_ute' : 'r_org')); }   // the woman opens with the uterus, tubes and ovaries: the whole organs are small
async function brainView() {
  if (sec.getKind() !== 'brain') brainDir = 'rl'; sec.setKind('brain'); await sec.load().catch(showError); sec.setBones(false); await setLayers([sex === 'male' ? 'brain_hra' : 'nervous', 'cord']); select(null); if (sec.getMode() !== 'gyri' || cutAxis !== 'off') brainSet('gyri'); else frameBrain(); }

/* ---------------------------------------------------------------- brain study view: gyri, lobes, functional areas, ventricles, brain stem, sections */
let brainDir = 'rl';
const BDIR = { rl: ['Right side', [-1, 0.12, 0.05]], ll: ['Left side', [1, 0.12, 0.05]], md: ['Medial surface', [1, 0.04, 0.02]], sup: ['Superior', [0, 1, -0.32]], inf: ['Inferior', [0, -1, 0.33]], ant: ['Anterior', [0, 0.2, 1]], post: ['Posterior', [0, 0.1, -1]], ob: ['Oblique', [0.75, 0.25, 0.8]], ob3: ['Oblique', [-0.75, 0.45, 0.6]], ob2: ['Oblique', [0.55, -0.8, 0.45]], ob4: ['Oblique', [0.35, -0.42, 1]] };
// one side view is enough where both sides look alike
const BVIEWS = { gyri: ['rl', 'md', 'sup', 'inf', 'ant', 'post'], lobes: ['rl', 'md', 'sup', 'inf', 'ant', 'post'], func: ['ll', 'rl', 'md', 'sup', 'inf'], vent: ['rl', 'ant', 'sup'], stem: ['ant', 'post', 'rl'], nerves: ['ant', 'inf', 'rl', 'post'], nuc: ['post', 'rl'], cord: ['post', 'ant', 'rl'], motor: ['ant', 'rl'], sens: ['post', 'rl'], art: ['inf', 'rl', 'md', 'ant', 'post', 'sup'], dura: ['rl', 'ob3', 'sup', 'post', 'inf'], wm: ['rl', 'sup', 'ant'], bg: ['rl', 'ant', 'sup'], thal: ['rl', 'sup', 'ant'], hypo: ['rl', 'ant'], limb: ['rl', 'ob3', 'sup'], ret: ['post', 'rl'], tr: ['post', 'ant', 'rl', 'sup', 'inf'], cbl: ['post', 'sup', 'inf', 'ant', 'rl'], csf: ['rl', 'ant', 'sup'], cbt: ['post', 'rl'], desc: ['ant', 'rl'], vis: ['sup', 'rl', 'inf'], aud: ['post', 'rl', 'sup'], olf: ['inf', 'rl'],
  r_org: ['ant', 'rl', 'post', 'sup'], r_med: ['md'], r_tes: ['rl', 'ant'], r_cord: ['ant', 'post'], r_cs: ['ant'], r_pen: ['ob', 'll', 'inf'], r_ps: ['ant'], r_ure: ['ant'], r_per: ['inf', 'ob2'], r_ute: ['post', 'ant'], r_ova: ['post'], r_vul: ['inf', 'ob2'], r_cli: ['inf', 'ant', 'rl', 'post'], r_uts: ['post', 'ant'], r_mri: ['ant', 'post', 'rl', 'sup', 'inf'] };
sec.init({ net, THREE, scene, camera, controls, canvas, renderer, markDirty, mkMat, inflate, ver: DATA_VER, clip: clipPlanes, partById, meshes: () => visibleMeshes().filter(m => studySys().includes(m.userData.sys)), sex: () => sex,
  busy: () => !brainOn || xsec.isOpen() || figs.isOpen() || quiz.active || !['', 'explore'].includes(document.body.dataset.tab || ''), area: brainArea, extent: brainExtent });
// the list of lecture topics opens pictures, photographs, questions and the other atlases
figs.init({ go: async (k, v) => {
  if (k === 'm') { const [m, z] = v.split(':'); brainSet(m, null, z); }
  else if (k === 'x') { brainSet('cord'); setTimeout(() => xsec.open(), 60); }
  else if (k === 'g') { setTab('gal'); for (let i = 0; i < 100 && !(galMod && $('#galN').textContent); i++) await new Promise(f => setTimeout(f, 80)); const q = $('#galQ'); q.value = v.replace(/\+/g, ' '); q.dispatchEvent(new Event('input')); }
  else if (k === 'q') { await openQuiz('mcq'); await qbLoad(); for (const b of $('#qbSets').children) b.classList.toggle('on', b.dataset.s === 'neuro'); }
  else if (k === 'c') openQuiz('case');
  else window.open(`https://hesham977.github.io/Virtual-${k === 'e' ? 'Embryology' : 'Histology'}-Atlas/`, '_blank', 'noopener');
} });
// names on all the other 3D pictures: free area beside the picture, below the bar on the right and above the study bar
names3.init({ THREE, scene, camera, controls, canvas, renderer, markDirty, clip: clipPlanes, partById, meshes: visibleMeshes, dn, lang, scale: () => bodyScale, selected: () => selected, fat: () => FAT.value, dens: () => densK, marks: () => les.active() ? les.getMarks() : study.namedMarks(), only: () => !les.active() && study.only(), unnamed: les.unnamed, lesson: les.active,
  busy: () => brainOn || quiz.active || mot?.active() || !manifest || document.body.classList.contains('rad') || document.body.classList.contains('gal') || !$('#quizPanel').hidden,
  area: () => {
    const w = innerWidth, h = innerHeight, wide = w > 760, rtl = document.documentElement.dir === 'rtl', big = document.body.classList.contains('bigView'), open = wide && !big && !$('#side').classList.contains('closed'), pad = open ? $('#side').offsetWidth + 24 : 10;
    const R = (q) => { const e = $(q), b = e && !e.hidden ? e.getBoundingClientRect() : null; return b && b.height ? b : null; }, sb = R('#sceneBar'), st = R('#studyBar'), hi = R('#hints'), inf = R('#info'), lc = R('#lesCard'), lb = R('#lesBar'), cp = R('#cmp'), sl = R('#sliceCtl'), pd = big ? R('#pad') : null, low = h < 481 && w > h, vb = sb && wide && !low, stL = vb && st, T = lb ? lb.bottom + 22 : (big ? 0 : $('#top').offsetHeight) + 18, sa = low ? null : R('#sliceAxis'), T2 = !low && (sb || sa) ? Math.max(T, (vb ? 0 : sb?.bottom || 0) + 20, (sa?.bottom || 0) + 16) : T;
    let l = rtl ? 10 : pad, r = w - (rtl ? pad : lb && wide ? 50 : 12), b = Math.min(st && !stL ? st.top - 14 : h - (stL ? 38 : 24), wide && R('#disBar') ? R('#disBar').top - 14 : h, hi && wide && !stL ? hi.top - 8 : h, lc && !wide && !low ? lc.top - 10 : h, inf && !wide && !low && inf.top > h * 0.3 ? inf.top - 10 : h); if (low && sb) { if (sb.left < w / 2) l = Math.max(l, sb.right + 8); else r = Math.min(r, sb.left - 8); } if (wide || low) for (const q of [vb && sb, inf, lc, cp, sl, pd, sl && R('#sLabel')]) if (q) { if (q.left > w * 0.55) r = Math.min(r, q.left - 12); else if (q.right < w * 0.45 && q.right > l) l = q.right + 12; }
    if (!wide && sl) { if (sl.left > w / 2) r = Math.min(r, sl.left - 6); else l = Math.max(l, sl.right + 6); }      // phone: names keep clear of the slice slider
    const by = low || stL ? h : Math.min(...(wide ? ['#zBig'] : ['#mCenter', '#mBig']).map((q) => { const y = R(q)?.top; return y > h / 2 ? y : h; })) - 14, e = Math.max(Math.min(b, by), T2 + 120); return { l, r, [rtl ? 'bl' : 'br']: e, tl: wide && !rtl && !sa ? T : T2, tr: wide && rtl && !sa ? T : T2, b: Math.max(b, T2 + 120), low: T2, bar: wide && sb && !vb ? [sb.left, sb.right] : null };
  } });
// lectures: the topics of the course as ready 3D pictures (lessons.js, data-les)
let lesBack = null;
les.init({ THREE, net, ver: DATA_VER, manifest: () => (swapping ? null : manifest), part: (id) => partById.get(id), partBox, mkMat, jitter, drop: (m) => { allMats.delete(m); m.dispose(); }, setLayers, refresh: refreshAll, fitBox, select, selected: () => selected, sex: () => sex, area: () => names3.area(), body: (b) => openBody(b), error: showError, tip: (n, x, y) => { if (n) showTip(n, '', '#f0cd8f', x, y); else tipEl.hidden = true; },
  clear: () => { study.off(true); names3.reset(); },
  enter: () => { dissecting = false; taken.length = 0; disShow(); if (splitK) setSplit(0); if (quiz.active || !$('#quizPanel').hidden || (document.body.dataset.tab || 'explore') !== 'explore' || document.body.classList.contains('rad')) setTab('explore'); if (cutAxis !== 'off') { $('#cutFlip').checked = false; setCut('off'); } lesBack = { side: !$('#side').classList.contains('closed') }; controls.minDistance = 0.03; controls.zoomToCursor = true; hidden.clear(); names3.focus(null); sysFocus = null; boneLook(''); $('#side').classList.add('closed'); resize(); },
  leave: () => { names3.reset(); controls.minDistance = 0.04; controls.zoomToCursor = false; if (lesBack?.side) $('#side').classList.remove('closed'); lesBack = null; resize(); select(null); setLayers(PRESETS.overview).then(() => $('#zReset').onclick()); },
  link: (k, v) => lesLink(k, v) });
async function lesLink(k, v) {
  if (k === 'gal') { les.close(); setTab('gal'); for (let i = 0; i < 100 && !(galMod && $('#galN').textContent); i++) await new Promise(f => setTimeout(f, 80)); const q = $('#galQ'); q.value = ''; q.dispatchEvent(new Event('input')); [...$('#galR').children].find(b => b.textContent.startsWith(v))?.click(); }
  else if (k === 'brain') { les.close(); await brainView(); const [m, z] = v.split(':'); brainSet(m, null, z); }
  else if (k === 'repro') { les.close(); reproView(v); }
  else if (k === 'model') { les.close(); location.hash = ''; location.hash = 'model=' + v; }
  else if (k === 'dia') figs.open(v);   // a diagram opens over the lecture; closing it leads back to the same topic
  else if (k === 'lec') { const [m, l, i] = v.split('.'); les.go(m, l - 1, i - 1); }
  else if (k === 'mcq') { les.close(); await openQuiz('mcq'); await qbLoad(); if (v) for (const b of $('#qbSets').children) b.classList.toggle('on', b.dataset.s === v); }
  else if (k === 'case') { les.close(); openQuiz('case'); }
  else window.open(`https://hesham977.github.io/Virtual-${{ histo: 'Histology', embryo: 'Embryology', rad: 'Radiology' }[k]}-Atlas/`, '_blank', 'noopener');
}
$('#nameBtn').onclick = nm.toggle; $('#testBtn').onclick = nm.toggleTest;
const nameButtons = () => { $('#nameBtn').classList.toggle('on', nm.all()); { const s = $('#nameBtn span'); if (s) s.textContent = t(nm.all() ? 'nm_off' : 'nm_show'); } $('#testBtn').classList.toggle('on', nm.test()); for (const [b, k] of [['#nameBtn', nm.all() ? 'nm_tip_on' : 'nm_tip_off'], ['#testBtn', 'nm_tip_test']]) $(b).title = t(k); };
nm.init({ area: () => names3.area(), names: () => les.names() || (brainOn ? sec.names() : names3.names()), busy: () => quiz.active || !['', 'explore'].includes(document.body.dataset.tab || '') || !$('#lesMenu').hidden });
nm.onChange(() => { nameButtons(); names3.reset(); study.draw(); les.renames(); tipEl.hidden = true; if (brainOn) { sec.draw(); sec.invalidate(); brainBar(); } markDirty(); });
const topicFly = new THREE.Vector3();
study.init({ THREE, net, ver: DATA_VER, camera, controls, sex: () => sex, part: (id) => partById.get(id), parts: () => manifest?.parts || [], partBox, mesh: (id) => meshOf.get(id), selected: () => selected, lesson: les.active, lessonMarks: les.getMarks, brain: () => brainOn, topics: les.topicsFor, refresh: refreshAll, names: () => names3.invalidate(),
  busy: () => brainOn || quiz.active || mot?.active() || !manifest || !!document.querySelector('body.rad,body.gal,body.xray') || !$('#quizPanel').hidden,
  toScreen: (v) => { v.project(camera); return { x: (v.x * 0.5 + 0.5) * canvas.clientWidth, y: (-v.y * 0.5 + 0.5) * canvas.clientHeight, z: v.z }; },
  firstHit: (o, d) => { ray.set(o, d); const h = ray.intersectObjects(visibleMeshes().filter(m => !m.material.transparent), false).find(q => cutAxis === 'off' || plane.distanceToPoint(q.point) >= 0); return h ? h.distance : null; },
  layout: () => resize(), zoomTo: (P, p, ids, dir) => { resize(); const b = new THREE.Box3(); if (P?.length) { for (const q of P) b.expandByPoint(q); b.union(partBox(p)); } else { b.copy(partBox(p)); for (const i of ids || []) b.union(partBox(partById.get(i))); } fitBox(b, dir || camera.position.clone().sub(controls.target)); },
  lookAt: (at, n, p) => { const s = partBox(p).getSize(topicFly).length(), dir = n ? n.clone() : camera.position.clone().sub(controls.target).normalize(); dir.y *= 0.55; if (dir.lengthSq() < 0.05) dir.set(0, 0.3, 1); dir.normalize(); fitBox(new THREE.Box3().setFromCenterAndSize(at, new THREE.Vector3().setScalar(Math.min(0.42, Math.max(0.07, s * 0.55)))), dir, 20); },
  need: async (L) => { L = L.filter(i => manifest.systems[i]); const my = epoch; let ok = true; await Promise.all(L.map(i => ensureSystem(i).catch(() => { ok = false; }))); return ok && my === epoch; },
  lecture: (m, l, i) => les.go(m, +l, +i), preset: (p) => { select(null); $(`#presets [data-p=${p}]`).click(); }, resized: () => names3.invalidate() });
nameButtons();
controls.addEventListener('change', () => names3.invalidate());
function brainArea() {
  const w = innerWidth, h = innerHeight, wide = w > 760 || h < 481, rtl = document.documentElement.dir === 'rtl', open = wide && !$('#side').classList.contains('closed'), pad = open ? $('#side').offsetWidth + 24 : 10, sl = cutAxis !== 'off' ? (wide ? 112 : 62) : 12;
  const pd = document.body.classList.contains('bigView') && wide ? $('#pad').getBoundingClientRect() : null, L = Math.max(rtl ? sl : big0() ? 10 : pad, pd?.width && pd.left < w / 2 ? pd.right + 8 : 0), Rr = Math.min(w - (rtl ? (big0() ? 10 : pad) : sl), pd?.width && pd.left > w / 2 ? pd.left - 8 : w);
  const tc = w > 1000 && document.getElementById('trCard')?.offsetWidth; return { l: tc && rtl ? L + tc + 14 : L, r: tc && !rtl ? Rr - tc - 14 : Rr, t: $('#brainBar').getBoundingClientRect().bottom + 16, b: wide ? h - (tc ? 16 : h < 481 ? 14 : 34) : h - (document.getElementById('trCard') ? h * 0.36 : selected ? Math.max(150, h * 0.27) : 72) };
}
function brainExtent() {
  const e = { l: 1e9, r: -1e9, t: 1e9, b: -1e9 }, w = canvas.clientWidth, h = canvas.clientHeight;
  for (const c of brainCorners(true)) { c.project(camera); const x = (c.x * 0.5 + 0.5) * w, y = (-c.y * 0.5 + 0.5) * h; e.l = Math.min(e.l, x); e.r = Math.max(e.r, x); e.t = Math.min(e.t, y); e.b = Math.max(e.b, y); }
  return e;
}
function brainCorners(all) {                          // all: with the far ends of ligaments and vessels, for the columns of names
  const md = sec.getMode(), z = sec.getZoom(); if (!sec.cordMode() && md !== 'stem') return sec.corners();
  let b = new THREE.Box3(); const r = [];
  if (sec.NEURO.has(md)) { b = sec.neuroBox(partBox); if (!b) return sec.corners(); } else
  if (sec.ZOOMS[md]?.length) { if (z === 'brain') return sec.corners(); b = sec.regionBox(partBox); if (z === 'all' && md !== 'cord') for (const c of sec.corners()) b.expandByPoint(c); }
  else for (const m of studySys().flatMap(i => sysState[i]?.meshes || [])) if (m.visible && !(all ? /^RM_dd|^RD_(cf|dd|sl_|rl_)/ : /^RM_(fat|dd|sl|rl|pt)|^RD_(cf|dd|sl_|us_|rl_)|^RK_(sl|dv|da|dn|vg|ur$)|^RO_(mm|sl|ur|ii|rl|uv|ul|bl)/).test(m.userData.id) && !(/^(CORD_cn11|CORD_n_11)/.test(m.userData.id) || (!/^[rl]l$/.test(brainDir) && /^(HB_|Allen_)olf/.test(m.userData.id)))) b.union(partBox(partById.get(m.userData.id)));
  if (b.isEmpty()) return sec.corners(); for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) r.push(new THREE.Vector3(x, y, z)); return r;
}
// look from a direction and fill the free area, with room for the names on both sides
function brainLook(k) {
  const dir = k ? new THREE.Vector3(...BDIR[k][1]).normalize() : sec.normal(cutAxis === 'off' ? 'tra' : cutAxis), P = brainCorners(), c = new THREE.Vector3(); P.forEach(p => c.add(p)); c.divideScalar(P.length);
  if (k) brainDir = k;
  const zx = dir.clone().negate(), right = new THREE.Vector3().crossVectors(zx, camera.up).normalize(), up = new THREE.Vector3().crossVectors(right, zx);
  let hw = 0, hh = 0; for (const p of P) { const d = p.clone().sub(c); hw = Math.max(hw, Math.abs(d.dot(right))); hh = Math.max(hh, Math.abs(d.dot(up))); }
  if (k && sec.getMode() !== 'stem' && !sec.cordMode()) { const f = k === 'sup' || k === 'inf' ? 1 : 0.9; hw *= f; hh *= f; }
  const A = brainArea(), w = canvas.clientWidth, h = canvas.clientHeight, names = w > 760 ? Math.min(300, Math.max(205, (A.r - A.l) * 0.25)) : 4;
  document.documentElement.style.setProperty('--bbT', Math.round(A.t) + 'px');
  const ppm = Math.min((A.b - A.t - 14) / (2 * hh), Math.max(120, A.r - A.l - 2 * names) / (2 * hw)), tan = Math.tan(camera.fov * Math.PI / 360) / camera.zoom, dist = h / (2 * tan * ppm);
  const v = camera.view, cx = w / 2 - (v?.offsetX || 0), cy = h / 2 - (v?.offsetY || 0);      // where the orbit centre falls on the screen
  const t = c.clone().addScaledVector(right, -((A.l + A.r) / 2 - cx) / ppm).addScaledVector(up, ((A.t + A.b) / 2 - cy) / ppm);
  flyTo(t, t.clone().addScaledVector(dir, dist));
}
function brainSet(m, a, z) {
  if (m === 'r_mri' && !sysState.pelvis_mri.visible) { ensureSystem('pelvis_mri').then(() => { if (!sysState.pelvis_mri.loaded || !brainOn) return; sysState.pelvis_mri.visible = true; brainSet(m, a); }).catch(showError); return; }
  if (sec.getKind() === 'brain' && (sec.CORDMODES.has(m) || sec.NEURO.has(m)) && !sysState.cord.visible) { ensureSystem('cord').then(() => { if (!sysState.cord.loaded) return; sysState.cord.visible = true; brainSet(m, a, z); }).catch(showError); return; }
  if (sec.getKind() === 'brain' && (sec.NEURO.has(m) || m === 'sens') && !sysState.neuro.visible) { ensureSystem('neuro').then(() => { if (!sysState.neuro.loaded || !brainOn) return; sysState.neuro.visible = true; brainSet(m, a, z); }).catch(showError); return; }
  if (sec.getBones() && m !== 'cord') { sec.setBones(false); sysState.skeletal.visible = false; }
  const was = sec.getMode();
  if (m === 'sec') { sec.setMode('sec', false); cutAxis = 'off'; brainAxis(a || 'tra'); return; }
  if (cutAxis !== 'off') { $('#cutFlip').checked = false; setCut('off'); }
  const v = BVIEWS[m]; if (was !== m && (!v.includes(brainDir) || m === 'func' || m === 'stem' || sec.CORDMODES.has(m) || sec.CORDMODES.has(was) || sec.NEURO.has(m) || sec.NEURO.has(was) || /^r_/.test(m) || was === 'sec')) brainDir = v[0];
  sec.setMode(m, brainDir === 'md'); if (z) { sec.setZoom(z); subView(m, z); } refreshAll(); brainBar(); brainLook(brainDir);
}
// some pictures are best seen from their own side
const SUBV = { 'art:cow': 'inf', 'art:cort': 'rl', 'art:terr': 'rl', 'art:deep': 'ant', 'art:bs': 'ant', 'art:cord': 'ant', 'cbl:nuc': 'post', 'cbl:lobe': 'post', 'cbl:lob': 'post', 'cbl:sag': 'md', 'csf:cp': 'rl', 'csf:flow': 'rl', 'csf:cis': 'rl', 'csf:lum': 'post', 'cbl:zone': 'post', 'cbl:ped': 'post', 'cbt:sp': 'post', 'cbt:aff': 'post', 'cbt:eff': 'post', 'wm:com': 'sup', 'wm:cc': 'sup', 'wm:ass': 'rl', 'wm:pro': 'ant', 'vis:all': 'sup', 'vis:rad': 'rl', 'vis:lr': 'sup' };
function subView(m, z) { if (m === 'tr') { brainDir = sec.trView(z); return; } const k = SUBV[`${m}:${z}`]; if (k) { brainDir = k; sec.setMode(m, k === 'md'); } }
function brainAxis(a) { $('#cutFlip').checked = true; const [lo, hi] = sec.RANGE[a]; $('#cutPos').value = (sec.START[a] - lo) / (hi - lo) * 1000; setCut(a); refreshAll(); brainBar(); brainLook(null); }
const brainMm = () => { const [lo, hi] = sec.RANGE[cutAxis]; return lo + (hi - lo) * +$('#cutPos').value / 1000; };
function brainCut() { sec.setPlane(plane, cutAxis, brainMm()); sec.show(cutAxis, brainMm()); for (const m of [...allMats, gtao.normalMaterial]) if (m.side !== THREE.DoubleSide) { m.side = THREE.DoubleSide; m.needsUpdate = true; } markScene(); }
function brainSliceUI() {
  $('#sliceCtl').hidden = false; $('#sliceAxis').hidden = true; $('#sliceBtn').classList.add('on'); const v = +$('#cutPos').value, mm = brainMm(); $('#slicePos').value = v;
  const L = { tra: ['top', 'bottom'], cor: ['w_ant', 'w_post'], sag: ['d_left', 'd_right'] }[cutAxis]; $('#sTop').textContent = t(L[0]); $('#sBot').textContent = t(L[1]);
  $('#sLabel').textContent = `${mm > 0.5 ? '+' : ''}${Math.round(mm)} mm`; $('#sLabel').style.top = (100 - v / 10) + '%';
  for (const b of document.querySelectorAll('#bbViews [data-mm]')) b.classList.toggle('on', Math.abs(+b.dataset.mm - mm) < 2.6);
}
function brainMode() {                                 // entering or leaving the brain study view
  document.body.classList.toggle('brainView', brainOn); $('#brainBar').hidden = !brainOn; controls.maxDistance = brainOn ? 4 : 8; controls.minDistance = 0.04; controls.zoomToCursor = brainOn; if (!brainOn && sec.getBones()) sec.setBones(false); controls.enableZoom = true;
  if (brainOn && sec.getKind() === 'repro') { brainBar(); sec.invalidate(); }
  else if (brainOn) { sec.load().then(() => { brainBar(); sec.invalidate(); if (cutAxis !== 'off') brainSet('sec'); }).catch(showError); brainBar(); }
  else { document.getElementById('trCard')?.remove(); document.body.classList.remove('tract'); xsec.close(); figs.close(); sec.hide(); sec.draw(); if (cutAxis !== 'off') { cutAxis = 'off'; $('#cutFlip').checked = false; plane.normal.set(1, 0, 0); plane.constant = 1e4; $('#sliceCtl').hidden = true; $('#sliceBtn').classList.remove('on'); } if (sec.getMode() === 'sec' || sec.getKind() === 'repro') sec.setKind('brain'), sec.setMode('gyri', false); }
}
const lastOf = {};
// useful sides of a picture that has its own set
const VSUB = { 'art:cow': ['inf', 'ant', 'rl'], 'art:cort': ['rl', 'md', 'inf', 'sup'], 'art:terr': ['rl', 'md', 'inf', 'sup'], 'art:deep': ['ant', 'rl'], 'art:bs': ['ant', 'post', 'rl'], 'art:cord': ['ant', 'post'], 'cbl:sag': ['md'], 'csf:flow': ['rl', 'ant', 'sup'], 'csf:cis': ['rl', 'inf', 'ant', 'post'], 'csf:lum': ['post', 'rl', 'ant'], 'cbl:nuc': ['post', 'sup'], 'cbl:ped': ['post', 'rl', 'ant'], 'dura:vein': ['rl', 'sup'], 'dura:dv': ['rl', 'sup'] };
const viewsOf = (m) => VSUB[`${m}:${sec.getZoom()}`] || BVIEWS[m];
// the detailed models that belong to a picture of the brain or of the reproductive organs
const HDV = { cbl: [['cbreal', 'Detailed model'], ['cbsec', 'Section in the midline']], stem: [['stnew', 'Detailed model']], nerves: [['stnew', 'Detailed model']], nuc: [['stnew', 'Detailed model']], r_vul: [['vulhd', 'Detailed model']], r_ute: [['femhd', 'Detailed model'], ['uano', 'Anomalies']], r_uts: [['femhd', 'Detailed model'], ['uano', 'Anomalies']], r_ova: [['femhd', 'Detailed model']] };
function hdPick(box, g) {
  const s = document.createElement('select'); s.className = 'hd'; s.setAttribute('aria-label', tb('More detailed models')); s.append(new Option(tb('More detailed models'), ''));
  import('./models-h.js?v=ui136').then(({ MH }) => { for (const k in MH) if (MH[k].g === g && !MH[k].hide) s.append(new Option(t(MH[k].key), k)); if (g === 'female') s.append(new Option(tb('Virtual microscope') + ' ↗', 'his')); });
  s.onchange = () => { const v = s.value; s.value = ''; if (v === 'his') open('https://hesham977.github.io/Virtual-Histology-Atlas/#slides=organs_reproductive', '_blank', 'noopener'); else if (v) location.hash = 'model=' + v; }; box.append(s);
}
let tmap = null; const tmLoad = () => (tmap ??= import('./tractmap.js?v=ui136')), tractMap = (k) => tmLoad().then((m) => m.open(k)).catch(showError), textsUp = () => { guide?.langChanged(); apart?.langChanged(); tmap?.then((m) => m.langChanged()); };
function brainBar() {
  xsec.close(); figs.close();
  const m = sec.getMode(), M = $('#bbModes'), V = $('#bbViews'); M.replaceChildren(); V.replaceChildren();
  const mk = (box, text, on, f, d = {}) => { const b = document.createElement('button'); b.textContent = tb(text); b.classList.toggle('on', on); Object.assign(b.dataset, d); b.onclick = f; box.appendChild(b); return b; };
  if (sec.getKind() === 'repro') { for (const [k, n] of sec.modes()) mk(M, n, k === m, () => brainSet(k)); if (sec.modes().some((e) => e[0] === 'r_ute')) hdPick(M, 'female'); }
  else {                                                // one row of groups; the pictures of the open group stand first in the second row
    const g = sec.GROUPS.find(g => g[1].some(e => e[0] === m));
    for (const q of sec.GROUPS) mk(M, q[0], q === g, () => brainSet(lastOf[q[0]] || q[1][0][0])); lastOf[g[0]] = m;
    mk(M, 'Diagrams', false, () => figs.open()).className += ' dg'; mk(M, 'Lecture topics', false, () => figs.topics()).className += ' dg'; mk(M, 'Pathways, one by one', false, () => tractMap(m === 'tr' ? sec.getZoom() : 'dcml')).className += ' dg'; hdPick(M, 'brain');
    if (g[1].length > 1) { for (const [k, n] of g[1]) mk(V, n, k === m, () => brainSet(k)).className += ' md'; V.appendChild(document.createElement('i')); }
  }
  if (m === 'sec') {
    for (const [a, n] of [['tra', 'Horizontal'], ['cor', 'Coronal'], ['sag', 'Sagittal']]) mk(V, n, a === cutAxis, () => brainAxis(a)).className += ' ax';
    V.appendChild(document.createElement('i'));
    for (const [mm, n] of sec.LEVELS[cutAxis] || []) mk(V, n, false, () => { const [lo, hi] = sec.RANGE[cutAxis]; $('#cutPos').value = (mm - lo) / (hi - lo) * 1000; applyCut(); sliceUI(); brainLook(null); }, { mm });
  }
  document.getElementById('trCard')?.remove(); document.body.classList.toggle('tract', m === 'tr' && sec.getKind() === 'brain');
  for (const [k, n] of HDV[m] || []) mk(V, n, false, () => { location.hash = 'model=' + k; }).className += ' dg';
  if (m === 'tr') {                                     // a list of the pathways, the region and the text card
    const go = (k) => { sec.setZoom(k); subView(m, k); refreshAll(); brainBar(); brainLook(brainDir); }, at = TRACTS.findIndex(q => q.k === sec.getZoom());
    mk(V, '‹', false, () => go(TRACTS[(at + TRACTS.length - 1) % TRACTS.length].k)).title = tb('Previous pathway'); const S = document.createElement('select'); S.setAttribute('aria-label', tb('Pathway'));
    for (const g of new Set(TRACTS.map(q => q.g))) { const G = document.createElement('optgroup'); G.label = tb(g); TRACTS.forEach((q, i) => { if (q.g === g) { const o = document.createElement('option'); o.value = q.k; o.textContent = `${i + 1}. ${tb(q.t)}`; o.selected = i === at; G.append(o); } }); S.append(G); }
    S.onchange = () => go(S.value); V.append(S); mk(V, '›', false, () => go(TRACTS[(at + 1) % TRACTS.length].k)).title = tb('Next pathway'); V.appendChild(document.createElement('i'));
    mk(V, 'Simple diagram', false, () => tractMap(sec.getZoom())).className += ' dg';
    for (const [k, n] of sec.trZones()) mk(V, n, k === sec.getTrZ(), () => { sec.setTrZ(k); brainBar(); brainLook(brainDir); }).className += ' sb'; V.appendChild(document.createElement('i')); (innerWidth > 1000 || innerWidth <= 760 ? document.body : $('#brainBar')).append(card(sec.getZoom()));
  } else if (sec.ZOOMS[m]?.length) { for (const [k, n] of sec.ZOOMS[m]) mk(V, n, k === sec.getZoom(), () => { sec.setZoom(k); subView(m, k); if (sec.NEURO.has(m) || m === 'sens') refreshAll(); brainBar(); brainLook(brainDir); }).className += ' sb'; V.appendChild(document.createElement('i')); }
  if (m !== 'sec' && viewsOf(m).length > 1) for (const k of viewsOf(m)) mk(V, m === 'r_tes' && k === 'rl' ? 'Opened from the side' : m === 'r_per' || m === 'r_vul' ? (k === 'inf' ? 'From below' : 'Oblique') : /^[rl]l$/.test(k) && m !== 'func' ? 'Side' : BDIR[k][0], k === brainDir, () => { brainDir = k; sec.setMode(m, k === 'md'); refreshAll(); brainBar(); brainLook(k); });
  if (V.childElementCount) V.appendChild(document.createElement('i'));
  if (m === 'r_mri') for (const [k, n] of [['bones', 'Bones'], ['art', 'Arteries'], ['ner', 'Nerves']]) mk(V, n, sec.mriGet(k), () => { sec.mriSet(k, !sec.mriGet(k)); refreshAll(); brainBar(); brainLook(brainDir); }).className += ' tg';
  if (m === 'r_med') mk(V, 'Fat', sec.getFat(), () => { sec.setFat(!sec.getFat()); refreshAll(); brainBar(); }).className += ' tg';
  if (m === 'cord') { mk(V, 'Vertebrae', sec.getBones(), async () => { const on = !sec.getBones(); if (on) { await ensureSystem('skeletal').catch(showError); if (!sysState.skeletal.loaded) return; } sec.setBones(on); sysState.skeletal.visible = on; refreshAll(); brainBar(); }).className += ' tg'; }
  if (m === 'cord') mk(V, 'Cross-sections', false, () => xsec.open()).className += ' tg';
  if (m === 'sec') mk(V, 'Colours', !sec.isNatural(), () => { sec.setNatural(!sec.isNatural()); refreshAll(); applyCut(); brainBar(); sliceUI(); }).className += ' tg';
  { const b = mk(V, 'Names', nm.all(), nm.toggle); b.textContent = t(nm.all() ? 'nm_off' : 'nm_show'); b.className += ' tg'; } mk(V, t('nm_test'), nm.test(), nm.toggleTest).className += ' tg';
  $('#bbNote').textContent = tb({ vent: 'CSF flow: lateral ventricles → interventricular foramina → 3rd ventricle → cerebral aqueduct → 4th ventricle → apertures → subarachnoid space', func: 'Brodmann areas (BA) follow the gyri; their true borders vary between people. Language areas are usually on the left.',
    nerves: 'CN III–X and XII leave the brain stem (CN IV from the back); the spinal root of CN XI arises from cord segments C1–C5.', nuc: 'Red: somatic motor · Orange: branchial motor · Violet: parasympathetic · Blue: sensory. Schematic shapes at their positions.',
    cord: 'Roots leave at their own foramina: C1–C7 above, C8 and all others below the vertebra of the same number. Below the conus they form the cauda equina.',
    r_org: 'Whole organs in their place. Open a section or a dissection from the buttons above.', r_med: 'The right half of the pelvis, seen from the cut face.', r_tes: 'Seminiferous tubules → straight tubules → rete testis → efferent ductules → duct of epididymis → ductus deferens. Tubules are drawn thicker than in life.',
    r_cord: 'The coverings are cut at different levels on the left side and complete on the right side.', r_pen: 'The coverings are removed step by step from the root towards the glans.', r_ps: 'Section through the body of the penis. Dorsal side up.', r_cs: 'Section through the spermatic cord.', r_ure: 'Bladder, prostate and proximal urethra opened from in front.',
    r_mri: 'Living 25-year-old woman, high-resolution MRI. Model: audreybyrd, Oklahoma State University (CC BY 4.0). Switch the bones off to see the organs.',
    r_ute: 'Opened from behind: the posterior half of the uterus and vagina is removed; the left tube and ovary are opened. The vagina is drawn in line with the uterus.', r_ova: 'All stages are shown together for teaching; in life they follow one another. Small follicles are enlarged.', r_vul: 'Labia are drawn slightly apart to show the vestibule.', r_cli: 'Erectile tissue without the labia and muscles. The bulbs lie on each side of the vestibule; the crura are attached to the ischiopubic rami.', r_uts: 'Opened from behind, without the vessels and the broad ligament. The vagina is drawn in line with the uterus.', r_per: 'Superficial perineal pouch: erectile tissue, muscles and glands.',
    motor: 'Motor cortex → corona radiata → internal capsule → cerebral peduncle → basilar pons → pyramid → decussation (about 85 %) → lateral corticospinal tract', sens: 'Blue / green: touch, vibration and position sense, crossing in the medulla. Violet: pain and temperature, crossing in the cord.',
    ...figs.NOTES }[sec.NEURO.has(m) ? `${m}:${sec.getZoom()}` : m] || '');
  if (cutAxis !== 'off') brainSliceUI();
  if (innerWidth <= 760) for (const x of [M, V]) { const b = x.querySelector('.on'); if (b) x.scrollLeft = b.offsetLeft - x.offsetLeft - (x.clientWidth - b.offsetWidth) / 2; }
}

// in the pictures of the inner systems the skeleton is a faint background, so the organs, vessels and nerves inside it can be seen and named
const FAINT = new Set(['vessels', 'nerves', 'lymph', 'resp', 'dig', 'uro', 'endo']);
function boneLook(p) { const v = FAINT.has(p) ? 0.16 : 1; for (const i of ['skeletal', 'skeletal_h', 'skeletal_d']) if (sysState[i].opacity !== v) setOpacity(i, v); for (const e of document.querySelectorAll('#layers li[data-ids~="skeletal"] .op input')) e.value = v * 100; }
$('#presets').onclick = (e) => { if (splitK) setSplit(0); const p = e.target.dataset?.p; if (p) { boneLook(p); names3.focus(null); } if (p === 'brain') brainView(); else if (p === 'repro') reproView(); else if (p) { const far = brainOn || sysFocus; setLayers(PRESETS[p]).then(() => { if (brainOn) return; sysFocus = FOCUS[p] ? p : null; if (sysFocus) sysLook(); else if (far) $('#zReset').onclick(); }); } };
// the organs of one system fill the picture; the names stand on both sides
const FOCUS = { nerves: ['nervous', 'cord', 'nerves_z'], resp: ['respiratory'], dig: ['digestive'], uro: ['urinary', 'reproductive'], endo: ['endocrine', 'endocrine_z'] };
let sysFocus = null;
function sysLook() {
  const b = new THREE.Box3(); for (const p of manifest.parts) if (FOCUS[sysFocus].includes(p.s) && meshOf.get(p.id)?.visible) b.union(partBox(p)); if (b.isEmpty()) return;
  fitBox(b, new THREE.Vector3(0, 0, 1));
}
// look at a box from a direction so that it fills the free area between the two columns of names
function fitBox(b, dir, side, free) {                                       // side: room kept for the names on each side
  const c = b.getCenter(new THREE.Vector3()), A = free || names3.area(), w = canvas.clientWidth, h = canvas.clientHeight, names = side ?? (w > 760 ? 230 : 96), top = Math.max(A.tl, A.tr), v = camera.view;
  const zx = dir.clone().normalize().negate(), right = new THREE.Vector3().crossVectors(zx, Math.abs(zx.y) > 0.99 ? new THREE.Vector3(0, 0, zx.y > 0 ? 1 : -1) : camera.up).normalize(), up = new THREE.Vector3().crossVectors(right, zx), q = new THREE.Vector3();
  let hw = 0, hh = 0, hd = 0; for (const x of [b.min.x, b.max.x]) for (const y of [b.min.y, b.max.y]) for (const z of [b.min.z, b.max.z]) { q.set(x, y, z).sub(c); hw = Math.max(hw, Math.abs(q.dot(right))); hh = Math.max(hh, Math.abs(q.dot(up))); hd = Math.max(hd, Math.abs(q.dot(zx))); }
  const ppm = Math.min(Math.max(110, A.b - top - 10) / (2 * hh), Math.max(110, A.r - A.l - 2 * names) / (2 * hw)), dist = h / (2 * Math.tan(camera.fov * Math.PI / 360) / camera.zoom * ppm) + hd;
  const t = c.addScaledVector(right, -((A.l + A.r) / 2 - (w / 2 - (v?.offsetX || 0))) / ppm).addScaledVector(up, ((top + A.b) / 2 - (h / 2 - (v?.offsetY || 0))) / ppm);
  flyTo(t, t.clone().addScaledVector(zx, -dist));
}
$('#regions').onclick = (e) => { const r = e.target.dataset?.r; if (r) goRegion(r); };
$('#dirs').onclick = (e) => { const d = e.target.dataset?.d; if (d) goDir(d); };
$('#cutAxis').onclick = (e) => { const a = e.target.dataset?.a; if (!a) return; if (a === 'off') { $('#cutFlip').checked = false; setCut('off'); } else enterSlice(a); };
$('#cutPos').oninput = () => { applyCut(); sliceUI(); }; $('#cutFlip').onchange = applyCut;
$('#menuBtn').onclick = () => { $('#side').classList.toggle('closed'); resize(); };
new MutationObserver(() => document.body.classList.toggle('panelClosed', $('#side').classList.contains('closed'))).observe($('#side'), { attributes: true, attributeFilter: ['class'] });

const qEl = $('#q'), resEl = $('#results');
let resList = [], resSel = 0;
function norm(s) { return s.toLowerCase().replace(/peroneus/g, 'fibularis').replace(/peroneal/g, 'fibular'); }
function search(text) {
  const t = norm(text).trim(); if (t.length < 2) return [];
  const toks = t.split(/\s+/);
  const out = [];
  for (const p of manifest.parts) {
    if (p.id === 'CORD_ghost' || p.s === 'variants_z') continue;
    const n = p._n; let ok = true; for (const k of toks) if (!n.includes(k)) { ok = false; break; }
    if (ok) out.push([p, (n.startsWith(t) ? 0 : n.includes(' ' + t) ? 1 : 2) * 100 + p.n.length + (p.s === 'pelvis_mri' || (p.s === 'repro_s' && !/uter|vagin|vulv|clitor|penis|testi|prostat|semin/i.test(p.n)) ? 70 : p.s === 'attach_z' ? 130 : /^(arterial|venous|nervous|lymphatic)$/.test(p.s) ? 40 : 0)]);
  }
  out.sort((a, b) => a[1] - b[1]);
  return out.slice(0, 14).map(x => x[0]);
}
function renderResults() {
  resEl.innerHTML = '';
  resList.forEach((p, i) => {
    const li = document.createElement('li'); if (i === resSel) li.className = 'sel';
    li.innerHTML = '<span><i></i><b></b></span><small></small>'; li.querySelector('i').style.background = SYS[p.s].color; li.querySelector('b').textContent = dn(p.n); li.querySelector('b').style.fontWeight = '500'; li.children[1].textContent = sysLabel(p.s);
    li.onmousedown = (e) => { e.preventDefault(); chooseResult(p); };
    resEl.appendChild(li);
  });
  resEl.hidden = resList.length === 0;
}
async function chooseResult(p) {
  resEl.hidden = true; qEl.value = dn(p.n); qEl.blur();
  if (innerWidth < 760 || innerHeight < 481) $('#side').classList.add('closed');
  if (p.s === 'pelvis_mri' || p.s === 'repro_s' || (p.s === 'reproductive' && brainOn && sec.getKind() === 'repro')) { await reproView(sec.rModeOf(p)); select(p.id); return; }
  if (p.s === 'neuro') { const [m, z] = sec.nModeOf(p); if (!brainOn || sec.getKind() !== 'brain') await brainView(); await ensureSystem('neuro'); brainSet(m, null, z); select(p.id); return; }
  if (p.s === 'cord' && (sec.inner(p) || brainOn)) { if (!brainOn) await brainView(); brainSet(sec.modeOf(p)); select(p.id); return; }   // nuclei and tracts lie inside: shown in the study view
  const deep = brainOn; await ensureSystem(p.s).catch(showError);
  sysState[p.s].visible = true; hidden.delete(p.id);
  if (deep) camera.position.copy(controls.target).add(new THREE.Vector3(0, 0, 1));   // back from the brain, seen from below or above: the body is met from in front
  select(p.id, { zoom: true });
}
qEl.oninput = () => { resList = search(qEl.value); resSel = 0; renderResults(); };
qEl.onkeydown = (e) => {
  if (e.key === 'ArrowDown') { resSel = Math.min(resList.length - 1, resSel + 1); renderResults(); e.preventDefault(); }
  else if (e.key === 'ArrowUp') { resSel = Math.max(0, resSel - 1); renderResults(); e.preventDefault(); }
  else if (e.key === 'Enter' && resList[resSel]) chooseResult(resList[resSel]);
  else if (e.key === 'Escape') { resEl.hidden = true; }
};
qEl.onblur = () => setTimeout(() => (resEl.hidden = true), 120);
addEventListener('keydown', (e) => { if (e.key === 'Escape' && !quiz.active && document.activeElement !== qEl) select(null); });

/* ---------------------------------------------------------------- pointer: tap = select, hover = tooltip */
const tipEl = $('#tip');
// the name under the pointer: a named point of the bone or brain first, then the structure itself
function nameAt(id, x, y, r) {
  const p = id && partById.get(id), tag = (q) => sysLabel(q.ds || q.s).split(':')[0];
  if (brainOn) { const s = sec.near(x, y, r); return s ? [s, '', '#f0cd8f'] : p ? [dn(p.n), '', ''] : null; }
  const m = study.near(x, y, r); if (m) return [les.active() ? m.t : dn(m.t), dn(partById.get(m.b)?.n || ''), '#f0cd8f'];
  return p ? [dn(p.n), tag(p), '#' + (meshOf.get(id)?.userData.base.color.getHexString() || 'fff')] : null;
}
function showTip(name, sub, col, x, y) {
  tipEl.innerHTML = '<i></i><span><b></b><small></small></span>'; const [i, s] = tipEl.children; i.hidden = !col; i.style.background = col || ''; s.children[0].textContent = name; s.children[1].textContent = sub || ''; s.children[1].hidden = !sub;
  tipEl.hidden = false; const w = tipEl.offsetWidth, h = tipEl.offsetHeight; tipEl.style.left = Math.max(6, x + 16 + w > innerWidth - 8 ? x - w - 12 : x + 16) + 'px'; tipEl.style.top = Math.max(6, y + 18 + h > innerHeight - 8 ? y - h - 12 : y + 18) + 'px';
}
let touchT = 0;
function touchName(id, e) { study.over(id); const n = nm.test() ? null : nameAt(id, e.clientX, e.clientY, 26); clearTimeout(touchT); if (!n) { tipEl.hidden = true; return; } showTip(...n, e.clientX, e.clientY - 70); touchT = setTimeout(() => { tipEl.hidden = true; }, 2600); }
let down = null, lastMove = 0;
canvas.addEventListener('pointerdown', (e) => { down = { x: e.clientX, y: e.clientY, t: performance.now() }; });
canvas.addEventListener('pointerup', (e) => {
  if (!down) return; const d = Math.hypot(e.clientX - down.x, e.clientY - down.y), dt = performance.now() - down.t; down = null;
  if (d > 6 || dt > 500) return;
  const nid = !quiz.active && !dissecting && !brainOn && !mot?.active() && names3.nameUnder(e.clientX, e.clientY); if (nid && partById.get(nid)) { select(nid); return; }   // a click on a name chooses its structure
  const id = pick(e.clientX, e.clientY);
  if (quiz.active) return quizClick(id);
  if (dissecting) return disTake(id);
  if (mot?.active()) { if (id && e.pointerType !== 'mouse') { showTip(dn(partById.get(id).n), '', '#f0cd8f', e.clientX, e.clientY - 70); clearTimeout(touchT); touchT = setTimeout(() => { tipEl.hidden = true; }, 2600); } return; }
  if (e.pointerType !== 'mouse') touchName(id, e);
  if (id) select(id === selected ? null : id); else select(null);
  if (innerWidth < 760 || innerHeight < 481) $('#side').classList.add('closed');
});
canvas.addEventListener('dblclick', (e) => { if (quiz.active || dissecting || mot?.active()) return; const id = pick(e.clientX, e.clientY); if (id) select(id, { zoom: true }); });
canvas.addEventListener('pointermove', (e) => {
  if (e.pointerType !== 'mouse' || e.buttons || quiz.active) { tipEl.hidden = true; return; }
  const now = performance.now(); if (now - lastMove < 70) return; lastMove = now;
  const id = pick(e.clientX, e.clientY);
  if (mot?.active()) { if (mot.hover(id)) refreshAll(); canvas.style.cursor = id ? 'pointer' : ''; if (id) showTip(dn(partById.get(id).n), '', '#f0cd8f', e.clientX, e.clientY); else tipEl.hidden = true; return; }
  if (id !== hoverId) { const old = hoverId; hoverId = id; if (old) refreshMesh(old); if (id) refreshMesh(id); }
  study.over(id);
  const skin = id && sysState.integumentary.visible && partById.get(id).s === 'integumentary', named = nameAt(skin ? null : id, e.clientX, e.clientY); canvas.style.cursor = named ? 'pointer' : ''; if (named && !nm.test()) showTip(...named, e.clientX, e.clientY); else tipEl.hidden = true;
});
canvas.addEventListener('pointerleave', (e) => { if (e.pointerType === 'mouse') tipEl.hidden = true; study.over(null); study.near(-99, -99); sec.near(-99, -99); sec.highlight(0); if (hoverId) { const o = hoverId; hoverId = null; refreshMesh(o); } });

/* ---------------------------------------------------------------- quiz */
const TOPIC_SYS = { skeletal: ['skeletal'], muscular: ['muscular', 'muscular_z'], arterial: ['arterial'], venous: ['venous'], nervous: ['nervous'], organs: ['cardiac', 'respiratory', 'digestive', 'urinary', 'reproductive', 'endocrine'] };
const BAD_NAME = /branch|tributary|segment|communicating|portion|part of|ramus|plexus|margin|surface|lobule|trunk of|root of|ciliary|ganglion|tract of|nucleus|area of|tuft|ventricular wall|half\)|\((a|b|c|d|e|f|g|h|i|j|k|sup|inf|frontal|upper lobe|lower lobe|middle lobe)\)$/i;
// One quiz item per structure NAME: a structure can be drawn as several meshes (e.g. two parts of one muscle), and any of them counts.
const nkey = (n) => n.toLowerCase();
function groupIds(n) { return nameGroups.get(nkey(n)) || []; }
function quizPool(mode) {
  const sys = new Set(); for (const t of quiz.topics) for (const s of TOPIC_SYS[t]) sys.add(s);
  const minD = mode === 'find' ? 0.045 : 0.025, seen = new Set(), out = [];
  for (const p of manifest.parts) {
    const k = nkey(p.n);
    if (seen.has(k) || !sys.has(p.s) || p.n.length > 52 || BAD_NAME.test(p.n)) continue;
    const ids = groupIds(p.n); if (ids.some(i => !sys.has(partById.get(i).s))) continue;
    const d = Math.max(...ids.map(i => partById.get(i)._d)); if (d < minD) continue;
    seen.add(k); out.push(p);
  }
  return out;
}
const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
function stem(n) { return n.toLowerCase().replace(/\b(left|right|first|second|third|fourth|fifth|sixth|seventh|eighth|ninth|tenth|eleventh|twelfth)\b/g, '').replace(/\s+/g, ' ').trim(); }
async function startQuiz(from) {
  quiz.mode = $('#quizMode .on').dataset.m;
  quiz.topics = new Set([...document.querySelectorAll('#quizTopics .on')].map(b => b.dataset.t)); if (!quiz.topics.size) quiz.topics.add('skeletal');
  quiz.len = +$('#quizLen .on').dataset.n;
  quiz.pool = quizPool(quiz.mode);
  if (quiz.pool.length < 4) { showError(new Error('Not enough structures in the chosen topics for this mode.')); return; }
  quiz.list = shuffle((from ?? quiz.pool).slice()).slice(0, quiz.len); quiz.i = 0; quiz.score = 0; quiz.missed = [];
  quiz.saved = { vis: SYSTEMS.map(s => [s.id, sysState[s.id].visible]), op: sysState.skeletal.opacity };
  select(null); hidden.clear(); $('#quizEnd').hidden = true;
  quiz.active = true; quiz.fb = new Map(); quiz.hi = null;
  quiz.pickSys = new Set(); for (const t of quiz.topics) for (const s of TOPIC_SYS[t]) quiz.pickSys.add(s);
  const show = new Set(quiz.pickSys);
  quiz.context = !quiz.pickSys.has('skeletal');          // faint skeleton for orientation, not clickable
  if (quiz.context) show.add('skeletal');
  await setLayers([...show]);
  setOpacity('skeletal', quiz.context ? 0.16 : 1);
  $('#quizBar').hidden = false; tipEl.hidden = true;
  $('#side').classList.add('closed'); resize();
  goRegion('whole');
  nextQuestion();
}
// a short lesson of the learning path: find and name questions take turns; named points of a bone are marked with a red ball
const markBall = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 14), new THREE.MeshBasicMaterial({ color: '#ff3b30', depthTest: false, transparent: true, opacity: 0.95 })); markBall.renderOrder = 9; markBall.visible = false; scene.add(markBall);
async function startLesson(L) {
  if (quiz.active) await leaveQuiz(); setTab('explore'); if (les.active()) les.close();
  quiz.lesson = L; quiz.mode = 'find'; quiz.topics = new Set(); quiz.list = L.items; quiz.pool = L.pool.map((x) => x.p); quiz.i = 0; quiz.score = 0; quiz.missed = []; quiz.len = L.items.length;
  quiz.saved = { vis: SYSTEMS.map(s => [s.id, sysState[s.id].visible]), op: sysState.skeletal.opacity }; select(null); hidden.clear(); if (cutAxis !== 'off') { $('#cutFlip').checked = false; setCut('off'); } $('#quizEnd').hidden = true;
  quiz.active = true; quiz.fb = new Map(); quiz.hi = null; quiz.pickSys = new Set(L.layers); const show = new Set(L.layers); quiz.context = L.ghost && !show.has('skeletal'); if (quiz.context) show.add('skeletal');
  $('#side').classList.add('closed'); resize(); await setLayers([...show]); if (quiz.lesson !== L) return; setOpacity('skeletal', quiz.context ? 0.16 : 1); $('#quizBar').hidden = false; tipEl.hidden = true;
  const b = new THREE.Box3(); for (const x of L.items) b.union(partBox(x.p)); quiz.box = b; fitBox(b, new THREE.Vector3(-0.35, 0.08, 1)); quiz.until = L.seconds ? performance.now() + L.seconds * 1000 : 0; clearInterval(quiz.clock); if (quiz.until) quiz.clock = setInterval(() => { if (quiz.lesson !== L || !quiz.active) return clearInterval(quiz.clock); const s = Math.max(0, Math.ceil((quiz.until - performance.now()) / 1000)); $('#qProg').textContent = `${s} s`; if (!s) { clearInterval(quiz.clock); quiz.answered = true; endQuiz(); } }, 250);
  nextQuestion();
}
/* a point can lie on a wide region too (body, surface, end, part): such a name is a wrong choice only beside a region of the same kind */
const RGN = /(^(?:body|shaft) of)|(surface)|(\bend\b)|(\bparts?\b)|(\b(?:border|margin)\b)/i;
function lessonQuestion(q) {
  const L = quiz.lesson, n = quiz.i, naming = !!q.mark || n % 2 === 1 || !!L.seconds; quiz.mode = naming ? 'name' : 'find'; markBall.visible = false; const opts = $('#qOpts'); opts.innerHTML = '';
  if (!quiz.until) $('#qProg').textContent = t('question_n', n + 1, quiz.list.length); $('#qScore').textContent = t('score', quiz.score); $('#qFeedback').textContent = ''; $('#qFeedback').className = ''; $('#qNext').hidden = true;
  if (!naming) { $('#qPrompt').textContent = t('find_x', dn(q.n)); opts.hidden = true; refreshAll(); if (quiz.box) fitBox(quiz.box, camera.position.clone().sub(controls.target)); return; }
  $('#qPrompt').textContent = t(q.mark ? 'pa_mark' : 'what_is'); opts.hidden = false; let names;
  if (q.mark) { const m = q.mark; markBall.position.set(...m.p); quiz.hi = null; quiz.only = q.p.id; const s = partBox(q.p).getSize(new THREE.Vector3()).length(); markBall.scale.setScalar(Math.min(0.006, Math.max(0.0016, s * 0.014))); markBall.visible = true; const d = new THREE.Vector3(...(m.n || [0, 0.2, 1])); d.y *= 0.5; if (d.lengthSq() < 0.05) d.set(0, 0.3, 1); fitBox(new THREE.Box3().setFromCenterAndSize(markBall.position.clone(), new THREE.Vector3().setScalar(Math.min(0.42, Math.max(0.06, s * 0.6)))), d.normalize(), 20); const fair = (x) => !(RGN.test(x.n) && !RGN.exec(x.n).slice(1).some((v, i) => v && RGN.exec(q.n)?.[i + 1])), own = [...new Set(L.pool.filter((x) => x.p.id === q.p.id && fair(x) && Math.hypot(...x.mark.p.map((v, i) => v - m.p[i])) > s * 0.12).map((x) => x.n))], oth = [...new Set(L.pool.filter((x) => x.p.id !== q.p.id && fair(x)).map((x) => x.n))]; names = shuffle(own.filter((x) => x !== q.n)).slice(0, 3); for (const x of shuffle(oth)) if (names.length < 3 && x !== q.n && !names.includes(x)) names.push(x); }
  else { quiz.only = null; quiz.hi = new Set(groupIds(q.n)); frameBox(groupBox(q.p), 4.5); const st = stem(q.n), all = [...new Set(L.pool.map((x) => x.n))].filter((x) => nkey(x) !== nkey(q.n) && nkey(x) !== nkey(q.p.a || '')), near = shuffle(all.filter((x) => stem(x).split(' ').some((w) => w.length > 3 && st.includes(w)))).slice(0, 2); names = [...near, ...shuffle(all.filter((x) => !near.includes(x))).slice(0, 3 - near.length)]; }
  refreshAll(); for (const n2 of shuffle([q.n, ...names])) { const b = document.createElement('button'); b.textContent = dn(n2); b.onclick = () => { if (quiz.answered) return; const ok = n2 === q.n; for (const x of opts.children) { x.disabled = true; if (x.textContent === dn(q.n)) x.classList.add('ok'); } if (!ok) b.classList.add('bad'); if (!q.mark) for (const i of groupIds(q.n)) quiz.fb.set(i, 'ok'); finishQuestion(ok, q, ok ? t('correct') : t('it_was', dn(q.n))); if (quiz.until) setTimeout(() => { if (quiz.active && quiz.lesson === L && quiz.answered && $('#quizEnd').hidden) { quiz.i++; nextQuestion(); } }, ok ? 450 : 1100); }; opts.appendChild(b); }
}
function nextQuestion() {
  quiz.answered = false; quiz.fb = new Map(); quiz.hi = null; refreshAll();
  if (quiz.i >= quiz.list.length) return endQuiz();
  const q = quiz.list[quiz.i]; if (quiz.lesson) return lessonQuestion(q);
  $('#qProg').textContent = t('question_n', quiz.i + 1, quiz.list.length); $('#qScore').textContent = t('score', quiz.score);
  $('#qFeedback').textContent = ''; $('#qFeedback').className = ''; $('#qNext').hidden = true;
  const opts = $('#qOpts'); opts.innerHTML = '';
  if (quiz.mode === 'find') {
    $('#qPrompt').textContent = t('find_x', dn(q.n)); opts.hidden = true;
  } else {
    $('#qPrompt').textContent = t('what_is'); opts.hidden = false;
    quiz.hi = new Set(groupIds(q.n)); refreshAll(); frameBox(groupBox(q), 4.5);
    const st = stem(q.n), qa = nkey(q.a || '');
    // never offer a second name for the same structure (its former name, or the same name)
    const same = quiz.pool.filter(p => nkey(p.n) !== nkey(q.n) && nkey(p.n) !== qa && nkey(p.a || '') !== nkey(q.n) && p.s === q.s);
    const near = same.filter(p => stem(p.n).split(' ').some(w => w.length > 3 && st.includes(w)));
    let ds = shuffle(near).slice(0, 2); ds = ds.concat(shuffle(same.filter(p => !ds.includes(p))).slice(0, 3 - ds.length));
    const choices = shuffle([q, ...ds]);
    for (const c of choices) { const b = document.createElement('button'); b.textContent = dn(c.n); b.dataset.id = c.id; b.onclick = () => nameAnswer(b, c, q); opts.appendChild(b); }
  }
}
function finishQuestion(correct, q, msg) {
  quiz.answered = true;
  if (correct) quiz.score++; else quiz.missed.push(q);
  $('#qScore').textContent = t('score', quiz.score);
  const f = $('#qFeedback'); f.textContent = msg; f.className = correct ? 'ok' : 'bad';
  const n = $('#qNext'); n.hidden = false; n.textContent = quiz.i + 1 >= quiz.list.length ? t('finish') : t('next');
  refreshAll();
}
function quizClick(id) {
  if (quiz.mode !== 'find' || quiz.answered) return;
  const q = quiz.list[quiz.i];
  if (!id) { const f = $('#qFeedback'); f.textContent = t('click_direct'); f.className = ''; return; }
  const ids = groupIds(q.n);
  if (ids.includes(id)) { for (const i of ids) quiz.fb.set(i, 'ok'); finishQuestion(true, q, t('correct')); }
  else { for (const i of ids) quiz.fb.set(i, 'ok'); quiz.fb.set(id, 'bad'); finishQuestion(false, q, t('you_clicked', dn(partById.get(id).n))); frameBox(groupBox(q.p || q), 3.5); }
}
function nameAnswer(btn, c, q) {
  if (quiz.answered) return;
  const ok = c.id === q.id;
  for (const b of $('#qOpts').children) { if (b.dataset.id === q.id) b.classList.add('ok'); b.disabled = true; }
  if (!ok) btn.classList.add('bad');
  for (const i of groupIds(q.n)) quiz.fb.set(i, 'ok');
  finishQuestion(ok, q, ok ? t('correct') : t('it_was', dn(q.n)));
}
$('#qNext').onclick = () => { quiz.i++; nextQuestion(); };
function endQuiz() {
  markBall.visible = false; quiz.only = null; const L = quiz.lesson; clearInterval(quiz.clock); if (L?.seconds) quiz.list = quiz.list.slice(0, Math.max(1, quiz.score + quiz.missed.length)); if (L) { L.end(quiz.score, quiz.list.length); $('#endAgain').textContent = L.next && quiz.score / quiz.list.length >= 0.6 ? t('pa_nextl') : t('pa_title'); $('#endRetry').textContent = t('pa_again'); } else { $('#endAgain').textContent = t('new_quiz'); $('#endRetry').textContent = t('retry_missed'); }
  $('#quizBar').hidden = true; quiz.hi = null; quiz.fb = new Map();
  const n = quiz.list.length, pc = Math.round(100 * quiz.score / n);
  $('#endTitle').textContent = `${quiz.score} / ${n}  (${pc}%)`;
  $('#endText').textContent = quiz.missed.length ? t('to_review') : t('perfect');
  const ul = $('#endMissed'); ul.innerHTML = ''; for (const p of quiz.missed) { const li = document.createElement('li'); li.textContent = dn(p.n); ul.appendChild(li); }
  $('#endRetry').hidden = !L && quiz.missed.length === 0;
  $('#quizEnd').hidden = false; refreshAll();
}
async function leaveQuiz() {
  markBall.visible = false; quiz.only = null; clearInterval(quiz.clock); quiz.lesson = null;
  quiz.active = false; quiz.fb = new Map(); quiz.hi = null;
  $('#quizBar').hidden = true; $('#quizEnd').hidden = true;
  if (quiz.saved) { for (const [id, v] of quiz.saved.vis) sysState[id].visible = v && sysState[id].loaded; setOpacity('skeletal', quiz.saved.op); quiz.saved = null; }
  refreshAll();
}
$('#qExit').onclick = async () => { const L = quiz.lesson; await leaveQuiz(); setTab('explore'); if (L) L.back(); };
$('#endClose').onclick = async () => { await leaveQuiz(); setTab('explore'); };
$('#endAgain').onclick = async () => { const L = quiz.lesson, go = L && L.next && quiz.score / quiz.list.length >= 0.6; await leaveQuiz(); if (L) { setTab('explore'); return go ? L.next() : L.back(); } setTab('quiz'); };
$('#endRetry').onclick = async () => { if (quiz.lesson) { const L = quiz.lesson; await leaveQuiz(); return L.again(); } const miss = quiz.missed.slice(); await leaveQuiz(); startQuiz(miss); };
let qbMod = null, qbWait = null;                       // question bank (qbank.js), loaded on first use; Start waits until the sets are ready
const qbLoad = () => (qbWait ??= import('./qbank.js?v=ui136d1').then(async (m) => { await m.qbInit({ showByName }); qbMod = m; return m; }).catch((e) => { qbWait = null; throw e; }));
// highlight the 3D structures a question links to: turn their system on and select the first
async function showByName(names, alone) {
  const want = new Set(names.map(nkey)), hits = [...partById.values()].filter(p => want.has(nkey(p.n)));
  if (!hits.length) return;
  for (const p of hits) { await ensureSystem(p.s).catch(showError); sysState[p.s].visible = true; hidden.delete(p.id); }
  select(hits[0].id, { zoom: true });
  if (alone) {   // deep structures would stay behind the skin of organs: everything else fades, the "Focus" key brings it back
    focusMode = true; isoMode = false; focusSet = new Set(hits.map((p) => p.id)); $('#bFocus').classList.add('on'); $('#bIso').classList.remove('on'); refreshAll();
    if (hits.length > 1) { const b = new THREE.Box3(); for (const p of hits) b.union(partBox(p)); if (!b.isEmpty()) fitBox(b, camera.position.clone().sub(controls.target), 8); }
  }
}
$('#quizStart').onclick = () => {
  if ($('#quizMode .on').dataset.m === 'mcq') { qbLoad().then(m => m.qbStart(+$('#quizLen .on').dataset.n)).catch(showError); return; }
  if ($('#quizMode .on').dataset.m === 'case') { qbLoad().then(m => m.csStart()).catch(showError); return; }
  startQuiz();
};
$('#quizMode').onclick = (e) => {
  const m = e.target.dataset.m; if (!m) return;
  if (m !== 'ospe') for (const b of $('#quizMode').children) b.classList.toggle('on', b === e.target);
  if (m === 'ospe') { alone('ospe').then(MORE_ITEMS.ospe).catch(showError); return; }
  const mcq = m === 'mcq', cs = m === 'case';
  $('#qbSets').hidden = $('#qbSetsH').hidden = !mcq; $('#quizTopics').hidden = $('#quizTopicsH').hidden = mcq || cs;
  $('#csList').hidden = $('#csListH').hidden = !cs; $('#quizLen').hidden = $('#quizLenH').hidden = cs;
  $('#quizPanel .hint').hidden = mcq || cs;
  $('#quizStart').textContent = t(cs ? 'cs_random' : 'start_quiz');
  if (mcq || cs) qbLoad().then(q => cs && q.csInit()).catch(showError);
  syncTop();
};
// the three quiz keys of the top bar share one panel: light the one that matches its mode
function syncTop() {
  const q = !$('#quizPanel').hidden, m = $('#quizMode .on').dataset.m;
  $('#goQb').classList.toggle('on', q && m === 'mcq'); $('#goCs').classList.toggle('on', q && m === 'case'); $('#tabQuiz').classList.toggle('on', q && m !== 'mcq' && m !== 'case');
}
async function openQuiz(m) {
  if (quiz.active) await leaveQuiz();
  if (qbMod) qbMod.qbClose();
  setTab('quiz');
  const now = $('#quizMode .on').dataset.m;
  if (m ? now !== m : now === 'mcq' || now === 'case') $(`#quizMode [data-m=${m || 'find'}]`).click();
}
$('#quizLen').onclick = (e) => { if (e.target.dataset.n) for (const b of $('#quizLen').children) b.classList.toggle('on', b === e.target); };
$('#quizTopics').onclick = (e) => { const b = e.target; if (!b.dataset.t) return; const on = document.querySelectorAll('#quizTopics .on'); if (b.classList.contains('on') && on.length === 1) return; b.classList.toggle('on'); };

let galMod = null;                                     // dissection photographs (gallery.js)
function setTab(t) {
  if (t === 'rad' && !ext.WEB) { location.href = 'https://hesham977.github.io/Virtual-Radiology-Atlas/'; return; }      // opens in the browser
  if (t === 'gal' && !ext.WEB) { location.href = 'https://hesham977.github.io/Anatomy-Atlas/#photo=1-1'; return; }   // the photographs are on the website only: the Windows app opens the browser
  if (mot?.active()) mot.close(true);
  if (t !== 'explore' && dissecting) { dissecting = false; disShow(); }
  const q = t === 'quiz', g = t === 'gal', r = t === 'rad' || g;   // the gallery and the imaging viewer both cover the 3D stage
  $('#tabExplore').classList.toggle('on', t === 'explore'); $('#tabGal').classList.toggle('on', g);
  $('#explorePanel').hidden = t !== 'explore'; $('#quizPanel').hidden = !q; $('#radPanel').hidden = $('#radView').hidden = !r || g; $('#galPanel').hidden = $('#galView').hidden = !g;
  syncTop();
  document.body.classList.toggle('rad', r); document.body.classList.toggle('gal', g);
  if (!q && quiz.active) leaveQuiz();
  if (!q && qbMod) qbMod.qbClose();
  if (r) { select(null); if (cutAxis !== 'off') { $('#cutFlip').checked = false; setCut('off'); } }
  $('#side').classList.toggle('closed', (innerWidth < 760 || innerHeight < 481) && !q); resize();      // on a phone the panel would cover the pictures: it stays closed until asked for
  if (g) (galMod ? Promise.resolve(galMod) : import('./gallery.js?v=ui136').then(m => (galMod = m))).then(m => m.openGal()).catch(showError);
  else if (r) location.href = 'https://hesham977.github.io/Virtual-Radiology-Atlas/';
}
$('#tabExplore').onclick = () => setTab('explore');
// #photo=1-1 opens one dissection photograph
const RXP = /^(34-1|34-2|34-3|34-4|34-5|34-6|34-7|35-2|35-3|35-5|35-7|37-2|37-5|38-7|39-7|40-5|40-6|41-4|42-1|42-3|42-7|43-4|45-3|46-5|47-4|47-5|47-6|47-7|55-1|58A-1|88-2|88-3|88-4|88-5|88-6|88-7|116-4|119-7|123-6|129-6|147-1|147-2|149-6|150-1|155-1|175-4|176-2|178-1|178-2|178-3|178-4|178-5|178-6|178-7|179-1|179-2|208-7|209-6|209-7|210-2|210-3|210-4|210-5|210-6)$/;   // radiographs of the collection: now in the Radiology atlas
const photoHash = async () => { const m = /^#photo=([\w-]+)$/.exec(location.hash); if (!m || ext.go(ext.photo(m[1]))) return; if (!ext.WEB) { location.href = 'https://hesham977.github.io/Anatomy-Atlas/' + m[0]; return; } if (RXP.test(m[1])) { location.href = `https://hesham977.github.io/Virtual-Radiology-Atlas/#film=c${m[1].replace('-', '_')}`; return; } try { while (!manifest) await new Promise((f) => setTimeout(f, 80)); if (les.active()) les.close(); setTab('gal'); for (let i = 0; i < 100 && !galMod; i++) await new Promise((f) => setTimeout(f, 60)); await galMod.openPhoto(m[1]); } catch (e) { showError(e); } }; addEventListener('hashchange', photoHash); photoHash();
$('#tabGal').onclick = () => setTab('gal');
$('#tabQuiz').onclick = () => openQuiz();
$('#goQb').onclick = () => openQuiz('mcq');
$('#goCs').onclick = () => openQuiz('case');
// Imaging lives in its own site (Virtual Radiology Atlas); the old built-in viewer and its data-rad/ folder were removed in ui22.
// Histology and embryology are separate, non-commercial websites: their links never appear in the paid desktop app.
if (location.protocol === 'app:') for (const id of ['#tabHisto', '#tabEmbryo', '#tabAnat']) $(id)?.closest('nav')?.remove();
// Real body sections (Visible Human Male photographs with CT), loaded on first use
let bodySec = null; const secLoad = () => (bodySec ??= import('./sections.js?v=ui136d3').then((m) => { m.init({ showByName, error: showError, sex: () => sex, showIn: async (s, names) => { if (s !== sex) await loadBody(s); return showByName(names, true); } }); return m; }).catch((e) => { bodySec = null; throw e; }));
$('#secBtn').onclick = () => secLoad().then((m) => m.show()).catch(showError);
// skin maps and enlarged models share one small stage
let stage = null; const stLoad = () => (stage ??= Promise.all([import('./stage3d.js?v=ui136'), import('./skinmap.js?v=ui136'), import('./models3d.js?v=ui136d3'), import('./xray.js?v=ui136'), import('./attach.js?v=ui136'), import('./flow.js?v=ui136d3')]).then(([st, sk, md, xr, at, fl]) => { st.init({ error: showError, sex: () => sex, showIn: async (s, n) => { if (s !== sex) await loadBody(s); return showByName(n, true); } }); return { st, skin: (id) => st.show(sk.menu(() => sex), id), model: (id) => st.show(md.menu(), id), flow: () => st.show(fl.menu(), 'body'), xray: (id) => st.show(xr.menu(), id), attach: async (id) => { await at.ready(); return st.show(at.menu(), id); }, plate: (id) => st.show(at.plates(), id), langChanged: () => st.langChanged() }; }).catch((e) => { stage = null; throw e; }));
// movements, library, learning path and the body in cubes: each is loaded on first use
const lazy = (load) => { let p = null; return () => (p ??= load().catch((e) => { p = null; throw e; })); };
const motLoad = lazy(() => import('./motion.js?v=ui136').then((m) => { m.init({ body, markDirty, parts: () => manifest.parts, part: (id) => partById.get(id), mesh: (id) => meshOf.get(id), partBox, refresh: refreshAll, setLayers: async (l) => { motOwn = true; try { await setLayers(l); } finally { motOwn = false; } }, nerves: () => net.json(`data-les/muscles.json?v=${DATA_VER}`),
  male: async () => { if (sex !== 'male') await loadBody('male'); return sex === 'male'; }, fit: (b, d, stay, side, free) => { if (!stay) fitBox(b, d, side, free); },
  enter: () => { if (les.active()) les.close(); select(null); if (dissecting) { dissecting = false; disShow(); } if ((document.body.dataset.tab || 'explore') !== 'explore' || !$('#quizPanel').hidden || document.body.classList.contains('gal')) setTab('explore'); if (cutAxis !== 'off') { $('#cutFlip').checked = false; setCut('off'); } hidden.clear(); sun.castShadow = false; $('#side').classList.add('closed'); resize(); },
  leave: (quiet) => { sun.castShadow = true; tipEl.hidden = true; canvas.style.cursor = ''; if (innerWidth > 760) $('#side').classList.remove('closed'); resize(); refreshAll(); if (!quiet) setLayers(PRESETS.overview).then(() => $('#zReset').onclick()); } }); return (mot = m); }));
// the body guide: a window in the skin over a painful place, a group of muscles or an organ (bodymap.js)
let guide = null, musTab = null; const guideLoad = lazy(() => import('./bodymap.js?v=ui136').then((m) => { m.init({ THREE, renderer, env: () => scene.environment, scale: () => bodyScale, has: (s) => !!manifest.systems[s], ensure: ensureSystem, meshes: (s) => sysState[s].meshes, parts: () => manifest.parts, part: (id) => partById.get(id), mk: mkMat, forget: (k) => allMats.delete(k), muscle: (n) => musTab?.[n], sex: () => sex, body: openBody, web: ext.WEB, fat: (d) => { FAT.value = Math.min(0.0021, Math.max(0, d - 0.25) * 0.0011); },
  enter: async () => { musTab ??= await net.json(`data-les/muscles.json?v=${DATA_VER}`).catch(() => null); if (les.active()) les.close(); if (mot?.active()) mot.close(true); select(null); if (dissecting) { dissecting = false; disShow(); } if ((document.body.dataset.tab || 'explore') !== 'explore' || !$('#quizPanel').hidden || document.body.classList.contains('gal')) setTab('explore'); if (cutAxis !== 'off') { $('#cutFlip').checked = false; setCut('off'); } tipEl.hidden = true; }, leave: () => { resize(); refreshAll(); } }); return (guide = m); }));
let apart = null; const apartLoad = lazy(() => Promise.all([import('./apart.js?v=ui136'), import('./attach.js?v=ui136')]).then(([m, at]) => { m.init({ THREE, renderer, env: () => scene.environment, sex: () => sex, mk: mkMat, forget: (k) => allMats.delete(k), fat: (d) => { FAT.value = Math.min(0.0021, Math.max(0, d - 0.25) * 0.0011); }, has: (sx, id) => !!(sx === sex ? manifest : ASIDE[sx]?.mf)?.systems[id], parts: partsOf, drop: asideDrop, nat: (p) => COLOR_RULES.find(([re]) => re.test(p.n))?.[1], tall: (sx) => Math.max(...(sx === sex ? manifest : ASIDE[sx].mf).parts.map((p) => p.b[4])),
  latin: (n) => latinOf(n), plate: (id) => at.plateOf(id), show: async (p, sx) => { if (sx !== sex) await loadBody(sx); await picOf('overview'); chooseResult(partById.get(p.id)).catch(showError); }, preset: async (p, sx) => { if (sx !== sex) await loadBody(sx); await picOf(p); },
  enter: async () => { await asideMf(sex === 'male' ? 'female' : 'male'); if (les.active()) les.close(); if (mot?.active()) mot.close(true); select(null); if (dissecting) { dissecting = false; disShow(); } if ((document.body.dataset.tab || 'explore') !== 'explore' || !$('#quizPanel').hidden || document.body.classList.contains('gal')) setTab('explore'); if (cutAxis !== 'off') { $('#cutFlip').checked = false; setCut('off'); } tipEl.hidden = true; }, leave: () => { resize(); refreshAll(); markDirty(); } }); return (apart = m); }));
const apartHash = async () => { const m = /^#apart(?:=(\w*))?$/.exec(location.hash); if (!m) { if (location.hash) apart?.close(true); return; } while (!manifest) await new Promise((f) => setTimeout(f, 80)); try { await alone('apart'); (await apartLoad()).open(m[1]); } catch (e) { showError(e); } }; addEventListener('hashchange', apartHash); setTimeout(apartHash);
const guideHash = async () => { const m = /^#guide(?:=(pain|mus|org)(?:\.([a-z]+))?)?$/.exec(location.hash); if (!m) { if (location.hash) guide?.close(true); return; } while (!manifest) await new Promise((f) => setTimeout(f, 80)); try { await alone('guide'); (await guideLoad()).open(m[1] || 'pain', m[2]); } catch (e) { showError(e); } };
const libLoad = lazy(() => import('./library.js?v=ui136d3').then((m) => { m.init({ net, ver: DATA_VER, error: showError, parts: () => manifest.parts, sex: () => sex, sysColor: (s) => SYS[s]?.color || '#888', sysLabel, show: async (p) => { if ((document.body.dataset.tab || 'explore') !== 'explore') setTab('explore'); await chooseResult(p); }, mark: (n) => study.point(n), showBody: async (s, n) => { if (s !== sex) await loadBody(s); return showByName([n], true); }, topics: les.topicsFor, lecture: (m, l, i) => les.go(m, l, i), gallery: async (q) => { setTab('gal'); for (let i = 0; i < 100 && !(galMod && $('#galN').textContent); i++) await new Promise(f => setTimeout(f, 80)); const e = $('#galQ'); e.value = q; e.dispatchEvent(new Event('input')); }, photo: async (b) => { setTab('gal'); for (let i = 0; i < 100 && !galMod; i++) await new Promise(f => setTimeout(f, 60)); await galMod.openPhoto(b); }, section: (h) => { location.hash = h; }, stage: (h) => { location.hash = h; }, dia: (id) => figs.open(id), cord: (k) => xsec.open(k), figs: () => figs.names(), cords: () => xsec.names() }); return m; }));
const pathLoad = lazy(() => import('./path.js?v=ui136').then((m) => { m.init({ net, ver: DATA_VER, error: showError, parts: () => manifest.parts, ids: groupIds, part: (id) => partById.get(id), partBox, run: startLesson, stop: leaveQuiz, sex: () => sex, male: async () => { if (sex !== 'male') await loadBody('male'); } }); return m; }));
const cubeLoad = lazy(() => import('./cubes.js?v=ui136').then((m) => { m.init({ net, error: showError, sex: () => sex }); return m; }));
const ospeLoad = lazy(() => import('./ospe.js?v=ui136'));
const alone = async (k) => { $('#moreMenu').hidden = true; for (const [q, f, v] of [['library', libLoad, '#libView'], ['path', pathLoad, '#pathView'], ['cubes', cubeLoad, '#cubeView'], ['ospe', ospeLoad, '#osView']]) if (q !== k && $(v) && !$(v).hidden) (await f()).close(); if (k !== 'move' && mot?.active()) mot.close(); if (stage && !/^#(skin|model|xray|attach|plate|flow)=/.test(location.hash) && $('#stView') && !$('#stView').hidden) (await stage).st.close(); };
document.querySelector('#moreMenu [data-k=xray]')?.remove();
// an enlarged model or a bone that is open covers the body: close it before the body is shown
const offStage = async () => { if (stage && $('#stView') && !$('#stView').hidden) (await stage).st.close(); };
const picOf = async (p) => { await offStage(); if (les.active()) les.close(); if ((document.body.dataset.tab || 'explore') !== 'explore' || !$('#quizPanel').hidden || document.body.classList.contains('gal')) setTab('explore'); $(`#presets [data-p=${p}]`).click(); };
const figOf = async (id) => { await offStage(); await alone(''); if (les.active()) les.close(); if ((document.body.dataset.tab || 'explore') !== 'explore' || !$('#quizPanel').hidden || document.body.classList.contains('gal')) setTab('explore'); figs.open(id); };
const MORE_ITEMS = { apart: () => { location.hash = 'apart=sys'; }, pieces: () => { location.hash = 'apart=skull'; }, skel: () => picOf('skeleton'), brain: () => picOf('brain'), cbl: () => { location.hash = 'model=cbreal'; }, stem: () => { location.hash = 'model=stnew'; }, foram: () => { location.hash = 'model=skfor'; }, sinus: () => { location.hash = 'model=dursin'; }, rbone: () => { location.hash = 'plate=femur_r'; },
  ...Object.fromEntries([['gmpe', 'mpelvis'], ['gfur', 'furin'], ['gpel', 'fpelv'], ['gvul', 'vulhd'], ['gute', 'femhd'], ['gsec', 'vsec'], ['ghym', 'hymen']].map(([k, m]) => [k, () => { location.hash = 'model=' + m; }])),
  ...Object.fromEntries([['gova', 'female', 'r_ova'], ['gcli', 'female', 'r_cli'], ['gorg', 'male', 'r_org'], ['gpen', 'male', 'r_pen'], ['gtes', 'male', 'r_tes'], ['gcor', 'male', 'r_cord'], ['gpro', 'male', 'r_ure']].map(([k, s, m]) => [k, async () => { await offStage(); if (les.active()) les.close(); setTab('explore'); if (sex !== s) await loadBody(s); await reproView(m); }])), figs: () => figOf('st_ol'), tract: () => tractMap('dcml'), plate: () => stLoad().then((m) => m.plate()), attach: () => stLoad().then((m) => m.attach()), xray: () => stLoad().then((m) => m.xray()), move: () => motLoad().then((m) => m.open('shoulder')), library: () => libLoad().then((m) => m.open()), path: () => pathLoad().then((m) => m.open()), cubes: () => cubeLoad().then((m) => m.open()), ospe: () => ospeLoad().then((m) => m.open()), flow: () => stLoad().then((m) => m.flow()) };
$('#moreBtn').onclick = (e) => { e.stopPropagation(); const m = $('#moreMenu'); m.hidden = !m.hidden; if (!m.hidden) { const b = $('#moreBtn').getBoundingClientRect(), w = Math.min(330, innerWidth - 16); m.style.width = w + 'px'; m.style.top = b.bottom + 6 + 'px'; m.style.left = Math.max(8, Math.min(innerWidth - w - 8, document.documentElement.dir === 'rtl' ? b.right - w : b.left)) + 'px'; } };
$('#moreMenu').onclick = (e) => { const b = e.target.closest('button'); if (b) { $('#moreMenu').hidden = true; alone(b.dataset.k).then(MORE_ITEMS[b.dataset.k]).catch(showError); } }; addEventListener('click', () => { $('#moreMenu').hidden = true; });
// the start page by regions (home.js): the atlas opens with the whole body in 3D; this page opens first only when the reader has asked for it
const homeLoad = lazy(() => import('./home.js?v=ui136d2').then((m) => { m.init({ ver: DATA_VER, error: showError, more: async (k) => { await alone(k); return MORE_ITEMS[k](); },
  whole: async () => { if (les.active()) les.close(); while (!manifest) await new Promise((f) => setTimeout(f, 80)); await picOf('overview'); $('#regions [data-r=whole]').click(); }, scene: async (p, r, d) => { while (!manifest) await new Promise((f) => setTimeout(f, 80)); await alone(''); await picOf(p); if (r) { goRegion(r); if (d !== 'front') goDir(d); } },
  quiz: (s) => lesLink('mcq', s), kase: async (id) => { if (les.active()) les.close(); await openQuiz('case'); (await qbLoad()).csStart(id); } }); return m; }));
let homeOn = false; const homeOpen = (k) => { homeOn = true; return homeLoad().then((m) => m.open(k)).catch(showError); };
$('#homeBtn').onclick = async () => { if (document.body.classList.contains('home')) return (await homeLoad()).close(); if (homeOn) (await homeLoad()).again(); else homeOpen(''); };
new MutationObserver(() => { const on = document.body.classList.contains('home'); if (on !== $('#homeBtn').classList.contains('on')) { $('#homeBtn').classList.toggle('on', on); $('#tabExplore').classList.toggle('on', !on && (document.body.dataset.tab || 'explore') === 'explore' && $('#quizPanel').hidden && !document.body.classList.contains('gal')); } }).observe(document.body, { attributes: true, attributeFilter: ['class'] });
const homeHash = () => { const m = /^#home(?:=(\w+))?$/.exec(location.hash); if (m) homeOpen(m[1]); }; addEventListener('hashchange', homeHash); homeHash();
if (!location.hash) { let on = false; try { on = localStorage.getItem('atlas.start') === '1'; } catch { /* storage closed */ } if (on) homeOpen(''); }
const moreHash = async () => { const m = /^#(move|library|path|cubes|ospe)(?:=(.*))?$/.exec(location.hash); if (!m) { if (/^#(skin|model|xray|attach|plate|flow|photo|section|lecture)=/.test(location.hash)) alone(''); return; } while (!manifest) await new Promise((f) => setTimeout(f, 80)); try { await alone(m[1]); if (m[1] === 'move') { const [a, b] = (m[2] || '').split('.'); (await motLoad()).open(a, b); } else (await { library: libLoad, path: pathLoad, cubes: cubeLoad, ospe: ospeLoad }[m[1]]()).open(decodeURIComponent(m[2] || '')); } catch (e) { showError(e); } }; addEventListener('hashchange', moreHash); moreHash();
addEventListener('hashchange', guideHash); guideHash(); $('#guideBtn').onclick = () => { if (location.hash === '#guide=pain') guideHash(); else location.hash = 'guide=pain'; };
$('#skinBtn').onclick = () => stLoad().then((m) => m.skin()).catch(showError); $('#modBtn').onclick = () => stLoad().then((m) => m.model()).catch(showError);
const stHash = () => { const m = /^#(skin|model|xray|attach|plate|flow)=([a-z0-9_]+)$/.exec(location.hash); if (m && m[1] === 'model' && m[2] === 'ear' && ext.WEB) m[2] = 'earreal'; if (m && m[2] === 'cbhd') m[2] = 'cbreal'; if (m && !ext.go(m[1] === 'xray' ? ext.film(m[2]) : m[1] === 'model' ? ext.model(m[2]) : null)) stLoad().then((x) => x[m[1]](m[2])).catch(showError); }; addEventListener('hashchange', stHash); stHash();
const trHash = () => { const m = /^#tract=([a-z]+)$/.exec(location.hash); if (m) tractMap(m[1]); else if (location.hash) tmap?.then((x) => x.close()); }; addEventListener('hashchange', trHash); trHash();
const figHash = async () => { const m = /^#fig=(\w+)$/.exec(location.hash); if (!m) return; if (/^(rmid|rsag|rcb|rm1|rm2|rp1|rp2|rmb1|rmb2|rcor2?|rax)$/.test(m[1])) { location.href = 'https://hesham977.github.io/Virtual-Radiology-Atlas/#film=b7' + m[1]; return; }   /* the MRI sections moved to the Radiology atlas */ while (!manifest) await new Promise((f) => setTimeout(f, 80)); figOf(m[1]); }; addEventListener('hashchange', figHash); figHash();
{ const secHash = () => { if (/^#section=/.test(location.hash)) secLoad().catch(showError); }; addEventListener('hashchange', secHash); secHash(); }
if (location.protocol === 'app:') $('#tabGal').remove();   // CC BY-SA photographs: website only

// light, contrast, shine, size of names, simple and teaching view (display.js)
let shineK = 1; const dispLoad = import('./display.js?v=ui136').then((m) => { m.init({ dens: (k) => { densK = k; names3.invalidate(); }, fine: (k) => { fatK = k; names3.invalidate(); }, light: (k) => { lightK = k; renderer.toneMappingExposure = expo(); }, shine: (k) => { shineK = k; for (const m2 of mats3d()) { m2.userData.r0 ??= m2.roughness; m2.roughness = Math.min(1, Math.max(.12, m2.userData.r0 + (1 - k) * .3)); } }, redraw: markDirty }); return m; }).catch(showError);
function mats3d() { const s = new Set(); body.traverse((o) => { if (o.isMesh && o.material?.roughness !== undefined) s.add(o.material); }); return s; }

/* ---------------------------------------------------------------- loop */
function resize() {
  const w = innerWidth, h = innerHeight; renderer.setSize(w, h, false); composer.setPixelRatio(renderer.getPixelRatio()); composer.setSize(w, h); camera.aspect = w / h;
  camera.fov = w < h ? 44 : 32;
  const shift = (w > 760 && !$('#side').classList.contains('closed') && $('#side').offsetWidth) ? $('#side').offsetWidth / 2 - 5 - ($('#sceneBar').offsetWidth || 0) / 2 : 0;   // keep the body centred beside the panel
  // fit the body between the top bar (two rows; on a phone also the scene bar) and the view controls at the bottom
  const big = document.body.classList.contains('bigView'), ph = w <= 760, low = h < 481 && w > h, top = big ? 14 : $('#top').offsetHeight + (low ? 4 : ph ? 46 : brainOn ? 60 : 12), bot = big ? 14 : low ? 4 : ph ? 58 : brainOn ? 78 : 16;
  camera.zoom = w < h ? Math.max(0.5, Math.min(1, (h - top - bot) / (h * 0.68))) : Math.max(0.6, Math.min(big || !brainOn ? 1.15 : 1, (h - top - bot) / (h * 0.845)));
  const dy = -Math.round((top - bot) / 2 - h * 0.015);
  const cardW = w > 760 && (study.only() || study.view()) && !$('#info').hidden ? $('#info').offsetWidth / 2 + 8 : 0;   // a bone that is studied turns around itself in the free part beside the card
  camera.setViewOffset(w, h, (shift - cardW) * (document.documentElement.dir === 'rtl' ? 1 : -1), dy, w, h);
  camera.updateProjectionMatrix(); markDirty(); if (manifest) names3.invalidate(); if (brainOn) { sec.invalidate(); clearTimeout(resize.t); resize.t = setTimeout(() => brainOn && !selected && frameBrain(), 250); }
}
addEventListener('resize', resize);
const _bc = new THREE.Vector3();
controls.addEventListener('change', () => {
  markDirty(); if (!brainOn) return; sec.invalidate();
  if (tween || !sec.ready()) return;                    // the brain can never be moved off the screen: the orbit centre stays close to it
  if (sec.cordMode()) { const b = new THREE.Box3().setFromPoints(brainCorners()).expandByScalar(0.08); b.clampPoint(controls.target, _bc).sub(controls.target); if (_bc.lengthSq() > 1e-9) { controls.target.add(_bc); camera.position.add(_bc); } return; }
  _bc.copy(controls.target).sub(sec.centre()); const d = _bc.length(); if (d > 0.11) { _bc.multiplyScalar(0.11 / d - 1); controls.target.add(_bc); camera.position.add(_bc); }
});
function frame(now) {
  if (guide?.active()) { guide.frame(now); return requestAnimationFrame(frame); }
  if (apart?.active()) { apart.frame(now); return requestAnimationFrame(frame); }
  if (tween) {
    const k = Math.min(1, (now - tween.t0) / tween.ms), e = k < 0.5 ? 4 * k * k * k : 1 - Math.pow(-2 * k + 2, 3) / 2;
    controls.target.lerpVectors(tween.a, tween.b, e); camera.position.lerpVectors(tween.pa, tween.pb, e);
    if (k >= 1) tween = null; markDirty();
  }
  if (controls.update()) markDirty();
  if (manifest) skinFade(); pulse(now);
  if (dirty) {
    dirty = false; aoDone = false; idleAt = now + 180;
    if (shadowStale) { renderer.shadowMap.needsUpdate = true; shadowStale = false; }
    FAT.value = fatK * Math.min(0.0021, Math.max(0, (camera.position.distanceTo(controls.target) / camera.zoom - 0.25) * 0.0011)) + Math.max(0, fatK - 1) * 0.0002; renderer.render(scene, camera); if (pins.size) updatePins(); if (brainOn) sec.draw(); else names3.draw(); study.draw();
  } else if (aoOn && !aoDone && !tween && now > idleAt && !sec.active() && !mot?.active()) {
    aoDone = true; renderer.shadowMap.needsUpdate = false; drawAO();
  }
  sec.tick(now, brainOn && !tween); if (mot?.active()) mot.tick(now); else { names3.tick(now, !tween); study.tick(now, !tween); }
  requestAnimationFrame(frame);
}

function showError(e) { console.error(e); if (net.isNet(e)) return netMsg(() => location.reload()); const f = $('#fatal'); f.hidden = false; f.innerHTML = '<div><h2>Something went wrong</h2><p></p><button>Reload</button></div>'; f.querySelector('button').onclick = () => location.reload(); f.querySelector('p').textContent = e.message || String(e); setTimeout(() => { f.hidden = true; }, 7000); }

/* ---------------------------------------------------------------- body switch (male / female) */
const H_MALE = 1.75;                                   // approximate standing height of the male model, in metres
function disposeBody() {
  for (const s of SYSTEMS) {
    for (const m of sysState[s.id].meshes) {
      body.remove(m); m.geometry.dispose();
      for (const k of [m.userData.base, m.userData.ghost]) { allMats.delete(k); k.dispose(); }
    }
    sysState[s.id] = { loaded: false, loading: null, visible: false, opacity: s.opacity ?? 1, meshes: [], mats: [] };
  }
  partById.clear(); nameGroups.clear(); meshOf.clear(); hidden.clear(); hoverId = null;
  for (const el of pins.values()) el.remove(); pins.clear();
}
async function loadBody(next) {
  const my = ++epoch; swapping = true;
  if (quiz.active) { await leaveQuiz(); setTab('explore'); }
  select(null); study.clearBody(); les.dropMats(); disposeBody(); sysFocus = null;
  sex = next; const B = BODIES[sex];
  setLoading(true, t('loading'));
  try {
    const mf = await net.json(`${B.dir}manifest.json?v=${DATA_VER}`); if (my !== epoch) return;
    manifest = mf;
    for (const p of manifest.parts) {
      partById.set(p.id, p); const k = nkey(p.n); if (!nameGroups.has(k)) nameGroups.set(k, []); nameGroups.get(k).push(p.id);
      p._n = norm(p.n + ' ' + alias(p.n) + ' ' + (p.a || '') + ' ' + allNames(p.n)); p._d = Math.hypot(p.b[3] - p.b[0], p.b[4] - p.b[1], p.b[5] - p.b[2]);
    }
    swapping = false;
    for (const s of SYSTEMS) s.label = (sex === 'female' && s.labelF) ? s.labelF : s.labelM;
    const H = Math.max(...manifest.parts.map(p => p.b[4]));
    setBodyScale(sex === 'male' ? 1 : H / H_MALE);
    PRESETS = Object.fromEntries(Object.entries(PRESETS_FULL).map(([k, v]) => [k, v.filter(i => manifest.systems[i])]));
    { const none = !manifest.systems.endocrine && !manifest.systems.endocrine_z; $('#presets [data-p=endo]').hidden = none; if (none) delete PRESETS.endo; }
    buildLayerUI();
    setSub();
    $('#bodyNote').hidden = true;
    for (const b of $('#bodySeg').children) b.classList.toggle('on', b.dataset.b === sex);
    for (const b of $('#quizTopics').children) { const off = sex === 'female' && (b.dataset.t === 'muscular' || b.dataset.t === 'nervous'); b.hidden = off; if (off) b.classList.remove('on'); }
    if (![...$('#quizTopics').children].some(b => b.classList.contains('on'))) $(`#quizTopics [data-t="${sex === 'female' ? 'organs' : 'skeletal'}"]`).classList.add('on');
    setCut('off');
    controls.target.set(0, 0.88 * bodyScale, 0); camera.position.set(0, 1.0 * bodyScale, 3.6 * bodyScale); controls.update(); tween = null;
    const start = PRESETS_FULL.overview;                                  // the whole body: skin as an outline, bones and organs
    if (les.active()) les.again(); else if (!les.resume()) { await setLayers(start.filter(i => manifest.systems[i])); if (!location.hash && !tween && !quiz.active) { resize(); goRegion('open'); } }
    markDirty();
  } finally { setLoading(false); if (my === epoch) swapping = false; }
}
$('#bodySeg').onclick = (e) => { const b = e.target.dataset?.b; if (b && b !== sex) openBody(b); };
const openBody = (b) => loadBody(b).catch(e => net.isNet(e) ? netMsg(() => openBody(b)) : showError(e));

/* ---------------------------------------------------------------- compare two structures (measured on the model) */
var cmp = { a: null, b: null }, cmpIds = { a: new Set(), b: new Set() };
function cmpSearchSetup(key) {
  const inp = $(key === 'a' ? '#cmpA' : '#cmpB'), box = inp.parentElement, ul = box.querySelector('.cres'); let list = [], sel = 0;
  const render = () => {
    ul.innerHTML = '';
    list.forEach((p, i) => { const li = document.createElement('li'); if (i === sel) li.className = 'sel'; li.innerHTML = '<span></span><small></small>'; li.children[0].textContent = dn(p.n); li.children[1].textContent = sysLabel(p.s); li.onmousedown = (e) => { e.preventDefault(); choose(p); }; ul.appendChild(li); });
    ul.hidden = !list.length;
  };
  const choose = async (p) => {
    ul.hidden = true; inp.value = dn(p.n); inp.blur(); cmp[key] = p; cmpIds[key] = new Set(groupIds(p.n)); box.classList.add('set');
    await ensureSystem(p.s).catch(showError); sysState[p.s].visible = true; for (const i of cmpIds[key]) hidden.delete(i);
    refreshAll(); compareNow();
  };
  inp.oninput = () => { list = search(inp.value).slice(0, 10); sel = 0; render(); if (!inp.value) { cmp[key] = null; cmpIds[key] = new Set(); box.classList.remove('set'); refreshAll(); compareNow(); } };
  inp.onkeydown = (e) => {
    if (e.key === 'ArrowDown') { sel = Math.min(list.length - 1, sel + 1); render(); e.preventDefault(); }
    else if (e.key === 'ArrowUp') { sel = Math.max(0, sel - 1); render(); e.preventDefault(); }
    else if (e.key === 'Enter' && list[sel]) choose(list[sel]);
    else if (e.key === 'Escape') ul.hidden = true;
  };
  inp.onblur = () => setTimeout(() => (ul.hidden = true), 120);
}
cmpSearchSetup('a'); cmpSearchSetup('b');
function groupPoints(ids, max = 2500) {
  const pts = [];
  for (const i of ids) { const m = meshOf.get(i); if (!m) continue; const a = m.geometry.attributes.position; const step = Math.max(1, Math.floor(a.count * ids.size / max));
    for (let k = 0; k < a.count; k += step) pts.push(a.getX(k), a.getY(k), a.getZ(k)); }
  return pts;
}
function compareNow() {
  const out = $('#cmpOut');
  if (!cmp.a || !cmp.b) { out.innerHTML = `<p class="hint">${escapeHtml(t('cmp_hint'))}</p>`; return; }
  const A = cmp.a, B = cmp.b;
  const box = (ids) => { const b = new THREE.Box3(); for (const i of ids) { const p = partById.get(i); b.union(new THREE.Box3(new THREE.Vector3(p.b[0], p.b[1], p.b[2]), new THREE.Vector3(p.b[3], p.b[4], p.b[5]))); } return b; };
  const ba = box(cmpIds.a), bb = box(cmpIds.b), ca = ba.getCenter(new THREE.Vector3()), cb = bb.getCenter(new THREE.Vector3());
  const words = [], tol = 0.006;
  // vertical: compare centres, but only call it superior/inferior when the ranges are clearly offset
  const dy = ca.y - cb.y; if (Math.abs(dy) > tol) words.push(dy > 0 ? 'w_sup' : 'w_inf'); else words.push('w_level');
  const dz = ca.z - cb.z; if (Math.abs(dz) > tol) words.push(dz > 0 ? 'w_ant' : 'w_post');
  const sameSide = Math.sign(ca.x) === Math.sign(cb.x) || Math.abs(ca.x) < 0.01 || Math.abs(cb.x) < 0.01;
  if (!sameSide) words.push('w_opp');
  else { const dx = Math.abs(ca.x) - Math.abs(cb.x); if (Math.abs(dx) > tol) words.push(dx < 0 ? 'w_med' : 'w_lat'); }
  // closest surface distance from sampled vertices
  let d = Infinity; const pa = groupPoints(cmpIds.a), pb = groupPoints(cmpIds.b);
  for (let i = 0; i < pa.length; i += 3) for (let j = 0; j < pb.length; j += 3) { const x = pa[i] - pb[j], y = pa[i + 1] - pb[j + 1], z = pa[i + 2] - pb[j + 2]; const q = x * x + y * y + z * z; if (q < d) d = q; }
  d = Math.sqrt(d) * 1000;
  const size = (b) => (Math.max(...b.getSize(new THREE.Vector3()).toArray()) * 100).toFixed(1) + ' cm';
  const dist = d < 1.5 ? t('touching') : (d < 100 ? d.toFixed(1) + ' mm' : (d / 10).toFixed(1) + ' cm');
  out.innerHTML = `<h5></h5><div class="rel">${words.map(w => `<span>${escapeHtml(t(w))}</span>`).join('')}</div>
    <dl><dt>${escapeHtml(t('closest'))}</dt><dd>${dist}</dd>
    <dt>${escapeHtml(t('largest'))}</dt><dd><i style="background:#f1c75b"></i>${size(ba)} &nbsp; <i style="background:#4fd3e6"></i>${size(bb)}</dd></dl>`;
  out.querySelector('h5').textContent = t('rel_of', dn(A.n), dn(B.n));
  frameBox(ba.clone().union(bb), 2.6);
}
function openCompare(on) { $('#cmp').hidden = !on; $('#cmpBtn').classList.toggle('on', on); if (on) { select(null); $('#cmpA').focus(); } else { cmp = { a: null, b: null }; cmpIds = { a: new Set(), b: new Set() }; $('#cmpA').value = $('#cmpB').value = ''; for (const f of document.querySelectorAll('#cmp .cf')) f.classList.remove('set'); compareNow(); refreshAll(); } }
$('#cmpBtn').onclick = () => openCompare($('#cmp').hidden);
$('#cmpClose').onclick = () => openCompare(false);
$('#cmpSwap').onclick = () => { [cmp.a, cmp.b] = [cmp.b, cmp.a]; [cmpIds.a, cmpIds.b] = [cmpIds.b, cmpIds.a]; const A = $('#cmpA'), B = $('#cmpB'); [A.value, B.value] = [B.value, A.value];
  const fa = A.parentElement, fb = B.parentElement, sa = fa.classList.contains('set'), sb = fb.classList.contains('set'); fa.classList.toggle('set', sb); fb.classList.toggle('set', sa); refreshAll(); compareNow(); };

/* ---------------------------------------------------------------- study bar: views, exploded view, stepping */
$('#viewSeg').onclick = (e) => { const v = e.target.dataset?.v; if (!v) return; goDir(v); for (const b of $('#viewSeg').children) b.classList.toggle('on', b === e.target); };
// Exploded view: each structure moves away from the centre of everything shown, in proportion to its distance.
var splitK = 0;
function applySplit() {
  const vis = []; const c = new THREE.Vector3(), all = new THREE.Box3();
  const FR = new Set(['skeletal', 'skeletal_h', 'skeletal_d', 'connective', 'connective_h', 'integumentary']), onlyOrg = SYSTEMS.some(s => sysState[s.id].visible && !FR.has(s.id));
  for (const s of SYSTEMS) if (sysState[s.id].visible && !(onlyOrg && FR.has(s.id))) for (const m of sysState[s.id].meshes) { vis.push(m); all.union(partBox(partById.get(m.userData.id))); }
  all.getCenter(c);
  // with organs on screen, the frame (skeleton, skin) stays put and only the organs separate
  const FRAME = FR;
  const keep = SYSTEMS.some(s => sysState[s.id].visible && !FRAME.has(s.id));
  for (const s of SYSTEMS) for (const m of sysState[s.id].meshes) {
    if (splitK && sysState[s.id].visible && !(keep && FRAME.has(s.id))) { const pc = partBox(partById.get(m.userData.id)).getCenter(new THREE.Vector3()); m.position.copy(pc.sub(c).multiplyScalar(splitK)); }
    else m.position.set(0, 0, 0);
    m.updateMatrix();
  }
  markScene();
}
function setSplit(v) { splitK = v / 100 * 0.9; $('#splitK').value = v; $('#splitOut').textContent = v + '%'; $('#joinBtn').hidden = !v; applySplit(); names3.invalidate(); }
$('#splitK').oninput = (e) => setSplit(+e.target.value);
$('#joinBtn').onclick = () => { setSplit(0); centerView(); };
// a finger that only passes over the bar does not move it: the knob itself has to be taken
$('#splitK').addEventListener('touchstart', (e) => { const r = e.target.getBoundingClientRect(), k = +e.target.value / 100, x = r.left + 8 + (r.width - 16) * (document.documentElement.dir === 'rtl' ? 1 - k : k); if (Math.abs(e.touches[0].clientX - x) > 26) e.preventDefault(); }, { passive: false });
// Step through the structures of the selected one's system, ordered from head to foot.
function stepStructure(dir) {
  if (!selected) return; const p0 = partById.get(selected);
  const seen = new Set(), list = [];
  for (const m of sysState[p0.s].meshes) { const p = partById.get(m.userData.id); const k = nkey(p.n); if (seen.has(k) || hidden.has(p.id) || (p.id !== p0.id && (p._d < 0.03 || BAD_NAME.test(p.n)))) continue; seen.add(k); list.push(p); }
  list.sort((a, b) => (b.b[4] + b.b[1]) - (a.b[4] + a.b[1]) || a.n.localeCompare(b.n));
  const i = list.findIndex(p => nkey(p.n) === nkey(p0.n)); const nx = list[(i + dir + list.length) % list.length];
  if (nx) select(nx.id, { zoom: true });
}
$('#bPrev').onclick = () => stepStructure(-1); $('#bNext').onclick = () => stepStructure(1);

/* ---------------------------------------------------------------- zoom buttons and slice view */
function dolly(k) {
  const [t, r] = aim(), d = (tween ? tween.pb.clone().sub(tween.b) : camera.position.clone().sub(controls.target)).normalize(); if (k < 1 && ownZoom()) { const f = zoomGoal(); if (f) t.lerp(f.p, 1 - (f.mid ? k ** 4 : k)); }
  flyTo(t, t.clone().add(d.multiplyScalar(Math.max(controls.minDistance, Math.min(controls.maxDistance, r * k)))), 300);
}
// large picture: the header and the side panel step aside until the button (or Esc) brings them back
function bigView(on, native = true) {
  document.body.classList.toggle('bigView', on); buildPad(); $('#pad').hidden = !on; document.documentElement.style.setProperty('--top', $('#top').offsetHeight + 'px'); resize();
  if (native) try { if (on) document.documentElement.requestFullscreen?.().catch(() => {}); else if (document.fullscreenElement) document.exitFullscreen().catch(() => {}); } catch { /* not allowed here */ }
  if (brainOn) setTimeout(() => brainOn && !selected && frameBrain(), 60);
}
$('#zBig').onclick = () => bigView(!document.body.classList.contains('bigView'));
/* phone: two keys under the picture. Center brings what is shown back to the middle, seen from the same side; Full screen hides the bars of the site */
function centerView() {
  const d = $('#lesDirs .on'); if (les.active()) return d?.click();
  if (brainOn) return frameBrain();
  const b = selected && partById.get(selected) ? partBox(partById.get(selected)) : shownBox(); if (b.isEmpty()) return $('#zReset').onclick();
  fitBox(b, (tween ? tween.pb.clone().sub(tween.b) : camera.position.clone().sub(controls.target)), nm.all() ? 96 : 8);
}
const M_TXT = { c: ['Center', 'Centrer', 'Centrar', 'Centralizar', 'Zentrieren', 'توسيط', '居中', '中央へ', '가운데로', 'बीच में', 'Centra', 'Ortala', 'Căn giữa'], x: ['Exit', 'Quitter', 'Salir', 'Sair', 'Beenden', 'خروج', '退出', '終了', '나가기', 'बाहर', 'Esci', 'Çık', 'Thoát'] };
function phoneTools() {
  const i = Math.max(0, ['en', 'fr', 'es', 'pt', 'de', 'ar', 'zh', 'ja', 'ko', 'hi', 'it', 'tr', 'vi'].indexOf(lang())), big = document.body.classList.contains('bigView'); $('#mCenter b').textContent = $('#zCen b').textContent = $('#zCen').title = M_TXT.c[i]; $('#mBig b').textContent = big ? M_TXT.x[i] : t('big_view'); for (const q of ['#mCenter', '#mBig']) $(q).setAttribute('aria-label', $(q + ' b').textContent);
  const h = innerHeight; let b = 0; for (const q of ['#studyBar', '#info', '#lesCard', '#trCard', '#nmBar', '#sliceAxis', '#disBar']) { const e = $(q), r = e && !e.hidden && e.getBoundingClientRect(); if (r && r.height && r.top > h * 0.3 && r.bottom > h * 0.8) b = Math.max(b, h - r.top); }
  $('#mTools').style.bottom = `calc(${Math.round(b + 10)}px + ${b ? '0px' : 'env(safe-area-inset-bottom, 0px)'})`;
}
{ const seen = new ResizeObserver(phoneTools); for (const q of ['#studyBar', '#info', '#lesCard', '#nmBar', '#sliceAxis', '#disBar']) if ($(q)) seen.observe($(q)); new MutationObserver(phoneTools).observe(document.body, { attributes: true, attributeFilter: ['class'] }); new MutationObserver(phoneTools).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] }); addEventListener('resize', phoneTools); }
$('#mCenter').onclick = $('#zCen').onclick = centerView;
$('#mBig').onclick = () => { bigView(!document.body.classList.contains('bigView')); phoneTools(); setTimeout(centerView, 350); };
document.addEventListener('fullscreenchange', () => { if (!document.fullscreenElement && document.body.classList.contains('bigView')) bigView(false, false); });
addEventListener('keydown', (e) => { if (e.key === 'Escape' && document.body.classList.contains('bigView')) bigView(false); });
// the pad beside the full-screen picture: move, turn, jump to a region or a side (hold a button to keep going)
function moveView(x, y) { tween = null; const d = camera.position.distanceTo(controls.target) * 0.035, r = new THREE.Vector3().setFromMatrixColumn(camera.matrix, 0).multiplyScalar(-x * d).add(new THREE.Vector3().setFromMatrixColumn(camera.matrix, 1).multiplyScalar(-y * d)); controls.target.add(r); camera.position.add(r); markDirty(); }
function turnView(a, b) { tween = null; const o = camera.position.clone().sub(controls.target), s = new THREE.Spherical().setFromVector3(o); s.theta += a * 0.06; s.phi = Math.max(0.05, Math.min(Math.PI - 0.05, s.phi + b * 0.06)); camera.position.copy(controls.target).add(o.setFromSpherical(s)); camera.lookAt(controls.target); markDirty(); }
function buildPad() {
  const P = $('#pad'), A = { up: 'm6 15 6-6 6 6', down: 'm6 9 6 6 6-6', left: 'm15 6-6 6 6 6', right: 'm9 6 6 6-6 6' };
  if (!P.dataset.on) {
    P.dataset.on = 1;
    const cross = (k, mid) => `<div class="px" data-k="${k}">${['up', 'left', 'right', 'down'].map(d => `<button class="${d}" data-m="${k}:${d}" aria-label="${k} ${d}"><svg viewBox="0 0 24 24"><path d="${A[d]}"/></svg></button>`).join('')}<i>${mid}</i></div>`;
    P.innerHTML = cross('move', '<svg viewBox="0 0 24 24"><path d="M12 3v18M3 12h18M9.5 5.5 12 3l2.5 2.5M9.5 18.5 12 21l2.5-2.5M5.5 9.5 3 12l2.5 2.5M18.5 9.5 21 12l-2.5 2.5"/></svg>') + cross('turn', '<svg viewBox="0 0 24 24"><path d="M4 12a8 8 0 1 0 2.4-5.7"/><path d="M4 4v4.5h4.5"/></svg>') + '<select id="padR"></select><div class="pd"></div>';
    let h = null; const stop = () => { clearInterval(h); h = null; };
    const act = (m) => { const [k, d] = m.split(':'), x = d === 'left' ? -1 : d === 'right' ? 1 : 0, y = d === 'up' ? 1 : d === 'down' ? -1 : 0; if (k === 'move') moveView(x, y); else turnView(x, -y); };
    P.addEventListener('pointerdown', (e) => { const b = e.target.closest('[data-m]'); if (!b) return; e.preventDefault(); stop(); act(b.dataset.m); h = setInterval(() => act(b.dataset.m), 45); });
    for (const n of ['pointerup', 'pointerleave', 'pointercancel']) P.addEventListener(n, stop); addEventListener('blur', stop);
    P.addEventListener('click', (e) => { const b = e.target.closest('[data-m]'); if (b && !e.detail) act(b.dataset.m); const d = e.target.closest('[data-d]'); if (d) { if (brainOn) $(`#bbViews [data-v=${d.dataset.d}]`)?.click(); else goDir(d.dataset.d); } });
    $('#padR').onchange = (e) => { goRegion(e.target.value); e.target.blur(); };
  }
  const v = $('#padR').value; $('#padR').innerHTML = [...$('#regions').children].map(b => `<option value="${b.dataset.r}">${b.textContent}</option>`).join(''); if (v) $('#padR').value = v; $('#padR').hidden = brainOn;
  P.querySelector('.pd').innerHTML = [...$('#dirs').children].map(b => `<button data-d="${b.dataset.d}">${b.textContent}</button>`).join('');
}
pad({ dir: goDir, turn: turnView, reset: () => $('#zReset').onclick() });
addEventListener('keydown', (e) => {
  if (!document.body.classList.contains('bigView') || cutAxis !== 'off' || /INPUT|TEXTAREA|SELECT/.test(document.activeElement?.tagName)) return;
  const k = { ArrowUp: [0, 1], ArrowDown: [0, -1], ArrowLeft: [-1, 0], ArrowRight: [1, 0] }[e.key]; if (!k) return; e.preventDefault(); if (e.shiftKey) turnView(k[0], -k[1]); else moveView(...k);
});
$('#zIn').onclick = () => dolly(0.75); $('#zOut').onclick = () => dolly(1.33);
$('#zReset').onclick = () => { if (brainOn) return frameBrain(); names3.focus(null); if (sysFocus && !quiz.active) return sysLook(); const t = new THREE.Vector3(0, 0.88 * bodyScale, 0); flyTo(t, new THREE.Vector3(0, 1.0 * bodyScale, 3.6 * bodyScale)); };
function setCut(a) {
  cutAxis = a; for (const b of $('#cutAxis').children) b.classList.toggle('on', b.dataset.a === a);
  for (const b of $('#sliceAxis').children) b.classList.toggle('on', b.dataset.a === a);
  $('#cutPos').disabled = a === 'off'; applyCut(); sliceUI();
}
function sliceUI() {
  if (brainOn && cutAxis !== 'off') return brainSliceUI();
  const on = cutAxis !== 'off'; $('#sliceCtl').hidden = !on; $('#sliceAxis').hidden = !on; $('#sliceBtn').classList.toggle('on', on);
  if (!on) return;
  const v = +$('#cutPos').value; $('#slicePos').value = v;
  const [, lo, hi] = AX[cutAxis], pos = lo + (hi - lo) * v / 1000, cm = (pos * 100).toFixed(1);
  const L = { tra: ['top', 'bottom'], cor: ['w_ant', 'w_post'], sag: ['d_left', 'd_right'] }[cutAxis];
  $('#sTop').textContent = t(L[0]); $('#sBot').textContent = t(L[1]);
  $('#sLabel').textContent = cutAxis === 'tra' ? t('from_floor', cm) : Math.abs(pos) < 0.0005 ? t('w_level') : t('from_mid', Math.abs(pos * 100).toFixed(1), t(pos > 0 ? L[0] : L[1]).toLowerCase());
  $('#sLabel').style.top = (100 - v / 10) + '%';
}
// Transverse: keep the part below the cut and look at the cut face from above and in front, as in a CT read from the feet.
function sliceCamera(a) {
  const [tg, d] = aim();
  const v = { tra: [0, 0.75, 1], cor: [0, 0.15, 1], sag: [1, 0.15, 0.25] }[a];
  flyTo(tg, tg.clone().add(new THREE.Vector3(...v).normalize().multiplyScalar(d)));
}
function enterSlice(a) { $('#cutPos').value = a === 'tra' ? 640 : 500; $('#cutFlip').checked = a === 'tra'; setCut(a); sliceCamera(a); }
$('#sliceBtn').onclick = () => { if (brainOn) return brainSet(cutAxis === 'off' ? 'sec' : 'gyri'); if (cutAxis === 'off') enterSlice('tra'); else { $('#cutFlip').checked = false; setCut('off'); $('#zReset').onclick(); } };
$('#sliceAxis').onclick = (e) => { const a = e.target.dataset?.a; if (a) enterSlice(a); };
$('#slicePos').oninput = (e) => { $('#cutPos').value = e.target.value; applyCut(); sliceUI(); };
const stepSlice = (d) => { $('#cutPos').value = Math.max(0, Math.min(1000, +$('#cutPos').value + d)); applyCut(); sliceUI(); };
$('#sUp').onclick = () => stepSlice(10); $('#sDown').onclick = () => stepSlice(-10);
addEventListener('keydown', (e) => { if (cutAxis === 'off' || /INPUT|TEXTAREA/.test(document.activeElement?.tagName) && document.activeElement.type !== 'range') return;
  if (e.key === 'ArrowUp') { stepSlice(5); e.preventDefault(); } else if (e.key === 'ArrowDown') { stepSlice(-5); e.preventDefault(); } });

/* header subtitle: the author; the body reference goes to the Male / Female buttons' tooltips */
function setSub() {
  for (const b of $('#bodySeg').children) b.title = t(b.dataset.b === 'male' ? 'sub_male' : 'sub_female');
}
setSub();
/* ---------------------------------------------------------------- language, theme, keyboard */
const FLAGS = {
  en: '<svg viewBox="0 0 60 40"><rect width="60" height="40" fill="#012169"/><path d="M0 0l60 40M60 0 0 40" stroke="#fff" stroke-width="8"/><path d="M0 0l60 40M60 0 0 40" stroke="#C8102E" stroke-width="3"/><path d="M30 0v40M0 20h60" stroke="#fff" stroke-width="12"/><path d="M30 0v40M0 20h60" stroke="#C8102E" stroke-width="7"/></svg>',
  fr: '<svg viewBox="0 0 3 2"><rect width="1" height="2" fill="#002395"/><rect x="1" width="1" height="2" fill="#fff"/><rect x="2" width="1" height="2" fill="#ED2939"/></svg>',
  es: '<svg viewBox="0 0 3 2"><rect width="3" height="2" fill="#AA151B"/><rect y=".5" width="3" height="1" fill="#F1BF00"/></svg>',
  pt: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#009C3B"/><path d="M15 3 27 10 15 17 3 10z" fill="#FFDF00"/><circle cx="15" cy="10" r="4.2" fill="#002776"/></svg>',
  de: '<svg viewBox="0 0 5 3"><rect width="5" height="1" fill="#000"/><rect y="1" width="5" height="1" fill="#DD0000"/><rect y="2" width="5" height="1" fill="#FFCE00"/></svg>',
  ar: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#1d1f24"/><rect x=".75" y=".75" width="28.5" height="18.5" rx="2" fill="none" stroke="#c99a4e" stroke-width="1.5"/><text x="15" y="15" font-size="13" text-anchor="middle" fill="#e4c07e" font-family="Tahoma,Arial">ع</text></svg>',
  zh: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#EE1C25"/><path d="M5 2.5l1.1 3.3H9.6L6.8 7.8 7.9 11 5 9 2.1 11l1.1-3.2L.4 5.8h3.5z" fill="#FFFF00"/></svg>',
  ja: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#fff"/><circle cx="15" cy="10" r="6" fill="#BC002D"/></svg>',
  ko: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#fff"/><circle cx="15" cy="10" r="5" fill="#CD2E3A"/><path d="M10 10a5 5 0 0 0 10 0a2.5 2.5 0 0 0-5 0a2.5 2.5 0 0 1-5 0z" fill="#0047A0"/><g stroke="#000" stroke-width="1.1"><path d="M4 4.5l3-2M4.8 5.7l3-2M5.6 6.9l3-2M22.4 13.1l3-2M23.2 14.3l3-2M24 15.5l3-2M4 15.5l3 2M22.4 6.9l3 -2M24 4.5l3 2"/></g></svg>',
  hi: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#fff"/><rect width="30" height="6.67" fill="#FF9933"/><rect y="13.33" width="30" height="6.67" fill="#138808"/><circle cx="15" cy="10" r="2.6" fill="none" stroke="#000080" stroke-width=".8"/></svg>',
  it: '<svg viewBox="0 0 30 20"><rect width="10" height="20" fill="#009246"/><rect x="10" width="10" height="20" fill="#fff"/><rect x="20" width="10" height="20" fill="#CE2B37"/></svg>',
  tr: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#E30A17"/><circle cx="11" cy="10" r="5" fill="#fff"/><circle cx="12.300" cy="10" r="4" fill="#E30A17"/><path d="m19.800 10-4.500 1.460 2.780-3.820v4.720l-2.780-3.820z" fill="#fff"/></svg>',
  vi: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#DA251D"/><path d="m15 4 1.350 4.150h4.360l-3.530 2.560 1.350 4.150L15 12.300l-3.530 2.560 1.350-4.150-3.530-2.560h4.360z" fill="#FFFF00"/></svg>',
  la: '<svg viewBox="0 0 30 20"><rect width="30" height="20" fill="#1d1f24"/><rect x=".75" y=".75" width="28.5" height="18.5" rx="2" fill="none" stroke="#c99a4e" stroke-width="1.5"/><text x="15" y="14" font-size="9" font-weight="700" text-anchor="middle" fill="#e4c07e" font-family="Georgia,serif">LA</text></svg>',
};
function buildLangMenu() {
  const ul = $('#langMenu'); ul.innerHTML = '';
  for (const L of LANGS) {
    const li = document.createElement('li'); li.dir = L.rtl ? 'rtl' : 'ltr'; li.className = L.id === lang() ? 'on' : '';
    li.innerHTML = `<span class="flag">${FLAGS[L.id]}</span><span></span>`; li.lastChild.textContent = L.name;
    li.onclick = () => { ul.hidden = true; changeLang(L.id); };
    ul.appendChild(li);
  }
  $('#langFlag').innerHTML = FLAGS[lang()];
}
async function changeLang(id) {
  setLangCode(id); await loadTexts(id); if (lang() !== id) return; applyStatic(); buildLangMenu();
  if (manifest) {
    for (const p of manifest.parts) p._n = norm(p.n + ' ' + alias(p.n) + ' ' + (p.a || '') + ' ' + allNames(p.n));
    setSub();
    $('#bodyNote').hidden = true;
    buildLayerUI(); updateLayerUI();
  }
  for (const [id, el] of pins) { const p = partById.get(id); if (p) el.lastChild.textContent = dn(p.n); }
  if (selected) select(selected);
  if (cmp.a) $('#cmpA').value = dn(cmp.a.n); if (cmp.b) $('#cmpB').value = dn(cmp.b.n); compareNow();
  if (quiz.active && !quiz.answered) nextQuestion();
  sliceUI(); nm.paint(); nameButtons(); names3.invalidate();
  if (galMod) galMod.galLang(); disShow();
  guide?.langChanged(); apart?.langChanged(); tmap?.then((m) => m.langChanged()); if (bodySec) bodySec.then((m) => m.langChanged()).catch(() => {}); if (stage) stage.then((m) => m.langChanged()).catch(() => {});
  dispLoad.then((m) => m?.langChanged()); if (qbMod) qbMod.qbLang(); if (homeOn) homeLoad().then((m) => m.langChanged()); if (mot) mot.langChanged(); for (const [k, f] of [['#libView', libLoad], ['#pathView', pathLoad], ['#cubeView', cubeLoad], ['#osView', ospeLoad]]) if ($(k)) f().then((m) => m.langChanged()).catch(() => {});
  $('#hints').hidden = false; resize();
}
$('#langBtn').onclick = (e) => { e.stopPropagation(); $('#langMenu').hidden = !$('#langMenu').hidden; };
addEventListener('click', (e) => { if (!e.target.closest('.lang')) $('#langMenu').hidden = true; });
$('#themeBtn').onclick = () => {
  const next = document.documentElement.dataset.theme === 'light' ? 'dark' : 'light';
  document.documentElement.dataset.theme = next; try { localStorage.setItem('atlas.theme', next); } catch { /* storage blocked */ }
  paleBones(); renderer.toneMappingExposure = expo(); markDirty();
};
addEventListener('keydown', (e) => { if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === 'k') { e.preventDefault(); qEl.focus(); qEl.select(); } });
setLangCode(initialLang()); applyStatic(); buildLangMenu();

/* the top bar can wrap on small screens: keep everything below it */
if (innerWidth < 760 || innerHeight < 481) { $('#side').classList.add('closed'); $('#side').getBoundingClientRect(); }   // read once: closed without sliding
// the panels stay unseen until the height of the header is known: nothing jumps on the first picture
new ResizeObserver(() => { document.documentElement.style.setProperty('--top', $('#top').offsetHeight + 'px'); resize(); document.documentElement.classList.add('up'); }).observe($('#top'));

/* ---------------------------------------------------------------- boot */
(async function boot() {
  try {
    resize();
    requestAnimationFrame(frame);
    await Promise.all([loadNames(`data/names.json?v=${DATA_VER}`), loadTexts()]); applyStatic(); textsUp();
    await loadBody('male').catch(e => { if (!net.isNet(e)) throw e; netMsg(() => openBody('male')); });
    window.__atlas = { les, quizClick, groupIds, nextQuestion, composer, gtao, get aoDone() { return aoDone; }, THREE, scene, camera, controls, select, setLayers, goRegion, goDir, partById, meshOf, sysState, quiz, startQuiz, renderer, pick, ensureSystem, setSystemVisible, loadBody, BODIES, get sex() { return sex; }, get manifest() { return manifest; } };
    document.body.dataset.ready = '1';
    if (innerWidth < 760 || innerHeight < 481) $('#side').classList.add('closed');
  } catch (e) { showError(e); }
})();

