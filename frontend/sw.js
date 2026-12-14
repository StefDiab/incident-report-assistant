/* Author: Mostafa Aldiab */
// Service worker: makes the app installable and lets the screens open without network.
// The AI (/api/...) always needs the network; without it the app falls back to the offline demo.
// Bump VERSION whenever you change frontend files, so phones get the new version.
const VERSION = "ira-v17";
const APP_SHELL = ["/", "/index.html", "/app.js", "/styles.css", "/manifest.webmanifest",
  "/icons/securitas-logo.png", "/icons/securitas-dots.png", "/icons/icon-192.png", "/icons/icon-512.png", "/icons/apple-touch-icon.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(APP_SHELL)));
  self.skipWaiting();
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)))));
  self.clients.claim();
});

self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.pathname.startsWith("/api/")) return; // API: network only
  // Network first (always newest code while developing), cache as fallback when offline.
  e.respondWith(
    fetch(e.request)
      .then(res => { const copy = res.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); return res; })
      .catch(() => caches.match(e.request).then(r => r || caches.match("/")))
  );
});
