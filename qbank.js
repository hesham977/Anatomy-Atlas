/* Question bank: single-best-answer MCQs with explanations, by region or system, linked to the 3D model.
   Questions are original, written for this atlas and reviewed by the author (data-qbank/, English). */
import { json } from './net.js?v=ui136';
import { t, dn } from './i18n.js?v=ui136';
import { figure, notice, radLink } from './ospe.js?v=ui136';
import { graded, due, reviewButton } from './shared/review.js';

const $ = (s) => document.querySelector(s);
const PRE = { upper_limb: 'UL', lower_limb: 'LL', thorax: 'TH', abdomen: 'AB', pelvis: 'PE', back: 'BK', head: 'HD', neck: 'NK', neuro: 'NR', radiology: 'RD', cardio: 'CV', resp: 'RS', digestive: 'DG', urogenital: 'UG', joints: 'JT' };
const DIR = 'data-qbank/', VER = 'q8';
let INDEX = null, CASES = null, api = null;
const S = { list: [], i: 0, score: 0, missed: [], answered: false, order: [], case: null };
const esc = (x) => String(x).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const shuffle = (a) => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
// question files are small: always revalidate, so new sets show up at once
const get = async (f) => { return json(`${DIR}${f}?v=${VER}`); };

/* panel: the sets to draw from */
export async function qbInit(appApi) {
  api = appApi;
  if (!INDEX) INDEX = await get('index.json');
  const box = $('#qbSets');
  if (!box.children.length) {
    INDEX.sets.forEach((s, k) => {
      const b = document.createElement('button'); b.dataset.s = s.id; if (k === 0) b.classList.add('on');
      b.onclick = () => { b.classList.toggle('on'); if (!box.querySelector('.on')) b.classList.add('on'); };
      box.appendChild(b);
    });
  }
  qbLang();
}
export function qbLang() {
  if (CASES) csList();
  if ($('#quizMode .on')?.dataset.m === 'case') $('#quizStart').textContent = t('cs_random');
  if (!INDEX) return;
  for (const b of $('#qbSets').children) { const s = INDEX.sets.find(x => x.id === b.dataset.s); b.textContent = `${t('qs_' + s.id)} (${s.n})`; const pre = PRE[s.id], d = Object.keys(LOG).filter((i) => i.replace(/\d+$/, '') === pre).length; if (d) { const g = document.createElement('small'); g.className = 'qdone'; g.textContent = ` ${Math.min(100, Math.round(d / s.n * 100))}%`; b.append(g); } }
  if ($('#qbCard') && !$('#qbCard').hidden) render();
}

/* what has been answered, kept in this browser only: id -> 1 right, 0 wrong */
let LOG = {}; try { LOG = JSON.parse(localStorage.getItem('atlas.qbank') || '{}'); } catch { /* storage closed */ }
const note = (id, ok) => { if (!id) return; LOG[id] = ok ? 1 : 0; try { localStorage.setItem('atlas.qbank', JSON.stringify(LOG)); } catch { /* storage closed */ } };
// a round is mixed from 30 % knowledge, 30 % pictures, 30 % clinical and 10 % advanced questions; new and missed questions come first
const kind = (q) => ({ recall: 1, image: 1, clinical: 1, advanced: 1 })[q.type] ? q.type : /year-old|patient|\b(man|woman|child|baby|boy|girl|player|injur|fractur|surgeon|surgery)/i.test(q.stem) ? 'clinical' : 'recall';
function blend(all, len) {
  const box = { recall: [], image: [], clinical: [], advanced: [] }, out = []; for (const q of shuffle(all)) box[kind(q)].push(q); for (const k in box) box[k].sort((a, b) => (LOG[a.id] ?? -1) - (LOG[b.id] ?? -1));
  for (const [k, s] of [['recall', .3], ['image', .3], ['clinical', .3], ['advanced', .1]]) out.push(...box[k].splice(0, Math.round(len * s))); const rest = Object.values(box).flat().sort((a, b) => (LOG[a.id] ?? -1) - (LOG[b.id] ?? -1)); while (out.length < len && rest.length) out.push(rest.shift()); return shuffle(out.slice(0, len));
}

/* session */
export async function qbStart(len) {
  const ids = [...document.querySelectorAll('#qbSets .on')].map(b => b.dataset.s);
  const sets = await Promise.all(ids.map(id => get(INDEX.sets.find(s => s.id === id).file)));
  const all = sets.flatMap(s => s.questions.map(q => ({ ...q, set: s.id })));
  S.case = null;
  S.list = blend(all, len); S.i = 0; S.score = 0; S.missed = [];
  $('#qbEnd').hidden = true; $('#qbCard').hidden = false;
  next();
}

/* spaced review: the questions whose day has come, from all sets, at most 30 at a time */
async function dueStart() {
  const ids = due(), sets = await Promise.all(INDEX.sets.map(s => get(s.file))), all = new Map(sets.flatMap(s => s.questions.map(q => [q.id, { ...q, set: s.id }])));
  const list = ids.filter(id => all.has(id)).slice(0, 30).map(id => all.get(id)); if (!list.length) return;
  S.case = null; S.list = shuffle(list); S.i = 0; S.score = 0; S.missed = []; $('#qbEnd').hidden = true; $('#qbCard').hidden = false; next();
}

