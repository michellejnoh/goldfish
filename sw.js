// offline cache: the app files are kept on the phone. The page and ko.js are fetched fresh when online (falling back to the copy),
// everything else is served from the cache. Firestore and other sites are never touched.
const C='goldfish-20261220162612',CORE=['./','index.html','ko.js','vendor/three.min.js','bootfish.webp','manifest.webmanifest','fonts/nanum-pen-script.css','fonts/caveat-latin-400-normal.woff2','fonts/caveat-latin-500-normal.woff2'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(CORE)).catch(()=>{}));self.skipWaiting();});
// the Korean font pieces live in their own cache that survives updates, so they're fetched once
const FC='goldfish-fonts';
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k!==C&&k!==FC).map(k=>caches.delete(k)))).then(()=>self.clients.claim()));});
self.addEventListener('fetch',e=>{const r=e.request,u=new URL(r.url);if(r.method!=='GET'||u.origin!==location.origin||u.pathname.endsWith('version.json'))return;
  const fresh=r.mode==='navigate'||/\/(index\.html|ko\.js)?$/.test(u.pathname)&&!u.pathname.includes('/vendor/');
  if(fresh){e.respondWith(fetch(r).then(res=>{if(res.ok){const cp=res.clone();caches.open(C).then(c=>c.put(r,cp));}return res;}).catch(()=>caches.match(r).then(m=>m||caches.match('index.html'))));return;}
  const fc=u.pathname.includes('/fonts/nanum/');
  e.respondWith(caches.match(r).then(m=>m||fetch(r).then(res=>{if(res.ok&&res.type==='basic'){const cp=res.clone();caches.open(fc?FC:C).then(c=>c.put(r,cp));}return res;})));});
