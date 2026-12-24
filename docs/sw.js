/* Service worker for the CBIO+ course. It serves files saved by the "Download my lessons" button
   when there is no connection. It never sends data anywhere. */
const CACHE = 'cbio-course';
self.addEventListener('install', e => self.skipWaiting());
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()));
self.addEventListener('fetch', e => {
  if (e.request.method !== 'GET') return;
  e.respondWith((async () => {
    const c = await caches.open(CACHE);
    try {
      const r = await fetch(e.request);
      // keep the saved copy fresh when online; audio is range-requested, so only full responses are stored
      if (r.ok && r.status === 200 && (await c.match(e.request, { ignoreSearch: true }))) c.put(e.request, r.clone());
      return r;
    } catch (err) {
      const hit = await c.match(e.request, { ignoreSearch: true }) || (e.request.mode === 'navigate' ? await c.match('index.html') || await c.match('./') : null);
      if (hit) return hit;
      throw err;
    }
  })());
});
