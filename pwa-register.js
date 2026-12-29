(function () {
  if (!('serviceWorker' in navigator)) return;

  var host = location.hostname;
  var isLocal = host === 'localhost' || host === '127.0.0.1' || host === '[::1]' || host === '';
  if (!isLocal && location.protocol !== 'https:') return;

  var script = document.currentScript;
  var base;
  try {
    base = script && script.src ? new URL('.', script.src) : new URL('./', location.href);
  } catch (error) {
    base = new URL('./', location.href);
  }

  var RELOAD_KEY = 'pwa-register-last-reload';
  var RELOAD_COOLDOWN_MS = 30000;
  var hadController = !!navigator.serviceWorker.controller;
  var reloading = false;

  function allowReload() {
    try {
      var last = Number(window.sessionStorage.getItem(RELOAD_KEY) || 0);
      if (last && Date.now() - last < RELOAD_COOLDOWN_MS) return false;
      window.sessionStorage.setItem(RELOAD_KEY, String(Date.now()));
    } catch (error) {}
    return true;
  }

  navigator.serviceWorker.addEventListener('controllerchange', function () {
    if (reloading || !hadController || !allowReload()) return;
    reloading = true;
    window.location.reload();
  });

  function activateWhenReady(registration) {
    if (registration.waiting && navigator.serviceWorker.controller) {
      window.dispatchEvent(new CustomEvent('pwa-update-ready', { detail: registration }));
      registration.waiting.postMessage({ type: 'SKIP_WAITING' });
      return;
    }
    registration.addEventListener('updatefound', function () {
      var incoming = registration.installing;
      if (!incoming) return;
      incoming.addEventListener('statechange', function () {
        if (incoming.state === 'installed' && navigator.serviceWorker.controller) {
          window.dispatchEvent(new CustomEvent('pwa-update-ready', { detail: registration }));
          incoming.postMessage({ type: 'SKIP_WAITING' });
        }
      });
    });
  }

  var swUrl = new URL('sw.js', base).toString();

  function register() {
    navigator.serviceWorker.register(swUrl, { scope: base.pathname, updateViaCache: 'none' })
      .then(function (registration) {
        window.__pwaRegistration = registration;
        activateWhenReady(registration);
        var check = function () { registration.update().catch(function () {}); };
        check();
        setInterval(check, 30 * 60 * 1000);
        document.addEventListener('visibilitychange', function () {
          if (document.visibilityState === 'visible') check();
        });
      })
      .catch(function (error) {
        console.warn('[PWA] Service worker registration failed:', error);
      });
  }

  register();
})();