/* clinical cases: a scenario followed by questions in a fixed order, then the key points */
export async function csInit() {
  if (!CASES) CASES = (await get('cases.json')).cases;
  csList();
}
function csList() {
  const box = $('#csList'); box.innerHTML = '';
  let reg = null, n = 0;
  for (const c of CASES) {
    n++;
    if (c.region !== reg) { reg = c.region; const h = document.createElement('div'); h.className = 'csReg'; h.textContent = t('qs_' + reg); box.appendChild(h); }
    const b = document.createElement('button'); b.dataset.c = c.id;
    b.innerHTML = `<i>${n}</i><span>${esc(c.title)}</span>`;
    b.onclick = () => csStart(c.id);
    box.appendChild(b);
  }
}
export async function csStart(id) {
  await csInit();
  const c = id ? CASES.find(x => x.id === id) : CASES[Math.floor(Math.random() * CASES.length)];
  S.case = c; S.list = c.questions.slice(); S.i = 0; S.score = 0; S.missed = [];
  $('#qbEnd').hidden = true; $('#qbCard').hidden = false; $('#qbCard').scrollTop = 0;
  next();
}
function next() {
  S.answered = false;
  if (S.i >= S.list.length) return end();
  const q = S.list[S.i];
  S.order = shuffle(q.options.map((_, k) => k));
  render();
}
function render() {
  const q = S.list[S.i]; if (!q) return;
  $('#qbProg').textContent = t('question_n', S.i + 1, S.list.length);
  $('#qbScore').textContent = t('score', S.score);
  $('#qbCase').hidden = !S.case;
  if (S.case) { $('#qbCaseT').textContent = `${t('cs_case', CASES.indexOf(S.case) + 1)} · ${S.case.title}`; $('#qbCaseS').textContent = S.case.scenario; }
  $('#qbStem').textContent = q.stem; const im = $('#qbImg'); im.hidden = !q.img; if (q.img) { if (im.dataset.q !== q.id) { im.dataset.q = q.id; im.replaceChildren(figure(q.img)); } } else { im.dataset.q = ''; im.replaceChildren(); }
  const box = $('#qbOpts'); box.innerHTML = '';
  S.order.forEach((k) => {
    const b = document.createElement('button'); b.textContent = q.options[k]; b.dataset.k = k;
    b.onclick = () => answer(k);
    if (S.answered) { b.disabled = true; if (k === q.answer) b.classList.add('ok'); else if (k === S.picked) b.classList.add('bad'); }
    box.appendChild(b);
  });
  const fb = $('#qbFb');
  if (S.answered) {
    const ok = S.picked === q.answer;
    fb.innerHTML = `<b class="${ok ? 'ok' : 'bad'}">${esc(ok ? t('correct') : t('qb_wrong', q.options[q.answer]))}</b><p>${esc(q.explanation)}</p>${q.why ? `<b class="qwhy">${esc(t('qb_why'))}</b><ul class="qwhy">${S.order.filter((k) => k !== q.answer).map((k) => `<li><b>${esc(q.options[k])}</b> ${esc(q.why[k])}</li>`).join('')}</ul>` : ''}`;
    if (q.why || (S.case && +S.case.id.slice(1) > 40)) { const r = notice(); if (r) fb.append(r); }
    if (q.rad) fb.append(radLink(q.rad)); else if (q.model) { const g = document.createElement('button'); g.className = 'link'; g.textContent = t('os_model'); g.onclick = () => { location.hash = ''; location.hash = 'model=' + q.model; }; fb.appendChild(g); } else if (q.img?.b) { const g = document.createElement('button'); g.className = 'link'; g.textContent = t('os_photo'); g.onclick = () => { location.hash = ''; location.hash = 'photo=' + q.img.b; }; fb.appendChild(g); }
    if (q.links && q.links.length) {
      const s3 = document.createElement('button'); s3.className = 'link'; s3.textContent = t('qb_show3d');
      s3.onclick = () => api.showByName(q.links);
      fb.appendChild(s3);
    }
    fb.hidden = false;
    const n = $('#qbNext'); n.hidden = false; n.textContent = S.i + 1 >= S.list.length ? t('finish') : t('next');
  } else { fb.hidden = true; $('#qbNext').hidden = true; }
}
function answer(k) {
  if (S.answered) return;
  const q = S.list[S.i];
  S.answered = true; S.picked = k; graded(q.id, S.case?.region || q.set, k === q.answer);
  note(q.id, k === q.answer); if (k === q.answer) S.score++; else S.missed.push(q);
  render();
  $('#qbFb').scrollIntoView({ block: 'nearest', behavior: 'smooth' });
}
function end() {
  $('#qbCard').hidden = true;
  const box = $('#qbEnd'); box.hidden = false;
  $('#qbEndTitle').textContent = t('qb_done', S.score, S.list.length);
  const ul = $('#qbMissed'); ul.innerHTML = '';
  for (const q of S.missed) {
    const li = document.createElement('li');
    li.innerHTML = `<p>${esc(q.stem)}</p><b>${esc(q.options[q.answer])}</b><p class="hint">${esc(q.explanation)}</p>`;
    ul.appendChild(li);
  }
  $('#qbRetry').hidden = !S.missed.length || !!S.case;
  $('#qbKey').hidden = !S.case; $('#qbNextCase').hidden = !S.case;
  if (S.case) $('#qbKeyT').textContent = S.case.key;
}
export function qbClose() { $('#qbCard').hidden = true; $('#qbEnd').hidden = true; }

/* wire the card's own buttons once */
$('#qbNext').onclick = () => { S.i++; next(); };
$('#qbExit').onclick = () => end();
$('#qbRetry').onclick = () => { S.list = shuffle(S.missed.slice()); S.i = 0; S.score = 0; S.missed = []; $('#qbEnd').hidden = true; $('#qbCard').hidden = false; next(); };
$('#qbEndClose').onclick = () => qbClose();
$('#qbNextCase').onclick = () => { const k = CASES.indexOf(S.case); csStart(CASES[(k + 1) % CASES.length].id); };

reviewButton($('#quizStart'), () => dueStart().catch((e) => console.warn('review', e)));
