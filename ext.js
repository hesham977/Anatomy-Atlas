// 3D Anatomy Atlas - (c) Prof. Hesham N. Mustafa - program code: AGPL-3.0
/* Every subject in its own atlas: on the website films open in the Radiology atlas, microscopic models in the Histology atlas and development in the Embryology atlas. The Windows app keeps models and development inside; X-ray, CT and MRI are never in it: they open in the Radiology atlas in the browser. */
export const WEB = location.protocol !== 'app:';
const RAD = 'https://hesham977.github.io/Virtual-Radiology-Atlas/#film=', HIS = 'https://hesham977.github.io/Virtual-Histology-Atlas/#model=', EMB = 'https://hesham977.github.io/Virtual-Embryology-Atlas/#lecture=';
const TOPIC = { 'thx.9.1': RAD + 'cxpa', 'thx.9.2': RAD + 'cxlat', 'thx.8': EMB + '32.1', 'cvs.4.1': EMB + '29.1', 'cvs.4.2': EMB + '30.1', 'cvs.4.3': EMB + '31.1', 'neu.1.10': EMB + '38.1', 'll.11.12': RAD + 'hip', 'll.11.13': RAD + 'knap', 'll.11.14': RAD + 'ftlat', 'pel.1.10': RAD + 'pelm', 'ul.9.9': RAD + 'sholg', 'ul.9.10': RAD + 'elap', 'ul.9.11': RAD + 'hdpa' };
const MICRO = ['lung', 'liver', 'gut', 'nephron', 'snail', 'cochlea'];
const only = (u) => (WEB || /Radiology/.test(u || '') ? u || null : null);
export const topic = (m, l, i) => only(TOPIC[`${m}.${l + 1}.${i + 1}`] || TOPIC[`${m}.${l + 1}`]);
export const model = (id) => WEB && MICRO.includes(id) ? HIS + id : null;
export const histo = (u) => WEB ? HIS.replace('model=', '') + u : null;      // a word of microscopic anatomy: the page of the Histology atlas that explains it
export const film = (id) => RAD + (id === 'cxl' || /lat/.test(id || '') ? 'cxlat' : 'cxpa');
export const here = (id) => !WEB || (!MICRO.includes(id) && id !== 'ear');      // the drawn ear only where the real one is not shown
export const go = (u) => { if (!u) return false; location.href = u; if (!WEB && /^#(lecture|xray)=/.test(location.hash)) history.replaceState(null, '', location.pathname); return true; };      // in the app the page stays: clear the address, so that the same link works again
export const mark = (u) => !u ? '' : /Radiology/.test(u) ? 'rad_nav' : /Histology/.test(u) ? 'histo' : 'embryo';   // key of the name of that atlas
