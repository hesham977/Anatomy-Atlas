/* The light version (lite.html: lecture texts, questions without pictures, cases) works without internet. Only its few files are kept
   here; the 3D atlas itself always comes from the network. When a page of the atlas cannot be reached, the light version opens instead.
   V is written by tools/build_lite.py. (c) Prof. Hesham N. Mustafa */
const V = 'e708a47ea0';
const FILES = ['lite.html', 'lite.css', 'lite.js', 'lite.webmanifest', 'shared/review.js', 'data-les/lite.json', 'icons/app-192.png'];
const ROOT = new URL(self.registration.scope).pathname, PRE = ROOT.replace(/\W+/g, '') + '-lite-', NAME = PRE + V;
self.addEventListener('install', (e) => e.waitUntil((async () => {
  const c = await caches.open(NAME); await c.addAll(FILES.map((f) => new Request(ROOT + f, { cache: 'no-cache' }))); await self.skipWaiting();
})()));
self.addEventListener('activate', (e) => e.waitUntil((async () => {
  for (const k of await caches.keys()) if (k.startsWith(PRE) && k !== NAME) await caches.delete(k);
  await self.clients.claim();
})()));
const kept = async (f) => (await caches.open(NAME)).match(ROOT + f);
/* the network first, so that a correction shows at once; the saved copy after four seconds or without a connection */
async function fresh(req, f) {
  const net = fetch(req).then(async (r) => { if (r.status === 200) await (await caches.open(NAME)).put(ROOT + f, r.clone()); return r; });
  const old = await kept(f); if (!old) return net;
  return Promise.race([net.then((r) => (r.ok ? r : old), () => old), new Promise((r) => setTimeout(() => r(old), 4000))]);
}
self.addEventListener('fetch', (e) => {
  const q = e.request, u = new URL(q.url); if (q.method !== 'GET' || u.origin !== location.origin || !u.pathname.startsWith(ROOT)) return;
  const f = u.pathname.slice(ROOT.length);
  if (FILES.includes(f)) { e.respondWith(fresh(q, f)); e.waitUntil(new Promise((r) => setTimeout(r, 4500))); return; }
  if (q.mode !== 'navigate') return;
  e.respondWith(fetch(q).catch(async (err) => {
    if (!(await kept('lite.html'))) throw err;
    const m = /^lectures\/([a-z]+)-(\d+)-/.exec(f);
    return Response.redirect(`${ROOT}lite.html#${m ? `l=${m[1]}.${m[2]}` : 'lec'}`);
  }));
});
