const APP_VERSION = '1798536884';
const CACHE_NAME = 'pwa-cache-' + APP_VERSION;
const RUNTIME_CACHE = 'faiq-runtime-v1';
const WEBP_CACHE = 'faiq-webp-offline-v1';
const OFFLINE_URL = './offline.html';

const CORE_PRECACHE_URLS = [
  './',
  'index.html',
  'manifest.json',
  'offline.html',
  'pwa-register.js',
  'version.json',
  'vendor/lucide.min.js',
  'vendor/sql-wasm.js',
  'vendor/sql-wasm.wasm',
  'icon-192.png',
  'icon-512.png',
  'apple-touch-icon.png',
  'data/manifest.json'
];

self.addEventListener('install', (event) => {
  event.waitUntil((async () => {
    const cache = await caches.open(CACHE_NAME);
    const BATCH_SIZE = 4;
    for (let i = 0; i < CORE_PRECACHE_URLS.length; i += BATCH_SIZE) {
      const batch = CORE_PRECACHE_URLS.slice(i, i + BATCH_SIZE);
      await Promise.all(batch.map(async (url) => {
        try {
          const response = await fetch(new Request(url, { cache: 'reload' }));
          if (response && (response.ok || response.type === 'opaque')) {
            await cache.put(new Request(url), response);
          }
        } catch (error) {
          console.warn('[SW] Could not precache:', url, error);
        }
      }));
    }
    await self.skipWaiting();
  })());
});

self.addEventListener('activate', (event) => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys
      .filter((key) => key.startsWith('pwa-cache-') && key !== CACHE_NAME)
      .map((key) => caches.delete(key)));
    await self.clients.claim();
  })());
});

self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') self.skipWaiting();
});

async function offlineFallback() {
  const cache = await caches.open(CACHE_NAME);
  return (await cache.match(OFFLINE_URL)) || Response.error();
}

async function matchPage(cache, request) {
  const direct = await cache.match(request, { ignoreSearch: true });
  if (direct) return direct;
  try {
    const url = new URL(request.url);
    if (url.pathname.endsWith('/')) {
      const indexUrl = url.origin + url.pathname + 'index.html';
      return (await cache.match(indexUrl, { ignoreSearch: true })) || null;
    }
  } catch (error) {}
  return null;
}

self.addEventListener('fetch', (event) => {
  const request = event.request;
  if (request.method !== 'GET') return;

  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.endsWith('/sw.js')) return;

  if (request.mode === 'navigate') {
    event.respondWith((async () => {
      try {
        const response = await fetch(request);
        if (response && response.ok) {
          const cache = await caches.open(CACHE_NAME);
          cache.put(request, response.clone());
        }
        return response;
      } catch (error) {
        const cache = await caches.open(CACHE_NAME);
        const cached = await matchPage(cache, request);
        if (cached) return cached;
        const scopeIndex = new URL('index.html', self.registration.scope).toString();
        return (await cache.match(scopeIndex, { ignoreSearch: true }))
          || (await offlineFallback());
      }
    })());
    return;
  }

  const isWebpPage = /\/pages\/[^/]+\.webp$/i.test(url.pathname);
  const isDataChunk = /\/data\/.+\.json$/i.test(url.pathname);

  if (isWebpPage) {
    event.respondWith((async () => {
      const webpCache = await caches.open(WEBP_CACHE);
      const hit = await webpCache.match(request, { ignoreSearch: true });
      if (hit) return hit;
      const runtimeCache = await caches.open(RUNTIME_CACHE);
      const rtHit = await runtimeCache.match(request, { ignoreSearch: true });
      if (rtHit) return rtHit;
      try {
        const response = await fetch(request);
        if (response && response.ok) runtimeCache.put(request, response.clone());
        return response;
      } catch (error) {
        return Response.error();
      }
    })());
    return;
  }

  if (isDataChunk) {
    event.respondWith((async () => {
      const runtimeCache = await caches.open(RUNTIME_CACHE);
      const cached = await runtimeCache.match(request, { ignoreSearch: true });
      if (cached) {
        fetch(request).then((response) => {
          if (response && response.ok) runtimeCache.put(request, response.clone());
        }).catch(() => {});
        return cached;
      }
      try {
        const response = await fetch(request);
        if (response && response.ok) runtimeCache.put(request, response.clone());
        return response;
      } catch (error) {
        return Response.error();
      }
    })());
    return;
  }

  event.respondWith((async () => {
    const cache = await caches.open(CACHE_NAME);
    const cached = await cache.match(request, { ignoreSearch: true });
    if (cached) {
      fetch(request).then((response) => {
        if (response && response.ok) cache.put(request, response.clone());
      }).catch(() => {});
      return cached;
    }
    try {
      const response = await fetch(request);
      if (response && response.ok) cache.put(request, response.clone());
      return response;
    } catch (error) {
      return Response.error();
    }
  })());
});
