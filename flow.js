// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Circulation: the vessels of the male body with the blood moving in them. Every corner of the vessels carries its way along the vessel tree from the heart
   (data-les/model-flow-d.bin.gz, written by tools/models/regional/flow.py), so the bands run outwards in the arteries and back to the heart in the veins. */
import * as THREE from 'three';
import { bytes } from './net.js?v=ui136';
import { t } from './i18n.js?v=ui136';
import { shape } from './models3d.js?v=ui136d3';
const VER = 'f2', X = new THREE.Color();
// name, colour, text, direction of the flow (1 away from the heart, -1 towards the heart or the liver)
const P = {
  heart: ['Heart', '#b9574c', 'The right side sends blood to the lungs, the left side to the whole body. Both sides beat together.', 0],
  sa: ['Systemic arteries', '#d8342c', 'From the left ventricle and the aorta to all organs. The wall of the aorta stretches in systole and keeps the blood moving in diastole.', 1],
  sv: ['Systemic veins', '#3f62c9', 'Bring the blood back to the right atrium through the two venae cavae. Valves and the muscles of the leg help against gravity.', -1],
  pa: ['Pulmonary arteries', '#6f8fe6', 'Carry blood that is poor in oxygen from the right ventricle to the lungs.', 1],
  pu: ['Pulmonary veins', '#f0705a', 'Bring blood that is rich in oxygen to the left atrium. They are the only veins of the adult with such blood.', -1],
  pv: ['Portal vein and tributaries', '#8a5fd6', 'Collects the blood of the stomach, bowel, pancreas and spleen and takes it to the liver, before it reaches the inferior vena cava through the hepatic veins.', -1],
};
let M = null;
export async function load() {
  if (M) return M;
  const { H, geo } = await shape('flow'), raw = await bytes(`data-les/model-flow-d.bin.gz?v=${VER}`), u = raw[0] === 0x1f ? new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()) : raw, n = H.nv, D = new Float32Array(n);
  for (let i = 0, v = 0; i < n; i++) { const z = u[i] | u[n + i] << 8; v += (z >>> 1) ^ -(z & 1); D[i] = v; }
  const root = new THREE.Group(); root.scale.setScalar(.01); root.updateMatrixWorld(true); const U = { uT: { value: 0 } }, mats = {}, parts = []; let b = 0;
  for (const [k, g] of geo) {
    const q = P[k], c = g.attributes.position.count; g.setAttribute('aD', new THREE.BufferAttribute(D.subarray(b, b + c), 1)); b += c;
    const m = new THREE.MeshStandardMaterial({ color: q[1], roughness: .42, metalness: 0, side: THREE.DoubleSide }); m.userData.s = { value: q[3] }; m.userData.l = { value: 0 };
    m.onBeforeCompile = (s) => { s.uniforms.uT = U.uT; s.uniforms.uS = m.userData.s; s.uniforms.uL = m.userData.l;
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute float aD; varying float vD; uniform float uT, uS;').replace('#include <begin_vertex>', '#include <begin_vertex>\n vD = aD; if (uS == 0.) { float b = fract(uT * .9); transformed -= normal * 2.2 * smoothstep(0., .18, b) * (1. - smoothstep(.18, .5, b)); }');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vD; uniform float uT, uS, uL;').replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\n { float w = uS == 0. ? 0. : fract(vD / 95. * uS - uT * .9), a = smoothstep(0., .12, w) * (1. - smoothstep(.12, .5, w)); totalEmissiveRadiance += diffuseColor.rgb * (uL * .35 + (uS == 0. ? 0. : a * 1.5)); diffuseColor.rgb *= uS == 0. ? 1. : .5 + .5 * a; }'); };
    mats[k] = m; const o = new THREE.Mesh(g, m); o.userData.k = k; root.add(o); parts.push({ id: k, n: q[0], c: q[1], d: q[2], at: H.at[k] });
  }
  let run = !matchMedia('(prefers-reduced-motion: reduce)').matches, sp = 1, last = 0;
  M = { title: '', fresh: true, root, parts, note: 'The bright bands show the direction of the blood. Their speed is not to scale: blood takes about one minute for the whole way at rest. The vessels end where they become too small for the model; the capillaries lie between the arteries and the veins.',
    views: { v_front: [0, 4, 36, 0, -1.1, 0, 7.4], v_back: [180, 4, 36, 0, -1.1, 0, 7.4], gr_thorax: [-14, 6, 9, 0, 4.4, 0], gr_abdomen: [0, 4, 9.500, 0, 2.6, 0], gr_head: [-38, 6, 9, 0, 6.9, 0] },
    credit: 'Vessels: BodyParts3D, The Database Center for Life Science (CC BY 4.0), reduced; way along the vessels computed for this atlas. Texts: this atlas.', hit: (k) => k.object.userData.k,
    paint: (lit, off) => { const any = lit.size > 0; for (const o of root.children) { const k = o.userData.k, m = mats[k], on = lit.has(k); o.visible = !off.has(k); m.color.set(P[k][1]); m.userData.l.value = on ? 1 : 0; if (any && !on) m.color.lerp(X.set('#4b4a4c'), .55); } },
    tick: (now) => { const d = Math.min(.1, (now - last) / 1000 || 0); last = now; if (!run) return false; U.uT.value = (U.uT.value + d * sp) % 1e4; return true; },
    attach: () => { const e = document.createElement('div'); e.className = 'st3t flow'; const btn = document.createElement('button'), lab = document.createElement('label'), r = document.createElement('input'), o = document.createElement('output'); btn.type = 'button';
      const say = () => { btn.textContent = (run ? '❚❚ ' : '▶ ') + t(run ? 'fl_pause' : 'fl_play'); btn.classList.toggle('on', run); o.textContent = `${sp}×`; };
      btn.onclick = () => { run = !run; last = performance.now(); say(); }; r.type = 'range'; r.min = .25; r.max = 3; r.step = .25; r.value = sp; r.setAttribute('aria-label', t('fl_speed')); r.oninput = () => { sp = +r.value; say(); }; lab.append(t('fl_speed'), r, o); e.append(btn, lab); say(); return e; } };
  return M;
}
export const menu = () => ({ key: 'flow', title: () => t('fl_title'), items: [{ id: 'body', label: () => t('fl_title'), hash: 'flow=body', load }] });
