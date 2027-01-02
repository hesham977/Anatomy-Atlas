// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Every subject in its own atlas: on the website films open in the Radiology atlas, microscopic models in the Histology atlas and development in the Embryology atlas. The Windows app follows the same rule: those links open in the browser. */
export const WEB = location.protocol !== 'app:';
const RAD = 'https://hesham977.github.io/Virtual-Radiology-Atlas/#film=', HIS = 'https://hesham977.github.io/Virtual-Histology-Atlas/#model=', EMB = 'https://hesham977.github.io/Virtual-Embryology-Atlas/#lecture=';
const TOPIC = { 'thx.9.1': RAD + 'cxpa', 'thx.9.2': RAD + 'cxlat', 'thx.8': EMB + '32.1', 'cvs.4.1': EMB + '29.1', 'cvs.4.2': EMB + '30.1', 'cvs.4.3': EMB + '31.1', 'neu.1.10': EMB + '38.1', 'll.11.12': RAD + 'hip', 'll.11.13': RAD + 'knap', 'll.11.14': RAD + 'ftlat', 'pel.1.10': RAD + 'pelm', 'ul.9.9': RAD + 'sholg', 'ul.9.10': RAD + 'elap', 'ul.9.11': RAD + 'hdpa' };
const MICRO = ['lung', 'liver', 'gut', 'nephron', 'snail', 'cochlea'];
const EMBRYO = { placent: EMB + '13.2' };      // models whose place is the Embryology atlas
const DRAWN = { tube: EMB + '38.1', ves: EMB + '38.4', plates: EMB + '38.6', ntd: EMB + '38.14', cbx: HIS.replace('model=', 'lecture=') + '7.23' };   // drawings of development and of microscopic layers
export const DEVELOP = { 'Embryo': '16.5', 'Fetus': '16.1', 'Placenta': '13.2', 'Umbilical cord': '14.8', 'Amniotic sac': '14.1', 'Yolk sac': '15.1', 'Neural plate': '38.1', 'Neural tube': '38.2', 'Neural crest': '38.3', 'Brain vesicles': '38.4', 'Alar plate': '38.6', 'Basal plate': '38.6', 'Spina bifida': '38.16' };      // words of development for the library
export const develop = (k) => EMB + k;
export const drawing = (id) => DRAWN[id] || null;
export const PHOTOS = { '164-5': 'e5101', '164-6': 'e5102', '164-7': 'e5103', o45: 'e5104', o47: 'e4022', o48: 'e487' };   // photographs of the embryo and the placenta: number here, number in the Embryology atlas
export const photo = (b) => PHOTOS[b] ? EMB.replace('lecture=', 'image=') + PHOTOS[b] : null;
export const topic = (m, l, i) => TOPIC[`${m}.${l + 1}.${i + 1}`] || TOPIC[`${m}.${l + 1}`] || null;
export const model = (id) => MICRO.includes(id) ? HIS + id : EMBRYO[id] || null;
export const part = (id, p) => MICRO.includes(id) ? `${HIS}${id}.${p}` : EMBRYO[id] || null;      // a part of such a model
export const histo = (u) => HIS.replace('model=', '') + u;      // a word of microscopic anatomy: the page of the Histology atlas that explains it
export const film = (id) => RAD + (id === 'cxl' || /lat/.test(id || '') ? 'cxlat' : 'cxpa');
export const here = (id) => !MICRO.includes(id) && !EMBRYO[id] && (!WEB || id !== 'ear');      // the drawn ear only where the real one is not shown
export const go = (u) => { if (!u) return false; location.href = u; if (!WEB && /^#(lecture|xray|model|photo)=/.test(location.hash)) history.replaceState(null, '', location.pathname); return true; };      // in the app the page stays: clear the address, so that the same link works again
export const earCT = (k, p) => `${RAD.replace('film=', 'view=')}ct_ear1.${k === 'co' ? `cor.${Math.round((39.4 - p) / .25)}` : k === 'sa' ? `sag.${Math.round((p + 29.4) / .25)}` : `ax.${Math.round((29.2 - p) / .25)}`}`;      // CT of the bone of the real ear, at the same slice (grid: tools/studies/ear.py of that atlas)
export const mark = (u) => !u ? '' : /Radiology/.test(u) ? 'rad_nav' : /Histology/.test(u) ? 'histo' : 'embryo';   // key of the name of that atlas
